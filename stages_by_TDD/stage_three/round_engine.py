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
        raise NotImplementedError("RoundResult.percentage is not implemented yet.")


def difficulty_weight(difficulty: str) -> int:
    """Return the base Stage Two weight for a supported difficulty."""
    raise NotImplementedError("difficulty_weight is not implemented yet.")


def create_question_pool(questions: Sequence[Question]) -> tuple[QuestionItem, ...]:
    """Assign stable identities to questions and enforce the five-question minimum."""
    raise NotImplementedError("create_question_pool is not implemented yet.")


def prepare_round(
    question_pool: Sequence[QuestionItem],
    shuffle_fn: Callable[[list[QuestionItem]], None],
) -> tuple[QuestionItem, ...]:
    """Return a shuffled copy of the currently available question pool."""
    raise NotImplementedError("prepare_round is not implemented yet.")


def weight_for_question(
    question: QuestionItem,
    previous_record: AnswerRecord | None = None,
) -> int:
    """Return base weight plus at most one point based on the previous answer."""
    raise NotImplementedError("weight_for_question is not implemented yet.")


def calculate_round_result(records: Sequence[AnswerRecord]) -> RoundResult:
    """Summarize response times and weighted results for one round."""
    raise NotImplementedError("calculate_round_result is not implemented yet.")


def eligible_question_ids(round_result: RoundResult) -> set[int]:
    """Return IDs answered correctly in strictly less than the round average."""
    raise NotImplementedError("eligible_question_ids is not implemented yet.")


def update_question_pool(
    question_pool: Sequence[QuestionItem],
    round_result: RoundResult,
) -> tuple[QuestionItem, ...]:
    """Retire eligible questions in pool order without going below five."""
    raise NotImplementedError("update_question_pool is not implemented yet.")
