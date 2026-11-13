import json

import pytest

import quiz
from question_loader import load_questions
from quiz import (
    calculate_percentage,
    calculate_score,
    difficulty_weight,
    is_correct_answer,
    play_quiz,
)


def make_questions():
    difficulties = ["easy", "medium", "hard", "easy", "medium"]
    correct_answers = ["A", "B", "C", "D", "A"]
    return [
        {
            "question": f"Question {index + 1}?",
            "options": {
                "A": f"Option A{index + 1}",
                "B": f"Option B{index + 1}",
                "C": f"Option C{index + 1}",
                "D": f"Option D{index + 1}",
            },
            "correct_answer": correct_answers[index],
            "difficulty": difficulties[index],
        }
        for index in range(5)
    ]


@pytest.mark.parametrize(
    ("answer", "correct_answer", "expected"),
    [
        (answer, correct_answer, answer == correct_answer)
        for answer in "ABCD"
        for correct_answer in "ABCD"
    ],
)
def test_answer_checking_matches_only_the_correct_label(
    answer, correct_answer, expected
):
    assert is_correct_answer(answer, correct_answer) is expected


@pytest.mark.parametrize(
    ("answer", "correct_answer"),
    [
        (variant, correct_answer)
        for correct_answer in "ABCD"
        for variant in (
            correct_answer.lower(),
            f" {correct_answer.lower()} ",
            f"\t{correct_answer}\n",
        )
    ],
)
def test_answer_checking_normalizes_case_and_whitespace(answer, correct_answer):
    assert is_correct_answer(answer, correct_answer)


@pytest.mark.parametrize("answer", ["", " ", "X", "AA", "A!", None, 1, [], {}])
def test_invalid_answers_are_incorrect_without_crashing(answer):
    assert not is_correct_answer(answer, "A")


@pytest.mark.parametrize(
    ("difficulty", "weight"),
    [("easy", 1), ("medium", 2), ("hard", 3)],
)
def test_difficulty_weight(difficulty, weight):
    assert difficulty_weight(difficulty) == weight


def test_unknown_difficulty_raises_clear_error():
    with pytest.raises(ValueError, match="Unsupported difficulty"):
        difficulty_weight("trivial")


def test_calculate_score_includes_correct_count_earned_and_maximum_points():
    questions = make_questions()

    assert calculate_score(questions, [" a ", "X", "C", "D", "A"]) == (4, 7, 9)


def test_calculate_score_handles_all_incorrect_answers():
    assert calculate_score(make_questions(), ["X"] * 5) == (0, 0, 9)


def test_calculate_score_handles_all_correct_answers():
    questions = make_questions()
    answers = [question["correct_answer"] for question in questions]

    assert calculate_score(questions, answers) == (5, 9, 9)


def test_calculate_score_rejects_mismatched_question_and_answer_counts():
    with pytest.raises(ValueError, match="same number"):
        calculate_score(make_questions(), ["A"])


def test_calculate_score_rejects_empty_quiz():
    with pytest.raises(ValueError, match="at least one question"):
        calculate_score([], [])


@pytest.mark.parametrize(
    ("earned", "maximum", "expected"),
    [(7, 10, 70), (0, 10, 0), (10, 10, 100), (2, 3, 67)],
)
def test_percentage_is_rounded_to_nearest_whole_number(earned, maximum, expected):
    assert calculate_percentage(earned, maximum) == expected


def test_percentage_rejects_zero_maximum():
    with pytest.raises(ValueError, match="maximum score must be positive"):
        calculate_percentage(0, 0)


def test_file_backed_game_presents_each_question_once_and_shows_weighted_result(
    tmp_path,
):
    questions = make_questions()
    question_file = tmp_path / "questions.json"
    question_file.write_text(
        json.dumps({"questions": questions}),
        encoding="utf-8",
    )
    loaded_questions = load_questions(question_file)
    answers = iter([" a ", "X", "C", "D", "A"])
    output = []

    result = play_quiz(
        loaded_questions,
        input_fn=lambda _prompt: next(answers),
        output_fn=output.append,
    )

    assert result == (4, 5, 7, 9, 78)
    displayed = "\n".join(output)
    for index in range(1, 6):
        assert displayed.count(f"Question {index}:") == 1
    assert "A) Option A1" in displayed
    assert "D) Option D5" in displayed
    assert "Not quite. The correct answer is B) Option B2." in displayed
    assert "You answered 4 out of 5 questions correctly." in displayed
    assert "Weighted score: 7 out of 9 (78%)." in displayed


def test_main_loads_default_question_file_from_any_working_directory(
    monkeypatch, tmp_path
):
    loaded_questions = []
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(
        quiz,
        "play_quiz",
        lambda questions: loaded_questions.extend(questions),
    )

    assert quiz.main() == 0
    assert len(loaded_questions) >= 5


def test_main_reports_question_file_errors_without_starting_quiz(
    monkeypatch, capsys, tmp_path
):
    started = []
    monkeypatch.setattr(quiz, "DEFAULT_QUESTION_FILE", tmp_path / "missing.json")
    monkeypatch.setattr(quiz, "play_quiz", lambda _questions: started.append(True))

    assert quiz.main() == 1
    assert "Error loading quiz questions" in capsys.readouterr().err
    assert started == []
