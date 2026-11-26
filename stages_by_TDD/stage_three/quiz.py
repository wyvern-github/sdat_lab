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
    raise NotImplementedError("is_correct_answer is not implemented yet.")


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
    raise NotImplementedError("play_round is not implemented yet.")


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
