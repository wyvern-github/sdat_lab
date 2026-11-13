import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtGui import QImage, QPainter
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication

import main as app_entrypoint
from main_window import MainWindow
from question_loader import load_questions


QUESTION_FILE = Path(__file__).resolve().parents[2] / "quiz_questions.json"


class FakeClock:
    def __init__(self):
        self.value = 0.0

    def __call__(self):
        return self.value

    def advance(self, seconds):
        self.value += seconds


def first(items, count):
    return list(items[:count])


def no_shuffle(_items):
    return None


def get_app():
    return QApplication.instance() or QApplication([])


def click_option(button):
    QTest.mouseClick(
        button,
        Qt.MouseButton.LeftButton,
        pos=QPoint(10, button.height() // 2),
    )


def test_gui_requires_an_answer_and_prevents_duplicate_submission():
    app = get_app()
    clock = FakeClock()
    window = MainWindow(
        load_questions(QUESTION_FILE),
        sample_fn=first,
        shuffle_fn=no_shuffle,
        clock=clock,
    )
    window.show()
    app.processEvents()
    QTest.mouseClick(window.start_button, Qt.MouseButton.LeftButton)

    QTest.mouseClick(window.submit_button, Qt.MouseButton.LeftButton)
    assert window.feedback_label.text() == "Select an answer before submitting."
    assert window._engine.answered_count == 0

    item = window._engine.current_question
    click_option(window.option_buttons[item.data["correct_answer"]])
    clock.advance(1.0)
    QTest.mouseClick(window.submit_button, Qt.MouseButton.LeftButton)

    assert window._engine.answered_count == 1
    assert not window.submit_button.isEnabled()
    assert window.feedback_label.text() == "Correct!"
    window.close()


def test_gui_completes_two_rounds_and_renders_final_statistics():
    app = get_app()
    clock = FakeClock()
    window = MainWindow(
        load_questions(QUESTION_FILE),
        sample_fn=first,
        shuffle_fn=no_shuffle,
        clock=clock,
    )
    window.show()
    app.processEvents()
    QTest.mouseClick(window.start_button, Qt.MouseButton.LeftButton)

    first_round_count = len(window._engine.current_questions)
    for index in range(first_round_count):
        item = window._engine.current_question
        click_option(window.option_buttons[item.data["correct_answer"]])
        clock.advance(float(index + 1))
        QTest.mouseClick(window.submit_button, Qt.MouseButton.LeftButton)
        QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)

    assert window.pages.currentWidget() is window.round_summary_page
    assert window._engine.round_result.correct_count == first_round_count

    QTest.mouseClick(window.continue_button, Qt.MouseButton.LeftButton)
    second_round_count = len(window._engine.current_questions)
    assert second_round_count < first_round_count
    assert second_round_count >= 5
    assert window.progress_label.text().startswith("Round 2")
    for _ in range(second_round_count):
        item = window._engine.current_question
        click_option(window.option_buttons[item.data["correct_answer"]])
        clock.advance(1.0)
        QTest.mouseClick(window.submit_button, Qt.MouseButton.LeftButton)
        QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)

    assert window.pages.currentWidget() is window.round_summary_page
    QTest.mouseClick(window.finish_button, Qt.MouseButton.LeftButton)

    assert window.pages.currentWidget() is window.final_page
    assert "36 of 36" in window.final_summary_label.text()
    assert window.statistics_widget is not None
    assert len(window.statistics_widget.statistics.round_scores) == 2
    assert "Testing:" in window.topic_summary_label.text()
    assert "Correct and incorrect answers by topic" in chart_description(
        window.statistics_widget
    )
    assert "Weighted points by round" in chart_description(window.statistics_widget)
    assert "Round 2" in chart_description(window.statistics_widget)

    chart = window.statistics_widget
    chart.resize(960, 600)
    image = QImage(
        chart.size(),
        QImage.Format.Format_ARGB32,
    )
    image.fill(Qt.GlobalColor.white)
    painter = QPainter(image)
    chart.render(painter)
    painter.end()
    assert not image.isNull()
    assert chart.accessibleName() == "Final quiz statistics charts"
    window.close()


def test_startup_error_is_reported_without_starting_the_quiz(monkeypatch, tmp_path):
    class FakeApplication:
        def __init__(self, _arguments):
            pass

    messages = []
    monkeypatch.setattr(app_entrypoint, "QApplication", FakeApplication)
    monkeypatch.setattr(
        app_entrypoint,
        "DEFAULT_QUESTION_FILE",
        tmp_path / "missing.json",
    )
    monkeypatch.setattr(
        app_entrypoint.QMessageBox,
        "critical",
        lambda *_args: messages.append(_args[-1]),
    )

    assert app_entrypoint.main() == 1
    assert len(messages) == 1
    assert "Unable to read question file" in messages[0]


def chart_description(widget):
    return widget.accessibleDescription()
