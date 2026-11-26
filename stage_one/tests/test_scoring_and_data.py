"""Scoring and question data: score counting and integrity of ``QUESTIONS``.

Unit under test: ``quiz.calculate_score`` and the built-in ``quiz.QUESTIONS``
tuple. The tests cover the empty, single, and full-quiz boundaries of scoring
and the structural rules of the project brief for the question data.
"""

import pytest

from quiz import QUESTIONS, calculate_score


@pytest.mark.parametrize(
    ("results", "expected"),
    [
        pytest.param([], (0, 0), id="empty-quiz"),
        pytest.param([True], (1, 1), id="one-correct"),
        pytest.param([False], (0, 1), id="one-wrong"),
        pytest.param([True, False], (1, 2), id="mixed-two"),
        pytest.param([False] * 5, (0, 5), id="all-wrong"),
        pytest.param([True] * 5, (5, 5), id="all-correct"),
        pytest.param([True, False, True, False, True], (3, 5), id="alternating"),
        pytest.param([False, False, False, False, True], (1, 5), id="last-only"),
        pytest.param([True, False, False, False, False], (1, 5), id="first-only"),
    ],
)
def test_calculate_score_counts_correct_and_total(results, expected):
    """Title: Score is the number of correct answers and the total asked.

    Situation: Result lists of length 0, 1, 2, and 5 with none, some, and all
    answers correct, and with the correct answer first or last.
    Coverage: STATEMENT, BOUNDARY, EQUIVALENCE
    Detail:
    - Boundaries: empty quiz (0 of 0), smallest non-empty quiz (1), minimum
      brief-sized quiz (5), score 0 and score == total.
    - Position cases guard against off-by-one errors in the counting.
    Expected: calculate_score returns (correct_count, total_count).
    """
    assert calculate_score(results) == expected


def test_calculate_score_accepts_a_one_shot_iterator():
    """Title: A generator of results is consumed exactly once.

    Situation: The caller passes a generator instead of a list, so iterating
    it twice (once for the sum, once for the length) would lose data.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - Equivalence class: any iterable, not only sequences.
    Expected: The generator yields (2, 3) for True, False, True.
    """
    assert calculate_score(value for value in (True, False, True)) == (2, 3)


def test_built_in_questions_meet_the_brief():
    """Title: The built-in question set follows the project brief.

    Situation: The shipped QUESTIONS tuple is inspected without playing.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Boundary: the brief requires at least five questions.
    - Each question has text, exactly the labels A-D with non-empty choices,
      and a correct answer that is one of those labels.
    Expected: All structural rules hold for every question.
    """
    assert len(QUESTIONS) >= 5
    for question in QUESTIONS:
        assert question["question"].strip()
        assert list(question["options"]) == ["A", "B", "C", "D"]
        assert all(text.strip() for text in question["options"].values())
        assert question["correct_answer"] in question["options"]


def test_built_in_questions_are_unique_and_have_distinct_choices():
    """Title: Questions and their choices are not duplicated.

    Situation: The shipped QUESTIONS are checked for repeated prompts and for
    repeated choices inside one question (an ambiguous item).
    Coverage: EQUIVALENCE
    Detail:
    - Each question must be asked only once and have four distinguishable
      choices so that exactly one answer can be correct.
    Expected: Prompts are unique and each question has four distinct choices.
    """
    prompts = [question["question"] for question in QUESTIONS]
    assert len(set(prompts)) == len(prompts)
    for question in QUESTIONS:
        assert len(set(question["options"].values())) == 4
