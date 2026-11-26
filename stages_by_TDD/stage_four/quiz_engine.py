"""Qt-independent session, round, timing, and scoring logic."""

from __future__ import annotations

import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from math import isfinite
from statistics import median
from typing import Optional

from question_loader import (
    OPTION_LABELS,
    Question,
    SUPPORTED_DIFFICULTIES,
    SUPPORTED_TOPICS,
)


WEIGHTS_BY_DIFFICULTY = {"easy": 1, "medium": 2, "hard": 3}
SLOW_ANSWER_SECONDS = 10.0
QUESTIONS_PER_TOPIC = 4
SESSION_QUESTION_COUNT = len(SUPPORTED_TOPICS) * QUESTIONS_PER_TOPIC


@dataclass(frozen=True)
class QuestionItem:
    question_id: int
    data: Question


@dataclass(frozen=True)
class AnswerRecord:
    question: QuestionItem
    selected_answer: str | None
    correct: bool
    elapsed_seconds: float
    weight: int


def percent_of(part: int, whole: int) -> int:
    """Return part/whole as a whole percent, rounding halves up (0 if empty)."""
    if whole <= 0:
        return 0
    return (part * 200 + whole) // (2 * whole)


@dataclass(frozen=True)
class RoundResult:
    records: tuple[AnswerRecord, ...]
    average_response_time: float
    correct_count: int
    earned_points: int
    maximum_points: int

    @property
    def percentage(self) -> int:
        return percent_of(self.earned_points, self.maximum_points)


@dataclass(frozen=True)
class TopicStatistics:
    topic: str
    correct_count: int
    incorrect_count: int
    average_response_time: float = 0.0

    @property
    def total(self) -> int:
        return self.correct_count + self.incorrect_count

    @property
    def accuracy_percent(self) -> int:
        return percent_of(self.correct_count, self.total)


@dataclass(frozen=True)
class DifficultyStatistics:
    difficulty: str
    correct_count: int
    incorrect_count: int
    average_response_time: float = 0.0

    @property
    def total(self) -> int:
        return self.correct_count + self.incorrect_count

    @property
    def accuracy_percent(self) -> int:
        return percent_of(self.correct_count, self.total)


@dataclass(frozen=True)
class RoundStatistics:
    round_number: int
    earned_points: int
    maximum_points: int
    correct_count: int = 0
    question_count: int = 0
    average_response_time: float = 0.0

    @property
    def accuracy_percent(self) -> int:
        return percent_of(self.correct_count, self.question_count)

    @property
    def weighted_percent(self) -> int:
        return percent_of(self.earned_points, self.maximum_points)


@dataclass(frozen=True)
class AnswerSummary:
    """One answer of the latest round, in the order it was given."""

    number: int
    question: str
    topic: str
    difficulty: str
    correct: bool
    elapsed_seconds: float
    weight: int


@dataclass(frozen=True)
class MissedQuestion:
    question: str
    topic: str
    difficulty: str
    correct_answer: str
    correct_text: str
    miss_count: int
    attempt_count: int


@dataclass(frozen=True)
class SlowQuestion:
    question: str
    topic: str
    difficulty: str
    average_seconds: float
    attempt_count: int


@dataclass(frozen=True)
class GameStatistics:
    total_questions: int
    correct_count: int
    earned_points: int
    maximum_points: int
    average_response_time: float
    topic_results: tuple[TopicStatistics, ...]
    round_scores: tuple[RoundStatistics, ...]
    difficulty_results: tuple[DifficultyStatistics, ...] = ()
    median_response_time: float = 0.0
    fastest_seconds: float = 0.0
    slowest_seconds: float = 0.0
    best_streak: int = 0
    latest_round_answers: tuple[AnswerSummary, ...] = ()
    missed_questions: tuple[MissedQuestion, ...] = ()
    slowest_questions: tuple[SlowQuestion, ...] = ()

    @property
    def percentage(self) -> int:
        return percent_of(self.correct_count, self.total_questions)

    @property
    def weighted_percentage(self) -> int:
        return percent_of(self.earned_points, self.maximum_points)

    @property
    def accuracy_change(self) -> Optional[int]:
        """Accuracy change in percentage points from the first to the last round."""
        if len(self.round_scores) < 2:
            return None
        return self.round_scores[-1].accuracy_percent - self.round_scores[0].accuracy_percent

    @property
    def strongest_topic(self) -> TopicStatistics:
        return max(self.topic_results, key=lambda result: result.accuracy_percent)

    @property
    def weakest_topic(self) -> TopicStatistics:
        return min(self.topic_results, key=lambda result: result.accuracy_percent)


def difficulty_weight(difficulty: str) -> int:
    """Return the base Stage Two weight for a supported difficulty."""
    if not isinstance(difficulty, str) or difficulty not in WEIGHTS_BY_DIFFICULTY:
        raise ValueError(f"Unsupported difficulty: {difficulty!r}.")
    return WEIGHTS_BY_DIFFICULTY[difficulty]


def select_session_questions(
    questions: Sequence[Question],
    sample_fn: Callable[[Sequence[Question], int], list[Question]] = random.sample,
    shuffle_fn: Callable[[list[Question]], None] = random.shuffle,
) -> tuple[Question, ...]:
    """Select four questions per topic, covering all difficulty levels."""
    selected = []
    selected_texts = set()
    by_topic = {
        topic: [question for question in questions if question["topic"] == topic]
        for topic in SUPPORTED_TOPICS
    }

    for topic in SUPPORTED_TOPICS:
        topic_questions = by_topic[topic]
        if len(topic_questions) < QUESTIONS_PER_TOPIC:
            raise ValueError(
                f"Topic '{topic}' needs at least {QUESTIONS_PER_TOPIC} "
                "questions for a session."
            )

        for difficulty in SUPPORTED_DIFFICULTIES:
            candidates = [
                question
                for question in topic_questions
                if question["difficulty"] == difficulty
                and question["question"].casefold() not in selected_texts
            ]
            if not candidates:
                raise ValueError(
                    f"Topic '{topic}' has no {difficulty} question for a session."
                )
            chosen = _sample_one(sample_fn, candidates, topic, difficulty)
            selected.append(chosen)
            selected_texts.add(chosen["question"].casefold())

        remaining = [
            question
            for question in topic_questions
            if question["question"].casefold() not in selected_texts
        ]
        chosen = _sample_one(sample_fn, remaining, topic, "additional")
        selected.append(chosen)
        selected_texts.add(chosen["question"].casefold())

    shuffle_fn(selected)
    if len(selected) != SESSION_QUESTION_COUNT:
        raise ValueError("The session selector did not produce the required question count.")
    return tuple(selected)


def _sample_one(
    sample_fn: Callable[[Sequence[Question], int], list[Question]],
    candidates: list[Question],
    topic: str,
    difficulty: str,
) -> Question:
    selected = sample_fn(candidates, 1)
    if len(selected) != 1 or selected[0] not in candidates:
        raise ValueError(
            f"Question sampler must return one available {difficulty} "
            f"question for topic '{topic}'."
        )
    return selected[0]


def create_question_pool(questions: Sequence[Question]) -> tuple[QuestionItem, ...]:
    """Assign stable identities to a selected set of questions."""
    return tuple(
        QuestionItem(question_id=index, data=question)
        for index, question in enumerate(questions)
    )


def prepare_round(
    question_pool: Sequence[QuestionItem],
    shuffle_fn: Callable[[list[QuestionItem]], None],
) -> tuple[QuestionItem, ...]:
    """Return a shuffled copy of the fixed-length session question pool."""
    if len(question_pool) != SESSION_QUESTION_COUNT:
        raise ValueError(
            f"A round must contain exactly {SESSION_QUESTION_COUNT} questions."
        )
    round_questions = list(question_pool)
    shuffle_fn(round_questions)
    return tuple(round_questions)


def weight_for_question(
    question: QuestionItem,
    previous_record: AnswerRecord | None = None,
) -> int:
    """Return base weight plus one for a previous miss or slow response."""
    base_weight = difficulty_weight(question.data["difficulty"])
    if previous_record is None or (
        previous_record.question.question_id != question.question_id
    ):
        return base_weight
    if (
        not previous_record.correct
        or previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS
    ):
        return base_weight + 1
    return base_weight


def calculate_round_result(records: Sequence[AnswerRecord]) -> RoundResult:
    """Summarize response times and weighted results for one round."""
    if not records:
        raise ValueError("A round must contain at least one answer.")
    for record in records:
        if not _is_valid_elapsed_time(record.elapsed_seconds):
            raise ValueError("Elapsed response time must be finite and non-negative.")
        if record.weight <= 0:
            raise ValueError("Question weight must be positive.")

    average_response_time = sum(record.elapsed_seconds for record in records) / len(
        records
    )
    correct_count = sum(record.correct for record in records)
    earned_points = sum(record.weight for record in records if record.correct)
    maximum_points = sum(record.weight for record in records)
    return RoundResult(
        records=tuple(records),
        average_response_time=average_response_time,
        correct_count=correct_count,
        earned_points=earned_points,
        maximum_points=maximum_points,
    )


def _is_valid_elapsed_time(value: object) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and isfinite(value)
        and value >= 0
    )


def _mean(values: Sequence[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def build_game_statistics(rounds: Sequence[RoundResult]) -> GameStatistics:
    """Aggregate accuracy, timing, streaks, and review data of all rounds."""
    raise NotImplementedError("build_game_statistics is not implemented yet.")


def _topic_statistics(topic: str, records: Sequence[AnswerRecord]) -> TopicStatistics:
    raise NotImplementedError("_topic_statistics is not implemented yet.")


def _difficulty_statistics(
    difficulty: str, records: Sequence[AnswerRecord]
) -> DifficultyStatistics:
    raise NotImplementedError("_difficulty_statistics is not implemented yet.")


def _longest_streak(records: Sequence[AnswerRecord]) -> int:
    raise NotImplementedError("_longest_streak is not implemented yet.")


def _missed_questions(records: Sequence[AnswerRecord]) -> tuple[MissedQuestion, ...]:
    raise NotImplementedError("_missed_questions is not implemented yet.")


def _slowest_questions(
    records: Sequence[AnswerRecord], limit: int = 5
) -> tuple[SlowQuestion, ...]:
    raise NotImplementedError("_slowest_questions is not implemented yet.")


class QuizEngine:
    """Manage successive 24-question rounds and cumulative game statistics."""

    def __init__(
        self,
        questions: Sequence[Question],
        sample_fn: Callable[[Sequence[Question], int], list[Question]] = random.sample,
        shuffle_fn: Callable[[list], None] = random.shuffle,
    ) -> None:
        raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")

    @property
    def round_number(self) -> int:
        raise NotImplementedError("QuizEngine.round_number is not implemented yet.")

    @property
    def current_questions(self) -> tuple[QuestionItem, ...]:
        raise NotImplementedError("QuizEngine.current_questions is not implemented yet.")

    @property
    def current_question(self) -> QuestionItem | None:
        raise NotImplementedError("QuizEngine.current_question is not implemented yet.")

    @property
    def round_result(self) -> RoundResult | None:
        raise NotImplementedError("QuizEngine.round_result is not implemented yet.")

    @property
    def round_results(self) -> tuple[RoundResult, ...]:
        raise NotImplementedError("QuizEngine.round_results is not implemented yet.")

    @property
    def answered_count(self) -> int:
        raise NotImplementedError("QuizEngine.answered_count is not implemented yet.")

    @property
    def question_pool(self) -> tuple[QuestionItem, ...]:
        raise NotImplementedError("QuizEngine.question_pool is not implemented yet.")

    @property
    def current_weight(self) -> Optional[int]:
        """Points the current question is worth (None when there is none)."""
        raise NotImplementedError("QuizEngine.current_weight is not implemented yet.")

    @property
    def current_records(self) -> tuple[AnswerRecord, ...]:
        """Answers recorded so far in the active round."""
        raise NotImplementedError("QuizEngine.current_records is not implemented yet.")

    @property
    def round_points(self) -> tuple[int, int]:
        """Earned and attempted points of the answers given in this round."""
        raise NotImplementedError("QuizEngine.round_points is not implemented yet.")

    def start_round(self) -> tuple[QuestionItem, ...]:
        """Start the initial round; later rounds use continue_round."""
        raise NotImplementedError("QuizEngine.start_round is not implemented yet.")

    def submit_answer(
        self,
        question_id: int,
        answer: object,
        elapsed_seconds: float,
    ) -> AnswerRecord:
        """Record one answer for the current question, rejecting duplicates."""
        raise NotImplementedError("QuizEngine.submit_answer is not implemented yet.")

    def continue_round(self) -> tuple[QuestionItem, ...]:
        """Repeat the selected 24-question session with adaptive scoring."""
        raise NotImplementedError("QuizEngine.continue_round is not implemented yet.")

    def final_statistics(self) -> GameStatistics:
        """Return statistics for all completed rounds."""
        raise NotImplementedError("QuizEngine.final_statistics is not implemented yet.")

    def _begin_round(self) -> tuple[QuestionItem, ...]:
        raise NotImplementedError("QuizEngine._begin_round is not implemented yet.")
