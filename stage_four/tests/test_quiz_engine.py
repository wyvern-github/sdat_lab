import math
from collections import Counter
from pathlib import Path

import pytest

from question_loader import SUPPORTED_DIFFICULTIES, SUPPORTED_TOPICS, load_questions
from quiz_engine import (
    AnswerRecord,
    QuizEngine,
    build_game_statistics,
    calculate_round_result,
    create_question_pool,
    eligible_question_ids,
    select_session_questions,
    update_question_pool,
    weight_for_question,
)


QUESTION_FILE = Path(__file__).resolve().parents[2] / "quiz_questions.json"


@pytest.fixture(scope="module")
def questions():
    return load_questions(QUESTION_FILE)


def first(items, count):
    return list(items[:count])


def no_shuffle(_items):
    return None


def test_session_selects_four_unique_questions_per_topic_and_all_difficulties(
    questions,
):
    selected = select_session_questions(questions, first, no_shuffle)

    assert len(selected) == 24
    assert len({question["question"] for question in selected}) == 24
    assert Counter(question["topic"] for question in selected) == {
        topic: 4 for topic in SUPPORTED_TOPICS
    }
    for topic in SUPPORTED_TOPICS:
        assert {
            question["difficulty"]
            for question in selected
            if question["topic"] == topic
        } == set(SUPPORTED_DIFFICULTIES)


def test_session_selector_rejects_a_bad_sampler(questions):
    with pytest.raises(ValueError, match="sampler"):
        select_session_questions(
            questions,
            lambda _items, _count: [],
            no_shuffle,
        )


def test_engine_records_answers_timing_scoring_and_retirement(questions):
    engine = QuizEngine(questions, first, no_shuffle)
    selected_questions = engine.start_round()
    assert len(selected_questions) == 24

    for index, item in enumerate(selected_questions):
        answer = None if index == 0 else item.data["correct_answer"]
        record = engine.submit_answer(item.question_id, answer, index + 1.0)
        assert record.correct is (index != 0)

    result = engine.round_result
    assert result is not None
    assert result.correct_count == 23
    assert result.average_response_time == pytest.approx(12.5)
    assert len(engine.question_pool) >= 5
    assert len(eligible_question_ids(result)) > 0

    next_questions = engine.continue_round()
    assert engine.round_number == 2
    assert engine.round_result is None
    assert len(engine.question_pool) < len(selected_questions)
    assert len(next_questions) == len(engine.question_pool)
    assert next_questions[0].question_id == 0
    retry_record = engine.submit_answer(
        next_questions[0].question_id,
        next_questions[0].data["correct_answer"],
        1.0,
    )
    assert retry_record.weight == weight_for_question(
        next_questions[0], result.records[0]
    )


@pytest.mark.parametrize("answer", [None, 42, [], {}, "not a choice", " e "])
def test_invalid_answer_types_are_incorrect_and_never_crash(questions, answer):
    engine = QuizEngine(questions, first, no_shuffle)
    item = engine.start_round()[0]

    record = engine.submit_answer(item.question_id, answer, 0.25)

    assert not record.correct
    assert record.selected_answer is None


def test_duplicate_or_out_of_order_submissions_are_rejected(questions):
    engine = QuizEngine(questions, first, no_shuffle)
    round_questions = engine.start_round()
    first_item = round_questions[0]
    correct_answer = first_item.data["correct_answer"]
    engine.submit_answer(first_item.question_id, correct_answer, 1.0)

    with pytest.raises(ValueError, match="current question"):
        engine.submit_answer(first_item.question_id, correct_answer, 1.0)
    with pytest.raises(ValueError, match="current question"):
        engine.submit_answer(round_questions[2].question_id, correct_answer, 1.0)


@pytest.mark.parametrize("elapsed", [-1.0, math.nan, math.inf])
def test_engine_rejects_invalid_elapsed_times(questions, elapsed):
    engine = QuizEngine(questions, first, no_shuffle)
    item = engine.start_round()[0]

    with pytest.raises(ValueError, match="Elapsed"):
        engine.submit_answer(item.question_id, "A", elapsed)


def test_final_statistics_match_topic_answers_and_round_scores(questions):
    engine = QuizEngine(questions, first, no_shuffle)
    for item in engine.start_round():
        engine.submit_answer(
            item.question_id,
            item.data["correct_answer"],
            2.0,
        )

    statistics = engine.final_statistics()

    assert statistics.total_questions == 24
    assert statistics.correct_count == 24
    assert statistics.percentage == 100
    assert sum(result.correct_count for result in statistics.topic_results) == 24
    assert sum(result.incorrect_count for result in statistics.topic_results) == 0
    assert len(statistics.round_scores) == 1
    assert statistics.round_scores[0].earned_points == statistics.round_scores[0].maximum_points


def test_round_pool_retirement_preserves_five_question_minimum(questions):
    pool = create_question_pool(questions[:6])
    records = tuple(
        AnswerRecord(item, "A", True, float(index), 1)
        for index, item in enumerate(pool)
    )
    result = calculate_round_result(records)

    remaining = update_question_pool(pool, result)

    assert len(remaining) == 5


def test_retirement_requires_correct_response_strictly_faster_than_average(questions):
    pool = create_question_pool(questions[:5])
    records = (
        AnswerRecord(pool[0], "A", True, 1.0, 1),
        AnswerRecord(pool[1], "A", True, 2.0, 1),
        AnswerRecord(pool[2], None, False, 3.0, 1),
    )
    result = calculate_round_result(records)

    assert result.average_response_time == 2.0
    assert eligible_question_ids(result) == {pool[0].question_id}


def test_slow_correct_or_fast_incorrect_answer_increases_next_weight(questions):
    question = create_question_pool(questions[:5])[0]
    base_weight = weight_for_question(question)
    slow_correct = AnswerRecord(question, "A", True, 10.0, base_weight)
    fast_incorrect = AnswerRecord(question, None, False, 1.0, base_weight)

    assert weight_for_question(question, slow_correct) == base_weight + 1
    assert weight_for_question(question, fast_incorrect) == base_weight + 1


def test_round_result_includes_incorrect_times_and_rejects_invalid_values(questions):
    pool = create_question_pool(questions[:5])
    records = (
        AnswerRecord(pool[0], "A", True, 1.0, 1),
        AnswerRecord(pool[1], None, False, 3.0, 2),
    )
    result = calculate_round_result(records)

    assert result.average_response_time == 2.0
    assert result.correct_count == 1
    assert result.earned_points == 1
    assert result.maximum_points == 3

    with pytest.raises(ValueError, match="non-negative"):
        calculate_round_result((AnswerRecord(pool[0], "A", True, -1.0, 1),))


def test_statistics_reject_empty_game():
    with pytest.raises(ValueError, match="at least one"):
        build_game_statistics(())
