"""Quiz engine: session selection, rounds, adaptive weights, and statistics.

Unit under test: ``quiz_engine`` (pure Python, no Qt). The tests cover the
24-question session selector (4 per topic, all difficulties), the sampler
safety checks, strict timing validation, adaptive weights with the 10-second
boundary, the round life cycle of ``QuizEngine``, and every number of the
cumulative statistics used by the charts. All compound decisions get MC/DC
pairs and all limits are tested below, on, and above the limit. Sampling,
shuffling, and time are injected, so nothing is random or slow.
"""

import math
import random
from collections import Counter
from pathlib import Path

import pytest

import quiz_engine
from question_loader import (
    OPTION_LABELS,
    SUPPORTED_DIFFICULTIES,
    SUPPORTED_TOPICS,
    load_questions,
)
from quiz_engine import (
    SESSION_QUESTION_COUNT,
    SLOW_ANSWER_SECONDS,
    AnswerRecord,
    DifficultyStatistics,
    QuestionItem,
    QuizEngine,
    RoundStatistics,
    TopicStatistics,
    _is_valid_elapsed_time,
    build_game_statistics,
    calculate_round_result,
    create_question_pool,
    difficulty_weight,
    percent_of,
    prepare_round,
    select_session_questions,
    weight_for_question,
)

QUESTION_FILE = Path(__file__).resolve().parents[2] / "quiz_questions.json"


def make_question(topic, difficulty, number, answer=None):
    return {
        "question": f"{topic} {difficulty} {number}?",
        "options": {label: f"{topic}-{difficulty}-{number}-{label}" for label in OPTION_LABELS},
        "correct_answer": answer or OPTION_LABELS[number % 4],
        "difficulty": difficulty,
        "topic": topic,
    }


def make_bank(per_cell=2):
    """Topic -> difficulty -> number ordered bank with `per_cell` questions per cell."""
    return [
        make_question(topic, difficulty, number)
        for topic in SUPPORTED_TOPICS
        for difficulty in SUPPORTED_DIFFICULTIES
        for number in range(per_cell)
    ]


def first(items, count):
    return list(items[:count])


def no_shuffle(_items):
    return None


def new_engine(bank=None):
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)


def finish_round(engine, correct=True, elapsed=2.0, wrong_ids=()):
    """Answer all remaining questions; ids in `wrong_ids` are answered wrongly."""
    records = []
    for item in engine.current_questions:
        right = item.data["correct_answer"]
        wrong = next(label for label in OPTION_LABELS if label != right)
        is_right = correct and item.question_id not in wrong_ids
        records.append(engine.submit_answer(item.question_id, right if is_right else wrong, elapsed))
    return records


def make_item(index, topic="testing", difficulty="easy"):
    return QuestionItem(index, make_question(topic, difficulty, index))


def make_record(item, correct=True, elapsed=1.0, weight=1):
    return AnswerRecord(item, item.data["correct_answer"] if correct else None, correct, elapsed, weight)


# ------------------------------------------------------------------ percent


@pytest.mark.parametrize(
    ("part", "whole", "expected"),
    [
        pytest.param(0, 1, 0, id="zero"),
        pytest.param(1, 1, 100, id="full"),
        pytest.param(7, 10, 70, id="brief-example"),
        pytest.param(1, 3, 33, id="third-rounds-down"),
        pytest.param(2, 3, 67, id="two-thirds-rounds-up"),
        pytest.param(1, 8, 13, id="12.5-rounds-up"),
        pytest.param(3, 8, 38, id="37.5-rounds-up"),
        pytest.param(5, 8, 63, id="62.5-rounds-up"),
        pytest.param(1, 200, 1, id="0.5-rounds-up"),
        pytest.param(199, 200, 100, id="99.5-rounds-up"),
        pytest.param(1, 201, 0, id="0.497-rounds-down"),
        pytest.param(5, 0, 0, id="whole-zero-gives-zero"),
        pytest.param(3, -4, 0, id="whole-negative-gives-zero"),
    ],
)
def test_percent_of_rounds_halves_up_and_tolerates_empty_groups(part, whole, expected):
    """Title: Whole-percent helper rounds half up and never divides by zero.

    Situation: Zero, full, the brief's 7 of 10, thirds, exact .5 fractions,
    values just below .5, and empty or negative denominators.
    Coverage: BOUNDARY, BRANCH, EQUIVALENCE
    Detail:
    - Boundary: 0%, 100%, the rounding midpoint (12.5 -> 13, banker's rounding
      would give 12), and whole = 0 / -4 (an empty group shows 0%).
    - Both branches of 'whole <= 0'.
    Expected: The documented whole percentage.
    """
    assert percent_of(part, whole) == expected


# --------------------------------------------------------- session selection


def test_session_has_four_unique_questions_per_topic_with_every_difficulty():
    """Title: A session is 24 unique questions, 4 per topic, all difficulties.

    Situation: A bank with 6 questions per topic and the first-item sampler.
    Coverage: STATEMENT, BRANCH, EQUIVALENCE
    Detail:
    - Runs the whole selector: one question per difficulty plus one extra for
      each of the six topics.
    Expected: 24 unique prompts, four per topic, and each topic holds easy,
    medium, and hard questions.
    """
    selected = select_session_questions(make_bank(), first, no_shuffle)

    assert len(selected) == SESSION_QUESTION_COUNT == 24
    assert len({q["question"] for q in selected}) == 24
    assert Counter(q["topic"] for q in selected) == {t: 4 for t in SUPPORTED_TOPICS}
    for topic in SUPPORTED_TOPICS:
        levels = {q["difficulty"] for q in selected if q["topic"] == topic}
        assert levels == set(SUPPORTED_DIFFICULTIES)


def test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining():
    """Title: The selection order is deterministic with an injected sampler.

    Situation: The sampler always returns the first candidate.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - Documents the algorithm: easy, medium, hard candidates first, then the
      first remaining question of that topic.
    Expected: For 'testing' the picks are easy 0, medium 0, hard 0, easy 1.
    """
    selected = select_session_questions(make_bank(), first, no_shuffle)

    testing = [q["question"] for q in selected if q["topic"] == "testing"]
    assert testing == [
        "testing easy 0?", "testing medium 0?", "testing hard 0?", "testing easy 1?",
    ]


@pytest.mark.parametrize("seed", [0, 1, 7, 42, 2024])
def test_random_sampling_keeps_the_session_rules(seed):
    """Title: Real random sampling still yields a valid balanced session.

    Situation: The real shared bank sampled with seeded random generators.
    Coverage: EQUIVALENCE, INTEGRATION
    Detail:
    - Guards the topic/difficulty rules for arbitrary random draws, not just
      the first-item draw.
    Expected: 24 unique questions, 4 per topic, all levels per topic.
    """
    rng = random.Random(seed)
    selected = select_session_questions(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)

    assert len({q["question"] for q in selected}) == 24
    assert Counter(q["topic"] for q in selected) == {t: 4 for t in SUPPORTED_TOPICS}
    for topic in SUPPORTED_TOPICS:
        assert {q["difficulty"] for q in selected if q["topic"] == topic} == set(SUPPORTED_DIFFICULTIES)


def test_selected_questions_are_shuffled_once_by_the_injected_function():
    """Title: The session is shuffled exactly once, via the injected function.

    Situation: A recording shuffle function that also reverses the list.
    Coverage: STATEMENT, BRANCH
    Detail:
    - Proves the engine does not depend on global randomness.
    Expected: One call with a list of 24 questions; the returned tuple has the
    reversed order.
    """
    calls = []

    def reverse(items):
        calls.append(list(items))
        items.reverse()

    selected = select_session_questions(make_bank(), first, reverse)

    assert len(calls) == 1 and len(calls[0]) == 24
    assert list(selected) == list(reversed(calls[0]))


def test_prompt_already_chosen_for_another_topic_is_skipped():
    """Title: A prompt repeated across topics is never selected twice.

    Situation: 'versioning_release' easy 0 has the same text as the already
    selected 'testing' easy 0, differing only in letter case.
    Coverage: MCDC, BRANCH, EQUIVALENCE
    Detail:
    - Decision in the candidate filter: 'difficulty == d and text not in
      selected'. The duplicate has condition 1 True and condition 2 False
      (outcome False: filtered out); a normal question has both True.
    Expected: The duplicate is not selected and all 24 prompts stay unique.
    """
    bank = make_bank()
    duplicate = next(q for q in bank if q["topic"] == "versioning_release" and q["difficulty"] == "easy")
    duplicate["question"] = "TESTING EASY 0?"

    selected = select_session_questions(bank, first, no_shuffle)

    assert duplicate not in selected
    assert len({q["question"].casefold() for q in selected}) == 24


def test_a_topic_with_exactly_four_questions_is_enough():
    """Title: Four questions per topic is the minimum (boundary).

    Situation: Every topic has exactly easy, medium, hard, and one more easy.
    Coverage: BOUNDARY
    Detail:
    - Boundary of 'len(topic_questions) < 4': exactly 4 passes.
    Expected: The session selects all 24 questions of the bank.
    """
    bank = [
        make_question(topic, difficulty, number)
        for topic in SUPPORTED_TOPICS
        for difficulty, number in (("easy", 0), ("medium", 0), ("hard", 0), ("easy", 1))
    ]

    assert len(select_session_questions(bank, first, no_shuffle)) == 24


@pytest.mark.parametrize("available", [0, 3])
def test_a_topic_below_four_questions_is_rejected(available):
    """Title: Fewer than four questions in a topic is an error.

    Situation: 'git_github' has 0 or 3 questions (one below the boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'len(topic_questions) < 4'.
    Expected: ValueError "Topic 'git_github' needs at least 4 questions".
    """
    bank = [q for q in make_bank() if q["topic"] != "git_github"]
    bank += [make_question("git_github", d, 0) for d in SUPPORTED_DIFFICULTIES][:available]

    with pytest.raises(ValueError, match="Topic 'git_github' needs at least 4 questions"):
        select_session_questions(bank, first, no_shuffle)


def test_a_topic_without_one_difficulty_is_rejected():
    """Title: Every topic needs easy, medium, and hard candidates.

    Situation: 'testing' has four questions but none is hard.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of 'not candidates' for the hard level.
    Expected: ValueError "Topic 'testing' has no hard question".
    """
    bank = [q for q in make_bank() if q["topic"] != "testing"]
    bank += [make_question("testing", d, n) for d in ("easy", "medium") for n in range(2)]

    with pytest.raises(ValueError, match="Topic 'testing' has no hard question"):
        select_session_questions(bank, first, no_shuffle)


@pytest.mark.parametrize(
    "sampler",
    [
        pytest.param(lambda items, count: [], id="empty-result"),
        pytest.param(lambda items, count: list(items[:2]), id="two-results"),
        pytest.param(lambda items, count: [make_question("other", "easy", 99)], id="foreign-question"),
    ],
)
def test_a_misbehaving_sampler_is_rejected(sampler):
    """Title: A sampler must return exactly one of the offered candidates.

    Situation: The sampler returns nothing, two questions, or a question that
    was never offered.
    Coverage: MCDC, BRANCH
    Detail:
    - Decision 'len(selected) != 1 or selected[0] not in candidates'.
      empty/two-results make condition 1 True (short-circuit); the foreign
      question keeps it False and makes condition 2 True; the first-item
      sampler used elsewhere is the all-False vector.
    Expected: ValueError mentioning 'sampler'; no partial session is built.
    """
    with pytest.raises(ValueError, match="sampler"):
        select_session_questions(make_bank(), sampler, no_shuffle)


def test_selector_checks_its_own_result_size(monkeypatch):
    """Title: The selector verifies it produced the required question count.

    Situation: The required count constant is patched to 25 while the
    selector can only build 24.
    Coverage: BRANCH
    Detail:
    - Defensive guard that is unreachable with the real constants; patching
      the constant proves the guard raises instead of returning a short list.
    Expected: ValueError 'required question count'.
    """
    monkeypatch.setattr(quiz_engine, "SESSION_QUESTION_COUNT", 25)

    with pytest.raises(ValueError, match="required question count"):
        select_session_questions(make_bank(), first, no_shuffle)


# -------------------------------------------------------------- pool / round


def test_question_pool_assigns_stable_sequential_ids():
    """Title: Selected questions get ids 0..n-1 in order.

    Situation: Three questions and an empty selection.
    Coverage: STATEMENT, BOUNDARY
    Detail:
    - Boundary: the empty pool is valid for this factory (the 24-question rule
      is enforced by prepare_round).
    Expected: Ids 0, 1, 2 with the original data; an empty tuple for [].
    """
    questions = make_bank()[:3]

    pool = create_question_pool(questions)

    assert [(item.question_id, item.data) for item in pool] == list(enumerate(questions))
    assert create_question_pool([]) == ()


@pytest.mark.parametrize(
    ("count", "accepted"), [(0, False), (23, False), (24, True), (25, False)],
)
def test_round_needs_exactly_24_questions(count, accepted):
    """Title: A round is exactly 24 questions (23 and 25 are rejected).

    Situation: Pools of 0, 23, 24, and 25 items.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary around SESSION_QUESTION_COUNT in both directions; keeps the
      fixed progress bar (0-24) and the round length in step.
    Expected: Only 24 prepares; others raise 'exactly 24 questions'.
    """
    pool = tuple(make_item(i) for i in range(count))

    if accepted:
        assert len(prepare_round(pool, no_shuffle)) == 24
    else:
        with pytest.raises(ValueError, match="exactly 24 questions"):
            prepare_round(pool, no_shuffle)


def test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order():
    """Title: Each round is a shuffled copy of the unchanged pool.

    Situation: The shuffle function reverses the list in place.
    Coverage: STATEMENT
    Detail:
    - The pool must keep its order so later rounds repeat the same questions.
    Expected: The round is the reversed pool; the pool is unchanged.
    """
    pool = create_question_pool(make_bank()[:24])

    shuffled = prepare_round(pool, lambda items: items.reverse())

    assert shuffled == tuple(reversed(pool))
    assert [item.question_id for item in pool] == list(range(24))


# ----------------------------------------------------------- weights / results


@pytest.mark.parametrize(("difficulty", "weight"), [("easy", 1), ("medium", 2), ("hard", 3)])
def test_base_weights_follow_the_brief(difficulty, weight):
    """Title: Base weights are easy 1, medium 2, hard 3.

    Situation: Each supported difficulty.
    Coverage: STATEMENT, EQUIVALENCE, MCDC
    Detail:
    - Valid values are the all-False vector of the decision
      'not isinstance(d, str) or d not in WEIGHTS'.
    Expected: 1, 2, 3.
    """
    assert difficulty_weight(difficulty) == weight


@pytest.mark.parametrize(
    "difficulty",
    [None, 2, [], {}, "trivial", "Hard", ""],
    ids=["type-null", "type-int", "type-list", "type-dict", "value-unknown", "value-capital", "value-empty"],
)
def test_unsupported_difficulty_raises_value_error(difficulty):
    """Title: Unknown or wrongly typed difficulty raises ValueError.

    Situation: Null, number, unhashable containers, unknown names.
    Coverage: MCDC, BRANCH, EQUIVALENCE
    Detail:
    - type-* flip condition 1 (short-circuit); value-* flip condition 2.
      Unhashable values prove the type check precedes the dictionary lookup.
    Expected: ValueError 'Unsupported difficulty'.
    """
    with pytest.raises(ValueError, match="Unsupported difficulty"):
        difficulty_weight(difficulty)


@pytest.mark.parametrize(
    ("correct", "elapsed", "increase"),
    [
        pytest.param(True, 0.0, 0, id="correct-instant"),
        pytest.param(True, 9.999, 0, id="correct-just-below-10s"),
        pytest.param(True, SLOW_ANSWER_SECONDS, 1, id="correct-exactly-10s"),
        pytest.param(True, 10.001, 1, id="correct-just-above-10s"),
        pytest.param(False, 0.0, 1, id="missed-instant"),
        pytest.param(False, 9.999, 1, id="missed-just-below-10s"),
        pytest.param(False, 10.0, 1, id="missed-and-slow-still-plus-one"),
        pytest.param(False, 120.0, 1, id="missed-very-slow"),
    ],
)
@pytest.mark.parametrize(("difficulty", "base"), [("easy", 1), ("medium", 2), ("hard", 3)])
def test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer(difficulty, base, correct, elapsed, increase):
    """Title: A previous miss or a 10 s+ answer adds exactly one point.

    Situation: Every difficulty with correct/missed answers around the
    10-second boundary.
    Coverage: MCDC, BOUNDARY, BRANCH
    Detail:
    - Decision 'not previous.correct or previous.elapsed >= 10': a miss makes
      condition 1 True; correct answers let condition 2 decide, so the
      correct-fast / correct-slow pair isolates condition 2 and the
      missed / correct-fast pair isolates condition 1.
    - Boundary: 9.999 s versus exactly 10.0 s; a missed slow answer is +1,
      not +2.
    Expected: base weight + increase.
    """
    item = make_item(3, difficulty=difficulty)

    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase


def test_weight_ignores_missing_or_foreign_previous_records():
    """Title: Only a record of the same question changes its weight.

    Situation: No previous record, and a missed record of another question.
    Coverage: MCDC, BRANCH
    Detail:
    - Decision 'previous is None or previous.id != question.id': None gives
      (T,-); another id gives (F,T); the same id gives (F,F) in the adaptive
      tests above - together the independence pairs of both conditions.
    Expected: The base weight (2 for a medium question) in both cases.
    """
    item = make_item(0, difficulty="medium")
    foreign = make_record(make_item(9), correct=False, elapsed=99.0)

    assert weight_for_question(item) == 2
    assert weight_for_question(item, None) == 2
    assert weight_for_question(item, foreign) == 2


def test_round_result_aggregates_every_answer():
    """Title: A round result sums times, counts, and points of all answers.

    Situation: Three answers: 1 s correct w1, 3 s wrong w2, 8 s correct w3.
    Coverage: STATEMENT, BRANCH
    Detail:
    - The average includes the incorrect answer.
    Expected: average 4.0 s, 2 correct, 4 of 6 points, 67 percent.
    """
    items = [make_item(i) for i in range(3)]
    result = calculate_round_result(
        (make_record(items[0], True, 1.0, 1), make_record(items[1], False, 3.0, 2),
         make_record(items[2], True, 8.0, 3))
    )

    assert result.average_response_time == pytest.approx(4.0)
    assert (result.correct_count, result.earned_points, result.maximum_points) == (2, 4, 6)
    assert result.percentage == 67


@pytest.mark.parametrize(
    ("flags", "expected"),
    [([True] + [False] * 7, 13), ([True] * 3 + [False] * 5, 38), ([True] * 8, 100), ([False] * 8, 0)],
    ids=["12.5-up", "37.5-up", "full", "zero"],
)
def test_round_percentage_rounds_halves_up(flags, expected):
    """Title: A round's weighted percentage rounds half up.

    Situation: Eight weight-1 answers giving 12.5, 37.5, 100, and 0 percent.
    Coverage: BOUNDARY
    Detail:
    - Python's round() would give 12 for 12.5; the brief wants the nearest
      whole number, so halves go up.
    Expected: 13, 38, 100, 0.
    """
    records = tuple(make_record(make_item(i), flag, 1.0, 1) for i, flag in enumerate(flags))

    assert calculate_round_result(records).percentage == expected


def test_round_result_rejects_an_empty_round():
    """Title: A round needs at least one answer.

    Situation: No records (lower boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'not records'.
    Expected: ValueError 'at least one answer'.
    """
    with pytest.raises(ValueError, match="at least one answer"):
        calculate_round_result(())


@pytest.mark.parametrize("elapsed", [-0.001, -1.0, math.nan, math.inf, -math.inf])
def test_round_result_rejects_invalid_elapsed_times(elapsed):
    """Title: Negative or non-finite response times poison no average.

    Situation: -0.001 (just below 0), -1, NaN, +/- infinity.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of the elapsed-time validation in calculate_round_result.
    Expected: ValueError 'finite and non-negative'.
    """
    with pytest.raises(ValueError, match="finite and non-negative"):
        calculate_round_result((make_record(make_item(0), True, elapsed, 1),))


@pytest.mark.parametrize("weight", [0, -1])
def test_round_result_rejects_non_positive_weights(weight):
    """Title: Question weights must be positive.

    Situation: Weight 0 (boundary) and -1.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'weight <= 0'; 1 is the first accepted value.
    Expected: ValueError 'weight must be positive'.
    """
    with pytest.raises(ValueError, match="weight must be positive"):
        calculate_round_result((make_record(make_item(0), True, 1.0, weight),))


@pytest.mark.parametrize(
    ("value", "valid"),
    [
        pytest.param(0, True, id="int-zero"),
        pytest.param(0.0, True, id="float-zero"),
        pytest.param(-0.0, True, id="negative-zero"),
        pytest.param(2.5, True, id="float"),
        pytest.param(1e9, True, id="huge-finite"),
        pytest.param("1.0", False, id="c1-string"),
        pytest.param(None, False, id="c1-null"),
        pytest.param([1], False, id="c1-list"),
        pytest.param(True, False, id="c2-bool-true"),
        pytest.param(False, False, id="c2-bool-false"),
        pytest.param(math.nan, False, id="c3-nan"),
        pytest.param(math.inf, False, id="c3-inf"),
        pytest.param(-math.inf, False, id="c3-minus-inf"),
        pytest.param(-0.001, False, id="c4-just-below-zero"),
        pytest.param(-5, False, id="c4-negative-int"),
    ],
)
def test_elapsed_time_validation_decides_on_four_independent_conditions(value, valid):
    """Title: Only finite, non-negative, non-bool numbers are valid times.

    Situation: Valid numbers (0, -0.0, floats, a huge value) and one group of
    invalid values for each of the four conditions.
    Coverage: MCDC, BOUNDARY, EQUIVALENCE
    Detail:
    - Decision: 'is number and not bool and finite and >= 0'.
      c1-* (not a number) flip condition 1, c2-* (bool is an int subclass)
      flip condition 2, c3-* flip condition 3, c4-* flip condition 4; every
      valid value is the all-True vector of the independence pairs.
    - Boundary: 0 and -0.0 are valid, -0.001 is not.
    Expected: True only for the valid group.
    """
    assert _is_valid_elapsed_time(value) is valid


# ------------------------------------------------------------- engine life cycle


def test_new_engine_has_not_started():
    """Title: A fresh engine has a pool but no active round.

    Situation: The engine is created and nothing else is called.
    Coverage: STATEMENT, BRANCH, MCDC
    Detail:
    - round_result decision 'active or no results': inactive and empty gives
      (F,T) -> None, the pair partner of the completed-round case.
    - current_question decision 'not active' gives None.
    Expected: Round 1 pending, 24-question pool, no current question or
    result, no weight, no records, zero points.
    """
    engine = new_engine()

    assert engine.round_number == 1
    assert len(engine.question_pool) == 24
    assert engine.current_questions == ()
    assert engine.current_question is None
    assert engine.round_result is None
    assert engine.round_results == ()
    assert engine.current_weight is None
    assert engine.current_records == ()
    assert engine.round_points == (0, 0)
    assert engine.answered_count == 0


def test_start_round_activates_the_first_question():
    """Title: Starting exposes the 24 shuffled questions and the first one.

    Situation: start_round() is called on a fresh engine.
    Coverage: STATEMENT, BRANCH, MCDC
    Detail:
    - start decision 'active or results': fresh engine gives (F,F), the
      passing vector; the two failure vectors are tested separately.
    Expected: 24 questions, current question is the first, weight is the base
    weight, round_result is still None (active round).
    """
    engine = new_engine()

    questions = engine.start_round()

    assert len(questions) == 24 and engine.current_questions == questions
    assert engine.current_question == questions[0]
    assert engine.current_weight == difficulty_weight(questions[0].data["difficulty"])
    assert engine.round_result is None


def test_starting_twice_or_after_a_finished_round_is_rejected():
    """Title: start_round() is only valid once.

    Situation: A second start while active, and a start after a completed
    round.
    Coverage: MCDC, BRANCH
    Detail:
    - Decision 'self._active or self._round_results': active -> (T,-);
      completed -> (F,T); fresh -> (F,F) passes (see the start test).
    Expected: RuntimeError 'already started' both times.
    """
    engine = new_engine()
    engine.start_round()
    with pytest.raises(RuntimeError, match="already started"):
        engine.start_round()

    finish_round(engine)
    with pytest.raises(RuntimeError, match="already started"):
        engine.start_round()


def test_submitting_before_start_or_after_the_round_is_rejected():
    """Title: Answers need an active round with an unanswered question.

    Situation: Submit before start and after the 24th answer.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of 'question is None' for both inactive situations.
    Expected: RuntimeError 'no unanswered question'.
    """
    engine = new_engine()
    with pytest.raises(RuntimeError, match="no unanswered question"):
        engine.submit_answer(0, "A", 1.0)

    engine.start_round()
    finish_round(engine)
    with pytest.raises(RuntimeError, match="no unanswered question"):
        engine.submit_answer(0, "A", 1.0)


def test_answers_must_follow_the_question_order():
    """Title: Duplicate or out-of-order answers are rejected.

    Situation: The first question is answered, then it is answered again, and
    a later question is answered out of turn.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Protects question/result alignment; state must not change on failure.
    Expected: ValueError 'current question'; answered_count stays 1.
    """
    engine = new_engine()
    questions = engine.start_round()
    engine.submit_answer(questions[0].question_id, "A", 1.0)

    for wrong_id in (questions[0].question_id, questions[5].question_id):
        with pytest.raises(ValueError, match="current question"):
            engine.submit_answer(wrong_id, "A", 1.0)
    assert engine.answered_count == 1


@pytest.mark.parametrize("elapsed", [-1.0, math.nan, math.inf, True, "2", None])
def test_engine_rejects_invalid_elapsed_times_without_recording(elapsed):
    """Title: Invalid response times never become answers.

    Situation: Negative, NaN, infinite, boolean, string, and null times.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - True branch of the elapsed-time check in submit_answer.
    Expected: ValueError 'Elapsed'; no answer is recorded.
    """
    engine = new_engine()
    item = engine.start_round()[0]

    with pytest.raises(ValueError, match="Elapsed"):
        engine.submit_answer(item.question_id, "A", elapsed)
    assert engine.answered_count == 0


@pytest.mark.parametrize(
    ("answer", "selected"),
    [
        pytest.param("a", "A", id="lowercase"),
        pytest.param(" b ", "B", id="padded"),
        pytest.param("\tC\n", "C", id="tab-newline"),
        pytest.param("D", "D", id="uppercase"),
        pytest.param("", None, id="empty"),
        pytest.param("E", None, id="e"),
        pytest.param("@", None, id="at-sign"),
        pytest.param("AB", None, id="two-letters"),
        pytest.param(None, None, id="null"),
        pytest.param(1, None, id="int"),
        pytest.param([], None, id="list"),
        pytest.param({}, None, id="dict"),
        pytest.param(b"A", None, id="bytes"),
    ],
)
def test_answer_normalisation_and_invalid_answers(answer, selected):
    """Title: Answers are normalised; anything else counts as wrong.

    Situation: Lower-case and padded labels, labels next to the A-D range, and
    values of the wrong type.
    Coverage: MCDC, BRANCH, BOUNDARY, EQUIVALENCE
    Detail:
    - Decision 'isinstance(answer, str) and normalised in A-D': non-strings
      give (F,-); strings outside the labels give (T,F); valid labels give
      (T,T) - the independence pairs of both conditions.
    - Boundary: '@' and 'E' sit just outside the label range.
    Expected: selected_answer is the upper-case label or None; correct only
    when it equals the question's correct label.
    """
    engine = new_engine()
    item = engine.start_round()[0]

    record = engine.submit_answer(item.question_id, answer, 0.5)

    assert record.selected_answer == selected
    assert record.correct is (selected == item.data["correct_answer"])


def test_round_completes_after_the_last_answer():
    """Title: The 24th answer finishes the round and stores its result.

    Situation: All 24 questions answered correctly at 2.0 s each.
    Coverage: STATEMENT, BRANCH, MCDC
    Detail:
    - round_result decision 'active or no results': completed round gives
      (F,F) -> returns the result; mid-round gives (T,-) -> None.
    Expected: round_result has 24 correct answers; no current question; the
    round count is 1 and round_number advances to 2.
    """
    engine = new_engine()
    engine.start_round()
    assert engine.round_result is None
    for item in engine.current_questions[:-1]:
        engine.submit_answer(item.question_id, item.data["correct_answer"], 2.0)
        assert engine.round_result is None

    last = engine.current_questions[-1]
    engine.submit_answer(last.question_id, last.data["correct_answer"], 2.0)

    assert engine.round_result.correct_count == 24
    assert engine.round_result.average_response_time == pytest.approx(2.0)
    assert engine.current_question is None and engine.current_weight is None
    assert len(engine.round_results) == 1 and engine.round_number == 2
    assert engine.answered_count == 24


def test_continuing_requires_a_finished_round():
    """Title: continue_round() is only valid after a completed round.

    Situation: Continue before starting and in the middle of a round.
    Coverage: MCDC, BRANCH
    Detail:
    - Decision 'active or no results': mid-round gives (T,-), unstarted gives
      (F,T), a completed round gives (F,F) and continues (next tests).
    Expected: RuntimeError 'completed round is required'.
    """
    engine = new_engine()
    with pytest.raises(RuntimeError, match="completed round is required"):
        engine.continue_round()

    engine.start_round()
    with pytest.raises(RuntimeError, match="completed round is required"):
        engine.continue_round()


def test_replay_repeats_the_same_24_questions_and_adapts_weights():
    """Title: Round 2 repeats the questions; a miss or slow answer adds a point.

    Situation: Round 1: question 0 wrong, question 1 correct in exactly 10 s,
    question 2 correct in 9.9 s, all others correct in 2 s. Round 2 follows.
    Coverage: BOUNDARY, INTEGRATION, MCDC
    Detail:
    - The previous-round lookup supplies the adaptive weight through
      current_weight and the recorded weight.
    - Boundary: 10.0 s (+1) versus 9.9 s (+0).
    Expected: Same 24 ids in round 2; weights are base+1, base+1, base, base...
    and round 2 is round_number 2 with its own empty progress.
    """
    engine = new_engine()
    questions = engine.start_round()
    for index, item in enumerate(questions):
        answer = "Z" if index == 0 else item.data["correct_answer"]
        engine.submit_answer(item.question_id, answer, {1: 10.0, 2: 9.9}.get(index, 2.0))

    second = engine.continue_round()

    assert {i.question_id for i in second} == {i.question_id for i in questions}
    assert engine.round_number == 2 and engine.answered_count == 0
    assert engine.round_result is None
    for index, item in enumerate(second):
        base = difficulty_weight(item.data["difficulty"])
        expected = base + (1 if item.question_id in (questions[0].question_id, questions[1].question_id) else 0)
        assert engine.current_weight == expected
        record = engine.submit_answer(item.question_id, item.data["correct_answer"], 1.0)
        assert record.weight == expected


def test_weights_reset_when_the_previous_round_was_good():
    """Title: An extra point lasts one round only.

    Situation: Question 0 is missed in round 1, answered well in round 2, and
    asked again in round 3.
    Coverage: INTEGRATION, BOUNDARY
    Detail:
    - The 'previous round' is always the immediately preceding one.
    Expected: Weights of question 0 over the rounds: base, base+1, base.
    """
    engine = new_engine()
    engine.start_round()
    target = engine.current_questions[0].question_id
    finish_round(engine, wrong_ids=(target,))
    for _ in range(2):
        engine.continue_round()
        finish_round(engine)
    weights = [
        next(r.weight for r in result.records if r.question.question_id == target)
        for result in engine.round_results
    ]
    base = difficulty_weight(engine.question_pool[target].data["difficulty"])
    assert weights == [base, base + 1, base]


def test_live_points_follow_the_answers_of_the_active_round():
    """Title: round_points and current_records track the active round.

    Situation: Two answers (one right, one wrong) in a fresh round.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - The UI shows 'points so far' from earned and attempted weights.
    Expected: earned = weight of the right answer, attempted = both weights,
    and current_records holds both records in order.
    """
    engine = new_engine()
    first_item, second_item = engine.start_round()[:2]

    right = engine.submit_answer(first_item.question_id, first_item.data["correct_answer"], 1.0)
    wrong_label = next(label for label in "ABCD" if label != second_item.data["correct_answer"])
    wrong = engine.submit_answer(second_item.question_id, wrong_label, 1.0)

    assert engine.round_points == (right.weight, right.weight + wrong.weight)
    assert engine.current_records == (right, wrong)
    assert engine.answered_count == 2


def test_final_statistics_need_a_completed_round_and_no_active_round():
    """Title: Statistics exist only between rounds.

    Situation: Requested before any round, in the middle of a round, and after
    a completed round.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Active round -> RuntimeError; no completed round -> ValueError from the
      aggregation; completed -> statistics.
    Expected: Matching errors, then a GameStatistics with 24 answers.
    """
    engine = new_engine()
    with pytest.raises(ValueError, match="at least one completed round"):
        engine.final_statistics()

    engine.start_round()
    with pytest.raises(RuntimeError, match="active round must finish"):
        engine.final_statistics()

    finish_round(engine)
    assert engine.final_statistics().total_questions == 24


def test_engine_with_default_random_functions_builds_a_valid_session():
    """Title: Without injected functions the engine uses random.sample/shuffle.

    Situation: The real bank with the default (global) random functions.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Covers the default arguments of the constructor; only structural
      properties are asserted because the order is random.
    Expected: 24 unique questions, four per topic.
    """
    engine = QuizEngine(load_questions(QUESTION_FILE))

    pool = engine.question_pool
    assert len({item.data["question"] for item in pool}) == 24
    assert Counter(item.data["topic"] for item in pool) == {t: 4 for t in SUPPORTED_TOPICS}


def test_shuffle_function_is_used_for_selection_and_every_round():
    """Title: Every round reshuffles through the injected function.

    Situation: A counting shuffle function and two rounds.
    Coverage: STATEMENT
    Detail:
    - One call for the session selection plus one per round start.
    Expected: Three calls after two rounds have been started.
    """
    calls = []
    engine = QuizEngine(make_bank(), first, lambda items: calls.append(len(items)))
    engine.start_round()
    finish_round(engine)
    engine.continue_round()

    assert calls == [24, 24, 24]


# ------------------------------------------------------------------ statistics


def scenario_round():
    """Six hand-made answers with known statistics (ids 0-5)."""
    specs = [
        (0, "testing", "easy", True, 1.0, 1),
        (1, "testing", "hard", False, 12.0, 3),
        (2, "git_github", "easy", True, 3.0, 1),
        (3, "git_github", "medium", False, 5.0, 2),
        (4, "c_programming", "hard", True, 10.0, 3),
        (5, "c_programming", "easy", True, 2.0, 1),
    ]
    records = tuple(
        make_record(make_item(index, topic, difficulty), correct, elapsed, weight)
        for index, topic, difficulty, correct, elapsed, weight in specs
    )
    return calculate_round_result(records)


def test_statistics_summarise_a_hand_made_round():
    """Title: Every aggregate of a known round is computed correctly.

    Situation: Six answers (4 correct) over three topics and all difficulties
    with times 1, 12, 3, 5, 10, 2 s and weights 1, 3, 1, 2, 3, 1.
    Coverage: STATEMENT, BRANCH, EQUIVALENCE
    Detail:
    - Totals, mean (5.5 s) and median (4.0 s: mean of the two middle values),
      fastest/slowest, weighted points (6 of 11 = 55%), best streak (T F T F
      T T gives 2), per-topic and per-difficulty counts and mean times.
    Expected: The documented numbers.
    """
    stats = build_game_statistics([scenario_round()])

    assert (stats.total_questions, stats.correct_count, stats.percentage) == (6, 4, 67)
    assert (stats.earned_points, stats.maximum_points, stats.weighted_percentage) == (6, 11, 55)
    assert stats.average_response_time == pytest.approx(5.5)
    assert stats.median_response_time == pytest.approx(4.0)
    assert (stats.fastest_seconds, stats.slowest_seconds) == (1.0, 12.0)
    assert stats.best_streak == 2
    topics = {t.topic: t for t in stats.topic_results}
    assert [(t.correct_count, t.incorrect_count) for t in stats.topic_results] == [
        (1, 1), (0, 0), (1, 1), (2, 0), (0, 0), (0, 0)
    ]
    assert topics["testing"].average_response_time == pytest.approx(6.5)
    assert topics["c_programming"].average_response_time == pytest.approx(6.0)
    assert topics["versioning_release"].average_response_time == 0.0
    difficulties = {d.difficulty: d for d in stats.difficulty_results}
    assert (difficulties["easy"].correct_count, difficulties["easy"].incorrect_count) == (3, 0)
    assert difficulties["easy"].average_response_time == pytest.approx(2.0)
    assert difficulties["medium"].accuracy_percent == 0
    assert (difficulties["hard"].correct_count, difficulties["hard"].incorrect_count) == (1, 1)
    assert difficulties["hard"].average_response_time == pytest.approx(11.0)


def test_statistics_list_latest_round_answers_in_order():
    """Title: The latest round is listed answer by answer for the timeline.

    Situation: The six-answer scenario.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - Numbers start at 1; each entry keeps topic, level, result, time, weight.
    Expected: Six summaries numbered 1-6 matching the records.
    """
    stats = build_game_statistics([scenario_round()])

    assert [a.number for a in stats.latest_round_answers] == [1, 2, 3, 4, 5, 6]
    second = stats.latest_round_answers[1]
    assert (second.topic, second.difficulty, second.correct) == ("testing", "hard", False)
    assert (second.elapsed_seconds, second.weight) == (12.0, 3)
    assert second.question == "testing hard 1?"


def test_missed_questions_are_collected_with_correct_answers():
    """Title: Missed questions come with their correct answer for review.

    Situation: Two questions were answered wrongly in the scenario round.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - The review list shows the question, topic, level, miss counts, and the
      correct label with its text.
    Expected: Two entries, one miss out of one attempt each, sorted by prompt.
    """
    stats = build_game_statistics([scenario_round()])

    assert [m.question for m in stats.missed_questions] == ["git_github medium 3?", "testing hard 1?"]
    git = stats.missed_questions[0]
    assert (git.miss_count, git.attempt_count, git.topic, git.difficulty) == (1, 1, "git_github", "medium")
    assert git.correct_answer == "D" and git.correct_text == "git_github-medium-3-D"


def test_slowest_questions_are_limited_to_five_and_sorted():
    """Title: The slowest-question list holds the five slowest questions.

    Situation: Six answered questions; the quickest one (1 s) must be left out.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Boundary of the top-five limit: six candidates, five shown.
    Expected: 12, 10, 5, 3, 2 seconds in that order.
    """
    stats = build_game_statistics([scenario_round()])

    assert [s.average_seconds for s in stats.slowest_questions] == [12.0, 10.0, 5.0, 3.0, 2.0]
    assert all(s.attempt_count == 1 for s in stats.slowest_questions)


def test_statistics_over_several_rounds_aggregate_attempts_per_question():
    """Title: Several rounds are merged per question and per game.

    Situation: The same question set played twice. Question 0 is missed in
    both rounds, question 1 only in round 1; times differ per round.
    Coverage: INTEGRATION, EQUIVALENCE
    Detail:
    - Attempts and misses are counted per question across rounds; averages use
      all attempts; round scores stay separate and ordered.
    Expected: Question 0: 2 of 2 missed; question 1: 1 of 2 missed; the missed
    list is ordered by miss count then prompt; two RoundStatistics entries.
    """
    items = [make_item(i, "testing", "easy") for i in range(3)]
    first_round = calculate_round_result(tuple(
        make_record(item, correct, elapsed, 1)
        for item, (correct, elapsed) in zip(items, [(False, 4.0), (False, 6.0), (True, 2.0)])
    ))
    second_round = calculate_round_result(tuple(
        make_record(item, correct, elapsed, 2 if not first.correct else 1)
        for item, first, (correct, elapsed) in zip(
            items, first_round.records, [(False, 8.0), (True, 2.0), (True, 2.0)])
    ))

    stats = build_game_statistics([first_round, second_round])

    assert stats.total_questions == 6 and stats.correct_count == 3
    assert [(m.question, m.miss_count, m.attempt_count) for m in stats.missed_questions] == [
        ("testing easy 0?", 2, 2), ("testing easy 1?", 1, 2)
    ]
    assert [s.average_seconds for s in stats.slowest_questions] == [6.0, 4.0, 2.0]
    assert [r.round_number for r in stats.round_scores] == [1, 2]
    assert [r.correct_count for r in stats.round_scores] == [1, 2]
    assert [r.question_count for r in stats.round_scores] == [3, 3]
    assert stats.round_scores[0].average_response_time == pytest.approx(4.0)
    assert stats.latest_round_answers[0].elapsed_seconds == 8.0


def test_best_streak_continues_across_a_round_boundary():
    """Title: The best streak counts correct answers in a row over rounds.

    Situation: Round 1 ends with two correct answers and round 2 starts with
    three; a miss sits before and after.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Streak boundaries: an all-wrong game gives 0; the whole-game streak is
      the longest run in answering order.
    Expected: Best streak 5; an all-wrong game has streak 0.
    """
    items = [make_item(i) for i in range(5)]
    round_one = calculate_round_result(tuple(
        make_record(item, flag, 1.0, 1) for item, flag in zip(items, [False, True, True, True, True][:3])
    ))
    round_two = calculate_round_result(tuple(
        make_record(item, flag, 1.0, 1) for item, flag in zip(items, [True, True, True, False, True])
    ))
    all_wrong = calculate_round_result(tuple(make_record(i, False, 1.0, 1) for i in items))

    assert build_game_statistics([round_one, round_two]).best_streak == 5
    assert build_game_statistics([all_wrong]).best_streak == 0


def test_perfect_game_has_no_review_items_and_full_streak():
    """Title: A perfect round has no missed questions.

    Situation: The engine plays one round with every answer correct.
    Coverage: BOUNDARY, INTEGRATION
    Detail:
    - Upper boundary of every metric: 100 percent, streak 24, nothing missed.
    Expected: percentage 100, best streak 24, missed list empty, five
    slowest questions listed, accuracy change None.
    """
    engine = new_engine()
    engine.start_round()
    finish_round(engine)

    stats = engine.final_statistics()

    assert (stats.percentage, stats.weighted_percentage, stats.best_streak) == (100, 100, 24)
    assert stats.missed_questions == ()
    assert len(stats.slowest_questions) == 5
    assert stats.accuracy_change is None


def test_all_wrong_game_is_reported_as_zero_percent():
    """Title: A round without a single correct answer is handled.

    Situation: The engine plays one round with every answer wrong.
    Coverage: BOUNDARY, INTEGRATION
    Detail:
    - Lower boundary of every metric: 0 percent, streak 0, all 24 questions in
      the review list.
    Expected: percentages 0, 24 missed questions, topic accuracies all 0.
    """
    engine = new_engine()
    engine.start_round()
    finish_round(engine, correct=False)

    stats = engine.final_statistics()

    assert (stats.percentage, stats.weighted_percentage, stats.best_streak) == (0, 0, 0)
    assert len(stats.missed_questions) == 24
    assert all(t.accuracy_percent == 0 for t in stats.topic_results)


@pytest.mark.parametrize(
    ("first_wrong", "second_wrong", "expected"),
    [
        pytest.param(6, 0, 25, id="improvement"),
        pytest.param(0, 6, -25, id="decline"),
        pytest.param(3, 3, 0, id="unchanged"),
    ],
)
def test_accuracy_change_compares_the_first_and_the_last_round(first_wrong, second_wrong, expected):
    """Title: Accuracy change = last round minus first round, in points.

    Situation: Round 1 and round 2 with 6, 0, or 3 wrong answers.
    Coverage: BOUNDARY, BRANCH, EQUIVALENCE
    Detail:
    - Improvement, decline, and zero change; a single round has no change
      (see the perfect-game test).
    Expected: +25, -25, or 0 percentage points.
    """
    engine = new_engine()
    engine.start_round()
    finish_round(engine, wrong_ids=set(range(first_wrong)))
    engine.continue_round()
    finish_round(engine, wrong_ids=set(range(second_wrong)))

    assert engine.final_statistics().accuracy_change == expected


def test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties():
    """Title: Best and worst topic are picked by accuracy; ties use list order.

    Situation: The scenario round: c_programming 100%, testing and git_github
    50%, the others 0% (no answers).
    Coverage: EQUIVALENCE, BOUNDARY
    Detail:
    - Ties resolve to the first topic in SUPPORTED_TOPICS order, which keeps
      the result deterministic.
    Expected: Strongest c_programming; weakest versioning_release (first 0%).
    """
    stats = build_game_statistics([scenario_round()])

    assert stats.strongest_topic.topic == "c_programming"
    assert stats.weakest_topic.topic == "versioning_release"


def test_statistics_reject_an_empty_game():
    """Title: Statistics need at least one completed round.

    Situation: No rounds at all (lower boundary).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - True branch of 'not rounds'.
    Expected: ValueError 'at least one completed round'.
    """
    with pytest.raises(ValueError, match="at least one completed round"):
        build_game_statistics([])


@pytest.mark.parametrize(
    "cls", [TopicStatistics, DifficultyStatistics], ids=["topic", "difficulty"]
)
def test_group_statistics_properties(cls):
    """Title: Group statistics expose totals and a safe accuracy.

    Situation: A group with 3 correct and 1 incorrect answers, and an empty
    group.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Empty groups show 0 percent instead of dividing by zero.
    Expected: total 4 and 75 percent; total 0 and 0 percent.
    """
    group = cls("x", 3, 1)
    empty = cls("x", 0, 0)

    assert (group.total, group.accuracy_percent) == (4, 75)
    assert (empty.total, empty.accuracy_percent) == (0, 0)


def test_round_statistics_percent_properties():
    """Title: Round statistics expose accuracy and weighted percentages.

    Situation: 13 of 24 correct with 20 of 40 points, and an empty round.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - 13/24 = 54.17% rounds to 54; 20/40 is 50%; empty values show 0%.
    Expected: 54 and 50 percent; 0 and 0 for the empty round.
    """
    round_stats = RoundStatistics(1, 20, 40, correct_count=13, question_count=24)
    empty = RoundStatistics(1, 0, 0)

    assert (round_stats.accuracy_percent, round_stats.weighted_percent) == (54, 50)
    assert (empty.accuracy_percent, empty.weighted_percent) == (0, 0)


def test_real_bank_session_runs_end_to_end():
    """Title: A full game on the real bank produces consistent statistics.

    Situation: The shared bank, seeded random selection, two complete rounds
    with controlled times and one wrong answer in round 1.
    Coverage: INTEGRATION, EQUIVALENCE
    Detail:
    - Cross-checks aggregate numbers against the engine's own records.
    Expected: 48 answers, per-topic totals of 8, matching correct counts and
    two round scores.
    """
    rng = random.Random(3)
    engine = QuizEngine(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)
    engine.start_round()
    finish_round(engine, wrong_ids={engine.current_questions[0].question_id}, elapsed=3.0)
    engine.continue_round()
    finish_round(engine, elapsed=4.0)

    stats = engine.final_statistics()

    assert stats.total_questions == 48 and stats.correct_count == 47
    assert all(t.total == 8 for t in stats.topic_results)
    assert sum(d.total for d in stats.difficulty_results) == 48
    assert stats.average_response_time == pytest.approx(3.5)
    assert [r.question_count for r in stats.round_scores] == [24, 24]
