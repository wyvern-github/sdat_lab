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
    if not rounds:
        raise ValueError("Final statistics require at least one completed round.")

    all_records = [record for result in rounds for record in result.records]
    elapsed_all = [record.elapsed_seconds for record in all_records]

    topic_results = tuple(
        _topic_statistics(topic, all_records) for topic in SUPPORTED_TOPICS
    )
    difficulty_results = tuple(
        _difficulty_statistics(difficulty, all_records)
        for difficulty in SUPPORTED_DIFFICULTIES
    )
    round_scores = tuple(
        RoundStatistics(
            round_number=round_number,
            earned_points=result.earned_points,
            maximum_points=result.maximum_points,
            correct_count=result.correct_count,
            question_count=len(result.records),
            average_response_time=result.average_response_time,
        )
        for round_number, result in enumerate(rounds, start=1)
    )
    latest_round_answers = tuple(
        AnswerSummary(
            number=number,
            question=record.question.data["question"],
            topic=record.question.data["topic"],
            difficulty=record.question.data["difficulty"],
            correct=record.correct,
            elapsed_seconds=record.elapsed_seconds,
            weight=record.weight,
        )
        for number, record in enumerate(rounds[-1].records, start=1)
    )
    return GameStatistics(
        total_questions=len(all_records),
        correct_count=sum(record.correct for record in all_records),
        earned_points=sum(result.earned_points for result in rounds),
        maximum_points=sum(result.maximum_points for result in rounds),
        average_response_time=_mean(elapsed_all),
        topic_results=topic_results,
        round_scores=round_scores,
        difficulty_results=difficulty_results,
        median_response_time=median(elapsed_all),
        fastest_seconds=min(elapsed_all),
        slowest_seconds=max(elapsed_all),
        best_streak=_longest_streak(all_records),
        latest_round_answers=latest_round_answers,
        missed_questions=_missed_questions(all_records),
        slowest_questions=_slowest_questions(all_records),
    )


def _topic_statistics(topic: str, records: Sequence[AnswerRecord]) -> TopicStatistics:
    selected = [r for r in records if r.question.data["topic"] == topic]
    return TopicStatistics(
        topic=topic,
        correct_count=sum(r.correct for r in selected),
        incorrect_count=sum(not r.correct for r in selected),
        average_response_time=_mean([r.elapsed_seconds for r in selected]),
    )


def _difficulty_statistics(
    difficulty: str, records: Sequence[AnswerRecord]
) -> DifficultyStatistics:
    selected = [r for r in records if r.question.data["difficulty"] == difficulty]
    return DifficultyStatistics(
        difficulty=difficulty,
        correct_count=sum(r.correct for r in selected),
        incorrect_count=sum(not r.correct for r in selected),
        average_response_time=_mean([r.elapsed_seconds for r in selected]),
    )


def _longest_streak(records: Sequence[AnswerRecord]) -> int:
    best = current = 0
    for record in records:
        current = current + 1 if record.correct else 0
        best = max(best, current)
    return best


def _missed_questions(records: Sequence[AnswerRecord]) -> tuple[MissedQuestion, ...]:
    by_question: dict[int, list[AnswerRecord]] = {}
    for record in records:
        by_question.setdefault(record.question.question_id, []).append(record)
    missed = []
    for attempts in by_question.values():
        misses = sum(not attempt.correct for attempt in attempts)
        if misses == 0:
            continue
        data = attempts[0].question.data
        label = data["correct_answer"]
        missed.append(
            MissedQuestion(
                question=data["question"],
                topic=data["topic"],
                difficulty=data["difficulty"],
                correct_answer=label,
                correct_text=data["options"][label],
                miss_count=misses,
                attempt_count=len(attempts),
            )
        )
    return tuple(sorted(missed, key=lambda item: (-item.miss_count, item.question)))


def _slowest_questions(
    records: Sequence[AnswerRecord], limit: int = 5
) -> tuple[SlowQuestion, ...]:
    by_question: dict[int, list[AnswerRecord]] = {}
    for record in records:
        by_question.setdefault(record.question.question_id, []).append(record)
    slow = [
        SlowQuestion(
            question=attempts[0].question.data["question"],
            topic=attempts[0].question.data["topic"],
            difficulty=attempts[0].question.data["difficulty"],
            average_seconds=_mean([a.elapsed_seconds for a in attempts]),
            attempt_count=len(attempts),
        )
        for attempts in by_question.values()
    ]
    slow.sort(key=lambda item: (-item.average_seconds, item.question))
    return tuple(slow[:limit])


class QuizEngine:
    """Manage successive 24-question rounds and cumulative game statistics."""

    def __init__(
        self,
        questions: Sequence[Question],
        sample_fn: Callable[[Sequence[Question], int], list[Question]] = random.sample,
        shuffle_fn: Callable[[list], None] = random.shuffle,
    ) -> None:
        self._question_pool = create_question_pool(
            select_session_questions(questions, sample_fn, shuffle_fn)
        )
        self._shuffle_fn = shuffle_fn
        self._round_questions: tuple[QuestionItem, ...] = ()
        self._records: list[AnswerRecord] = []
        self._round_results: list[RoundResult] = []
        self._previous_records: dict[int, AnswerRecord] = {}
        self._active = False

    @property
    def round_number(self) -> int:
        return len(self._round_results) + 1

    @property
    def current_questions(self) -> tuple[QuestionItem, ...]:
        return self._round_questions

    @property
    def current_question(self) -> QuestionItem | None:
        if not self._active:
            return None
        return self._round_questions[len(self._records)]

    @property
    def round_result(self) -> RoundResult | None:
        if self._active or not self._round_results:
            return None
        return self._round_results[-1]

    @property
    def round_results(self) -> tuple[RoundResult, ...]:
        return tuple(self._round_results)

    @property
    def answered_count(self) -> int:
        return len(self._records)

    @property
    def question_pool(self) -> tuple[QuestionItem, ...]:
        return self._question_pool

    @property
    def current_weight(self) -> Optional[int]:
        """Points the current question is worth (None when there is none)."""
        question = self.current_question
        if question is None:
            return None
        return weight_for_question(
            question, self._previous_records.get(question.question_id)
        )

    @property
    def current_records(self) -> tuple[AnswerRecord, ...]:
        """Answers recorded so far in the active round."""
        return tuple(self._records)

    @property
    def round_points(self) -> tuple[int, int]:
        """Earned and attempted points of the answers given in this round."""
        earned = sum(record.weight for record in self._records if record.correct)
        attempted = sum(record.weight for record in self._records)
        return earned, attempted

    def start_round(self) -> tuple[QuestionItem, ...]:
        """Start the initial round; later rounds use continue_round."""
        if self._active or self._round_results:
            raise RuntimeError("The game has already started.")
        return self._begin_round()

    def submit_answer(
        self,
        question_id: int,
        answer: object,
        elapsed_seconds: float,
    ) -> AnswerRecord:
        """Record one answer for the current question, rejecting duplicates."""
        question = self.current_question
        if question is None:
            raise RuntimeError("There is no unanswered question in the active round.")
        if question.question_id != question_id:
            raise ValueError("Answers must be submitted for the current question.")
        if not _is_valid_elapsed_time(elapsed_seconds):
            raise ValueError("Elapsed response time must be finite and non-negative.")

        selected_answer = (
            answer.strip().upper()
            if isinstance(answer, str) and answer.strip().upper() in OPTION_LABELS
            else None
        )
        correct = selected_answer == question.data["correct_answer"]
        record = AnswerRecord(
            question=question,
            selected_answer=selected_answer,
            correct=correct,
            elapsed_seconds=elapsed_seconds,
            weight=weight_for_question(
                question, self._previous_records.get(question.question_id)
            ),
        )
        self._records.append(record)
        if len(self._records) == len(self._round_questions):
            result = calculate_round_result(self._records)
            self._round_results.append(result)
            self._active = False
        return record

    def continue_round(self) -> tuple[QuestionItem, ...]:
        """Repeat the selected 24-question session with adaptive scoring."""
        if self._active or not self._round_results:
            raise RuntimeError("A completed round is required before continuing.")
        self._previous_records = {
            record.question.question_id: record
            for record in self._round_results[-1].records
        }
        return self._begin_round()

    def final_statistics(self) -> GameStatistics:
        """Return statistics for all completed rounds."""
        if self._active:
            raise RuntimeError("The active round must finish before final statistics.")
        return build_game_statistics(self._round_results)

    def _begin_round(self) -> tuple[QuestionItem, ...]:
        self._round_questions = prepare_round(self._question_pool, self._shuffle_fn)
        self._records = []
        self._active = True
        return self._round_questions
