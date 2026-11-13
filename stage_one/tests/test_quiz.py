from unittest.mock import Mock

import pytest

from quiz import QUESTIONS, calculate_score, is_correct_answer, play_quiz


@pytest.mark.parametrize(
    ("answer", "correct_answer", "expected"),
    [
        (answer, correct_answer, answer == correct_answer)
        for answer in "ABCD"
        for correct_answer in "ABCD"
    ],
)
def test_all_answer_choices_are_checked_against_each_correct_answer(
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
def test_valid_answers_ignore_case_and_surrounding_whitespace(answer, correct_answer):
    assert is_correct_answer(answer, correct_answer)


@pytest.mark.parametrize("answer", ["", " ", "X", "AA", "A!", "1"])
@pytest.mark.parametrize("correct_answer", "ABCD")
def test_malformed_string_answers_are_incorrect(answer, correct_answer):
    assert not is_correct_answer(answer, correct_answer)


@pytest.mark.parametrize(
    "answer",
    [
        pytest.param(None, id="none"),
        pytest.param(1, id="integer"),
        pytest.param(1.5, id="float"),
        pytest.param(True, id="boolean"),
        pytest.param([], id="list"),
        pytest.param({}, id="dict"),
        pytest.param(b"A", id="bytes"),
        pytest.param(object(), id="object"),
    ],
)
def test_non_string_answers_are_incorrect_without_crashing_quiz(answer):
    assert not is_correct_answer(answer, "A")

    input_fn = Mock(return_value=answer)
    output = []

    assert play_quiz(
        questions=QUESTIONS[:1],
        input_fn=input_fn,
        output_fn=output.append,
    ) == (0, 1)
    assert input_fn.call_count == 1


def test_calculate_score_returns_correct_and_total_counts():
    assert calculate_score([True, False, True, False, True]) == (3, 5)


def test_calculate_score_handles_no_questions():
    assert calculate_score([]) == (0, 0)


def test_play_quiz_shows_choices_gives_feedback_and_asks_once_per_question():
    answers = Mock(side_effect=[" b ", "X", "", "A", " b "])
    output = []

    result = play_quiz(input_fn=answers, output_fn=output.append)

    assert result == (3, 5)
    assert answers.call_count == len(QUESTIONS)
    displayed = "\n".join(output)
    assert "A) func" in displayed
    assert "B) def" in displayed
    assert "Correct!" in displayed
    assert "Not quite. The correct answer is C) dictionary." in displayed
    assert "You scored 3 out of 5." in displayed
