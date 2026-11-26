"""Run the multi-round adaptive quiz."""

from __future__ import annotations

import random
import sys
import time
from collections.abc import Callable, Sequence
from pathlib import Path

from question_loader import Question, QuestionDataError, load_questions
from round_engine import (
    AnswerRecord,
    MINIMUM_QUESTION_COUNT,
    QuestionItem,
    RoundResult,
    calculate_round_result,
    create_question_pool,
    prepare_round,
    update_question_pool,
    weight_for_question,
)


DEFAULT_QUESTION_FILE = Path(__file__).resolve().parents[1] / "quiz_questions.json"


def is_correct_answer(answer: object, correct_answer: str) -> bool:
    """Return whether a normalized A-D answer matches the correct label."""
    if not isinstance(answer, str):
        return False
    return answer.strip().upper() == correct_answer


def play_round(
    question_pool: Sequence[QuestionItem],
    previous_round: RoundResult | None = None,
    input_fn: Callable[[str], object] | None = None,
    output_fn: Callable[[str], None] | None = None,
    clock: Callable[[], float] = time.monotonic,
    shuffle_fn: Callable[[list[QuestionItem]], None] = random.shuffle,
    round_number: int = 1,
) -> RoundResult:
    """Shuffle, present, time, and score one round."""
    if input_fn is None:
        input_fn = input
    if output_fn is None:
        output_fn = print

    previous_records = (
        {
            record.question.question_id: record
            for record in previous_round.records
        }
        if previous_round is not None
        else {}
    )
    round_questions = prepare_round(question_pool, shuffle_fn)
    records = []

    output_fn(f"\nRound {round_number}")
    for number, question_item in enumerate(round_questions, start=1):
        question = question_item.data
        output_fn(f"\nQuestion {number}: {question['question']}")
        for label in ("A", "B", "C", "D"):
            output_fn(f"{label}) {question['options'][label]}")

        started_at = clock()
        answer = input_fn("Your answer: ")
        elapsed_seconds = clock() - started_at
        correct = is_correct_answer(answer, question["correct_answer"])
        weight = weight_for_question(
            question_item,
            previous_records.get(question_item.question_id),
        )
        records.append(
            AnswerRecord(
                question=question_item,
                correct=correct,
                elapsed_seconds=elapsed_seconds,
                weight=weight,
            )
        )

        if correct:
            output_fn("Correct!")
        else:
            correct_label = question["correct_answer"]
            correct_option = question["options"][correct_label]
            output_fn(
                f"Not quite. The correct answer is {correct_label}) {correct_option}."
            )

    result = calculate_round_result(records)
    output_fn(
        f"\nYou answered {result.correct_count} out of "
        f"{len(result.records)} questions correctly."
    )
    output_fn(
        f"Weighted score: {result.earned_points} out of "
        f"{result.maximum_points} ({result.percentage}%)."
    )
    output_fn(
        f"Average response time: {result.average_response_time:.2f} seconds."
    )
    return result


def _ask_to_replay(
    input_fn: Callable[[str], object],
    output_fn: Callable[[str], None],
) -> bool:
    raise NotImplementedError("_ask_to_replay is not implemented yet.")


def play_game(
    questions: Sequence[Question],
    input_fn: Callable[[str], object] | None = None,
    output_fn: Callable[[str], None] | None = None,
    clock: Callable[[], float] = time.monotonic,
    shuffle_fn: Callable[[list[QuestionItem]], None] = random.shuffle,
) -> tuple[RoundResult, ...]:
    """Run rounds until the player declines to continue."""
    raise NotImplementedError("play_game is not implemented yet.")


def main() -> int:
    """Load the shared question bank and start the adaptive quiz."""
    raise NotImplementedError("main is not implemented yet.")


if __name__ == "__main__":
    raise SystemExit(main())
