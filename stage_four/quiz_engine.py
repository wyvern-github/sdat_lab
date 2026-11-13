"""Qt-independent session, round, timing, and scoring logic."""

from __future__ import annotations

import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from math import isfinite

from question_loader import Question, SUPPORTED_DIFFICULTIES, SUPPORTED_TOPICS


WEIGHTS_BY_DIFFICULTY = {"easy": 1, "medium": 2, "hard": 3}
SLOW_ANSWER_SECONDS = 10.0
MINIMUM_QUESTION_COUNT = 5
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


@dataclass(frozen=True)
class RoundResult:
    records: tuple[AnswerRecord, ...]
    average_response_time: float
    correct_count: int
    earned_points: int
    maximum_points: int

    @property
    def percentage(self) -> int:
        return round(self.earned_points * 100 / self.maximum_points)


@dataclass(frozen=True)
class TopicStatistics:
    topic: str
    correct_count: int
    incorrect_count: int


@dataclass(frozen=True)
class RoundStatistics:
    round_number: int
    earned_points: int
    maximum_points: int


@dataclass(frozen=True)
class GameStatistics:
    total_questions: int
    correct_count: int
    earned_points: int
    maximum_points: int
    average_response_time: float
    topic_results: tuple[TopicStatistics, ...]
    round_scores: tuple[RoundStatistics, ...]

    @property
    def percentage(self) -> int:
        return round(self.correct_count * 100 / self.total_questions)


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
    """Assign stable identities to questions and enforce the five-question minimum."""
    if len(questions) < MINIMUM_QUESTION_COUNT:
        raise ValueError(
            f"A round must start with at least {MINIMUM_QUESTION_COUNT} questions."
        )
    return tuple(
        QuestionItem(question_id=index, data=question)
        for index, question in enumerate(questions)
    )


def prepare_round(
    question_pool: Sequence[QuestionItem],
    shuffle_fn: Callable[[list[QuestionItem]], None],
) -> tuple[QuestionItem, ...]:
    """Return a shuffled copy of the currently available question pool."""
    if len(question_pool) < MINIMUM_QUESTION_COUNT:
        raise ValueError(
            f"A round must start with at least {MINIMUM_QUESTION_COUNT} questions."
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


def eligible_question_ids(round_result: RoundResult) -> set[int]:
    """Return IDs answered correctly in strictly less than the round average."""
    return {
        record.question.question_id
        for record in round_result.records
        if record.correct
        and record.elapsed_seconds < round_result.average_response_time
    }


def update_question_pool(
    question_pool: Sequence[QuestionItem],
    round_result: RoundResult,
) -> tuple[QuestionItem, ...]:
    """Retire eligible questions in pool order without going below five."""
    if len(question_pool) < MINIMUM_QUESTION_COUNT:
        raise ValueError(
            f"A round must start with at least {MINIMUM_QUESTION_COUNT} questions."
        )

    eligible_ids = eligible_question_ids(round_result)
    retired_ids = set()
    remaining_count = len(question_pool)
    for question in question_pool:
        if (
            question.question_id in eligible_ids
            and remaining_count > MINIMUM_QUESTION_COUNT
        ):
            retired_ids.add(question.question_id)
            remaining_count -= 1

    return tuple(
        question
        for question in question_pool
        if question.question_id not in retired_ids
    )


def build_game_statistics(rounds: Sequence[RoundResult]) -> GameStatistics:
    """Aggregate answer accuracy, response time, and weighted scores."""
    if not rounds:
        raise ValueError("Final statistics require at least one completed round.")

    topic_totals = {
        topic: {"correct": 0, "incorrect": 0} for topic in SUPPORTED_TOPICS
    }
    all_records = []
    round_scores = []
    for round_number, result in enumerate(rounds, start=1):
        for record in result.records:
            topic_totals[record.question.data["topic"]][
                "correct" if record.correct else "incorrect"
            ] += 1
            all_records.append(record)
        round_scores.append(
            RoundStatistics(
                round_number=round_number,
                earned_points=result.earned_points,
                maximum_points=result.maximum_points,
            )
        )

    topic_results = tuple(
        TopicStatistics(
            topic=topic,
            correct_count=topic_totals[topic]["correct"],
            incorrect_count=topic_totals[topic]["incorrect"],
        )
        for topic in SUPPORTED_TOPICS
    )
    return GameStatistics(
        total_questions=len(all_records),
        correct_count=sum(record.correct for record in all_records),
        earned_points=sum(result.earned_points for result in rounds),
        maximum_points=sum(result.maximum_points for result in rounds),
        average_response_time=(
            sum(record.elapsed_seconds for record in all_records) / len(all_records)
        ),
        topic_results=topic_results,
        round_scores=tuple(round_scores),
    )


class QuizEngine:
    """Manage a selected session and its successive adaptive rounds."""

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
        self._previous_round: RoundResult | None = None
        self._active = False

    @property
    def round_number(self) -> int:
        return len(self._round_results) + 1

    @property
    def current_questions(self) -> tuple[QuestionItem, ...]:
        return self._round_questions

    @property
    def current_question(self) -> QuestionItem | None:
        if not self._active or len(self._records) >= len(self._round_questions):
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
            if isinstance(answer, str) and answer.strip().upper() in ("A", "B", "C", "D")
            else None
        )
        correct = selected_answer == question.data["correct_answer"]
        previous_records = (
            {
                record.question.question_id: record
                for record in self._previous_round.records
            }
            if self._previous_round is not None
            else {}
        )
        record = AnswerRecord(
            question=question,
            selected_answer=selected_answer,
            correct=correct,
            elapsed_seconds=elapsed_seconds,
            weight=weight_for_question(
                question, previous_records.get(question.question_id)
            ),
        )
        self._records.append(record)
        if len(self._records) == len(self._round_questions):
            result = calculate_round_result(self._records)
            self._round_results.append(result)
            self._active = False
        return record

    def continue_round(self) -> tuple[QuestionItem, ...]:
        """Apply retirement rules and begin the next round."""
        if self._active or not self._round_results:
            raise RuntimeError("A completed round is required before continuing.")
        self._previous_round = self._round_results[-1]
        self._question_pool = update_question_pool(
            self._question_pool, self._previous_round
        )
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
