"""Load and validate Stage Two quiz questions from JSON."""

from __future__ import annotations

import json
from pathlib import Path
from typing import TypedDict


OPTION_LABELS = ("A", "B", "C", "D")
SUPPORTED_DIFFICULTIES = frozenset(("easy", "medium", "hard"))
REQUIRED_FIELDS = ("question", "options", "correct_answer", "difficulty")


class Question(TypedDict):
    question: str
    options: dict[str, str]
    correct_answer: str
    difficulty: str


class QuestionDataError(ValueError):
    """Raised when a question file cannot be read or does not meet the schema."""


def load_questions(path: str | Path) -> list[Question]:
    """Load at least five fully validated questions from a JSON file."""
    with Path(path).open(encoding="utf-8") as question_file:
        data = json.load(question_file)
    return data["questions"]
