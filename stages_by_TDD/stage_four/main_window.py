"""PyQt6 interface for the Stage Four quiz."""

from __future__ import annotations

import random
import time
from collections.abc import Callable, Sequence
from functools import partial
from typing import Optional

from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QCloseEvent, QFont, QKeySequence, QResizeEvent, QShortcut, QTextDocument
from PyQt6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QGridLayout,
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
from quiz_engine import (
    QUESTIONS_PER_TOPIC,
    SESSION_QUESTION_COUNT,
    SLOW_ANSWER_SECONDS,
    QuizEngine,
    difficulty_weight,
)
from statistics_widget import (
    DIFFICULTY_COLORS,
    DIFFICULTY_NAMES,
    TOPIC_NAMES,
    StatisticsWidget,
)


APP_STYLESHEET = """
QMainWindow, QStackedWidget, QWidget#page { background-color: #0f172a; }
QLabel { color: #e2e8f0; }
QLabel#muted { color: #94a3b8; }
QProgressBar {
    background-color: #1e293b; border: 1px solid #334155; border-radius: 9px;
    text-align: center; color: #f8fafc; min-height: 18px; max-height: 18px;
}
QProgressBar::chunk { background-color: #3b82f6; border-radius: 8px; }
QPushButton {
    background-color: #334155; color: #f8fafc; border: 1px solid #475569;
    border-radius: 8px; padding: 8px 20px; font-size: 14px;
}
QPushButton:hover { background-color: #3f4f66; }
QPushButton#startButton, QPushButton#nextButton, QPushButton#restartButton {
    background-color: #2563eb; border-color: #3b82f6; font-weight: bold;
}
QPushButton#startButton:hover, QPushButton#nextButton:hover,
QPushButton#restartButton:hover { background-color: #1d4ed8; }
QFrame#topicCard { background-color: #1e293b; border: 1px solid #334155; border-radius: 10px; }
"""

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

TIMER_STYLE = "font-size: 18px; font-weight: bold; color: #e2e8f0;"
TIMER_SLOW_STYLE = "font-size: 18px; font-weight: bold; color: #fbbf24;"
CHIP_STYLE = (
    "background-color: {background}; color: #0f172a; border-radius: 11px;"
    " padding: 3px 12px; font-size: 12px; font-weight: bold;"
)
HINT_TEXT = "Press A-D to answer, Enter for the next question."


class MainWindow(QMainWindow):
    """Present questions and results while delegating rules to QuizEngine."""

    def __init__(
        self,
        questions: Sequence[Question],
        parent: Optional[QWidget] = None,
        sample_fn: Optional[Callable] = None,
        shuffle_fn: Optional[Callable] = None,
        clock: Callable[[], float] = time.monotonic,
    ):
        super().__init__(parent)
        self._questions = tuple(questions)
        self._sample_fn = random.sample if sample_fn is None else sample_fn
        self._shuffle_fn = random.shuffle if shuffle_fn is None else shuffle_fn
        self._clock = clock
        self._engine: Optional[QuizEngine] = None
        self._question_started_at = 0.0
        self._statistics_widget: Optional[StatisticsWidget] = None

        self.setWindowTitle("Stage Four Quiz")
        self.setStyleSheet(APP_STYLESHEET)
        self.resize(1100, 800)
        self.setMinimumSize(900, 700)

        central_widget = QWidget(self)
        central_widget.setObjectName("page")
        central_layout = QVBoxLayout(central_widget)
        central_layout.setContentsMargins(0, 0, 0, 0)

        self.progress_header = QWidget(central_widget)
        self.progress_header.setObjectName("page")
        progress_layout = QVBoxLayout(self.progress_header)
        progress_layout.setContentsMargins(48, 20, 48, 0)
        progress_layout.setSpacing(6)
        header_row = QHBoxLayout()
        self.progress_label = QLabel()
        self.progress_label.setObjectName("progressLabel")
        self.progress_label.setStyleSheet("font-size: 15px; font-weight: bold;")
        self.score_label = QLabel()
        self.score_label.setObjectName("scoreLabel")
        self.score_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        header_row.addWidget(self.progress_label)
        header_row.addStretch()
        header_row.addWidget(self.score_label)
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("roundProgressBar")
        self.progress_bar.setRange(0, SESSION_QUESTION_COUNT)
        self.progress_bar.setFormat("Answered %v of %m")
        progress_layout.addLayout(header_row)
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

        self._timer = QTimer(self)
        self._timer.setInterval(100)
        self._timer.timeout.connect(self._update_timer)
        self._create_shortcuts()

    @property
    def statistics_widget(self) -> Optional[StatisticsWidget]:
        return self._statistics_widget

    # ------------------------------------------------------------------ pages

    def _create_welcome_page(self) -> None:
        self.welcome_page = QWidget()
        self.welcome_page.setObjectName("page")
        layout = QVBoxLayout(self.welcome_page)
        layout.setContentsMargins(60, 30, 60, 30)
        layout.addStretch()
        title = QLabel("Software Development Quiz")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 32px; font-weight: bold; color: #f8fafc;")
        description = QLabel(
            f"{SESSION_QUESTION_COUNT} questions, {QUESTIONS_PER_TOPIC} from each of "
            f"{len(TOPIC_NAMES)} topics. Every answer is timed and adds to a weighted "
            "score; play again to see how you improve."
        )
        description.setObjectName("muted")
        description.setWordWrap(True)
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addSpacing(18)

        topics = QGridLayout()
        topics.setSpacing(10)
        for index, name in enumerate(TOPIC_NAMES.values()):
            card = QFrame()
            card.setObjectName("topicCard")
            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(14, 10, 14, 10)
            topic_label = QLabel(name)
            topic_label.setStyleSheet("font-size: 15px; font-weight: bold;")
            count_label = QLabel(f"{QUESTIONS_PER_TOPIC} questions")
            count_label.setObjectName("muted")
            card_layout.addWidget(topic_label)
            card_layout.addWidget(count_label)
            topics.addWidget(card, index // 3, index % 3)
        layout.addLayout(topics)
        layout.addSpacing(14)

        self.rules_label = QLabel(
            "Scoring: easy 1 point, medium 2, hard 3. In later rounds a question "
            f"is worth one more point if you missed it or needed {SLOW_ANSWER_SECONDS:.0f} "
            "seconds or longer.\n" + HINT_TEXT
        )
        self.rules_label.setObjectName("muted")
        self.rules_label.setWordWrap(True)
        self.rules_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.rules_label)
        layout.addSpacing(18)
        self.start_button = QPushButton("Start quiz")
        self.start_button.setObjectName("startButton")
        self.start_button.clicked.connect(self.start_game)
        layout.addWidget(self.start_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addStretch()
        self.pages.addWidget(self.welcome_page)

    def _create_quiz_page(self) -> None:
        self.quiz_page = QWidget()
        self.quiz_page.setObjectName("page")
        layout = QVBoxLayout(self.quiz_page)
        layout.setContentsMargins(64, 24, 64, 24)
        layout.setSpacing(12)
        layout.addStretch(1)

        self.meta_row = QWidget(self.quiz_page)
        self.meta_row.setMinimumWidth(720)
        self.meta_row.setMaximumWidth(820)
        self.meta_row.setFixedHeight(34)
        meta_layout = QHBoxLayout(self.meta_row)
        meta_layout.setContentsMargins(0, 0, 0, 0)
        meta_layout.setSpacing(8)
        self.topic_chip = QLabel()
        self.topic_chip.setObjectName("topicChip")
        self.difficulty_chip = QLabel()
        self.difficulty_chip.setObjectName("difficultyChip")
        self.points_chip = QLabel()
        self.points_chip.setObjectName("pointsChip")
        self.timer_label = QLabel("0.0 s")
        self.timer_label.setObjectName("timerLabel")
        self.timer_label.setStyleSheet(TIMER_STYLE)
        for chip in (self.topic_chip, self.difficulty_chip, self.points_chip):
            meta_layout.addWidget(chip)
        meta_layout.addStretch()
        meta_layout.addWidget(self.timer_label)
        layout.addWidget(self.meta_row, alignment=Qt.AlignmentFlag.AlignHCenter)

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
        self.question_label.setStyleSheet("padding: 12px; color: #f8fafc;")
        question_layout.addWidget(
            self.question_label,
            alignment=Qt.AlignmentFlag.AlignCenter,
        )
        question_layout.addStretch(1)
        layout.addWidget(
            self.question_area,
            alignment=Qt.AlignmentFlag.AlignHCenter,
        )
        layout.addSpacing(8)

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
        self.feedback_label.setStyleSheet("font-size: 14px;")
        self.feedback_label.setFixedHeight(64)
        layout.addWidget(self.feedback_label)
        layout.addStretch(1)

        controls_widget = QWidget(self.quiz_page)
        controls_widget.setFixedHeight(36)
        controls = QHBoxLayout(controls_widget)
        controls.setContentsMargins(0, 0, 0, 0)
        self.hint_label = QLabel(HINT_TEXT)
        self.hint_label.setObjectName("muted")
        controls.addWidget(self.hint_label)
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
        self.final_page.setObjectName("page")
        layout = QVBoxLayout(self.final_page)
        layout.setContentsMargins(32, 12, 32, 16)
        layout.setSpacing(6)
        self.final_title = QLabel("Statistics")
        self.final_title.setObjectName("finalTitle")
        self.final_title.setStyleSheet("font-size: 22px; font-weight: bold; color: #f8fafc;")
        layout.addWidget(self.final_title)
        self.final_summary_label = QLabel()
        self.final_summary_label.setObjectName("finalSummaryLabel")
        self.final_summary_label.setWordWrap(True)
        layout.addWidget(self.final_summary_label)
        self.insight_label = QLabel()
        self.insight_label.setObjectName("insightLabel")
        self.insight_label.setWordWrap(True)
        layout.addWidget(self.insight_label)

        self.statistics_container = QVBoxLayout()
        layout.addLayout(self.statistics_container, stretch=1)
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

    def _create_shortcuts(self) -> None:
        self._shortcuts = []
        bindings = [(label, partial(self._shortcut_answer, label)) for label in "ABCD"]
        bindings += [(key, self._shortcut_next) for key in ("Return", "Enter", "N")]
        for key, handler in bindings:
            shortcut = QShortcut(QKeySequence(key), self)
            shortcut.activated.connect(handler)
            self._shortcuts.append(shortcut)

    # ---------------------------------------------------------------- actions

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
        self._update_score_label()
        self._update_meta(item)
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
        self._update_timer()
        self._timer.start()
        self.pages.setCurrentWidget(self.quiz_page)
        self._fit_question_text()
        QTimer.singleShot(0, self._fit_question_text)

    def _update_meta(self, item) -> None:
        difficulty = item.data["difficulty"]
        weight = self._engine.current_weight
        bonus = weight - difficulty_weight(difficulty)
        self.topic_chip.setText(TOPIC_NAMES[item.data["topic"]])
        self.topic_chip.setStyleSheet(CHIP_STYLE.format(background="#a5b4fc"))
        self.difficulty_chip.setText(DIFFICULTY_NAMES[difficulty])
        self.difficulty_chip.setStyleSheet(
            CHIP_STYLE.format(background=DIFFICULTY_COLORS[difficulty].name())
        )
        self.points_chip.setText(
            f"{weight} pts" if bonus == 0 else f"{weight} pts (+{bonus} retry bonus)"
        )
        self.points_chip.setStyleSheet(CHIP_STYLE.format(background="#e2e8f0"))

    def _update_score_label(self) -> None:
        earned, attempted = self._engine.round_points
        correct = sum(record.correct for record in self._engine.current_records)
        self.score_label.setText(
            f"Points so far: {earned} of {attempted} | {correct} correct"
        )

    def _update_timer(self) -> None:
        elapsed = max(0.0, self._clock() - self._question_started_at)
        self.timer_label.setText(f"{elapsed:.1f} s")
        self.timer_label.setStyleSheet(
            TIMER_SLOW_STYLE if elapsed >= SLOW_ANSWER_SECONDS else TIMER_STYLE
        )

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
        self._timer.stop()
        self._update_timer()
        selected_button = self.option_buttons[selected_label]
        self._set_option_result(
            selected_button,
            "correct" if record.correct else "incorrect",
        )
        for button in self.option_buttons.values():
            button.setEnabled(False)
        self.progress_bar.setValue(self._engine.answered_count)
        self._update_score_label()
        self.feedback_label.setText(self._feedback_text(item, record))
        if self._engine.round_result is not None:
            self.next_button.hide()
            self.progress_bar.setValue(SESSION_QUESTION_COUNT)
            self.show_statistics()
            return
        self.next_button.show()

    @staticmethod
    def _feedback_text(item, record) -> str:
        timing = f"Answered in {record.elapsed_seconds:.1f} s."
        if record.correct:
            headline = f"Correct! +{record.weight} points."
            note = (
                " Slow answer: worth one more point next round."
                if record.elapsed_seconds >= SLOW_ANSWER_SECONDS
                else ""
            )
        else:
            correct_label = item.data["correct_answer"]
            correct_option = item.data["options"][correct_label]
            headline = f"Incorrect. The correct answer is {correct_label}) {correct_option}."
            note = " Missed: worth one more point next round."
        return f"{headline}\n{timing}{note}"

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
        if self.question_label.text():
            QTimer.singleShot(0, self._fit_question_text)

    def closeEvent(self, event: QCloseEvent) -> None:
        self._timer.stop()
        super().closeEvent(event)

    def advance(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        self._show_question()

    def _shortcut_answer(self, label: str) -> None:
        button = self.option_buttons[label]
        if self.pages.currentWidget() is self.quiz_page and button.isEnabled():
            button.click()

    def _shortcut_next(self) -> None:
        page = self.pages.currentWidget()
        if page is self.welcome_page:
            self.start_game()
        elif page is self.quiz_page and self.next_button.isVisible():
            self.advance()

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
            f"{statistics.earned_points} of {statistics.maximum_points} "
            f"({statistics.weighted_percentage}%). "
            f"Average response time: {statistics.average_response_time:.2f} seconds."
        )
        self.insight_label.setText(self._insight_text(statistics))
        latest = statistics.round_scores[-1]
        self.score_label.setText(
            f"This round: {latest.earned_points} of {latest.maximum_points} points "
            f"({latest.weighted_percent}%)"
        )
        if self._statistics_widget is not None:
            self.statistics_container.removeWidget(self._statistics_widget)
            self._statistics_widget.deleteLater()
        self._statistics_widget = StatisticsWidget(statistics, self.final_page)
        self.statistics_container.addWidget(self._statistics_widget)
        self.pages.setCurrentWidget(self.final_page)

    @staticmethod
    def _insight_text(statistics) -> str:
        strongest = statistics.strongest_topic
        weakest = statistics.weakest_topic
        if strongest.accuracy_percent == weakest.accuracy_percent:
            text = f"Every topic is at {strongest.accuracy_percent}% accuracy."
        else:
            text = (
                f"Strongest topic: {TOPIC_NAMES[strongest.topic]} "
                f"({strongest.accuracy_percent}%). Weakest topic: "
                f"{TOPIC_NAMES[weakest.topic]} ({weakest.accuracy_percent}%)."
            )
        change = statistics.accuracy_change
        if change is not None:
            text += f" Accuracy change since round 1: {change:+d} points."
        return text

    def start_next_round(self) -> None:
        if self._engine is None:
            raise RuntimeError("The quiz has not started.")
        self._engine.continue_round()
        self._show_question()
