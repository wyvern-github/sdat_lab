"""Pure data and scoring logic for Stage Three quiz rounds."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from math import isfinite

from question_loader import Question


WEIGHTS_BY_DIFFICULTY = {"easy": 1, "medium": 2, "hard": 3}
MINIMUM_QUESTION_COUNT = 5
SLOW_ANSWER_SECONDS = 10.0


@dataclass(frozen=True)
class QuestionItem:
    question_id: int
    data: Question


@dataclass(frozen=True)
class AnswerRecord:
    question: QuestionItem
    correct: bool
    elapsed_seconds: float
    weight: int


@dataclass(frozen=True)
class RoundResult:
    records: tuple[AnswerRecord, ...]
    average_response_time: float
    correct_count: int
    earned_points: int
    maximum_points: int

    @property
    def percentage(self) -> int:
        """Earned share of the maximum as a whole percent, rounding halves up."""
        return (self.earned_points * 200 + self.maximum_points) // (
            2 * self.maximum_points
        )


def difficulty_weight(difficulty: str) -> int:
    """Return the base Stage Two weight for a supported difficulty."""
    if not isinstance(difficulty, str) or difficulty not in WEIGHTS_BY_DIFFICULTY:
        raise ValueError(f"Unsupported difficulty: {difficulty!r}.")
    return WEIGHTS_BY_DIFFICULTY[difficulty]


def create_question_pool(questions: Sequence[Question]) -> tuple[QuestionItem, ...]:
    """Assign stable identities to questions and enforce the five-question minimum."""
    if len(questions) < MINIMUM_QUESTION_COUNT:
        raise ValueError(
            f"A round must start with at least {MINIMUM_QUESTION_COUNT} questions."
        )
    return tuple(
        QuestionItem(question_id=index, data=question)
        for index, question in enumerate(questions)
    )


def prepare_round(
    question_pool: Sequence[QuestionItem],
    shuffle_fn: Callable[[list[QuestionItem]], None],
) -> tuple[QuestionItem, ...]:
    """Return a shuffled copy of the currently available question pool."""
    if len(question_pool) < MINIMUM_QUESTION_COUNT:
        raise ValueError(
            f"A round must start with at least {MINIMUM_QUESTION_COUNT} questions."
        )
    round_questions = list(question_pool)
    shuffle_fn(round_questions)
    return tuple(round_questions)


def weight_for_question(
    question: QuestionItem,
    previous_record: AnswerRecord | None = None,
) -> int:
    """Return base weight plus at most one point based on the previous answer."""
    base_weight = difficulty_weight(question.data["difficulty"])
    if previous_record is None or (
        previous_record.question.question_id != question.question_id
    ):
        return base_weight
    if (
        not previous_record.correct
        or previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS
    ):
        return base_weight + 1
    return base_weight


def calculate_round_result(records: Sequence[AnswerRecord]) -> RoundResult:
    """Summarize response times and weighted results for one round."""
    if not records:
        raise ValueError("A round must contain at least one answer.")
    for record in records:
        if not isfinite(record.elapsed_seconds) or record.elapsed_seconds < 0:
            raise ValueError("Elapsed response time must be finite and non-negative.")
        if record.weight <= 0:
            raise ValueError("Question weight must be positive.")

    average_response_time = sum(record.elapsed_seconds for record in records) / len(
        records
    )
    correct_count = sum(record.correct for record in records)
    earned_points = sum(record.weight for record in records if record.correct)
    maximum_points = sum(record.weight for record in records)

    return RoundResult(
        records=tuple(records),
        average_response_time=average_response_time,
        correct_count=correct_count,
        earned_points=earned_points,
        maximum_points=maximum_points,
    )


def eligible_question_ids(round_result: RoundResult) -> set[int]:
    """Return IDs answered correctly in strictly less than the round average."""
    return {
        record.question.question_id
        for record in round_result.records
        if record.correct
        and record.elapsed_seconds < round_result.average_response_time
    }


def update_question_pool(
    question_pool: Sequence[QuestionItem],
    round_result: RoundResult,
) -> tuple[QuestionItem, ...]:
    """Retire eligible questions in pool order without going below five."""
    if len(question_pool) < MINIMUM_QUESTION_COUNT:
        raise ValueError(
            f"A round must start with at least {MINIMUM_QUESTION_COUNT} questions."
        )

    eligible_ids = eligible_question_ids(round_result)
    retired_ids = set()
    remaining_count = len(question_pool)
    for question in question_pool:
        if (
            question.question_id in eligible_ids
            and remaining_count > MINIMUM_QUESTION_COUNT
        ):
            retired_ids.add(question.question_id)
            remaining_count -= 1

    return tuple(
        question
        for question in question_pool
        if question.question_id not in retired_ids
    )
