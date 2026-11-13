import pytest

from round_engine import (
    AnswerRecord,
    calculate_round_result,
    create_question_pool,
    eligible_question_ids,
    prepare_round,
    update_question_pool,
    weight_for_question,
)


def make_questions(count=5, difficulty="easy"):
    return [
        {
            "question": f"Question {index}?",
            "options": {
                "A": "Correct",
                "B": "Wrong B",
                "C": "Wrong C",
                "D": "Wrong D",
            },
            "correct_answer": "A",
            "difficulty": difficulty,
        }
        for index in range(count)
    ]


def make_round(pool, elapsed_times, correct_answers):
    records = tuple(
        AnswerRecord(
            question=question,
            correct=correct,
            elapsed_seconds=elapsed,
            weight=weight_for_question(question),
        )
        for question, elapsed, correct in zip(
            pool, elapsed_times, correct_answers
        )
    )
    return calculate_round_result(records)


def test_round_order_can_be_shuffled_deterministically_and_contains_each_item_once():
    pool = create_question_pool(make_questions())
    shuffled = prepare_round(pool, lambda questions: questions.reverse())

    assert [item.question_id for item in shuffled] == [4, 3, 2, 1, 0]
    assert sorted(item.question_id for item in shuffled) == [
        item.question_id for item in pool
    ]
    assert [item.question_id for item in pool] == [0, 1, 2, 3, 4]


def test_question_pool_requires_at_least_five_questions():
    with pytest.raises(ValueError, match="at least 5"):
        create_question_pool(make_questions(4))


def test_round_preparation_rejects_pool_with_fewer_than_five_questions():
    pool = create_question_pool(make_questions())[:4]

    with pytest.raises(ValueError, match="at least 5"):
        prepare_round(pool, lambda _questions: None)


def test_round_result_average_includes_incorrect_answers_and_keeps_each_record():
    pool = create_question_pool(make_questions())[:3]
    result = make_round(pool, [1.0, 2.0, 6.0], [True, False, True])

    assert result.average_response_time == pytest.approx(3.0)
    assert result.correct_count == 2
    assert result.earned_points == 2
    assert result.maximum_points == 3
    assert [record.correct for record in result.records] == [
        True,
        False,
        True,
    ]
    assert [record.elapsed_seconds for record in result.records] == [
        1.0,
        2.0,
        6.0,
    ]


def test_only_correct_answers_strictly_faster_than_average_are_eligible():
    pool = create_question_pool(make_questions())[:3]
    result = make_round(pool, [1.0, 3.0, 2.0], [True, True, False])

    assert result.average_response_time == pytest.approx(2.0)
    assert eligible_question_ids(result) == {pool[0].question_id}


def test_retirement_can_leave_exactly_five_and_uses_pool_order():
    pool = create_question_pool(make_questions(6))
    result = make_round(pool, [1, 2, 3, 4, 5, 6], [True] * 6)

    next_pool = update_question_pool(pool, result)

    assert [item.question_id for item in next_pool] == [1, 2, 3, 4, 5]


def test_retirement_keeps_five_when_all_candidates_would_leave_fewer():
    pool = create_question_pool(make_questions(7))
    result = make_round(pool, [1, 1, 1, 1, 1, 10, 12], [True] * 7)

    next_pool = update_question_pool(pool, result)

    assert [item.question_id for item in next_pool] == [2, 3, 4, 5, 6]


def test_pool_with_five_questions_does_not_retire_any_question():
    pool = create_question_pool(make_questions(5))
    result = make_round(pool, [1, 1, 1, 1, 1], [True] * 5)

    assert update_question_pool(pool, result) == tuple(pool)


def test_retired_question_does_not_return_in_a_later_pool():
    pool = create_question_pool(make_questions(6))
    first_round = make_round(pool, [1, 2, 3, 4, 5, 6], [True] * 6)
    next_pool = update_question_pool(pool, first_round)
    second_round = make_round(next_pool, [5] * 5, [False] * 5)

    final_pool = update_question_pool(next_pool, second_round)

    assert 0 not in {item.question_id for item in final_pool}
    assert final_pool == next_pool


@pytest.mark.parametrize(
    ("correct", "elapsed", "expected_weight"),
    [
        (True, 9.99, 3),
        (True, 10.0, 4),
        (True, 10.01, 4),
        (False, 1.0, 4),
        (False, 10.0, 4),
    ],
)
def test_next_round_weight_increases_once_for_a_miss_or_slow_answer(
    correct, elapsed, expected_weight
):
    question = create_question_pool(make_questions(5, difficulty="hard"))[0]
    previous_round = make_round([question], [elapsed], [correct])

    assert weight_for_question(question, previous_round.records[0]) == expected_weight


def test_next_round_weight_uses_only_the_immediately_previous_result():
    question = create_question_pool(make_questions(5, difficulty="hard"))[0]
    slow_round = make_round([question], [10.0], [True])
    fast_round = make_round([question], [1.0], [True])

    assert weight_for_question(question, slow_round.records[0]) == 4
    assert weight_for_question(question, fast_round.records[0]) == 3


def test_round_result_rejects_negative_elapsed_time():
    question = create_question_pool(make_questions())[0]
    record = AnswerRecord(question, True, -1.0, 1)

    with pytest.raises(ValueError, match="non-negative"):
        calculate_round_result((record,))
