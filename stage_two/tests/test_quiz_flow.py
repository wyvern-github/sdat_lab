"""Game flow: presenting file-backed questions, feedback, and the entry point.

Unit under test: ``quiz.play_quiz`` and ``quiz.main`` working together with
``question_loader``. Input and output are injected; question files live in
temporary directories.
"""

import builtins
import json
import runpy
from pathlib import Path
from unittest.mock import Mock

import pytest

import quiz
from question_loader import load_questions
from quiz import QuizResult, play_quiz


def make_questions():
    difficulties = ["easy", "medium", "hard", "easy", "medium"]
    correct = ["A", "B", "C", "D", "A"]
    return [
        {
            "question": f"Question {index + 1}?",
            "options": {label: f"Option {label}{index + 1}" for label in "ABCD"},
            "correct_answer": correct[index],
            "difficulty": difficulties[index],
        }
        for index in range(5)
    ]


def test_file_backed_game_shows_each_question_once_and_the_weighted_result(tmp_path):
    """Title: A game loaded from a JSON file is played and scored end to end.

    Situation: Five questions are written to a temporary JSON file, loaded,
    and answered ' a ', 'X', 'C', 'D', 'A' (one wrong, one padded lowercase).
    Coverage: STATEMENT, BRANCH, INTEGRATION
    Detail:
    - Covers loader + game together, both feedback branches, and the final
      two summary lines.
    - Each question is presented exactly once with all four options.
    Expected: Result (4 correct, 5 questions, 7 of 9 points, 78%); the
    summary lines match the brief's wording and the wrong answer reveals B.
    """
    path = tmp_path / "questions.json"
    path.write_text(json.dumps({"questions": make_questions()}), encoding="utf-8")
    answers = iter([" a ", "X", "C", "D", "A"])
    output = []

    result = play_quiz(load_questions(path), lambda _p: next(answers), output.append)

    assert result == QuizResult(4, 5, 7, 9, 78)
    shown = "\n".join(output)
    for number in range(1, 6):
        assert shown.count(f"Question {number}:") == 1
    assert "A) Option A1" in shown and "D) Option D5" in shown
    assert "Not quite. The correct answer is B) Option B2." in shown
    assert "You answered 4 out of 5 questions correctly." in shown
    assert "Weighted score: 7 out of 9 (78%)." in shown


@pytest.mark.parametrize(
    ("answers", "expected"),
    [
        pytest.param(["A", "B", "C", "D", "A"], QuizResult(5, 5, 9, 9, 100), id="perfect"),
        pytest.param(["X"] * 5, QuizResult(0, 5, 0, 9, 0), id="nothing-correct"),
        pytest.param(["", None, 3, [], {}], QuizResult(0, 5, 0, 9, 0), id="invalid-inputs"),
    ],
)
def test_result_boundaries_zero_and_full_score(answers, expected):
    """Title: Lowest and highest possible results are reported correctly.

    Situation: All answers right, all wrong, and all of invalid types.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Boundaries of the percentage (0 and 100) and of earned points
      (0 and the maximum); invalid input is simply wrong, not re-asked.
    Expected: The matching QuizResult.
    """
    iterator = iter(answers)

    assert play_quiz(make_questions(), lambda _p: next(iterator), lambda _t: None) == expected


def test_each_question_is_asked_exactly_once_even_for_invalid_input():
    """Title: An invalid selection is wrong and is not asked again.

    Situation: Every answer is invalid (empty text).
    Coverage: BRANCH, INTEGRATION
    Detail:
    - The brief: an empty or other invalid selection is incorrect and the
      question is not repeated.
    Expected: The input function is called exactly five times.
    """
    input_fn = Mock(return_value="")

    play_quiz(make_questions(), input_fn, lambda _t: None)

    assert input_fn.call_count == 5


def test_correct_answer_feedback_and_wrong_answer_reveal():
    """Title: Feedback says 'Correct!' or reveals the right option.

    Situation: First question right, second wrong.
    Coverage: BRANCH
    Detail:
    - Takes both branches of the per-question feedback decision.
    Expected: 'Correct!' once; 'Not quite. The correct answer is B) ...' once.
    """
    answers = iter(["A", "A"])
    output = []

    play_quiz(make_questions()[:2], lambda _p: next(answers), output.append)

    assert output.count("Correct!") == 1
    assert "Not quite. The correct answer is B) Option B2." in output


def test_empty_question_list_is_rejected_by_scoring():
    """Title: Playing with no questions fails loudly instead of showing 0/0.

    Situation: An empty list reaches play_quiz (lower boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - The loop runs zero times and the scoring step rejects the empty quiz.
    Expected: ValueError 'at least one question'.
    """
    with pytest.raises(ValueError, match="at least one question"):
        play_quiz([], lambda _p: "A", lambda _t: None)


def test_default_input_and_output_use_the_console(monkeypatch, capsys):
    """Title: Without injected functions the game uses input() and print().

    Situation: input() is patched; no input_fn/output_fn are passed.
    Coverage: BRANCH, STATEMENT
    Detail:
    - True branches of both 'is None' defaults.
    Expected: The welcome text is printed and answers are read via input().
    """
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "a")

    assert play_quiz(make_questions()[:1]).correct_count == 1
    assert "Welcome to the quiz!" in capsys.readouterr().out


@pytest.mark.parametrize("inject", ["input", "output"])
def test_defaults_are_independent(monkeypatch, capsys, inject):
    """Title: Providing only one injected function keeps the other default.

    Situation: Only input_fn, or only output_fn, is injected.
    Coverage: BRANCH, MCDC
    Detail:
    - The two 'is None' guards are separate single-condition decisions; each
      is flipped while the other is held fixed (independence pairs).
    Expected: The injected one is used; the other uses the console.
    """
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "a")
    collected = []
    kwargs = (
        {"input_fn": lambda _p: "a"} if inject == "input" else {"output_fn": collected.append}
    )

    play_quiz(make_questions()[:1], **kwargs)

    printed = capsys.readouterr().out
    if inject == "input":
        assert "Welcome to the quiz!" in printed
    else:
        assert "Welcome to the quiz!" in collected and printed == ""


def test_main_plays_the_default_question_file_from_any_directory(monkeypatch, tmp_path):
    """Title: main() finds quiz_questions.json regardless of the cwd.

    Situation: The working directory is a temporary folder; play_quiz is a
    stub that records the loaded questions.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Guards against a cwd-relative default path.
    Expected: main() returns 0 and at least five questions were passed on.
    """
    played = []
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(quiz, "play_quiz", lambda questions: played.extend(questions))

    assert quiz.main() == 0
    assert len(played) >= 5


def test_main_reports_a_bad_question_file_without_starting(monkeypatch, capsys, tmp_path):
    """Title: A missing or invalid question file stops startup with exit 1.

    Situation: DEFAULT_QUESTION_FILE points to a missing file.
    Coverage: BRANCH, STATEMENT
    Detail:
    - Takes the QuestionDataError branch of main().
    Expected: Exit code 1, message on stderr, no quiz started.
    """
    started = Mock()
    monkeypatch.setattr(quiz, "DEFAULT_QUESTION_FILE", tmp_path / "missing.json")
    monkeypatch.setattr(quiz, "play_quiz", started)

    assert quiz.main() == 1
    assert "Error loading quiz questions" in capsys.readouterr().err
    started.assert_not_called()


@pytest.mark.parametrize("error", [EOFError, KeyboardInterrupt])
def test_main_cancels_cleanly_on_eof_or_interrupt(monkeypatch, capsys, error):
    """Title: Ctrl+D or Ctrl+C ends the game without a traceback.

    Situation: play_quiz raises EOFError or KeyboardInterrupt.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Takes the except branch for both exception types.
    Expected: 'Quiz cancelled.' is printed and main() returns 1.
    """
    monkeypatch.setattr(quiz, "play_quiz", Mock(side_effect=error))

    assert quiz.main() == 1
    assert "Quiz cancelled." in capsys.readouterr().out


def test_module_runs_as_a_script(monkeypatch, capsys):
    """Title: Running quiz.py as a script plays the bank and exits with 0.

    Situation: The file is executed like 'python quiz.py' with input patched.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Executes the __main__ guard and SystemExit(main()).
    Expected: SystemExit code 0 and the weighted score printed.
    """
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "a")

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(Path(quiz.__file__)), run_name="__main__")

    assert exit_info.value.code == 0
    assert "Weighted score:" in capsys.readouterr().out
