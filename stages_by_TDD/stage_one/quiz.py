"""A simple multiple-choice quiz for Stage 1."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from typing import TypedDict


class Question(TypedDict):
    question: str
    options: dict[str, str]
    correct_answer: str


QUESTIONS: tuple[Question, ...] = ()


def is_correct_answer(answer: object, correct_answer: str) -> bool:
    """Return whether a string A-D answer matches, ignoring case and outer spaces."""
    raise NotImplementedError("is_correct_answer is not implemented yet.")


def calculate_score(results: Iterable[bool]) -> tuple[int, int]:
    """Return the number of correct answers and the number of questions."""
    raise NotImplementedError("calculate_score is not implemented yet.")


def play_quiz(
    questions: Sequence[Question] = QUESTIONS,
    input_fn: Callable[[str], object] | None = None,
    output_fn: Callable[[str], None] | None = None,
) -> tuple[int, int]:
    """Run one quiz round and return the correct and total question counts."""
    raise NotImplementedError("play_quiz is not implemented yet.")


def main() -> int:
    """Play the built-in quiz; end cleanly if input is closed or interrupted."""
    raise NotImplementedError("main is not implemented yet.")


if __name__ == "__main__":
    raise SystemExit(main())
