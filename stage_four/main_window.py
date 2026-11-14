"""PyQt6 interface for the Stage Four quiz."""

from __future__ import annotations

import random
import time
from collections.abc import Callable, Sequence

from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QFont, QResizeEvent, QTextDocument
from PyQt6.QtWidgets import (
    QButtonGroup,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QProgressBar,
    QPushButton,
    QRadioButton,
    QSizePolicy,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from question_loader import Question
from quiz_engine import SESSION_QUESTION_COUNT, QuizEngine
from statistics_widget import StatisticsWidget, TOPIC_NAMES


OPTION_BUTTON_STYLESHEET = (
    "QRadioButton {"
    " color: #ffffff;"
    " background-color: #4b5563;"
    " padding: 14px 18px;"
    " border: 1px solid #6b7280;"
    " border-radius: 8px;"
    " spacing: 12px;"
    " font-size: 16px;"
    "}"
    "QRadioButton:hover { background-color: #59636f; }"
    "QRadioButton:disabled:hover { background-color: #4b5563; }"
    "QRadioButton[answerResult=\"correct\"] {"
    " color: #ffffff;"
    " background-color: #166534;"
    " border-color: #15803d;"
    "}"
    "QRadioButton[answerResult=\"incorrect\"] {"
    " color: #ffffff;"
    " background-color: #991b1b;"
    " border-color: #b91c1c;"
    "}"
    "QRadioButton::indicator {"
    " width: 18px;"
    " height: 18px;"
    " border: 2px solid #ffffff;"
    " border-radius: 9px;"
    " background-color: transparent;"
    "}"
    "QRadioButton::indicator:checked {"
    " background-color: #ffffff;"
    " border-color: #ffffff;"
    "}"
)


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
        self.resize(1000, 760)
        self.setMinimumSize(900, 700)

        central_widget = QWidget(self)
        central_layout = QVBoxLayout(central_widget)
        central_layout.setContentsMargins(0, 0, 0, 0)

        self.progress_header = QWidget(central_widget)
        progress_layout = QVBoxLayout(self.progress_header)
        progress_layout.setContentsMargins(48, 24, 48, 0)
        self.progress_label = QLabel()
        self.progress_label.setObjectName("progressLabel")
        self.progress_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("roundProgressBar")
        self.progress_bar.setRange(0, SESSION_QUESTION_COUNT)
        self.progress_bar.setFormat("Answered %v of %m")
        progress_layout.addWidget(self.progress_label)
        progress_layout.addWidget(self.progress_bar)
        self.progress_header.hide()
        central_layout.addWidget(self.progress_header)

        self.pages = QStackedWidget(central_widget)
        central_layout.addWidget(self.pages, stretch=1)
        self.setCentralWidget(central_widget)
        self._create_welcome_page()
        self._create_quiz_page()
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
        layout.setContentsMargins(64, 32, 64, 32)
        layout.setSpacing(16)
        layout.addStretch(1)

        self.question_area = QWidget(self.quiz_page)
        self.question_area.setMinimumWidth(720)
        self.question_area.setMaximumWidth(820)
        self.question_area.setFixedHeight(180)
        question_layout = QVBoxLayout(self.question_area)
        question_layout.setContentsMargins(0, 0, 0, 0)
        question_layout.addStretch(1)

        self.question_label = QLabel()
        self.question_label.setObjectName("questionLabel")
        self.question_label.setWordWrap(True)
        self.question_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.question_label.setMinimumWidth(680)
        self.question_label.setMaximumWidth(800)
        self.question_label.setMaximumHeight(156)
        self.question_label.setSizePolicy(
            QSizePolicy.Policy.Preferred,
            QSizePolicy.Policy.Preferred,
        )
        self._base_question_font = QFont(self.question_label.font())
        self._base_question_font.setPointSize(18)
        self._base_question_font.setWeight(QFont.Weight.Bold)
        self.question_label.setFont(self._base_question_font)
        self.question_label.setStyleSheet("padding: 12px;")
        question_layout.addWidget(
            self.question_label,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        question_layout.addStretch(1)
        layout.addWidget(
            self.question_area,
            alignment=Qt.AlignmentFlag.AlignHCenter,
        )
        layout.addSpacing(12)

        self.option_group = QButtonGroup(self.quiz_page)
        self.option_buttons = {}
        options_container = QWidget(self.quiz_page)
        options_container.setMinimumWidth(720)
        options_container.setMaximumWidth(820)
        options_layout = QVBoxLayout(options_container)
        options_layout.setContentsMargins(0, 0, 0, 0)
        options_layout.setSpacing(12)
        for label in ("A", "B", "C", "D"):
            option = QRadioButton(options_container)
            option.setObjectName(f"option{label}")
            option.setMinimumHeight(56)
            option.setStyleSheet(OPTION_BUTTON_STYLESHEET)
            self.option_group.addButton(option)
            self.option_buttons[label] = option
            option.clicked.connect(
                lambda _checked=False, answer=label: self.submit_answer(answer)
            )
            options_layout.addWidget(option)
        layout.addWidget(options_container, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.feedback_label = QLabel()
        self.feedback_label.setObjectName("feedbackLabel")
        self.feedback_label.setWordWrap(True)
        self.feedback_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.feedback_label.setFixedHeight(60)
        layout.addWidget(self.feedback_label)
        layout.addStretch(1)

        controls_widget = QWidget(self.quiz_page)
        controls_widget.setFixedHeight(36)
        controls = QHBoxLayout(controls_widget)
        controls.setContentsMargins(0, 0, 0, 0)
        controls.addStretch()
        self.next_button = QPushButton("Next question")
        self.next_button.setObjectName("nextButton")
        self.next_button.setMinimumHeight(36)
        self.next_button.clicked.connect(self.advance)
        self.next_button.hide()
        controls.addWidget(self.next_button)
        layout.addWidget(controls_widget)
        self.pages.addWidget(self.quiz_page)

    def _create_final_page(self) -> None:
        self.final_page = QWidget()
        layout = QVBoxLayout(self.final_page)
        self.final_title = QLabel("Statistics")
        self.final_title.setObjectName("finalTitle")
        self.final_title.setStyleSheet("font-size: 24px; font-weight: bold;")
        layout.addWidget(self.final_title)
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
        self.restart_button.clicked.connect(self.start_next_round)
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
        self.progress_header.show()
        self._show_question()

    def _show_question(self) -> None:
        if self._engine is None or self._engine.current_question is None:
            raise RuntimeError("The quiz engine has no current question.")
        item = self._engine.current_question
        self.progress_label.setText(f"Round {self._engine.round_number}")
        self.progress_bar.setValue(self._engine.answered_count)
        self.question_label.setText(item.data["question"])
        self.question_label.setFont(self._base_question_font)
        self.option_group.setExclusive(False)
        for label, button in self.option_buttons.items():
            button.setText(f"{label}) {item.data['options'][label]}")
            button.setEnabled(True)
            button.setChecked(False)
            self._set_option_result(button, "")
        self.option_group.setExclusive(True)
        self.feedback_label.clear()
        self.next_button.hide()
        self.next_button.setText("Next question")
        self._question_started_at = self._clock()
        self.pages.setCurrentWidget(self.quiz_page)
        self._fit_question_text()
        QTimer.singleShot(0, self._fit_question_text)

    def submit_answer(self, selected_label: str) -> None:
        if self._engine is None or self._engine.current_question is None:
            raise RuntimeError("There is no current question to submit.")

        item = self._engine.current_question
        elapsed_seconds = self._clock() - self._question_started_at
        record = self._engine.submit_answer(
            item.question_id,
            selected_label,
            elapsed_seconds,
        )
        selected_button = self.option_buttons[selected_label]
        self._set_option_result(
            selected_button,
            "correct" if record.correct else "incorrect",
        )
        for button in self.option_buttons.values():
            button.setEnabled(False)
        self.progress_bar.setValue(self._engine.answered_count)
        if record.correct:
            self.feedback_label.setText("Correct!")
        else:
            correct_label = item.data["correct_answer"]
            correct_option = item.data["options"][correct_label]
            self.feedback_label.setText(
                f"Incorrect. The correct answer is {correct_label}) {correct_option}."
            )
        if self._engine.round_result is not None:
            self.next_button.hide()
            self.progress_bar.setValue(SESSION_QUESTION_COUNT)
            self.show_statistics()
            return
        self.next_button.show()

    @staticmethod
    def _set_option_result(button: QRadioButton, result: str) -> None:
        button.setProperty("answerResult", result)
        button.style().unpolish(button)
        button.style().polish(button)
        button.update()

    def _fit_question_text(self) -> None:
        if not self.question_label.text():
            return

        available_width = max(1, self.question_label.width() - 24)
        available_height = max(1, self.question_label.maximumHeight() - 24)
        font = QFont(self._base_question_font)
        for point_size in range(self._base_question_font.pointSize(), 9, -1):
            font.setPointSize(point_size)
            document = QTextDocument()
            document.setDocumentMargin(0)
            document.setDefaultFont(font)
            document.setTextWidth(available_width)
            document.setPlainText(self.question_label.text())
            if document.size().height() <= available_height:
                self.question_label.setFont(font)
                self.question_label.adjustSize()
                self.question_area.layout().activate()
                return

        font.setPointSize(10)
        self.question_label.setFont(font)
        self.question_label.adjustSize()
        self.question_area.layout().activate()

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        if hasattr(self, "question_label") and self.question_label.text():
            QTimer.singleShot(0, self._fit_question_text)

    def advance(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        self._show_question()

    def show_statistics(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        statistics = self._engine.final_statistics()
        completed_round = len(self._engine.round_results)
        self.progress_bar.setValue(SESSION_QUESTION_COUNT)
        self.progress_label.setText(f"Round {completed_round} complete")
        self.final_title.setText(f"Statistics after Round {completed_round}")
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

    def start_next_round(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        self._engine.continue_round()
        self._show_question()
