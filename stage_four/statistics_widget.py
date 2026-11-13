"""Accessible Qt charts for final quiz statistics."""

from __future__ import annotations

from PyQt6.QtCore import QRectF, Qt
from PyQt6.QtGui import QColor, QPainter, QPen
from PyQt6.QtWidgets import QWidget

from question_loader import SUPPORTED_TOPICS
from quiz_engine import GameStatistics


TOPIC_NAMES = {
    "testing": "Testing",
    "versioning_release": "Versioning & release",
    "git_github": "Git & GitHub",
    "c_programming": "C programming",
    "software_architecture": "Software architecture",
    "programming_fundamentals": "Programming fundamentals",
}


class StatisticsWidget(QWidget):
    """Draw topic accuracy and weighted score-by-round bar charts."""

    def __init__(self, statistics: GameStatistics, parent: QWidget | None = None):
        super().__init__(parent)
        self.statistics = statistics
        self.setMinimumSize(720, 560)
        self.setAccessibleName("Final quiz statistics charts")
        topic_labels = ", ".join(
            TOPIC_NAMES[result.topic] for result in statistics.topic_results
        )
        round_labels = ", ".join(
            f"Round {result.round_number}" for result in statistics.round_scores
        )
        self.setAccessibleDescription(
            "Correct and incorrect answers by topic: "
            f"{topic_labels}. Weighted points by round: {round_labels}."
        )

    def paintEvent(self, _event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QPen(QColor("#263238")))

        margin = 28.0
        chart_width = max(1.0, self.width() - 2 * margin)
        chart_height = max(1.0, (self.height() - 3 * margin) / 2)
        self._draw_topic_chart(
            painter,
            QRectF(margin, margin, chart_width, chart_height),
        )
        self._draw_round_chart(
            painter,
            QRectF(
                margin,
                2 * margin + chart_height,
                chart_width,
                chart_height,
            ),
        )
        painter.end()

    def _draw_topic_chart(self, painter: QPainter, bounds: QRectF) -> None:
        painter.save()
        painter.setPen(QPen(QColor("#263238")))
        painter.drawText(
            QRectF(bounds.left(), bounds.top(), bounds.width(), 28),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            "Correct and incorrect answers by topic",
        )

        legend_y = bounds.top() + 38
        self._draw_legend_item(painter, bounds.left(), legend_y, QColor("#2e7d32"), "Correct")
        self._draw_legend_item(
            painter, bounds.left() + 110, legend_y, QColor("#c62828"), "Incorrect"
        )

        plot_top = legend_y + 34
        plot_bottom = bounds.bottom() - 34
        plot_height = max(1.0, plot_bottom - plot_top)
        group_width = bounds.width() / len(SUPPORTED_TOPICS)
        maximum = max(
            1,
            *(
                max(result.correct_count, result.incorrect_count)
                for result in self.statistics.topic_results
            ),
        )
        bar_width = min(24.0, group_width * 0.26)
        for index, result in enumerate(self.statistics.topic_results):
            center = bounds.left() + group_width * (index + 0.5)
            for offset, value, color in (
                (-bar_width / 2, result.correct_count, QColor("#2e7d32")),
                (bar_width / 2, result.incorrect_count, QColor("#c62828")),
            ):
                height = plot_height * value / maximum
                bar = QRectF(
                    center + offset,
                    plot_bottom - height,
                    bar_width,
                    height,
                )
                painter.fillRect(bar, color)
                painter.setPen(QPen(QColor("#263238")))
                painter.drawText(
                    QRectF(bar.left() - 4, bar.top() - 18, bar.width() + 8, 16),
                    Qt.AlignmentFlag.AlignCenter,
                    str(value),
                )
            painter.drawText(
                QRectF(
                    bounds.left() + group_width * index,
                    plot_bottom + 5,
                    group_width,
                    30,
                ),
                Qt.AlignmentFlag.AlignHCenter
                | Qt.AlignmentFlag.AlignTop
                | Qt.TextFlag.TextWordWrap,
                TOPIC_NAMES[result.topic],
            )
        painter.restore()

    def _draw_round_chart(self, painter: QPainter, bounds: QRectF) -> None:
        painter.save()
        painter.setPen(QPen(QColor("#263238")))
        painter.drawText(
            QRectF(bounds.left(), bounds.top(), bounds.width(), 28),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            "Weighted points by round",
        )
        legend_y = bounds.top() + 38
        self._draw_legend_item(
            painter, bounds.left(), legend_y, QColor("#1565c0"), "Earned"
        )
        self._draw_legend_item(
            painter, bounds.left() + 100, legend_y, QColor("#90caf9"), "Maximum"
        )

        plot_top = legend_y + 34
        plot_bottom = bounds.bottom() - 28
        plot_height = max(1.0, plot_bottom - plot_top)
        scores = self.statistics.round_scores
        if not scores:
            painter.restore()
            return
        group_width = bounds.width() / len(scores)
        maximum = max(1, *(score.maximum_points for score in scores))
        bar_width = min(38.0, group_width * 0.3)
        for index, score in enumerate(scores):
            center = bounds.left() + group_width * (index + 0.5)
            for offset, value, color in (
                (-bar_width / 2, score.earned_points, QColor("#1565c0")),
                (bar_width / 2, score.maximum_points, QColor("#90caf9")),
            ):
                height = plot_height * value / maximum
                bar = QRectF(
                    center + offset,
                    plot_bottom - height,
                    bar_width,
                    height,
                )
                painter.fillRect(bar, color)
                painter.setPen(QPen(QColor("#263238")))
                painter.drawText(
                    QRectF(bar.left() - 5, bar.top() - 18, bar.width() + 10, 16),
                    Qt.AlignmentFlag.AlignCenter,
                    str(value),
                )
            painter.drawText(
                QRectF(
                    bounds.left() + group_width * index,
                    plot_bottom + 5,
                    group_width,
                    22,
                ),
                Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop,
                f"Round {score.round_number}",
            )
        painter.restore()

    @staticmethod
    def _draw_legend_item(
        painter: QPainter,
        x: float,
        y: float,
        color: QColor,
        label: str,
    ) -> None:
        painter.fillRect(QRectF(x, y + 3, 12, 12), color)
        painter.setPen(QPen(QColor("#263238")))
        painter.drawText(
            QRectF(x + 18, y, 92, 18),
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            label,
        )
