"""Run a file-backed, difficulty-weighted multiple-choice quiz."""

from __future__ import annotations

import sys
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import NamedTuple

from question_loader import Question, QuestionDataError, load_questions


WEIGHTS_BY_DIFFICULTY = {"easy": 1, "medium": 2, "hard": 3}
DEFAULT_QUESTION_FILE = Path(__file__).resolve().parents[1] / "quiz_questions.json"


class QuizResult(NamedTuple):
    correct_count: int
    question_count: int
    earned_points: int
    maximum_points: int
    percentage: int


def is_correct_answer(answer: object, correct_answer: str) -> bool:
    """Return whether a normalized A-D answer matches the correct label."""
    raise NotImplementedError("is_correct_answer is not implemented yet.")


def difficulty_weight(difficulty: str) -> int:
    """Return the Stage Two weight for a supported difficulty."""
    raise NotImplementedError("difficulty_weight is not implemented yet.")


def calculate_percentage(earned_points: int, maximum_points: int) -> int:
    """Return the earned score as a percentage, rounding halves up."""
    raise NotImplementedError("calculate_percentage is not implemented yet.")


def calculate_score(
    questions: Sequence[Question], answers: Sequence[object]
) -> tuple[int, int, int]:
    """Return correct count, earned points, and maximum points."""
    raise NotImplementedError("calculate_score is not implemented yet.")


def play_quiz(
    questions: Sequence[Question],
    input_fn: Callable[[str], object] | None = None,
    output_fn: Callable[[str], None] | None = None,
) -> QuizResult:
    """Present each question once and return the final weighted result."""
    raise NotImplementedError("play_quiz is not implemented yet.")


def main() -> int:
    """Load the repository question bank and start the quiz."""
    raise NotImplementedError("main is not implemented yet.")


if __name__ == "__main__":
    raise SystemExit(main())
