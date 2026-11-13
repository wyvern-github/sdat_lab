"""PyQt6 interface for the Stage Four quiz."""

from __future__ import annotations

import random
import time
from collections.abc import Callable, Sequence

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QButtonGroup,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QRadioButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from question_loader import Question
from quiz_engine import QuizEngine
from statistics_widget import StatisticsWidget, TOPIC_NAMES


class MainWindow(QMainWindow):
    """Present questions and results while delegating rules to QuizEngine."""

    def __init__(
        self,
        questions: Sequence[Question],
        parent: QWidget | None = None,
        sample_fn: Callable | None = None,
        shuffle_fn: Callable | None = None,
        clock: Callable[[], float] = time.monotonic,
    ):
        super().__init__(parent)
        self._questions = tuple(questions)
        self._sample_fn = sample_fn or random.sample
        self._shuffle_fn = shuffle_fn or random.shuffle
        self._clock = clock
        self._engine: QuizEngine | None = None
        self._question_started_at = 0.0
        self._statistics_widget: StatisticsWidget | None = None

        self.setWindowTitle("Stage Four Quiz")
        self.resize(1060, 900)
        self.setMinimumSize(900, 720)

        self.pages = QStackedWidget(self)
        self.setCentralWidget(self.pages)
        self._create_welcome_page()
        self._create_quiz_page()
        self._create_round_summary_page()
        self._create_final_page()
        self.pages.setCurrentWidget(self.welcome_page)

    @property
    def statistics_widget(self) -> StatisticsWidget | None:
        return self._statistics_widget

    def _create_welcome_page(self) -> None:
        self.welcome_page = QWidget()
        layout = QVBoxLayout(self.welcome_page)
        layout.addStretch()
        title = QLabel("Software Development Quiz")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 28px; font-weight: bold;")
        description = QLabel(
            "Answer a balanced set of questions across six software topics. "
            "Each answer is timed and contributes to your weighted score."
        )
        description.setWordWrap(True)
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addSpacing(18)
        self.start_button = QPushButton("Start quiz")
        self.start_button.setObjectName("startButton")
        self.start_button.clicked.connect(self.start_game)
        layout.addWidget(self.start_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addStretch()
        self.pages.addWidget(self.welcome_page)

    def _create_quiz_page(self) -> None:
        self.quiz_page = QWidget()
        layout = QVBoxLayout(self.quiz_page)

        self.progress_label = QLabel()
        self.progress_label.setObjectName("progressLabel")
        self.progress_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        layout.addWidget(self.progress_label)

        self.question_label = QLabel()
        self.question_label.setObjectName("questionLabel")
        self.question_label.setWordWrap(True)
        self.question_label.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(self.question_label)

        self.option_group = QButtonGroup(self.quiz_page)
        self.option_buttons = {}
        for label in ("A", "B", "C", "D"):
            option = QRadioButton()
            option.setObjectName(f"option{label}")
            self.option_group.addButton(option)
            self.option_buttons[label] = option
            layout.addWidget(option)

        self.feedback_label = QLabel()
        self.feedback_label.setObjectName("feedbackLabel")
        self.feedback_label.setWordWrap(True)
        layout.addWidget(self.feedback_label)
        layout.addStretch()

        controls = QHBoxLayout()
        controls.addStretch()
        self.submit_button = QPushButton("Submit answer")
        self.submit_button.setObjectName("submitButton")
        self.submit_button.clicked.connect(self.submit_answer)
        self.next_button = QPushButton("Next question")
        self.next_button.setObjectName("nextButton")
        self.next_button.clicked.connect(self.advance)
        self.next_button.hide()
        controls.addWidget(self.submit_button)
        controls.addWidget(self.next_button)
        layout.addLayout(controls)
        self.pages.addWidget(self.quiz_page)

    def _create_round_summary_page(self) -> None:
        self.round_summary_page = QWidget()
        layout = QVBoxLayout(self.round_summary_page)
        self.round_summary_title = QLabel()
        self.round_summary_title.setStyleSheet("font-size: 24px; font-weight: bold;")
        layout.addWidget(self.round_summary_title)
        self.round_summary_label = QLabel()
        self.round_summary_label.setWordWrap(True)
        layout.addWidget(self.round_summary_label)
        layout.addStretch()

        controls = QHBoxLayout()
        controls.addStretch()
        self.continue_button = QPushButton("Continue to next round")
        self.continue_button.setObjectName("continueButton")
        self.continue_button.clicked.connect(self.continue_game)
        self.finish_button = QPushButton("Finish and view statistics")
        self.finish_button.setObjectName("finishButton")
        self.finish_button.clicked.connect(self.finish_game)
        controls.addWidget(self.continue_button)
        controls.addWidget(self.finish_button)
        layout.addLayout(controls)
        self.pages.addWidget(self.round_summary_page)

    def _create_final_page(self) -> None:
        self.final_page = QWidget()
        layout = QVBoxLayout(self.final_page)
        title = QLabel("Final results")
        title.setStyleSheet("font-size: 24px; font-weight: bold;")
        layout.addWidget(title)
        self.final_summary_label = QLabel()
        self.final_summary_label.setObjectName("finalSummaryLabel")
        self.final_summary_label.setWordWrap(True)
        layout.addWidget(self.final_summary_label)
        self.topic_summary_label = QLabel()
        self.topic_summary_label.setObjectName("topicSummaryLabel")
        self.topic_summary_label.setWordWrap(True)
        layout.addWidget(self.topic_summary_label)

        self.statistics_container = QVBoxLayout()
        layout.addLayout(self.statistics_container)
        layout.addStretch()
        controls = QHBoxLayout()
        controls.addStretch()
        self.restart_button = QPushButton("Play again")
        self.restart_button.setObjectName("restartButton")
        self.restart_button.clicked.connect(self.restart_game)
        self.quit_button = QPushButton("Quit")
        self.quit_button.setObjectName("quitButton")
        self.quit_button.clicked.connect(self.close)
        controls.addWidget(self.restart_button)
        controls.addWidget(self.quit_button)
        layout.addLayout(controls)
        self.pages.addWidget(self.final_page)

    def start_game(self) -> None:
        self._engine = QuizEngine(
            self._questions,
            sample_fn=self._sample_fn,
            shuffle_fn=self._shuffle_fn,
        )
        self._engine.start_round()
        self._show_question()

    def _show_question(self) -> None:
        if self._engine is None or self._engine.current_question is None:
            raise RuntimeError("The quiz engine has no current question.")
        item = self._engine.current_question
        question_number = self._engine.answered_count + 1
        self.progress_label.setText(
            f"Round {self._engine.round_number} — "
            f"Question {question_number} of {len(self._engine.current_questions)}"
        )
        self.question_label.setText(item.data["question"])
        self.option_group.setExclusive(False)
        for label, button in self.option_buttons.items():
            button.setText(f"{label}) {item.data['options'][label]}")
            button.setEnabled(True)
            button.setChecked(False)
        self.option_group.setExclusive(True)
        self.feedback_label.clear()
        self.submit_button.setEnabled(True)
        self.next_button.hide()
        self.next_button.setText("Next question")
        self._question_started_at = self._clock()
        self.pages.setCurrentWidget(self.quiz_page)

    def submit_answer(self) -> None:
        if self._engine is None or self._engine.current_question is None:
            raise RuntimeError("There is no current question to submit.")
        selected_label = next(
            (
                label
                for label, button in self.option_buttons.items()
                if button.isChecked()
            ),
            None,
        )
        if selected_label is None:
            self.feedback_label.setText("Select an answer before submitting.")
            return

        item = self._engine.current_question
        elapsed_seconds = self._clock() - self._question_started_at
        record = self._engine.submit_answer(
            item.question_id,
            selected_label,
            elapsed_seconds,
        )
        for button in self.option_buttons.values():
            button.setEnabled(False)
        self.submit_button.setEnabled(False)
        if record.correct:
            self.feedback_label.setText("Correct!")
        else:
            correct_label = item.data["correct_answer"]
            correct_option = item.data["options"][correct_label]
            self.feedback_label.setText(
                f"Incorrect. The correct answer is {correct_label}) {correct_option}."
            )
        if self._engine.round_result is not None:
            self.next_button.setText("See round results")
        self.next_button.show()

    def advance(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        if self._engine.round_result is not None:
            result = self._engine.round_result
            self.round_summary_title.setText(
                f"Round {self._engine.round_number} complete"
            )
            self.round_summary_label.setText(
                f"You answered {result.correct_count} of {len(result.records)} "
                f"questions correctly. Weighted score: {result.earned_points} "
                f"of {result.maximum_points} ({result.percentage}%). "
                f"Average response time: {result.average_response_time:.2f} seconds."
            )
            self.pages.setCurrentWidget(self.round_summary_page)
            return
        self._show_question()

    def continue_game(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        self._engine.continue_round()
        self._show_question()

    def finish_game(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        statistics = self._engine.final_statistics()
        self.final_summary_label.setText(
            f"Correct: {statistics.correct_count} of {statistics.total_questions} "
            f"({statistics.percentage}%). Weighted points: "
            f"{statistics.earned_points} of {statistics.maximum_points}. "
            f"Average response time: {statistics.average_response_time:.2f} seconds."
        )
        self.topic_summary_label.setText(
            "By topic: "
            + "; ".join(
                f"{TOPIC_NAMES[result.topic]}: {result.correct_count} correct, "
                f"{result.incorrect_count} incorrect"
                for result in statistics.topic_results
            )
        )
        if self._statistics_widget is not None:
            self.statistics_container.removeWidget(self._statistics_widget)
            self._statistics_widget.deleteLater()
        self._statistics_widget = StatisticsWidget(statistics, self.final_page)
        self.statistics_container.addWidget(self._statistics_widget)
        self.pages.setCurrentWidget(self.final_page)

    def restart_game(self) -> None:
        self._engine = None
        self.pages.setCurrentWidget(self.welcome_page)
