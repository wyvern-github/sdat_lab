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
    if not isinstance(answer, str):
        return False
    return answer.strip().upper() == correct_answer


def difficulty_weight(difficulty: str) -> int:
    """Return the Stage Two weight for a supported difficulty."""
    if not isinstance(difficulty, str) or difficulty not in WEIGHTS_BY_DIFFICULTY:
        raise ValueError(f"Unsupported difficulty: {difficulty!r}.")
    return WEIGHTS_BY_DIFFICULTY[difficulty]


def calculate_percentage(earned_points: int, maximum_points: int) -> int:
    """Return the earned score as a percentage, rounding halves up."""
    if maximum_points <= 0:
        raise ValueError("The maximum score must be positive.")
    return (earned_points * 200 + maximum_points) // (2 * maximum_points)


def calculate_score(
    questions: Sequence[Question], answers: Sequence[object]
) -> tuple[int, int, int]:
    """Return correct count, earned points, and maximum points."""
    if not questions:
        raise ValueError("A quiz must contain at least one question.")
    if len(questions) != len(answers):
        raise ValueError("Questions and answers must have the same number of items.")

    correct_count = 0
    earned_points = 0
    maximum_points = 0

    for question, answer in zip(questions, answers):
        weight = difficulty_weight(question["difficulty"])
        maximum_points += weight
        if is_correct_answer(answer, question["correct_answer"]):
            correct_count += 1
            earned_points += weight

    return correct_count, earned_points, maximum_points


def play_quiz(
    questions: Sequence[Question],
    input_fn: Callable[[str], object] | None = None,
    output_fn: Callable[[str], None] | None = None,
) -> QuizResult:
    """Present each question once and return the final weighted result."""
    if input_fn is None:
        input_fn = input
    if output_fn is None:
        output_fn = print

    answers = []
    output_fn("Welcome to the quiz!")

    for number, question in enumerate(questions, start=1):
        output_fn(f"\nQuestion {number}: {question['question']}")
        for label in ("A", "B", "C", "D"):
            output_fn(f"{label}) {question['options'][label]}")

        answer = input_fn("Your answer: ")
        answers.append(answer)
        if is_correct_answer(answer, question["correct_answer"]):
            output_fn("Correct!")
        else:
            correct_label = question["correct_answer"]
            correct_option = question["options"][correct_label]
            output_fn(
                f"Not quite. The correct answer is {correct_label}) {correct_option}."
            )

    correct_count, earned_points, maximum_points = calculate_score(questions, answers)
    percentage = calculate_percentage(earned_points, maximum_points)
    result = QuizResult(
        correct_count=correct_count,
        question_count=len(questions),
        earned_points=earned_points,
        maximum_points=maximum_points,
        percentage=percentage,
    )
    output_fn(
        f"\nYou answered {result.correct_count} out of "
        f"{result.question_count} questions correctly."
    )
    output_fn(
        f"Weighted score: {result.earned_points} out of "
        f"{result.maximum_points} ({result.percentage}%)."
    )
    return result


def main() -> int:
    """Load the repository question bank and start the quiz."""
    try:
        questions = load_questions(DEFAULT_QUESTION_FILE)
    except QuestionDataError as error:
        print(f"Error loading quiz questions: {error}", file=sys.stderr)
        return 1

    try:
        play_quiz(questions)
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz cancelled.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
