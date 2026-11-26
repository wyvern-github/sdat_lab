"""A simple multiple-choice quiz for Stage 1."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from typing import TypedDict


class Question(TypedDict):
    question: str
    options: dict[str, str]
    correct_answer: str


QUESTIONS: tuple[Question, ...] = (
    {
        "question": "Which Python keyword defines a function?",
        "options": {
            "A": "func",
            "B": "def",
            "C": "function",
            "D": "define",
        },
        "correct_answer": "B",
    },
    {
        "question": "Which data type stores key-value pairs in Python?",
        "options": {
            "A": "list",
            "B": "tuple",
            "C": "dictionary",
            "D": "string",
        },
        "correct_answer": "C",
    },
    {
        "question": "Which operator checks whether two values are equal?",
        "options": {
            "A": "=",
            "B": "!=",
            "C": "is",
            "D": "==",
        },
        "correct_answer": "D",
    },
    {
        "question": "Which list method adds an item to the end of a list?",
        "options": {
            "A": "append()",
            "B": "add()",
            "C": "push()",
            "D": "insert_end()",
        },
        "correct_answer": "A",
    },
    {
        "question": "What does len('quiz') return?",
        "options": {
            "A": "3",
            "B": "4",
            "C": "5",
            "D": "An error",
        },
        "correct_answer": "B",
    },
)


def is_correct_answer(answer: object, correct_answer: str) -> bool:
    """Return whether a string A-D answer matches, ignoring case and outer spaces."""
    if not isinstance(answer, str):
        return False
    return answer.strip().upper() == correct_answer


def calculate_score(results: Iterable[bool]) -> tuple[int, int]:
    """Return the number of correct answers and the number of questions."""
    results = tuple(results)
    return sum(results), len(results)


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
