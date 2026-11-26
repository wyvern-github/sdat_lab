"""Dark-themed Qt Charts dashboard for cumulative quiz statistics."""

from __future__ import annotations

from typing import Optional, Sequence

from PyQt6.QtCharts import (
    QAbstractBarSeries,
    QBarCategoryAxis,
    QBarSeries,
    QBarSet,
    QChart,
    QChartView,
    QHorizontalBarSeries,
    QLineSeries,
    QPieSeries,
    QPieSlice,
    QScatterSeries,
    QStackedBarSeries,
    QValueAxis,
)
from PyQt6.QtCore import QMargins, Qt
from PyQt6.QtGui import QBrush, QColor, QFont, QPainter, QPen
from PyQt6.QtWidgets import (
    QAbstractItemView,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QScrollArea,
    QSizePolicy,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from quiz_engine import SLOW_ANSWER_SECONDS, GameStatistics


TOPIC_NAMES = {
    "testing": "Testing",
    "versioning_release": "Versioning & release",
    "git_github": "Git & GitHub",
    "c_programming": "C programming",
    "software_architecture": "Software architecture",
    "programming_fundamentals": "Programming fundamentals",
}
TOPIC_CHART_NAMES = {
    "testing": "Testing",
    "versioning_release": "Versioning",
    "git_github": "Git & GitHub",
    "c_programming": "C language",
    "software_architecture": "Architecture",
    "programming_fundamentals": "Fundamentals",
}
DIFFICULTY_NAMES = {"easy": "Easy", "medium": "Medium", "hard": "Hard"}

CARD_COLOR = QColor("#1e293b")
GRID_COLOR = QColor("#334155")
TEXT_COLOR = QColor("#e2e8f0")
MUTED_COLOR = QColor("#94a3b8")
CORRECT_COLOR = QColor("#34d399")
INCORRECT_COLOR = QColor("#f87171")
EARNED_COLOR = QColor("#60a5fa")
MAXIMUM_COLOR = QColor("#475569")
WARNING_COLOR = QColor("#fbbf24")
ACCENT_COLOR = QColor("#818cf8")
DIFFICULTY_COLORS = {
    "easy": QColor("#34d399"),
    "medium": QColor("#fbbf24"),
    "hard": QColor("#f87171"),
}

STATISTICS_STYLESHEET = """
QFrame#kpiCard { background: #1e293b; border: 1px solid #334155; border-radius: 10px; }
QLabel#kpiValue { color: #f8fafc; font-size: 20px; font-weight: bold; }
QLabel#kpiCaption { color: #94a3b8; font-size: 11px; }
QLabel#kpiTitle { color: #94a3b8; font-size: 11px; font-weight: bold; }
QWidget#tabContent { background: #0f172a; }
QScrollArea { background: #0f172a; border: none; }
QChartView { background: #0f172a; border: none; }
QTabWidget::pane { border: 1px solid #334155; border-radius: 8px; background: #0f172a; top: -1px; }
QTabBar::tab { background: #1e293b; color: #cbd5e1; padding: 7px 16px; margin-right: 3px;
    border-top-left-radius: 8px; border-top-right-radius: 8px; }
QTabBar::tab:selected { background: #3b82f6; color: #ffffff; font-weight: bold; }
QTabBar::tab:hover:!selected { background: #334155; }
QTableWidget { background: #1e293b; color: #e2e8f0; gridline-color: #334155;
    border: 1px solid #334155; border-radius: 6px; alternate-background-color: #243247; }
QHeaderView::section { background: #334155; color: #f1f5f9; padding: 5px; border: none; font-weight: bold; }
QLabel#emptyNote { color: #94a3b8; font-size: 14px; }
"""


def _percent_text(value: int) -> str:
    return f"{value}%"


def _seconds_text(value: float) -> str:
    return f"{value:.1f} s"


class StatisticsWidget(QWidget):
    """Show accuracy, topic, difficulty, timing, round, and review statistics."""

    def __init__(self, statistics: GameStatistics, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.statistics = statistics
        self.setObjectName("statisticsWidget")
        self.setMinimumSize(720, 260)
        self.setStyleSheet(STATISTICS_STYLESHEET)
        self.setAccessibleName("Final quiz statistics charts")

        round_labels = ", ".join(
            f"Round {result.round_number}" for result in statistics.round_scores
        )
        self.setAccessibleDescription(
            "Overall answer accuracy across all rounds; "
            "Correct and incorrect answers by topic across all rounds; "
            "Accuracy by difficulty; Response times by question, topic, and difficulty; "
            f"Cumulative weighted points after {round_labels}."
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        self.kpi_labels: dict[str, QLabel] = {}
        layout.addLayout(self._create_kpi_row())

        self.tabs = QTabWidget(self)
        self.tabs.setObjectName("statisticsTabs")
        self.tabs.addTab(self._create_overview_tab(), "Overview")
        self.tabs.addTab(self._create_topics_tab(), "Topics")
        self.tabs.addTab(self._create_timing_tab(), "Timing")
        self.tabs.addTab(self._create_rounds_tab(), "Rounds")
        self.tabs.addTab(self._create_review_tab(), "Review")
        layout.addWidget(self.tabs, stretch=1)

    # ------------------------------------------------------------------ KPIs

    def _create_kpi_row(self) -> QHBoxLayout:
        stats = self.statistics
        change = stats.accuracy_change
        rounds_caption = (
            "first round"
            if change is None
            else f"{change:+d} pts vs round 1"
        )
        cards = (
            (
                "accuracy",
                "ACCURACY",
                _percent_text(stats.percentage),
                f"{stats.correct_count} of {stats.total_questions} correct",
            ),
            (
                "weighted",
                "WEIGHTED SCORE",
                _percent_text(stats.weighted_percentage),
                f"{stats.earned_points} of {stats.maximum_points} points",
            ),
            (
                "average_time",
                "AVG RESPONSE",
                _seconds_text(stats.average_response_time),
                f"median {_seconds_text(stats.median_response_time)}",
            ),
            (
                "range",
                "FAST / SLOW",
                f"{stats.fastest_seconds:.1f} / {stats.slowest_seconds:.1f} s",
                "single answers",
            ),
            (
                "streak",
                "BEST STREAK",
                str(stats.best_streak),
                "correct in a row",
            ),
            (
                "rounds",
                "ROUNDS",
                str(len(stats.round_scores)),
                rounds_caption,
            ),
        )
        row = QHBoxLayout()
        row.setSpacing(8)
        for key, title, value, caption in cards:
            card = QFrame(self)
            card.setObjectName("kpiCard")
            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(10, 6, 10, 6)
            card_layout.setSpacing(0)
            title_label = QLabel(title, card)
            title_label.setObjectName("kpiTitle")
            value_label = QLabel(value, card)
            value_label.setObjectName("kpiValue")
            caption_label = QLabel(caption, card)
            caption_label.setObjectName("kpiCaption")
            for label in (title_label, value_label, caption_label):
                label.setMinimumWidth(1)
                label.setSizePolicy(
                    QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred
                )
                card_layout.addWidget(label)
            card.setMinimumWidth(100)
            card.setAccessibleName(f"{title.title()}: {value}, {caption}")
            self.kpi_labels[key] = value_label
            row.addWidget(card, stretch=1)
        return row

    # ------------------------------------------------------------------ tabs

    def _create_overview_tab(self) -> QWidget:
        tab, grid = self._new_tab()
        self.accuracy_chart_view = self._create_accuracy_chart()
        self.difficulty_chart_view = self._create_difficulty_accuracy_chart()
        self.topic_accuracy_chart_view = self._create_topic_accuracy_chart()
        grid.addWidget(self.accuracy_chart_view, 0, 0)
        grid.addWidget(self.difficulty_chart_view, 0, 1)
        grid.addWidget(self.topic_accuracy_chart_view, 1, 0, 1, 2)
        return tab

    def _create_topics_tab(self) -> QWidget:
        tab, grid = self._new_tab()
        self.topic_chart_view = self._create_topic_chart()
        grid.addWidget(self.topic_chart_view, 0, 0)
        self.topic_table = self._create_table(
            ("Topic", "Correct", "Incorrect", "Accuracy", "Avg time"),
            [
                (
                    TOPIC_NAMES[result.topic],
                    str(result.correct_count),
                    str(result.incorrect_count),
                    _percent_text(result.accuracy_percent),
                    _seconds_text(result.average_response_time),
                )
                for result in self.statistics.topic_results
            ],
            "Per-topic results",
        )
        grid.addWidget(self.topic_table, 1, 0)
        grid.setRowStretch(0, 3)
        grid.setRowStretch(1, 2)
        return tab

    def _create_timing_tab(self) -> QWidget:
        tab, grid = self._new_tab()
        self.question_time_chart_view = self._create_question_time_chart()
        self.topic_time_chart_view = self._create_topic_time_chart()
        self.difficulty_time_chart_view = self._create_difficulty_time_chart()
        grid.addWidget(self.question_time_chart_view, 0, 0, 1, 2)
        grid.addWidget(self.topic_time_chart_view, 1, 0)
        grid.addWidget(self.difficulty_time_chart_view, 1, 1)
        grid.setColumnStretch(0, 3)
        grid.setColumnStretch(1, 2)
        return tab

    def _create_rounds_tab(self) -> QWidget:
        tab, grid = self._new_tab()
        self.trend_chart_view = self._create_trend_chart()
        self.cumulative_chart_view = self._create_cumulative_chart()
        grid.addWidget(self.trend_chart_view, 0, 0)
        grid.addWidget(self.cumulative_chart_view, 0, 1)
        self.round_table = self._create_table(
            ("Round", "Correct", "Accuracy", "Points", "Weighted", "Avg time"),
            [
                (
                    f"Round {result.round_number}",
                    f"{result.correct_count} of {result.question_count}",
                    _percent_text(result.accuracy_percent),
                    f"{result.earned_points} of {result.maximum_points}",
                    _percent_text(result.weighted_percent),
                    _seconds_text(result.average_response_time),
                )
                for result in self.statistics.round_scores
            ],
            "Results per round",
        )
        grid.addWidget(self.round_table, 1, 0, 1, 2)
        grid.setRowStretch(0, 3)
        grid.setRowStretch(1, 2)
        return tab

    def _create_review_tab(self) -> QWidget:
        tab, grid = self._new_tab()
        missed = self.statistics.missed_questions
        self.review_note = QLabel(self)
        self.review_note.setObjectName("emptyNote")
        self.review_note.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.review_table = self._create_table(
            ("Missed question", "Topic", "Level", "Missed", "Correct answer"),
            [
                (
                    item.question,
                    TOPIC_NAMES[item.topic],
                    DIFFICULTY_NAMES[item.difficulty],
                    f"{item.miss_count} of {item.attempt_count}",
                    f"{item.correct_answer}) {item.correct_text}",
                )
                for item in missed
            ],
            "Questions answered incorrectly at least once",
            wide_first=True,
        )
        self.review_note.setText(
            "Review list: questions you missed in any round."
            if missed
            else "No missed questions so far - every answer was correct."
        )
        self.slow_table = self._create_table(
            ("Slowest question (average)", "Topic", "Level", "Avg time", "Answers"),
            [
                (
                    item.question,
                    TOPIC_NAMES[item.topic],
                    DIFFICULTY_NAMES[item.difficulty],
                    _seconds_text(item.average_seconds),
                    str(item.attempt_count),
                )
                for item in self.statistics.slowest_questions
            ],
            "Slowest questions",
            wide_first=True,
        )
        grid.addWidget(self.review_note, 0, 0)
        grid.addWidget(self.review_table, 1, 0)
        grid.addWidget(self.slow_table, 2, 0)
        grid.setRowStretch(1, 3)
        grid.setRowStretch(2, 2)
        return tab

    @staticmethod
    def _new_tab() -> tuple[QWidget, QGridLayout]:
        """Return a scrollable tab page so small windows never clip content."""
        content = QWidget()
        content.setObjectName("tabContent")
        grid = QGridLayout(content)
        grid.setContentsMargins(8, 8, 8, 8)
        grid.setSpacing(8)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setWidget(content)
        return scroll, grid

    @staticmethod
    def _create_table(
        headers: Sequence[str],
        rows: Sequence[Sequence[str]],
        accessible_name: str,
        wide_first: bool = False,
    ) -> QTableWidget:
        table = QTableWidget(len(rows), len(headers))
        table.setHorizontalHeaderLabels(list(headers))
        table.setAccessibleName(accessible_name)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        table.setAlternatingRowColors(True)
        table.verticalHeader().setVisible(False)
        table.setMinimumHeight(90)
        header = table.horizontalHeader()
        for column in range(len(headers)):
            stretch = not wide_first or column in (0, len(headers) - 1)
            header.setSectionResizeMode(
                column,
                QHeaderView.ResizeMode.Stretch
                if stretch
                else QHeaderView.ResizeMode.ResizeToContents,
            )
        for row_index, row in enumerate(rows):
            for column, text in enumerate(row):
                item = QTableWidgetItem(text)
                item.setToolTip(text)
                if column > 0 and not (wide_first and column == len(row) - 1):
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                table.setItem(row_index, column, item)
        return table

    # ---------------------------------------------------------------- charts

    def _create_accuracy_chart(self) -> QChartView:
        stats = self.statistics
        incorrect = stats.total_questions - stats.correct_count
        series = QPieSeries()
        series.setHoleSize(0.5)
        for label, count, color in (
            (f"Correct: {stats.correct_count}", stats.correct_count, CORRECT_COLOR),
            (f"Incorrect: {incorrect}", incorrect, INCORRECT_COLOR),
        ):
            pie_slice = QPieSlice(label, count)
            pie_slice.setBrush(color)
            pie_slice.setBorderColor(CARD_COLOR)
            pie_slice.setLabelVisible(True)
            pie_slice.setLabelColor(TEXT_COLOR)
            series.append(pie_slice)

        chart = self._new_chart(f"Overall accuracy: {_percent_text(stats.percentage)}")
        chart.addSeries(series)
        return self._chart_view(chart, "Overall answer accuracy")

    def _create_difficulty_accuracy_chart(self) -> QChartView:
        results = self.statistics.difficulty_results
        bar_set = QBarSet("Accuracy (%)")
        bar_set.setColor(EARNED_COLOR)
        bar_set.setLabelColor(TEXT_COLOR)
        bar_set.append([float(result.accuracy_percent) for result in results])
        series = QBarSeries()
        series.append(bar_set)
        self._label_bars(series, "@value%")

        chart = self._new_chart("Accuracy by difficulty")
        chart.addSeries(series)
        self._attach_category_axes(
            chart,
            series,
            [DIFFICULTY_NAMES[result.difficulty] for result in results],
            100.0,
            "%d%%",
        )
        chart.legend().setVisible(False)
        return self._chart_view(chart, "Accuracy by difficulty")

    def _create_topic_accuracy_chart(self) -> QChartView:
        # Horizontal bars are drawn bottom-up, so reverse to list the first topic on top.
        results = tuple(reversed(self.statistics.topic_results))
        bar_set = QBarSet("Accuracy (%)")
        bar_set.setColor(ACCENT_COLOR)
        bar_set.setLabelColor(TEXT_COLOR)
        bar_set.append([float(result.accuracy_percent) for result in results])
        series = QHorizontalBarSeries()
        series.append(bar_set)
        self._label_bars(series, "@value%")

        chart = self._new_chart("Accuracy by topic")
        chart.addSeries(series)
        self._attach_category_axes(
            chart,
            series,
            [TOPIC_NAMES[result.topic] for result in results],
            100.0,
            "%d%%",
            horizontal=True,
        )
        chart.legend().setVisible(False)
        return self._chart_view(chart, "Accuracy by topic")

    def _create_topic_chart(self) -> QChartView:
        topics = self.statistics.topic_results
        correct_set = QBarSet("Correct")
        incorrect_set = QBarSet("Incorrect")
        correct_set.setColor(CORRECT_COLOR)
        incorrect_set.setColor(INCORRECT_COLOR)
        for bar_set in (correct_set, incorrect_set):
            bar_set.setLabelColor(QColor("#0f172a"))
        correct_set.append([result.correct_count for result in topics])
        incorrect_set.append([result.incorrect_count for result in topics])

        series = QStackedBarSeries()
        series.append(correct_set)
        series.append(incorrect_set)
        self._label_bars(series, "@value", QAbstractBarSeries.LabelsPosition.LabelsCenter)

        chart = self._new_chart("Answers by topic (all rounds)")
        chart.addSeries(series)
        self._attach_category_axes(
            chart,
            series,
            [TOPIC_CHART_NAMES[result.topic] for result in topics],
            float(max(1, *(result.total for result in topics))),
            "%d",
        )
        view = self._chart_view(chart, "Correct and incorrect answers by topic")
        view.setAccessibleDescription(
            ", ".join(TOPIC_NAMES[result.topic] for result in topics)
        )
        return view

    def _create_topic_time_chart(self) -> QChartView:
        results = tuple(reversed(self.statistics.topic_results))
        bar_set = QBarSet("Average time (s)")
        bar_set.setColor(WARNING_COLOR)
        bar_set.setLabelColor(TEXT_COLOR)
        bar_set.append([round(result.average_response_time, 2) for result in results])
        series = QHorizontalBarSeries()
        series.append(bar_set)
        self._label_bars(series, "@value s")

        chart = self._new_chart("Average response time by topic")
        chart.addSeries(series)
        self._attach_category_axes(
            chart,
            series,
            [TOPIC_CHART_NAMES[result.topic] for result in results],
            max(SLOW_ANSWER_SECONDS, max(r.average_response_time for r in results) * 1.15),
            "%d",
            horizontal=True,
        )
        chart.legend().setVisible(False)
        return self._chart_view(chart, "Average response time by topic")

    def _create_difficulty_time_chart(self) -> QChartView:
        results = self.statistics.difficulty_results
        bar_set = QBarSet("Average time (s)")
        bar_set.setColor(WARNING_COLOR)
        bar_set.setLabelColor(TEXT_COLOR)
        bar_set.append([round(result.average_response_time, 2) for result in results])
        series = QBarSeries()
        series.append(bar_set)
        self._label_bars(series, "@value s")

        chart = self._new_chart("Average response time by difficulty")
        chart.addSeries(series)
        self._attach_category_axes(
            chart,
            series,
            [DIFFICULTY_NAMES[result.difficulty] for result in results],
            max(SLOW_ANSWER_SECONDS, max(r.average_response_time for r in results) * 1.15),
            "%d",
        )
        chart.legend().setVisible(False)
        return self._chart_view(chart, "Average response time by difficulty")

    def _create_question_time_chart(self) -> QChartView:
        answers = self.statistics.latest_round_answers
        count = len(answers)
        slowest = max(answer.elapsed_seconds for answer in answers)
        average = sum(answer.elapsed_seconds for answer in answers) / count

        timeline = QLineSeries()
        timeline.setName("Response time")
        timeline.setPen(QPen(MUTED_COLOR, 1.5))
        correct_points = QScatterSeries()
        correct_points.setName("Correct")
        incorrect_points = QScatterSeries()
        incorrect_points.setName("Incorrect")
        for points, color in (
            (correct_points, CORRECT_COLOR),
            (incorrect_points, INCORRECT_COLOR),
        ):
            points.setColor(color)
            points.setBorderColor(CARD_COLOR)
            points.setMarkerSize(10.0)
        for answer in answers:
            timeline.append(float(answer.number), answer.elapsed_seconds)
            target = correct_points if answer.correct else incorrect_points
            target.append(float(answer.number), answer.elapsed_seconds)

        x_min, x_max = 0.5, count + 0.5
        threshold = QLineSeries()
        threshold.setName(f"Slow answer ({SLOW_ANSWER_SECONDS:.0f} s)")
        threshold.setPen(QPen(WARNING_COLOR, 1.5, Qt.PenStyle.DashLine))
        average_line = QLineSeries()
        average_line.setName(f"Average ({average:.1f} s)")
        average_line.setPen(QPen(EARNED_COLOR, 1.5, Qt.PenStyle.DotLine))
        for line, value in ((threshold, SLOW_ANSWER_SECONDS), (average_line, average)):
            line.append(x_min, value)
            line.append(x_max, value)

        chart = self._new_chart(
            f"Response time per question number (round {self.statistics.round_scores[-1].round_number})"
        )
        x_axis = QValueAxis()
        x_axis.setRange(x_min, x_max)
        x_axis.setLabelFormat("%d")
        x_axis.setTickType(QValueAxis.TickType.TicksDynamic)
        x_axis.setTickAnchor(1.0)
        x_axis.setTickInterval(1.0 if count <= 12 else 2.0)
        y_axis = QValueAxis()
        y_axis.setRange(0.0, max(SLOW_ANSWER_SECONDS + 2.0, slowest * 1.1))
        y_axis.applyNiceNumbers()
        y_axis.setLabelFormat("%d s")
        for axis, orientation in (
            (x_axis, Qt.AlignmentFlag.AlignBottom),
            (y_axis, Qt.AlignmentFlag.AlignLeft),
        ):
            self._style_axis(axis)
            chart.addAxis(axis, orientation)
        for series in (timeline, threshold, average_line, correct_points, incorrect_points):
            chart.addSeries(series)
            series.attachAxis(x_axis)
            series.attachAxis(y_axis)
        # Hide the redundant marker of the connecting line.
        chart.legend().markers(timeline)[0].setVisible(False)
        return self._chart_view(chart, "Response time per question")

    def _create_trend_chart(self) -> QChartView:
        rounds = self.statistics.round_scores
        accuracy = QLineSeries()
        accuracy.setName("Accuracy (%)")
        weighted = QLineSeries()
        weighted.setName("Weighted score (%)")
        for series, color, values in (
            (accuracy, CORRECT_COLOR, [r.accuracy_percent for r in rounds]),
            (weighted, EARNED_COLOR, [r.weighted_percent for r in rounds]),
        ):
            series.setPen(QPen(color, 2.5))
            series.setPointsVisible(True)
            series.setPointLabelsVisible(series is accuracy)
            series.setPointLabelsFormat("@yPoint%")
            series.setPointLabelsColor(TEXT_COLOR)
            series.setPointLabelsClipping(False)
            for result, value in zip(rounds, values):
                series.append(float(result.round_number), float(value))

        chart = self._new_chart("Accuracy and weighted score per round")
        x_axis = QValueAxis()
        x_axis.setRange(0.5, float(len(rounds)) + 0.5)
        x_axis.setLabelFormat("%d")
        x_axis.setTickType(QValueAxis.TickType.TicksDynamic)
        x_axis.setTickAnchor(1.0)
        x_axis.setTickInterval(1.0)
        x_axis.setTitleText("Round")
        y_axis = QValueAxis()
        y_axis.setRange(0.0, 100.0)
        y_axis.setLabelFormat("%d%%")
        for axis, orientation in (
            (x_axis, Qt.AlignmentFlag.AlignBottom),
            (y_axis, Qt.AlignmentFlag.AlignLeft),
        ):
            self._style_axis(axis)
            chart.addAxis(axis, orientation)
        for series in (accuracy, weighted):
            chart.addSeries(series)
            series.attachAxis(x_axis)
            series.attachAxis(y_axis)
        return self._chart_view(chart, "Accuracy and weighted score per round")

    def _create_cumulative_chart(self) -> QChartView:
        round_scores = self.statistics.round_scores
        labels = []
        earned_values = []
        maximum_values = []
        earned_total = 0
        maximum_total = 0
        for result in round_scores:
            earned_total += result.earned_points
            maximum_total += result.maximum_points
            labels.append(f"After round {result.round_number}")
            earned_values.append(earned_total)
            maximum_values.append(maximum_total)

        earned_set = QBarSet("Earned")
        maximum_set = QBarSet("Possible")
        earned_set.setColor(EARNED_COLOR)
        maximum_set.setColor(MAXIMUM_COLOR)
        for bar_set in (earned_set, maximum_set):
            bar_set.setLabelColor(TEXT_COLOR)
        earned_set.append(earned_values)
        maximum_set.append(maximum_values)

        series = QBarSeries()
        series.append(earned_set)
        series.append(maximum_set)
        self._label_bars(series, "@value")

        chart = self._new_chart("Cumulative weighted points")
        chart.addSeries(series)
        self._attach_category_axes(chart, series, labels, float(max(1, *maximum_values)), "%d")
        return self._chart_view(chart, "Cumulative weighted points by round")

    # --------------------------------------------------------------- helpers

    @staticmethod
    def _label_bars(
        series: QAbstractBarSeries,
        label_format: str,
        position: QAbstractBarSeries.LabelsPosition = QAbstractBarSeries.LabelsPosition.LabelsOutsideEnd,
    ) -> None:
        series.setLabelsVisible(True)
        series.setLabelsFormat(label_format)
        series.setLabelsPosition(position)
        series.setBarWidth(0.7)

    @classmethod
    def _attach_category_axes(
        cls,
        chart: QChart,
        series: QAbstractBarSeries,
        categories: Sequence[str],
        value_maximum: float,
        value_format: str,
        horizontal: bool = False,
    ) -> None:
        category_axis = QBarCategoryAxis()
        category_axis.append(list(categories))
        value_axis = QValueAxis()
        value_axis.setRange(0.0, value_maximum)
        value_axis.applyNiceNumbers()
        value_axis.setLabelFormat(value_format)
        category_alignment = (
            Qt.AlignmentFlag.AlignLeft if horizontal else Qt.AlignmentFlag.AlignBottom
        )
        value_alignment = (
            Qt.AlignmentFlag.AlignBottom if horizontal else Qt.AlignmentFlag.AlignLeft
        )
        for axis, alignment in (
            (category_axis, category_alignment),
            (value_axis, value_alignment),
        ):
            cls._style_axis(axis)
            chart.addAxis(axis, alignment)
            series.attachAxis(axis)

    @staticmethod
    def _style_axis(axis) -> None:
        font = QFont()
        font.setPointSize(9)
        axis.setLabelsFont(font)
        axis.setLabelsColor(TEXT_COLOR)
        axis.setGridLineColor(GRID_COLOR)
        axis.setLinePenColor(GRID_COLOR)
        axis.setTitleBrush(QBrush(MUTED_COLOR))

    @staticmethod
    def _new_chart(title: str) -> QChart:
        chart = QChart()
        chart.setTitle(title)
        chart.setTitleBrush(QBrush(TEXT_COLOR))
        title_font = QFont()
        title_font.setPointSize(11)
        title_font.setBold(True)
        chart.setTitleFont(title_font)
        chart.setBackgroundBrush(QBrush(CARD_COLOR))
        chart.setBackgroundPen(QPen(GRID_COLOR))
        chart.setBackgroundRoundness(10)
        chart.setMargins(QMargins(8, 4, 8, 4))
        legend = chart.legend()
        legend.setVisible(True)
        legend.setLabelColor(TEXT_COLOR)
        legend.setAlignment(Qt.AlignmentFlag.AlignBottom)
        return chart

    @staticmethod
    def _chart_view(chart: QChart, accessible_name: str) -> QChartView:
        view = QChartView(chart)
        view.setRenderHint(QPainter.RenderHint.Antialiasing)
        view.setAccessibleName(accessible_name)
        view.setMinimumHeight(220)
        view.setFrameShape(QFrame.Shape.NoFrame)
        view.setBackgroundBrush(QBrush(QColor("#0f172a")))
        return view
