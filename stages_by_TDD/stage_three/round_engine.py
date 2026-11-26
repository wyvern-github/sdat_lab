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
