"""Quiz rules: answer checking, difficulty weights, weighted score, percentage.

Unit under test: the pure functions of ``quiz``. The percentage and weight
functions are tested at every boundary of their input space, and the compound
guard in ``difficulty_weight`` is covered with MC/DC pairs.
"""

import pytest

from quiz import (
    calculate_percentage,
    calculate_score,
    difficulty_weight,
    is_correct_answer,
)


def make_questions(difficulties=("easy", "medium", "hard", "easy", "medium"),
                   answers=("A", "B", "C", "D", "A")):
    return [
        {
            "question": f"Question {index + 1}?",
            "options": {label: f"Option {label}{index + 1}" for label in "ABCD"},
            "correct_answer": answers[index],
            "difficulty": difficulties[index],
        }
        for index in range(len(difficulties))
    ]


@pytest.mark.parametrize(
    ("answer", "correct_answer"),
    [(a, c) for a in "ABCD" for c in "ABCD"],
    ids=lambda value: str(value),
)
def test_answer_matches_only_the_correct_label(answer, correct_answer):
    """Title: Each of the 16 answer/correct-label pairs is judged correctly.

    Situation: Every label typed against every possible correct label.
    Coverage: STATEMENT, BRANCH, EQUIVALENCE, MCDC
    Detail:
    - True and false branch of the comparison statement.
    - The single-condition decision's independence pair is the equal /
      different label cases.
    Expected: Correct exactly when the two labels are identical.
    """
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)


@pytest.mark.parametrize(
    ("typed", "correct_answer"),
    [(t, c) for c in "ABCD"
     for t in (c.lower(), f" {c.lower()} ", f"\t{c}\n", f"  {c}", f"{c}   ")],
    ids=repr,
)
def test_answer_ignores_case_and_surrounding_whitespace(typed, correct_answer):
    """Title: ' b ' counts as B, as the project brief requires.

    Situation: Lowercase and whitespace-padded forms of each correct label.
    Coverage: EQUIVALENCE, BOUNDARY
    Detail:
    - Boundary: no padding, one-sided padding, two-sided padding.
    Expected: Judged correct.
    """
    assert is_correct_answer(typed, correct_answer) is True


@pytest.mark.parametrize(
    "answer",
    ["", " ", "X", "AA", "A!", "1", "@", "E", "`", "e", None, 1, 1.5, True, [], {}, b"A", object()],
    ids=lambda value: type(value).__name__ + ":" + (repr(value) if isinstance(value, str) else ""),
)
def test_invalid_answers_are_incorrect_and_never_raise(answer):
    """Title: Empty, malformed, out-of-range, and non-string answers are wrong.

    Situation: Strings next to the A-D range, empty text, and values of
    other types.
    Coverage: BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - True branch of the isinstance(answer, str) guard for the non-strings.
    - Boundary characters '@', 'E', '`', 'e' just outside the label range.
    Expected: False without raising an exception.
    """
    assert is_correct_answer(answer, "A") is False


@pytest.mark.parametrize(("difficulty", "weight"), [("easy", 1), ("medium", 2), ("hard", 3)])
def test_difficulty_weights_follow_the_brief(difficulty, weight):
    """Title: easy = 1, medium = 2, hard = 3.

    Situation: Each supported difficulty level.
    Coverage: STATEMENT, BRANCH, EQUIVALENCE, MCDC
    Detail:
    - Decision: 'not isinstance(d, str) or d not in WEIGHTS'. Supported
      values are the all-False vector that anchors the MC/DC pairs.
    Expected: The weight from the brief's table.
    """
    assert difficulty_weight(difficulty) == weight


@pytest.mark.parametrize(
    "difficulty",
    [
        pytest.param(None, id="type-null"),
        pytest.param(1, id="type-int"),
        pytest.param([], id="type-unhashable-list"),
        pytest.param({}, id="type-unhashable-dict"),
        pytest.param("trivial", id="value-unknown"),
        pytest.param("Easy", id="value-capitalised"),
        pytest.param("", id="value-empty"),
        pytest.param(" hard", id="value-padded"),
    ],
)
def test_unsupported_difficulty_raises_value_error(difficulty):
    """Title: Unknown or wrongly typed difficulty raises ValueError.

    Situation: Null, number, unhashable containers, unknown or differently
    spelled difficulty names.
    Coverage: MCDC, BRANCH, EQUIVALENCE
    Detail:
    - MC/DC for 'not isinstance(d, str) or d not in WEIGHTS': type-* make
      condition 1 True (short-circuit), value-* keep it False and make
      condition 2 True.
    - Unhashable values prove the type check runs before the lookup (no
      TypeError leaks out).
    Expected: ValueError 'Unsupported difficulty'.
    """
    with pytest.raises(ValueError, match="Unsupported difficulty"):
        difficulty_weight(difficulty)


@pytest.mark.parametrize(
    ("answers", "expected"),
    [
        pytest.param([" a ", "X", "C", "D", "A"], (4, 7, 9), id="one-wrong"),
        pytest.param(["X"] * 5, (0, 0, 9), id="all-wrong"),
        pytest.param(["A", "B", "C", "D", "A"], (5, 9, 9), id="all-correct"),
        pytest.param([None, None, None, None, "A"], (1, 2, 9), id="only-last-medium"),
        pytest.param(["A", None, None, None, None], (1, 1, 9), id="only-first-easy"),
        pytest.param([None, None, "C", None, None], (1, 3, 9), id="only-hard"),
    ],
)
def test_score_counts_correct_earned_and_maximum_points(answers, expected):
    """Title: Weighted score sums only correct answers' weights.

    Situation: Five questions (weights 1, 2, 3, 1, 2; maximum 9) with none,
    some, one, or all answers correct, including first/last position.
    Coverage: STATEMENT, BRANCH, BOUNDARY
    Detail:
    - Boundaries: 0 points earned, maximum earned, a single answer earned.
    - Both branches of the per-answer correctness check.
    Expected: (correct count, earned points, maximum points).
    """
    assert calculate_score(make_questions(), answers) == expected


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_single_question_quiz_scores_its_weight(difficulty):
    """Title: A one-question quiz earns exactly that question's weight.

    Situation: One correct answer for each difficulty.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Smallest non-empty input to calculate_score.
    Expected: (1, weight, weight).
    """
    question = make_questions((difficulty,), ("A",))

    weight = difficulty_weight(difficulty)
    assert calculate_score(question, ["A"]) == (1, weight, weight)


@pytest.mark.parametrize(
    ("question_count", "answer_count"),
    [(5, 4), (5, 6), (5, 0), (1, 2)],
    ids=["one-answer-missing", "one-answer-extra", "no-answers", "extra-for-one-question"],
)
def test_score_rejects_mismatched_question_and_answer_counts(question_count, answer_count):
    """Title: The number of answers must equal the number of questions.

    Situation: One answer too few/many, none at all, and an extra answer for
    a single-question quiz.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary: off by one in both directions around the equal case.
    Expected: ValueError 'same number'.
    """
    questions = make_questions(("easy",) * 5, ("A",) * 5)[:question_count]

    with pytest.raises(ValueError, match="same number"):
        calculate_score(questions, ["A"] * answer_count)


def test_score_rejects_an_empty_quiz():
    """Title: A quiz needs at least one question.

    Situation: Empty question and answer lists.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'not questions', the lower boundary of the input size.
    Expected: ValueError 'at least one question'.
    """
    with pytest.raises(ValueError, match="at least one question"):
        calculate_score([], [])


def test_score_propagates_an_invalid_difficulty():
    """Title: A question with an unsupported difficulty is not silently scored.

    Situation: One of the questions has difficulty 'trivial'.
    Coverage: BRANCH, INTEGRATION
    Detail:
    - The brief forbids substituting default values for malformed data.
    Expected: ValueError 'Unsupported difficulty'.
    """
    questions = make_questions()
    questions[2]["difficulty"] = "trivial"

    with pytest.raises(ValueError, match="Unsupported difficulty"):
        calculate_score(questions, ["A"] * 5)


@pytest.mark.parametrize(
    ("earned", "maximum", "expected"),
    [
        pytest.param(0, 1, 0, id="zero-of-one"),
        pytest.param(1, 1, 100, id="full-of-one"),
        pytest.param(7, 10, 70, id="brief-example"),
        pytest.param(0, 10, 0, id="zero"),
        pytest.param(10, 10, 100, id="full"),
        pytest.param(1, 3, 33, id="third-rounds-down"),
        pytest.param(2, 3, 67, id="two-thirds-rounds-up"),
        pytest.param(1, 8, 13, id="half-12.5-rounds-up"),
        pytest.param(3, 8, 38, id="half-37.5-rounds-up"),
        pytest.param(5, 8, 63, id="half-62.5-rounds-up"),
        pytest.param(7, 8, 88, id="half-87.5-rounds-up"),
        pytest.param(1, 200, 1, id="half-0.5-rounds-up"),
        pytest.param(199, 200, 100, id="half-99.5-rounds-up"),
        pytest.param(49, 100, 49, id="just-below-half"),
        pytest.param(1, 201, 0, id="0.497-rounds-down"),
        pytest.param(99, 100, 99, id="99-percent"),
        pytest.param(1, 1000, 0, id="tiny-share"),
        pytest.param(1999, 2000, 100, id="large-values-99.95"),
    ],
)
def test_percentage_is_rounded_to_the_nearest_whole_number(earned, maximum, expected):
    """Title: Percentage = earned / maximum x 100, nearest whole number.

    Situation: Zero, full, the brief's 7 of 10, thirds, exact .5 fractions
    (12.5, 37.5, 62.5, 87.5, 0.5, 99.5), and values just below/above .5.
    Coverage: BOUNDARY, EQUIVALENCE, STATEMENT
    Detail:
    - Boundaries: 0%, 100%, and the rounding midpoint. Python's round() uses
      banker's rounding (12.5 -> 12); the brief asks for the nearest whole
      number, so halves must round up (12.5 -> 13).
    Expected: The documented percentage.
    """
    assert calculate_percentage(earned, maximum) == expected


@pytest.mark.parametrize("maximum", [0, -1, -10])
def test_percentage_rejects_a_non_positive_maximum(maximum):
    """Title: The maximum score must be positive.

    Situation: Maximum of 0 (boundary), -1 (just below), and -10.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'maximum_points <= 0'; 1 is the first accepted value
      (see the percentage test).
    Expected: ValueError 'maximum score must be positive'.
    """
    with pytest.raises(ValueError, match="maximum score must be positive"):
        calculate_percentage(0, maximum)
