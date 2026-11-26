"""Load and validate the Stage Four question bank."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import TypedDict


OPTION_LABELS = ("A", "B", "C", "D")
SUPPORTED_DIFFICULTIES = ("easy", "medium", "hard")
SUPPORTED_TOPICS = (
    "testing",
    "versioning_release",
    "git_github",
    "c_programming",
    "software_architecture",
    "programming_fundamentals",
)
REQUIRED_FIELDS = (
    "question",
    "options",
    "correct_answer",
    "difficulty",
    "topic",
)
MINIMUM_QUESTION_COUNT = 140
MINIMUM_PER_TOPIC = 20
MINIMUM_PER_TOPIC_DIFFICULTY = 5


class Question(TypedDict):
    question: str
    options: dict[str, str]
    correct_answer: str
    difficulty: str
    topic: str


class QuestionDataError(ValueError):
    """Raised when a question file cannot be read or does not meet the schema."""


def load_questions(path: str | Path) -> list[Question]:
    """Load a complete, validated Stage Four question bank from JSON."""
    raise NotImplementedError("load_questions is not implemented yet.")


def _validate_bank_requirements(questions: list[Question]) -> None:
    raise NotImplementedError("_validate_bank_requirements is not implemented yet.")
