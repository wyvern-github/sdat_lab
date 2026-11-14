"""Accessible Qt Charts dashboard for cumulative quiz statistics."""

from __future__ import annotations

from PyQt6.QtCharts import (
    QBarCategoryAxis,
    QBarSeries,
    QBarSet,
    QChart,
    QChartView,
    QPieSeries,
    QPieSlice,
    QValueAxis,
)
from PyQt6.QtCore import QMargins, Qt
from PyQt6.QtGui import QColor, QFont, QPainter
from PyQt6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

from quiz_engine import GameStatistics


TOPIC_NAMES = {
    "testing": "Testing",
    "versioning_release": "Versioning & release",
    "git_github": "Git & GitHub",
    "c_programming": "C programming",
    "software_architecture": "Software architecture",
    "programming_fundamentals": "Programming fundamentals",
}
TOPIC_CHART_NAMES = {
    "testing": "Test",
    "versioning_release": "Version",
    "git_github": "Git",
    "c_programming": "C",
    "software_architecture": "Arch.",
    "programming_fundamentals": "Prog.",
}

CORRECT_COLOR = QColor("#25855a")
INCORRECT_COLOR = QColor("#df6267")
EARNED_COLOR = QColor("#2864dc")
MAXIMUM_COLOR = QColor("#a9c1ef")


class StatisticsWidget(QWidget):
    """Show aggregate accuracy, topic results, and cumulative weighted scores."""

    def __init__(self, statistics: GameStatistics, parent: QWidget | None = None):
        super().__init__(parent)
        self.statistics = statistics
        self.setMinimumSize(720, 440)
        self.setAccessibleName("Final quiz statistics charts")

        round_labels = ", ".join(
            f"Round {result.round_number}" for result in statistics.round_scores
        )
        self.setAccessibleDescription(
            "Overall answer accuracy across all rounds; "
            "Correct and incorrect answers by topic across all rounds; "
            f"Cumulative weighted points after {round_labels}."
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        top_row = QHBoxLayout()
        top_row.setSpacing(12)
        self.accuracy_chart_view = self._create_accuracy_chart()
        self.topic_chart_view = self._create_topic_chart()
        top_row.addWidget(self.accuracy_chart_view, stretch=1)
        top_row.addWidget(self.topic_chart_view, stretch=2)
        layout.addLayout(top_row, stretch=1)

        self.cumulative_chart_view = self._create_cumulative_chart()
        layout.addWidget(self.cumulative_chart_view, stretch=1)

    def _create_accuracy_chart(self) -> QChartView:
        series = QPieSeries()
        series.setHoleSize(0.42)
        slices = (
            QPieSlice(
                f"Correct: {self.statistics.correct_count}",
                self.statistics.correct_count,
            ),
            QPieSlice(
                "Incorrect: "
                f"{self.statistics.total_questions - self.statistics.correct_count}",
                self.statistics.total_questions - self.statistics.correct_count,
            ),
        )
        for pie_slice, color in zip(slices, (CORRECT_COLOR, INCORRECT_COLOR)):
            pie_slice.setBrush(color)
            pie_slice.setLabelVisible(True)
            series.append(pie_slice)

        chart = self._new_chart("Overall answer accuracy")
        chart.addSeries(series)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        return self._chart_view(chart, "Overall answer accuracy")

    def _create_topic_chart(self) -> QChartView:
        topics = self.statistics.topic_results
        correct_set = QBarSet("Correct")
        incorrect_set = QBarSet("Incorrect")
        correct_set.setColor(CORRECT_COLOR)
        incorrect_set.setColor(INCORRECT_COLOR)
        correct_set.append([result.correct_count for result in topics])
        incorrect_set.append([result.incorrect_count for result in topics])

        series = QBarSeries()
        series.append(correct_set)
        series.append(incorrect_set)

        chart = self._new_chart("Answers by topic (all rounds)")
        chart.addSeries(series)
        topic_axis = QBarCategoryAxis()
        topic_axis.append([TOPIC_CHART_NAMES[result.topic] for result in topics])
        topic_axis.setLabelsFont(QFont("Sans Serif", 9))
        value_axis = QValueAxis()
        value_axis.setRange(
            0,
            max(
                1,
                *(
                    result.correct_count + result.incorrect_count
                    for result in topics
                ),
            ),
        )
        value_axis.setLabelFormat("%d")
        chart.addAxis(topic_axis, Qt.AlignmentFlag.AlignBottom)
        chart.addAxis(value_axis, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(topic_axis)
        series.attachAxis(value_axis)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        view = self._chart_view(chart, "Correct and incorrect answers by topic")
        view.setAccessibleDescription(
            ", ".join(TOPIC_NAMES[result.topic] for result in topics)
        )
        return view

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
        earned_set.append(earned_values)
        maximum_set.append(maximum_values)

        series = QBarSeries()
        series.append(earned_set)
        series.append(maximum_set)

        chart = self._new_chart("Cumulative weighted points")
        chart.addSeries(series)
        round_axis = QBarCategoryAxis()
        round_axis.append(labels)
        value_axis = QValueAxis()
        value_axis.setRange(0, max(1, *maximum_values))
        value_axis.setLabelFormat("%d")
        chart.addAxis(round_axis, Qt.AlignmentFlag.AlignBottom)
        chart.addAxis(value_axis, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(round_axis)
        series.attachAxis(value_axis)
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        return self._chart_view(chart, "Cumulative weighted points by round")

    @staticmethod
    def _new_chart(title: str) -> QChart:
        chart = QChart()
        chart.setTitle(title)
        chart.setBackgroundBrush(QColor("white"))
        chart.setBackgroundRoundness(10)
        chart.setMargins(QMargins(10, 8, 10, 8))
        chart.legend().setVisible(True)
        return chart

    @staticmethod
    def _chart_view(chart: QChart, accessible_name: str) -> QChartView:
        view = QChartView(chart)
        view.setRenderHint(QPainter.RenderHint.Antialiasing)
        view.setAccessibleName(accessible_name)
        view.setMinimumHeight(210)
        return view
