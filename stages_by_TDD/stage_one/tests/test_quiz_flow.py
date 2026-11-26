"""Quiz flow: terminal interaction, feedback, and the program entry point.

Unit under test: ``quiz.play_quiz`` and ``quiz.main``. Input and output are
injected or patched, so no test needs a person or a real terminal.
"""

import builtins
import runpy
from pathlib import Path
from unittest.mock import Mock

import pytest

import quiz
from quiz import QUESTIONS, play_quiz


def make_question(correct="B"):
    return {
        "question": "Pick one?",
        "options": {"A": "alpha", "B": "beta", "C": "gamma", "D": "delta"},
        "correct_answer": correct,
    }


def test_full_quiz_shows_choices_feedback_and_final_score():
    """Title: A complete quiz shows each question once with feedback.

    Situation: Five built-in questions are answered with a padded lowercase
    right answer, a wrong letter, an empty answer, and two more answers.
    Coverage: STATEMENT, BRANCH, INTEGRATION
    Detail:
    - Runs every statement of play_quiz including the correct and incorrect
      feedback branches and the final summary.
    - Checks the prompt is asked once per question and the four choices are
      printed for every question.
    Expected: Score (3, 5); correct answers are praised, wrong answers reveal
    the right choice, and the summary reads 'You scored 3 out of 5.'.
    """
    answers = Mock(side_effect=[" b ", "X", "", "A", " b "])
    output = []

    result = play_quiz(input_fn=answers, output_fn=output.append)

    assert result == (3, 5)
    assert answers.call_count == len(QUESTIONS)
    displayed = "\n".join(output)
    for number in range(1, 6):
        assert displayed.count(f"Question {number}:") == 1
    assert "A) func" in displayed and "D) define" in displayed
    assert displayed.count("Correct!") == 3
    assert "Not quite. The correct answer is C) dictionary." in displayed
    assert "You scored 3 out of 5." in displayed


@pytest.mark.parametrize("correct", ["A", "B", "C", "D"])
def test_wrong_answer_reveals_the_correct_choice_for_every_label(correct):
    """Title: Feedback names the right label and text for each possible key.

    Situation: A one-question quiz whose correct label is A, B, C, or D is
    answered wrongly.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Takes the false branch of the correctness check and formats the
      correct label and its choice text.
    Expected: Output contains 'Not quite. The correct answer is X) text.'.
    """
    question = make_question(correct)
    wrong = next(label for label in "ABCD" if label != correct)
    output = []

    result = play_quiz([question], input_fn=lambda _p: wrong, output_fn=output.append)

    assert result == (0, 1)
    text = question["options"][correct]
    assert f"Not quite. The correct answer is {correct}) {text}." in output
    assert "Correct!" not in output


def test_empty_quiz_reports_zero_out_of_zero():
    """Title: A quiz without questions finishes immediately.

    Situation: play_quiz receives an empty question list (lower boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Takes the zero-iteration path of the question loop; the input function
      must never be called.
    Expected: Result (0, 0), summary 'You scored 0 out of 0.', no prompt.
    """
    input_fn = Mock()
    output = []

    assert play_quiz([], input_fn=input_fn, output_fn=output.append) == (0, 0)
    input_fn.assert_not_called()
    assert output[-1] == "\nYou scored 0 out of 0."


def test_single_question_quiz_is_the_smallest_non_empty_boundary():
    """Title: One question is asked once and scored 1 out of 1.

    Situation: A single correct question (first boundary above empty).
    Coverage: BOUNDARY
    Detail:
    - Confirms numbering starts at 1 and the loop runs exactly once.
    Expected: Result (1, 1) and 'Question 1:' printed exactly once.
    """
    output = []

    result = play_quiz([make_question("B")], input_fn=lambda _p: "b", output_fn=output.append)

    assert result == (1, 1)
    assert sum(line.startswith("\nQuestion 1:") for line in output) == 1


@pytest.mark.parametrize(
    "answer",
    [None, 5, 1.5, True, [], {}, b"A", object()],
    ids=["none", "int", "float", "bool", "list", "dict", "bytes", "object"],
)
def test_non_string_input_scores_wrong_and_is_asked_only_once(answer):
    """Title: Invalid input types do not crash or repeat the question.

    Situation: The injected input function returns a non-string value.
    Coverage: BRANCH, EQUIVALENCE, INTEGRATION
    Detail:
    - Exercises the answer-checking guard through the real quiz flow.
    - The brief says an invalid selection is incorrect and not re-asked.
    Expected: Result (0, 1) and the input function is called exactly once.
    """
    input_fn = Mock(return_value=answer)

    assert play_quiz(QUESTIONS[:1], input_fn=input_fn, output_fn=lambda _t: None) == (0, 1)
    assert input_fn.call_count == 1


def test_default_input_and_output_use_the_console(monkeypatch, capsys):
    """Title: Without injected functions the quiz uses input() and print().

    Situation: Neither input_fn nor output_fn is given; input() is patched.
    Coverage: BRANCH, STATEMENT
    Detail:
    - Takes the 'input_fn is None' and 'output_fn is None' true branches
      (the injected-function tests take the false branches).
    Expected: The quiz prints to stdout and reads answers from input().
    """
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "d")

    assert play_quiz(QUESTIONS[:1]) == (0, 1)
    assert "Welcome to the quiz!" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("use_default_input", "use_default_output"),
    [(True, False), (False, True)],
    ids=["default-input-only", "default-output-only"],
)
def test_each_default_is_independent_of_the_other(
    monkeypatch, capsys, use_default_input, use_default_output
):
    """Title: Injecting one function does not disable the other default.

    Situation: Only the input function, or only the output function, is given.
    Coverage: BRANCH, MCDC
    Detail:
    - The two 'is None' guards are independent single-condition decisions;
      varying one while the other is fixed shows each guard decides alone
      (independence pairs for both decisions).
    Expected: The injected function is used and the other falls back to the
    console implementation.
    """
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "a")
    collected = []
    kwargs = {}
    if not use_default_input:
        kwargs["input_fn"] = lambda _prompt: "a"
    if not use_default_output:
        kwargs["output_fn"] = collected.append

    assert play_quiz(QUESTIONS[:1], **kwargs) == (0, 1)
    printed = capsys.readouterr().out
    if use_default_output:
        assert "Welcome to the quiz!" in printed
    else:
        assert "Welcome to the quiz!" in collected and printed == ""


def test_main_returns_zero_after_a_completed_quiz(monkeypatch):
    """Title: main() reports success when the quiz completes.

    Situation: play_quiz is replaced by a stub that returns normally.
    Coverage: STATEMENT, BRANCH
    Detail:
    - Takes the no-exception path of the try block.
    Expected: main() returns 0 and the quiz was started once.
    """
    stub = Mock(return_value=(0, 0))
    monkeypatch.setattr(quiz, "play_quiz", stub)

    assert quiz.main() == 0
    stub.assert_called_once_with()


@pytest.mark.parametrize("error", [EOFError, KeyboardInterrupt])
def test_main_cancels_cleanly_when_input_ends_or_is_interrupted(monkeypatch, capsys, error):
    """Title: Closed stdin or Ctrl+C ends the game without a traceback.

    Situation: The player presses Ctrl+D (EOFError) or Ctrl+C
    (KeyboardInterrupt) while a question is waiting.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Takes the except branch for both supported exception types.
    Expected: main() prints 'Quiz cancelled.' and returns 1.
    """
    monkeypatch.setattr(quiz, "play_quiz", Mock(side_effect=error))

    assert quiz.main() == 1
    assert "Quiz cancelled." in capsys.readouterr().out


def test_module_runs_as_a_script(monkeypatch, capsys):
    """Title: Running quiz.py as a script starts the game and exits with 0.

    Situation: The file is executed like 'python quiz.py' with input patched.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Executes the __main__ guard and the SystemExit(main()) statement.
    Expected: SystemExit with code 0 and the final score printed.
    """
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "a")
    script = Path(quiz.__file__)

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(script), run_name="__main__")

    assert exit_info.value.code == 0
    assert "You scored" in capsys.readouterr().out
