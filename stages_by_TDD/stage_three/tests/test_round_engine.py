"""Round engine: question pool, shuffling, adaptive weights, results, retirement.

Unit under test: the pure functions of ``round_engine``. These tests carry the
Stage Three rules: the five-question minimum, the 10-second slow threshold,
"strictly faster than the average" eligibility, one-point weight increases, and
retirement of eligible questions in pool order. Every compound decision has
MC/DC pairs, and every numeric limit is tested below, on, and above the limit.
"""

import math

import pytest

from round_engine import (
    AnswerRecord,
    MINIMUM_QUESTION_COUNT,
    QuestionItem,
    SLOW_ANSWER_SECONDS,
    calculate_round_result,
    create_question_pool,
    difficulty_weight,
    eligible_question_ids,
    prepare_round,
    update_question_pool,
    weight_for_question,
)


def make_question(index, difficulty="easy"):
    return {
        "question": f"Question {index}?",
        "options": {label: f"Option {label}{index}" for label in "ABCD"},
        "correct_answer": "A",
        "difficulty": difficulty,
    }


def make_pool(count, difficulties=None):
    difficulties = difficulties or ["easy"] * count
    return create_question_pool([make_question(i, difficulties[i]) for i in range(count)])


def record(item, correct=True, elapsed=1.0, weight=1):
    return AnswerRecord(question=item, correct=correct, elapsed_seconds=elapsed, weight=weight)


# ------------------------------------------------------------------ pool


@pytest.mark.parametrize(
    ("count", "accepted"),
    [(0, False), (1, False), (4, False), (5, True), (6, True), (146, True)],
)
def test_pool_needs_at_least_five_questions(count, accepted):
    """Title: A game pool is created only from five or more questions.

    Situation: Pools of 0, 1, 4, 5, 6, and 146 questions.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary values around MINIMUM_QUESTION_COUNT (5): 4 fails, 5 passes.
    Expected: Fewer than five raise ValueError; otherwise one QuestionItem per
    question with stable ids 0..n-1 in input order.
    """
    questions = [make_question(i) for i in range(count)]

    if not accepted:
        with pytest.raises(ValueError, match="at least 5 questions"):
            create_question_pool(questions)
        return
    pool = create_question_pool(questions)
    assert [item.question_id for item in pool] == list(range(count))
    assert [item.data for item in pool] == questions


@pytest.mark.parametrize(("difficulty", "weight"), [("easy", 1), ("medium", 2), ("hard", 3)])
def test_base_weights_follow_the_brief(difficulty, weight):
    """Title: Base difficulty weights are 1, 2, and 3.

    Situation: Each supported difficulty.
    Coverage: STATEMENT, BRANCH, EQUIVALENCE, MCDC
    Detail:
    - Valid values are the all-False vector of the decision
      'not isinstance(d, str) or d not in WEIGHTS' that anchors its pairs.
    Expected: easy 1, medium 2, hard 3.
    """
    assert difficulty_weight(difficulty) == weight


@pytest.mark.parametrize(
    "difficulty",
    [
        pytest.param(None, id="type-null"),
        pytest.param(3, id="type-int"),
        pytest.param([], id="type-unhashable-list"),
        pytest.param("trivial", id="value-unknown"),
        pytest.param("Hard", id="value-capitalised"),
        pytest.param("", id="value-empty"),
    ],
)
def test_unsupported_difficulty_is_rejected(difficulty):
    """Title: Unknown or wrongly typed difficulty raises ValueError.

    Situation: Null, number, unhashable list, unknown/capitalised/empty text.
    Coverage: MCDC, BRANCH, EQUIVALENCE
    Detail:
    - MC/DC for 'not isinstance(d, str) or d not in WEIGHTS': type-* make
      condition 1 True; value-* keep it False and make condition 2 True.
    Expected: ValueError 'Unsupported difficulty' (never a TypeError).
    """
    with pytest.raises(ValueError, match="Unsupported difficulty"):
        difficulty_weight(difficulty)


# ----------------------------------------------------------------- shuffle


def test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool():
    """Title: Each round is a shuffled copy; the stored pool keeps its order.

    Situation: A six-question pool and a shuffle function that reverses the
    list in place.
    Coverage: STATEMENT, BRANCH
    Detail:
    - The shuffle function is injected so the order is deterministic; the
      pool tuple must not be mutated (retirement relies on pool order).
    Expected: The round is the reversed pool; the pool is unchanged; every
    question appears exactly once.
    """
    pool = make_pool(6)

    round_questions = prepare_round(pool, lambda items: items.reverse())

    assert round_questions == tuple(reversed(pool))
    assert [item.question_id for item in pool] == list(range(6))
    assert sorted(item.question_id for item in round_questions) == list(range(6))


def test_prepare_round_calls_the_shuffle_function_once_with_a_list():
    """Title: The shuffle function receives a fresh list exactly once.

    Situation: A recording shuffle function is injected.
    Coverage: STATEMENT
    Detail:
    - Proves the engine shuffles at the start of every round (one call per
      round) and does not hand the pool itself to the shuffler.
    Expected: One call with a list equal to the pool contents.
    """
    pool = make_pool(5)
    calls = []

    prepare_round(pool, calls.append)

    assert len(calls) == 1 and isinstance(calls[0], list) and tuple(calls[0]) == pool


@pytest.mark.parametrize(("count", "accepted"), [(0, False), (4, False), (5, True), (6, True)])
def test_prepare_round_enforces_the_five_question_minimum(count, accepted):
    """Title: A round never starts with fewer than five questions.

    Situation: Pools of 0, 4, 5, and 6 items (QuestionItem tuples built
    directly so the pool factory's own check is bypassed).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary: 4 fails, 5 passes.
    Expected: ValueError 'at least 5 questions' below the minimum.
    """
    pool = tuple(QuestionItem(i, make_question(i)) for i in range(count))

    if accepted:
        assert len(prepare_round(pool, lambda _items: None)) == count
    else:
        with pytest.raises(ValueError, match="at least 5 questions"):
            prepare_round(pool, lambda _items: None)


# ------------------------------------------------------------------ weights


@pytest.mark.parametrize("difficulty", ["easy", "medium", "hard"])
def test_first_round_weight_is_the_base_weight(difficulty):
    """Title: Without a previous result the weight equals the difficulty weight.

    Situation: No previous record (first round).
    Coverage: BRANCH, MCDC
    Detail:
    - Decision 'previous is None or previous.id != question.id': condition 1
      True (short-circuit). Pair for condition 1: this test (T -> base)
      versus a matching record (F, F -> continue to the adaptive rules).
    Expected: The unchanged base weight.
    """
    item = QuestionItem(0, make_question(0, difficulty))

    assert weight_for_question(item) == difficulty_weight(difficulty)
    assert weight_for_question(item, None) == difficulty_weight(difficulty)


def test_record_of_another_question_does_not_change_the_weight():
    """Title: A previous record for a different question id is ignored.

    Situation: The previous record belongs to question 7, not question 0, and
    describes a miss that would otherwise add a point.
    Coverage: MCDC, BRANCH
    Detail:
    - Decision 'previous is None or previous.id != question.id': condition 1
      False, condition 2 True. Pair for condition 2: a matching id (F, F).
    Expected: The base weight (no increase).
    """
    item = QuestionItem(0, make_question(0, "medium"))
    other = QuestionItem(7, make_question(7))

    assert weight_for_question(item, record(other, correct=False, elapsed=99.0)) == 2


@pytest.mark.parametrize(
    ("correct", "elapsed", "increase"),
    [
        pytest.param(True, 0.0, 0, id="correct-instant"),
        pytest.param(True, 1.0, 0, id="correct-fast"),
        pytest.param(True, 9.999, 0, id="correct-just-below-10s"),
        pytest.param(True, SLOW_ANSWER_SECONDS, 1, id="correct-exactly-10s"),
        pytest.param(True, 10.001, 1, id="correct-just-above-10s"),
        pytest.param(True, 600.0, 1, id="correct-very-slow"),
        pytest.param(False, 0.0, 1, id="missed-instant"),
        pytest.param(False, 5.0, 1, id="missed-fast"),
        pytest.param(False, 9.999, 1, id="missed-just-below-10s"),
        pytest.param(False, 10.0, 1, id="missed-and-exactly-slow"),
        pytest.param(False, 600.0, 1, id="missed-and-very-slow"),
    ],
)
@pytest.mark.parametrize(("difficulty", "base"), [("easy", 1), ("medium", 2), ("hard", 3)])
def test_adaptive_weight_adds_at_most_one_point(difficulty, base, correct, elapsed, increase):
    """Title: A previous miss or a 10 s+ answer adds exactly one point.

    Situation: Every difficulty combined with correct/missed answers at 0 s,
    just below 10 s, exactly 10 s, just above 10 s, and very slow.
    Coverage: MCDC, BOUNDARY, BRANCH
    Detail:
    - Decision 'not previous.correct or previous.elapsed >= 10': a miss makes
      condition 1 True (short-circuit); a correct answer keeps it False so
      condition 2 decides - the correct-fast / correct-slow cases are its pair
      and the miss / correct-fast cases are the pair for condition 1.
    - Boundary: 9.999 s (no increase) versus 10.0 s (increase). A missed and
      slow answer still increases by only one.
    Expected: base weight + increase.
    """
    item = QuestionItem(3, make_question(3, difficulty))
    previous = record(item, correct=correct, elapsed=elapsed, weight=base)

    assert weight_for_question(item, previous) == base + increase


# ------------------------------------------------------------------ results


def test_round_result_summarises_times_counts_and_points():
    """Title: A round result aggregates all answers, correct or not.

    Situation: Three answers (1 s correct w1, 3 s wrong w2, 8 s correct w3).
    Coverage: STATEMENT, BRANCH
    Detail:
    - The average includes the incorrect answer; earned points count only
      correct answers' weights; the maximum counts every question.
    Expected: average 4.0 s, 2 correct, 4 earned, 6 maximum, 67 percent.
    """
    pool = make_pool(5)
    result = calculate_round_result(
        (
            record(pool[0], True, 1.0, 1),
            record(pool[1], False, 3.0, 2),
            record(pool[2], True, 8.0, 3),
        )
    )

    assert result.average_response_time == pytest.approx(4.0)
    assert (result.correct_count, result.earned_points, result.maximum_points) == (2, 4, 6)
    assert result.percentage == 67
    assert len(result.records) == 3


def test_round_result_of_a_single_answer_is_valid():
    """Title: One answer is the smallest valid round.

    Situation: A single correct answer taking 0 s (also the lowest legal time).
    Coverage: BOUNDARY
    Detail:
    - Boundaries: one record; elapsed time exactly 0 is accepted.
    Expected: average 0.0, 1 of 1 correct, 100 percent.
    """
    result = calculate_round_result((record(make_pool(5)[0], True, 0.0, 2),))

    assert result.average_response_time == 0.0
    assert (result.correct_count, result.earned_points, result.maximum_points) == (1, 2, 2)
    assert result.percentage == 100


def test_round_result_of_all_wrong_answers_earns_zero():
    """Title: All-wrong rounds earn zero points.

    Situation: Five incorrect answers.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Lower boundary of the score; the average time is still computed.
    Expected: 0 correct, 0 earned, 5 maximum, 0 percent.
    """
    pool = make_pool(5)
    result = calculate_round_result(tuple(record(item, False, 2.0, 1) for item in pool))

    assert (result.correct_count, result.earned_points, result.maximum_points) == (0, 0, 5)
    assert result.percentage == 0
    assert result.average_response_time == pytest.approx(2.0)


@pytest.mark.parametrize(
    ("correct_flags", "expected_percentage"),
    [
        pytest.param([True] + [False] * 7, 13, id="12.5-rounds-up"),
        pytest.param([True] * 3 + [False] * 5, 38, id="37.5-rounds-up"),
        pytest.param([True] * 5 + [False] * 3, 63, id="62.5-rounds-up"),
        pytest.param([True] * 7 + [False], 88, id="87.5-rounds-up"),
        pytest.param([True] + [False] * 2, 33, id="33.3-rounds-down"),
        pytest.param([True] * 2 + [False], 67, id="66.7-rounds-up"),
        pytest.param([True] * 8, 100, id="full"),
    ],
)
def test_percentage_rounds_halves_up(correct_flags, expected_percentage):
    """Title: Percentages are rounded to the nearest whole number, halves up.

    Situation: Weight-1 rounds of 3 or 8 questions that give exact .5 fractions
    (12.5, 37.5, 62.5, 87.5), thirds, and a perfect score.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Python's round() would give 12 for 12.5 (banker's rounding); the brief
      asks for the nearest whole number, so a half goes up.
    Expected: The documented percentage.
    """
    pool = tuple(QuestionItem(i, make_question(i)) for i in range(len(correct_flags)))
    result = calculate_round_result(
        tuple(record(item, flag, 1.0, 1) for item, flag in zip(pool, correct_flags))
    )

    assert result.percentage == expected_percentage


def test_round_result_rejects_an_empty_round():
    """Title: A round needs at least one answer.

    Situation: An empty record list (lower boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'not records'.
    Expected: ValueError 'at least one answer'.
    """
    with pytest.raises(ValueError, match="at least one answer"):
        calculate_round_result(())


@pytest.mark.parametrize(
    "elapsed",
    [
        pytest.param(math.nan, id="type-nan"),
        pytest.param(math.inf, id="type-inf"),
        pytest.param(-math.inf, id="type-minus-inf"),
        pytest.param(-0.001, id="value-just-below-zero"),
        pytest.param(-1.0, id="value-negative"),
    ],
)
def test_round_result_rejects_invalid_elapsed_times(elapsed):
    """Title: Non-finite or negative response times are rejected.

    Situation: NaN, +/-infinity, -0.001 (just below the 0 boundary), -1.
    Coverage: MCDC, BOUNDARY, BRANCH
    Detail:
    - Decision 'not isfinite(t) or t < 0': nan/inf make condition 1 True;
      negative finite values keep it False and make condition 2 True; valid
      values (other tests) are the all-False vector.
    - Boundary: -0.001 fails while exactly 0.0 passes (single-answer test).
    Expected: ValueError 'finite and non-negative'.
    """
    with pytest.raises(ValueError, match="finite and non-negative"):
        calculate_round_result((record(make_pool(5)[0], True, elapsed, 1),))


@pytest.mark.parametrize("weight", [0, -1])
def test_round_result_rejects_non_positive_weights(weight):
    """Title: Question weights must be positive.

    Situation: Weight 0 (boundary) and -1.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'weight <= 0'; weight 1 is the first accepted value.
    Expected: ValueError 'weight must be positive'.
    """
    with pytest.raises(ValueError, match="weight must be positive"):
        calculate_round_result((record(make_pool(5)[0], True, 1.0, weight),))


# --------------------------------------------------------------- eligibility


def make_result(*specs):
    """Build a RoundResult from (correct, elapsed) pairs with ids 0..n-1."""
    items = [QuestionItem(i, make_question(i)) for i in range(len(specs))]
    return calculate_round_result(
        tuple(record(item, correct, elapsed, 1) for item, (correct, elapsed) in zip(items, specs))
    )


def test_only_correct_answers_strictly_faster_than_average_are_eligible():
    """Title: Eligible = correct AND strictly faster than the round average.

    Situation: Times 1, 2, 3, 10 (average 4): a fast correct, a fast wrong, a
    fast correct, and a slow correct answer.
    Coverage: MCDC, BRANCH
    Detail:
    - Decision 'record.correct and record.elapsed < average':
      (T,T)->T for ids 0 and 2; (T,F)->F for id 3 (pair for condition 2);
      (F,-)->F for id 1, a fast but wrong answer (pair for condition 1).
    Expected: {0, 2}.
    """
    result = make_result((True, 1.0), (False, 2.0), (True, 3.0), (True, 10.0))

    assert eligible_question_ids(result) == {0, 2}


@pytest.mark.parametrize(
    ("specs", "expected"),
    [
        pytest.param([(True, 2.0), (True, 2.0)], set(), id="all-equal-to-average"),
        pytest.param([(True, 1.0), (True, 3.0)], {0}, id="one-below-one-above"),
        pytest.param([(True, 1.999), (True, 2.001)], {0}, id="just-below-and-above-average"),
        pytest.param([(True, 3.0), (True, 1.0), (True, 2.0)], {1}, id="equal-to-average-excluded"),
        pytest.param([(False, 1.0), (False, 2.0)], set(), id="all-wrong"),
        pytest.param([(True, 0.0)], set(), id="single-answer-equals-average"),
    ],
)
def test_equal_to_average_is_not_faster_than_average(specs, expected):
    """Title: The average boundary is strict: equal is not 'faster'.

    Situation: Answers exactly at, just below, and just above the average, all
    wrong answers, and a single answer (always equal to its own average).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary of 'elapsed < average': below (eligible), on (not), above (not).
    Expected: Only strictly-faster correct answers are eligible.
    """
    assert eligible_question_ids(make_result(*specs)) == expected


# ------------------------------------------------------------ retirement


def result_with_fast_ids(pool, fast_ids, order=None):
    """A round over `pool` in which the ids in `fast_ids` are correct and fast."""
    items = [pool[i] for i in (order if order is not None else range(len(pool)))]
    records = tuple(
        record(item, True, 1.0 if item.question_id in fast_ids else 9.0, 1) for item in items
    )
    return calculate_round_result(records)


@pytest.mark.parametrize(
    ("pool_size", "fast_ids", "expected_remaining"),
    [
        pytest.param(5, {0, 1, 2}, [0, 1, 2, 3, 4], id="pool-5-minimum-keeps-all"),
        pytest.param(6, {2}, [0, 1, 3, 4, 5], id="pool-6-one-eligible-leaves-5"),
        pytest.param(6, {1, 2}, [0, 2, 3, 4, 5], id="pool-6-two-eligible-retires-only-first"),
        pytest.param(7, {0, 1, 2}, [2, 3, 4, 5, 6], id="pool-7-three-eligible-retires-two"),
        pytest.param(8, {1, 3, 5}, [0, 2, 4, 6, 7], id="pool-8-three-eligible-leaves-5"),
        pytest.param(10, {0, 1, 2, 3, 4, 5, 6, 7, 8}, [5, 6, 7, 8, 9], id="pool-10-many-eligible"),
        pytest.param(9, set(), [0, 1, 2, 3, 4, 5, 6, 7, 8], id="no-eligible-keeps-all"),
    ],
)
def test_retirement_never_leaves_fewer_than_five_questions(pool_size, fast_ids, expected_remaining):
    """Title: Eligible questions are retired only while five or more remain.

    Situation: Pools of 5-10 questions where 0 to 9 questions are eligible,
    including leaving exactly five and fewer than five possible.
    Coverage: MCDC, BOUNDARY, BRANCH
    Detail:
    - Decision 'id in eligible and remaining > 5':
      (T,T)->retire; (T,F)->keep (eligible but the pool is at the minimum:
      pair for condition 2); (F,-)->keep (not eligible: pair for condition 1).
    - Boundary: exactly five remaining (no further retirement) versus six
      (one more may go). Retirement follows pool order, earliest first.
    Expected: The documented remaining ids, in pool order, never below five.
    """
    pool = make_pool(pool_size)
    # eligibility needs a mix of fast and slow answers so that fast < average
    result = result_with_fast_ids(pool, fast_ids)

    remaining = update_question_pool(pool, result)

    assert [item.question_id for item in remaining] == expected_remaining
    assert len(remaining) >= MINIMUM_QUESTION_COUNT


def test_retirement_follows_pool_order_not_answer_order():
    """Title: Which eligible question is retired is deterministic.

    Situation: Six questions, ids 1 and 4 eligible, answered in reverse order
    (the round was shuffled).
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Only one question may leave (six -> five); the earliest eligible one in
      pool order (id 1) must be chosen even though id 4 was answered first.
    Expected: Question 1 retired, 0 2 3 4 5 remain.
    """
    pool = make_pool(6)
    result = result_with_fast_ids(pool, {1, 4}, order=[5, 4, 3, 2, 1, 0])

    assert [item.question_id for item in update_question_pool(pool, result)] == [0, 2, 3, 4, 5]


def test_retirement_ignores_answers_for_questions_not_in_the_pool():
    """Title: Eligible ids that are no longer in the pool are harmless.

    Situation: The round result mentions question 9, which was retired in an
    earlier round.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - The decision looks up pool members only; unknown ids cannot reduce the
      pool further.
    Expected: Question 9 changes nothing; the pool is returned unchanged.
    """
    pool = make_pool(5)
    stale = QuestionItem(9, make_question(9))
    result = calculate_round_result(
        (record(stale, True, 1.0, 1), record(pool[0], True, 9.0, 1), record(pool[1], True, 9.0, 1))
    )

    assert update_question_pool(pool, result) == pool


@pytest.mark.parametrize("count", [0, 4])
def test_update_pool_rejects_pools_below_the_minimum(count):
    """Title: A pool smaller than five can not be updated.

    Situation: Pools of 0 and 4 items (just below the boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'len(pool) < 5'.
    Expected: ValueError 'at least 5 questions'.
    """
    pool = tuple(QuestionItem(i, make_question(i)) for i in range(count))

    with pytest.raises(ValueError, match="at least 5 questions"):
        update_question_pool(pool, make_result((True, 1.0)))
