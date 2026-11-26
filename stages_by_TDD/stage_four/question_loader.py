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
    if len(raw_questions) < MINIMUM_QUESTION_COUNT:
        raise QuestionDataError(
            f"The Stage Four bank must contain at least "
            f"{MINIMUM_QUESTION_COUNT} questions."
        )

    questions = []
    seen_question_texts = set()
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
        normalized_question = question_text.strip().casefold()
        if normalized_question in seen_question_texts:
            raise QuestionDataError(f"{location}.question is duplicated.")
        seen_question_texts.add(normalized_question)

        options = raw_question["options"]
        if not isinstance(options, dict) or set(options) != set(OPTION_LABELS):
            raise QuestionDataError(
                f"{location}.options must contain exactly the labels A, B, C, and D."
            )
        option_texts = []
        for label in OPTION_LABELS:
            option = options[label]
            if not isinstance(option, str) or not option.strip():
                raise QuestionDataError(
                    f"{location}.options values must be non-empty strings."
                )
            option_texts.append(option.strip())
        if len(set(option_texts)) != len(OPTION_LABELS):
            raise QuestionDataError(
                f"{location}.options must contain four distinct answers."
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

        topic = raw_question["topic"]
        if not isinstance(topic, str) or topic not in SUPPORTED_TOPICS:
            raise QuestionDataError(
                f"{location}.topic must be one of "
                f"{', '.join(SUPPORTED_TOPICS)}."
            )

        questions.append(
            {
                "question": question_text,
                "options": {label: options[label] for label in OPTION_LABELS},
                "correct_answer": correct_answer,
                "difficulty": difficulty,
                "topic": topic,
            }
        )

    _validate_bank_requirements(questions)
    return questions


def _validate_bank_requirements(questions: list[Question]) -> None:
    topic_counts = Counter(question["topic"] for question in questions)
    for topic in SUPPORTED_TOPICS:
        if topic_counts[topic] < MINIMUM_PER_TOPIC:
            raise QuestionDataError(
                f"Topic '{topic}' must contain at least {MINIMUM_PER_TOPIC} "
                f"questions; found {topic_counts[topic]}."
            )

        difficulty_counts = Counter(
            question["difficulty"]
            for question in questions
            if question["topic"] == topic
        )
        for difficulty in SUPPORTED_DIFFICULTIES:
            if difficulty_counts[difficulty] < MINIMUM_PER_TOPIC_DIFFICULTY:
                raise QuestionDataError(
                    f"Topic '{topic}' must contain at least "
                    f"{MINIMUM_PER_TOPIC_DIFFICULTY} {difficulty} questions; "
                    f"found {difficulty_counts[difficulty]}."
                )

    observed_answer_counts = Counter(
        question["correct_answer"] for question in questions
    )
    answer_counts = {
        label: observed_answer_counts[label] for label in OPTION_LABELS
    }
    if max(answer_counts.values()) - min(answer_counts.values()) > 1:
        raise QuestionDataError(
            "Correct-answer labels A-D must be balanced within one question."
        )
