"""Load and validate Stage Three quiz questions from JSON."""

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
    question_path = Path(path)

    try:
        with question_path.open(encoding="utf-8") as question_file:
            data = json.load(question_file)
    except OSError as error:
        raise QuestionDataError(
            f"Unable to read question file '{question_path}': {error}"
        ) from error
    except UnicodeError as error:
        raise QuestionDataError(
            f"Question file '{question_path}' is not valid UTF-8: {error}"
        ) from error
    except json.JSONDecodeError as error:
        raise QuestionDataError(
            f"Invalid JSON in question file '{question_path}' "
            f"at line {error.lineno}, column {error.colno}: {error.msg}"
        ) from error

    if not isinstance(data, dict):
        raise QuestionDataError("Question file root must be a JSON object.")

    raw_questions = data.get("questions")
    if not isinstance(raw_questions, list):
        raise QuestionDataError("'questions' must be a JSON array.")
    if len(raw_questions) < 5:
        raise QuestionDataError("The quiz must contain at least 5 questions.")

    questions = []
    for index, raw_question in enumerate(raw_questions):
        location = f"questions[{index}]"
        if not isinstance(raw_question, dict):
            raise QuestionDataError(f"{location} must be a JSON object.")

        missing_fields = [
            field for field in REQUIRED_FIELDS if field not in raw_question
        ]
        if missing_fields:
            raise QuestionDataError(
                f"{location} is missing required field(s): "
                f"{', '.join(missing_fields)}."
            )

        question_text = raw_question["question"]
        if not isinstance(question_text, str) or not question_text.strip():
            raise QuestionDataError(
                f"{location}.question must be a non-empty string."
            )

        options = raw_question["options"]
        if not isinstance(options, dict) or set(options) != set(OPTION_LABELS):
            raise QuestionDataError(
                f"{location}.options must contain exactly the labels A, B, C, and D."
            )
        if any(
            not isinstance(options[label], str) or not options[label].strip()
            for label in OPTION_LABELS
        ):
            raise QuestionDataError(
                f"{location}.options values must be non-empty strings."
            )

        correct_answer = raw_question["correct_answer"]
        if not isinstance(correct_answer, str) or correct_answer not in OPTION_LABELS:
            raise QuestionDataError(
                f"{location}.correct_answer must be one of A, B, C, or D."
            )

        difficulty = raw_question["difficulty"]
        if (
            not isinstance(difficulty, str)
            or difficulty not in SUPPORTED_DIFFICULTIES
        ):
            raise QuestionDataError(
                f"{location}.difficulty must be easy, medium, or hard."
            )

        questions.append(
            {
                "question": question_text,
                "options": {label: options[label] for label in OPTION_LABELS},
                "correct_answer": correct_answer,
                "difficulty": difficulty,
            }
        )

    return questions
