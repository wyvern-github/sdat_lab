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


def test_answer_click_submits_immediately_and_shows_correction():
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
    assert window.progress_bar.minimum() == 0
    assert window.progress_bar.maximum() == 24
    assert window.progress_bar.value() == 0
    assert window.question_label.alignment() & Qt.AlignmentFlag.AlignHCenter
    assert all(
        button.minimumHeight() >= 56 for button in window.option_buttons.values()
    )
    assert window.option_buttons["A"].width() >= 700

    item = window._engine.current_question
    wrong_label = next(
        label
        for label in window.option_buttons
        if label != item.data["correct_answer"]
    )
    wrong_button = window.option_buttons[wrong_label]
    QTest.mouseMove(wrong_button, QPoint(10, wrong_button.height() // 2))
    app.processEvents()
    assert wrong_button.underMouse()
    assert "QRadioButton:hover" in wrong_button.styleSheet()
    assert "background-color: #59636f;" in wrong_button.styleSheet()
    assert "color: #ffffff;" in wrong_button.styleSheet()
    QTest.mouseMove(window.progress_label, QPoint(10, window.progress_label.height() // 2))
    app.processEvents()
    assert not wrong_button.underMouse()
    assert "background-color: #4b5563;" in wrong_button.styleSheet()

    clock.advance(1.0)
    question_position = window.question_area.mapTo(window.quiz_page, QPoint(0, 0))
    option_position = window.option_buttons["A"].mapTo(window.quiz_page, QPoint(0, 0))
    feedback_height = window.feedback_label.height()
    click_option(wrong_button)
    app.processEvents()

    assert window._engine.answered_count == 1
    assert window.progress_bar.value() == 1
    assert wrong_button.isChecked()
    assert not wrong_button.isEnabled()
    assert wrong_button.property("answerResult") == "incorrect"
    assert "background-color: #991b1b;" in wrong_button.styleSheet()
    assert "color: #ffffff;" in wrong_button.styleSheet()
    assert "QRadioButton::indicator:checked" in wrong_button.styleSheet()
    for label, button in window.option_buttons.items():
        if label != wrong_label:
            assert button.property("answerResult") in (None, "")
            assert not button.isChecked()
            assert "background-color: #4b5563;" in button.styleSheet()
    assert window.question_area.mapTo(window.quiz_page, QPoint(0, 0)) == question_position
    assert window.option_buttons["A"].mapTo(window.quiz_page, QPoint(0, 0)) == option_position
    assert window.feedback_label.height() == feedback_height
    assert item.data["options"][item.data["correct_answer"]] in window.feedback_label.text()
    assert window.next_button.isVisible()
    assert not hasattr(window, "submit_button")

    QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)
    assert window._engine.answered_count == 1
    assert window.feedback_label.text() == ""
    assert not window.next_button.isVisible()

    next_item = window._engine.current_question
    correct_button = window.option_buttons[next_item.data["correct_answer"]]
    click_option(correct_button)
    app.processEvents()
    assert correct_button.isChecked()
    assert correct_button.property("answerResult") == "correct"
    assert "background-color: #166534;" in correct_button.styleSheet()
    assert "color: #ffffff;" in correct_button.styleSheet()
    for label, button in window.option_buttons.items():
        if button is not correct_button:
            assert button.property("answerResult") in (None, "")
            assert "background-color: #4b5563;" in button.styleSheet()
    window.close()


def test_long_question_resizes_above_answers_without_moving_them():
    app = get_app()
    questions = load_questions(QUESTION_FILE)
    window = MainWindow(questions, sample_fn=first, shuffle_fn=no_shuffle)
    window.show()
    app.processEvents()
    QTest.mouseClick(window.start_button, Qt.MouseButton.LeftButton)
    app.processEvents()

    option_y = window.option_buttons["A"].y()
    initial_question_height = window.question_label.height()
    window.question_label.setText(
        "Explain the relationship between the design constraints, "
        "implementation details, validation rules, and user-facing behavior. "
        * 12
    )
    window._fit_question_text()
    app.processEvents()

    assert window.question_label.font().pointSize() < 18
    assert window.question_label.height() > initial_question_height
    assert window.question_label.height() <= window.question_area.height()
    assert window.option_buttons["A"].y() == option_y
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
    assert window.progress_label.text() == "Round 1"

    first_round_count = len(window._engine.current_questions)
    for index in range(first_round_count):
        item = window._engine.current_question
        clock.advance(float(index + 1))
        click_option(window.option_buttons[item.data["correct_answer"]])
        if index < first_round_count - 1:
            QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)

    assert window.pages.currentWidget() is window.final_page
    assert window.progress_bar.value() == 24
    assert window.final_title.text() == "Statistics after Round 1"
    assert "Round 2" not in window.final_title.text()
    assert window._engine.round_result.correct_count == first_round_count
    assert window.statistics_widget.statistics.total_questions == 24
    assert "Round 2" not in chart_description(window.statistics_widget)

    QTest.mouseClick(window.restart_button, Qt.MouseButton.LeftButton)
    assert window.pages.currentWidget() is window.quiz_page
    assert window.progress_label.text() == "Round 2"
    assert window.progress_bar.value() == 0
    assert len(window._engine.current_questions) == 24
    for index in range(24):
        item = window._engine.current_question
        clock.advance(1.0)
        click_option(window.option_buttons[item.data["correct_answer"]])
        if index < 23:
            QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)

    assert window.pages.currentWidget() is window.final_page
    assert "48 of 48" in window.final_summary_label.text()
    assert window.progress_bar.value() == 24
    assert window.statistics_widget is not None
    assert len(window.statistics_widget.statistics.round_scores) == 2
    assert window.statistics_widget.statistics.total_questions == 48
    assert "Testing:" in window.topic_summary_label.text()
    window.resize(900, 700)
    app.processEvents()
    assert window.restart_button.isVisible()
    assert window.quit_button.isVisible()
    assert window.quit_button.geometry().bottom() <= window.final_page.height()
    assert "Correct and incorrect answers by topic" in chart_description(
        window.statistics_widget
    )
    assert "Cumulative weighted points" in chart_description(window.statistics_widget)
    assert "Round 2" in chart_description(window.statistics_widget)
    cumulative_series = (
        window.statistics_widget.cumulative_chart_view.chart().series()[0]
    )
    earned_values = cumulative_series.barSets()[0]
    maximum_values = cumulative_series.barSets()[1]
    assert earned_values.at(1) > earned_values.at(0)
    assert maximum_values.at(1) > maximum_values.at(0)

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
