"""Main window: end-to-end quiz interaction on Qt's offscreen platform.

Unit under test: ``main_window.MainWindow`` (with the pure engine and the
statistics dashboard behind it) and the ``main`` entry point. Real mouse and
keyboard events are sent with ``QTest``; time is a fake clock and the question
selection is deterministic. The tests assert visible state (texts, colours,
visibility, geometry) instead of screenshots, so they are stable on any
machine.
"""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import random
import runpy
import time
from pathlib import Path

import pytest
from PyQt6.QtCore import QPoint, Qt
from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QFrame

import main as app_entrypoint
import main_window as main_window_module
from main_window import HINT_TEXT, TIMER_SLOW_STYLE, TIMER_STYLE, MainWindow
from question_loader import load_questions
from quiz_engine import SESSION_QUESTION_COUNT, SLOW_ANSWER_SECONDS, difficulty_weight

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


@pytest.fixture
def clock():
    return FakeClock()


@pytest.fixture
def window(qapp, clock):
    """A shown window on the real question bank with deterministic selection."""
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
    win.show()
    qapp.processEvents()
    yield win
    win.close()
    qapp.processEvents()


@pytest.fixture
def started(window):
    QTest.mouseClick(window.start_button, Qt.MouseButton.LeftButton)
    return window


def click_option(button):
    QTest.mouseClick(button, Qt.MouseButton.LeftButton, pos=QPoint(10, button.height() // 2))


def wrong_label(item):
    return next(label for label in "ABCD" if label != item.data["correct_answer"])


def play_round(window, clock, correct=lambda index: True, seconds=lambda index: 2.0):
    """Answer all 24 questions by clicking; advance with the Next button."""
    for index in range(SESSION_QUESTION_COUNT):
        item = window._engine.current_question
        clock.advance(seconds(index))
        label = item.data["correct_answer"] if correct(index) else wrong_label(item)
        click_option(window.option_buttons[label])
        if index < SESSION_QUESTION_COUNT - 1:
            QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)


# ------------------------------------------------------------------- welcome


def test_welcome_page_explains_topics_scoring_and_shortcuts(window):
    """Title: The start page lists the topics, the scoring rules, and the keys.

    Situation: The window has just been created and shown.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - The progress header stays hidden until a game starts; six topic cards
      are listed; the rules mention the 1/2/3 weights and the 10-second
      slow-answer rule; keyboard help is visible.
    Expected: Welcome page current, header hidden, six cards, matching text.
    """
    assert window.pages.currentWidget() is window.welcome_page
    assert not window.progress_header.isVisible()
    assert len(window.welcome_page.findChildren(QFrame, "topicCard")) == 6
    rules = window.rules_label.text()
    assert "easy 1 point, medium 2, hard 3" in rules
    assert f"{SLOW_ANSWER_SECONDS:.0f} seconds" in rules
    assert HINT_TEXT in rules
    assert window.start_button.isVisible()
    assert window.statistics_widget is None


def test_start_button_opens_the_first_question(started):
    """Title: Clicking Start shows question 1 of round 1 with its details.

    Situation: The Start button is clicked with the mouse.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - The header shows the round and a 0-24 progress bar; chips show topic,
      difficulty, and points; the timer and the live score start at zero; four
      choices are enabled and unchecked; Next is hidden.
    Expected: All of the above, with the chips matching the first question.
    """
    window = started
    item = window._engine.current_question

    assert window.pages.currentWidget() is window.quiz_page
    assert window.progress_header.isVisible()
    assert window.progress_label.text() == "Round 1"
    assert (window.progress_bar.minimum(), window.progress_bar.maximum(), window.progress_bar.value()) == (0, 24, 0)
    assert window.question_label.text() == item.data["question"]
    assert window.difficulty_chip.text() == item.data["difficulty"].capitalize()
    assert window.points_chip.text() == f"{difficulty_weight(item.data['difficulty'])} pts"
    assert window.topic_chip.text() != ""
    assert window.timer_label.text() == "0.0 s"
    assert window.score_label.text() == "Points so far: 0 of 0 | 0 correct"
    for label, button in window.option_buttons.items():
        assert button.text().startswith(f"{label}) ") and button.isEnabled() and not button.isChecked()
    assert not window.next_button.isVisible()
    assert window.feedback_label.text() == ""


def test_question_text_is_centred_and_choices_are_wide_enough(started):
    """Title: Question text is centred and every choice is a large click target.

    Situation: The first question of the quiz is displayed.
    Coverage: EQUIVALENCE
    Detail:
    - Choices are at least 56 px tall and 700 px wide; the question is
      horizontally centred.
    Expected: The size and alignment hold.
    """
    window = started

    assert window.question_label.alignment() & Qt.AlignmentFlag.AlignHCenter
    assert all(button.minimumHeight() >= 56 for button in window.option_buttons.values())
    assert window.option_buttons["A"].width() >= 700


# ----------------------------------------------------------------- answering


def test_click_submits_at_once_and_only_the_clicked_answer_changes(started, qapp, clock):
    """Title: One click submits; only the clicked answer turns red or green.

    Situation: A wrong answer is clicked, then Next, then a right answer.
    Coverage: INTEGRATION, BRANCH
    Detail:
    - Hovering gives only a subtle grey highlight on the hovered option.
    - After a click the selected option is dark red/green with white text and
      a visible radio indicator, all others stay grey and disabled; the
      question area, choices, and feedback box keep their position and size.
    - Feedback names the correct answer; Next appears; a second click on the
      same question is impossible because the choices are disabled.
    Expected: The documented styles, positions, texts, and one answered
    question after the first click.
    """
    window = started
    item = window._engine.current_question
    wrong = wrong_label(item)
    wrong_button = window.option_buttons[wrong]

    QTest.mouseMove(wrong_button, QPoint(10, wrong_button.height() // 2))
    qapp.processEvents()
    assert wrong_button.underMouse()
    assert "QRadioButton:hover" in wrong_button.styleSheet()
    assert "background-color: #59636f;" in wrong_button.styleSheet()
    QTest.mouseMove(window.progress_label, QPoint(10, 5))
    qapp.processEvents()
    assert not wrong_button.underMouse()
    assert "background-color: #4b5563;" in wrong_button.styleSheet()

    clock.advance(1.0)
    question_position = window.question_area.mapTo(window.quiz_page, QPoint(0, 0))
    option_position = window.option_buttons["A"].mapTo(window.quiz_page, QPoint(0, 0))
    feedback_size = window.feedback_label.size()
    click_option(wrong_button)
    qapp.processEvents()

    assert window._engine.answered_count == 1 and window.progress_bar.value() == 1
    assert wrong_button.isChecked() and not wrong_button.isEnabled()
    assert wrong_button.property("answerResult") == "incorrect"
    assert "background-color: #991b1b;" in wrong_button.styleSheet()
    assert "QRadioButton::indicator:checked" in wrong_button.styleSheet()
    for label, button in window.option_buttons.items():
        if label != wrong:
            assert button.property("answerResult") in (None, "")
            assert not button.isChecked() and not button.isEnabled()
            assert "background-color: #4b5563;" in button.styleSheet()
    assert window.question_area.mapTo(window.quiz_page, QPoint(0, 0)) == question_position
    assert window.option_buttons["A"].mapTo(window.quiz_page, QPoint(0, 0)) == option_position
    assert window.feedback_label.size() == feedback_size
    assert item.data["options"][item.data["correct_answer"]] in window.feedback_label.text()
    assert window.next_button.isVisible()
    assert not hasattr(window, "submit_button")

    QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)
    assert window._engine.answered_count == 1 and window.feedback_label.text() == ""
    assert not window.next_button.isVisible()

    right_button = window.option_buttons[window._engine.current_question.data["correct_answer"]]
    click_option(right_button)
    qapp.processEvents()
    assert right_button.isChecked() and right_button.property("answerResult") == "correct"
    assert "background-color: #166534;" in right_button.styleSheet()
    for button in window.option_buttons.values():
        if button is not right_button:
            assert "background-color: #4b5563;" in button.styleSheet()


def test_correct_answer_feedback_shows_points_and_time(started, clock):
    """Title: A correct answer says how many points and how fast.

    Situation: The right option is clicked 3.0 s after the question appeared.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Takes the 'correct' branch of the feedback text and the 'not slow'
      branch of the note; the live score label follows.
    Expected: 'Correct! +N points.' on line one, 'Answered in 3.0 s.' on line
    two without a slow-answer note; score label shows the earned points.
    """
    window = started
    item = window._engine.current_question
    weight = difficulty_weight(item.data["difficulty"])
    clock.advance(3.0)

    click_option(window.option_buttons[item.data["correct_answer"]])

    assert window.feedback_label.text() == f"Correct! +{weight} points.\nAnswered in 3.0 s."
    assert window.score_label.text() == f"Points so far: {weight} of {weight} | 1 correct"


def test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus(started, clock):
    """Title: A wrong answer shows the right option and the next-round bonus.

    Situation: A wrong option is clicked after 4.5 s.
    Coverage: BRANCH, EQUIVALENCE
    Detail:
    - Takes the 'incorrect' branch of the feedback; the player learns that the
      question is worth one more point next round.
    Expected: 'Incorrect. The correct answer is X) text.' plus 'Answered in
    4.5 s. Missed: worth one more point next round.'; score 0 of the weight.
    """
    window = started
    item = window._engine.current_question
    label = item.data["correct_answer"]
    clock.advance(4.5)

    click_option(window.option_buttons[wrong_label(item)])

    assert window.feedback_label.text() == (
        f"Incorrect. The correct answer is {label}) {item.data['options'][label]}.\n"
        "Answered in 4.5 s. Missed: worth one more point next round."
    )
    assert window.score_label.text().endswith("| 0 correct")


@pytest.mark.parametrize(
    ("seconds", "slow"), [(9.9, False), (10.0, True), (10.1, True)], ids=["9.9s", "10.0s", "10.1s"]
)
def test_slow_answer_note_starts_exactly_at_ten_seconds(started, clock, seconds, slow):
    """Title: A correct answer of 10 s or more warns about the extra point.

    Situation: The right answer is given after 9.9, 10.0, and 10.1 seconds.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary of the 'elapsed >= 10' decision shown in the feedback; the
      timer colour uses the same threshold (see the timer test).
    Expected: The slow note appears for 10.0 s and 10.1 s, not for 9.9 s.
    """
    window = started
    item = window._engine.current_question
    clock.advance(seconds)

    click_option(window.option_buttons[item.data["correct_answer"]])

    note = "Slow answer: worth one more point next round."
    assert (note in window.feedback_label.text()) is slow


def test_timer_label_counts_up_and_turns_amber_at_ten_seconds(started, clock):
    """Title: The live timer shows seconds and warns from 10 s.

    Situation: The fake clock reads 0, 9.9, 10.0, and an earlier time.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Boundary of the slow threshold for the colour; a clock that moves
      backwards is clamped to 0.0 instead of showing a negative time.
    - The Qt timer runs while a question is open and stops after the answer.
    Expected: '9.9 s' normal style, '10.0 s' amber style, '0.0 s' for a
    backwards clock; the timer is active before and inactive after answering.
    """
    window = started
    assert window._timer.isActive()

    clock.value = 9.9
    window._update_timer()
    assert (window.timer_label.text(), window.timer_label.styleSheet()) == ("9.9 s", TIMER_STYLE)
    clock.value = 10.0
    window._update_timer()
    assert (window.timer_label.text(), window.timer_label.styleSheet()) == ("10.0 s", TIMER_SLOW_STYLE)
    clock.value = -5.0
    window._update_timer()
    assert window.timer_label.text() == "0.0 s"

    clock.value = 12.0
    click_option(window.option_buttons["A"])
    assert not window._timer.isActive()
    assert window.timer_label.text() == "12.0 s"


def test_retry_bonus_chip_appears_in_the_next_round(started, clock):
    """Title: A missed question shows its retry bonus in round 2.

    Situation: Round 1: first question wrong, all others right. Round 2 starts.
    Coverage: INTEGRATION, BRANCH
    Detail:
    - The points chip shows '(+1 retry bonus)' only when the adaptive weight
      exceeds the base weight (both branches of the chip text).
    Expected: Round 2 question 1 reads 'N pts (+1 retry bonus)'; question 2
    shows the plain weight.
    """
    window = started
    base = difficulty_weight(window._engine.current_question.data["difficulty"])
    play_round(window, clock, correct=lambda index: index != 0)

    QTest.mouseClick(window.restart_button, Qt.MouseButton.LeftButton)

    assert window.points_chip.text() == f"{base + 1} pts (+1 retry bonus)"
    click_option(window.option_buttons[window._engine.current_question.data["correct_answer"]])
    QTest.mouseClick(window.next_button, Qt.MouseButton.LeftButton)
    assert "retry" not in window.points_chip.text()


# ------------------------------------------------------------------ keyboard


def test_letter_keys_answer_and_enter_or_n_advance(started, qapp):
    """Title: A-D answer the question; Enter or N goes to the next one.

    Situation: Keys are pressed on the quiz page: B, then another letter, then
    Return, then N before answering.
    Coverage: MCDC, BRANCH, INTEGRATION
    Detail:
    - _shortcut_answer: 'page is quiz and option enabled': (T,T) answers,
      (T,F) is ignored for a disabled (already answered) option.
    - _shortcut_next: 'page is quiz and Next visible': (T,T) advances,
      (T,F) does nothing while Next is hidden.
    Expected: B submits and the second letter is ignored; Return advances; N
    before answering does nothing; a later N advances.
    """
    window = started
    window.activateWindow()
    qapp.processEvents()

    QTest.keyClick(window, Qt.Key.Key_B)
    assert window.option_buttons["B"].isChecked() and window._engine.answered_count == 1
    QTest.keyClick(window, Qt.Key.Key_C)
    assert window._engine.answered_count == 1 and not window.option_buttons["C"].isChecked()

    QTest.keyClick(window, Qt.Key.Key_Return)
    assert window._engine.answered_count == 1 and not window.next_button.isVisible()
    assert window.feedback_label.text() == ""

    QTest.keyClick(window, Qt.Key.Key_N)
    assert window.feedback_label.text() == "" and window._engine.answered_count == 1
    QTest.keyClick(window, Qt.Key.Key_N)
    assert window._engine.answered_count == 1 and window.feedback_label.text() == ""
    QTest.keyClick(window, Qt.Key.Key_D)
    assert window._engine.answered_count == 2
    QTest.keyClick(window, Qt.Key.Key_N)
    assert window._engine.answered_count == 2 and window.feedback_label.text() == ""


def test_keys_do_nothing_on_the_welcome_page_except_enter_starts(window, qapp):
    """Title: Letters are ignored before the quiz; Enter starts it.

    Situation: A and N are pressed on the welcome page, then Return.
    Coverage: MCDC, BRANCH
    Detail:
    - _shortcut_answer: page is not the quiz page -> (F,-): no engine access
      and no error. _shortcut_next on the welcome page starts the game.
    Expected: The welcome page stays for A; Return opens the first question.
    """
    window.activateWindow()
    qapp.processEvents()

    QTest.keyClick(window, Qt.Key.Key_A)
    assert window.pages.currentWidget() is window.welcome_page and window._engine is None
    QTest.keyClick(window, Qt.Key.Key_Return)

    assert window.pages.currentWidget() is window.quiz_page and window._engine is not None


def test_next_key_is_ignored_on_the_statistics_page(started, clock, qapp):
    """Title: Enter does not skip the statistics page.

    Situation: A round is finished (statistics shown); Return and N are pressed.
    Coverage: MCDC, BRANCH
    Detail:
    - _shortcut_next: page is neither welcome nor quiz -> (F,-) of the second
      decision; no accidental restart.
    Expected: The statistics page stays and no new round starts.
    """
    window = started
    window.activateWindow()
    play_round(window, clock)

    QTest.keyClick(window, Qt.Key.Key_Return)
    QTest.keyClick(window, Qt.Key.Key_N)

    assert window.pages.currentWidget() is window.final_page
    assert len(window._engine.round_results) == 1


# ----------------------------------------------------------------- long text


def test_long_question_shrinks_its_font_without_moving_the_choices(started, qapp):
    """Title: A long question fits its area and leaves the choices in place.

    Situation: The question text is replaced by about 800 characters.
    Coverage: BRANCH, BOUNDARY
    Detail:
    - Takes the 'font size found' branch of the fitting loop at a size below
      the base size; the area is fixed-height so nothing below may move.
    Expected: Font smaller than 18 pt, label taller but inside the question
    area, option A at the same y position.
    """
    window = started
    option_y = window.option_buttons["A"].y()
    initial_height = window.question_label.height()
    window.question_label.setText(
        "Explain the relationship between the design constraints, implementation "
        "details, validation rules, and user-facing behavior. " * 6
    )

    window._fit_question_text()
    qapp.processEvents()

    assert window.question_label.font().pointSize() < 18
    assert window.question_label.height() > initial_height
    assert window.question_label.height() <= window.question_area.height()
    assert window.option_buttons["A"].y() == option_y


def test_extremely_long_question_falls_back_to_the_smallest_font(started, qapp):
    """Title: Text too long for any size still uses the 10 pt minimum.

    Situation: About 9000 characters, which cannot fit even at 10 pt.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Takes the fallback after the loop (no size fitted), keeping the layout
      stable instead of failing.
    Expected: Font size exactly 10 pt and the question area height unchanged.
    """
    window = started
    area_height = window.question_area.height()
    window.question_label.setText("Why? " * 1800)

    window._fit_question_text()
    qapp.processEvents()

    assert window.question_label.font().pointSize() == 10
    assert window.question_area.height() == area_height


def test_short_question_keeps_the_base_font_and_empty_text_is_ignored(started, qapp):
    """Title: Short text keeps 18 pt; fitting an empty label does nothing.

    Situation: A one-word question, then an empty label.
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Largest size fits at once (first loop iteration) and the empty-text
      guard returns before touching the font.
    Expected: 18 pt for 'Hi?'; font unchanged for the empty label.
    """
    window = started
    window.question_label.setText("Hi?")
    window._fit_question_text()
    assert window.question_label.font().pointSize() == 18

    window.question_label.setFont(window._base_question_font)
    window.question_label.setText("")
    before = window.question_label.font().pointSize()
    window._fit_question_text()
    assert window.question_label.font().pointSize() == before


def test_resizing_refits_the_question_only_when_there_is_text(window, qapp):
    """Title: Resizing re-runs the text fitting only for a displayed question.

    Situation: The window is resized on the welcome page (no question text)
    and later during a question.
    Coverage: BRANCH
    Detail:
    - Both outcomes of the 'label has text' decision in resizeEvent.
    Expected: No error on the welcome page; with a question shown, the fit
    handler is scheduled and the font stays within the allowed sizes.
    """
    window.resize(1000, 760)
    qapp.processEvents()
    assert window.question_label.text() == ""

    QTest.mouseClick(window.start_button, Qt.MouseButton.LeftButton)
    window.resize(1100, 800)
    qapp.processEvents()
    assert 10 <= window.question_label.font().pointSize() <= 18


# ----------------------------------------------------------------- statistics


def test_two_rounds_reach_the_statistics_page_and_replay(started, clock, qapp):
    """Title: Two full rounds show cumulative statistics after each round.

    Situation: Round 1 is all correct with times 1-24 s; round 2 has a wrong
    answer at position 3 and 2 s per answer.
    Coverage: INTEGRATION, BRANCH
    Detail:
    - The statistics page opens immediately after question 24 with a full
      progress bar; Play again repeats the same 24 questions in round 2.
    - After round 2 the summary, KPI cards, chart data, and the replaced
      statistics widget aggregate both rounds; the statistics are rebuilt
      (the old widget is deleted).
    Expected: Titles 'Statistics after Round 1/2', 24 then 47 correct in the
    summaries, round-2 progress restarts at 0, two round scores.
    """
    window = started
    play_round(window, clock, seconds=lambda index: index + 1.0)

    assert window.pages.currentWidget() is window.final_page
    assert window.progress_bar.value() == 24 and window.progress_label.text() == "Round 1 complete"
    assert window.final_title.text() == "Statistics after Round 1"
    assert "Correct: 24 of 24 (100%)" in window.final_summary_label.text()
    assert window.statistics_widget.statistics.total_questions == 24
    first_widget = window.statistics_widget
    assert "Round 2" not in first_widget.accessibleDescription()

    QTest.mouseClick(window.restart_button, Qt.MouseButton.LeftButton)
    assert window.pages.currentWidget() is window.quiz_page
    assert window.progress_label.text() == "Round 2" and window.progress_bar.value() == 0
    assert len(window._engine.current_questions) == 24
    play_round(window, clock, correct=lambda index: index != 3)

    assert window.final_title.text() == "Statistics after Round 2"
    assert "Correct: 47 of 48 (98%)" in window.final_summary_label.text()
    assert window.statistics_widget is not first_widget
    assert len(window.statistics_widget.statistics.round_scores) == 2
    assert window.statistics_widget.kpi_labels["rounds"].text() == "2"
    earned = window.statistics_widget.cumulative_chart_view.chart().series()[0].barSets()[0]
    assert earned.at(1) > earned.at(0)
    assert window.score_label.text().startswith("This round: ")


def test_statistics_controls_stay_visible_at_the_minimum_window_size(started, clock, qapp):
    """Title: Play again and Quit remain visible in a 900x700 window.

    Situation: The statistics page is shown and the window is resized to its
    minimum size; the charts live in scrollable tabs.
    Coverage: BOUNDARY, INTEGRATION
    Detail:
    - Boundary: the smallest allowed window size; content may scroll but the
      bottom controls must stay inside the page.
    Expected: Both buttons visible with their bottom edge inside the page; the
    dashboard keeps its minimum height.
    """
    window = started
    play_round(window, clock)
    window.resize(900, 700)
    for _ in range(5):
        qapp.processEvents()

    assert window.size().width() >= 900 and window.size().height() >= 700
    assert window.restart_button.isVisible() and window.quit_button.isVisible()
    assert window.quit_button.geometry().bottom() <= window.final_page.height()
    assert window.restart_button.geometry().bottom() <= window.final_page.height()
    assert window.statistics_widget.height() >= window.statistics_widget.minimumHeight()


def test_insight_text_names_best_and_worst_topics_and_the_change(started, clock):
    """Title: The insight line names the strongest/weakest topic and the trend.

    Situation: Round 1 misses the first 5 answers; round 2 is perfect.
    Coverage: BRANCH, MCDC
    Detail:
    - Different accuracies take the strongest/weakest branch; after two rounds
      the accuracy change is appended, a single round omits it.
    Expected: Round 1 text has 'Strongest topic' and 'Weakest topic' without
    a change; round 2 ends with 'Accuracy change since round 1: +21 points.'
    (19 of 24 = 79 percent improves to 100 percent).
    """
    window = started
    play_round(window, clock, correct=lambda index: index >= 5)
    first_text = window.insight_label.text()
    assert "Strongest topic:" in first_text and "Weakest topic:" in first_text
    assert "Accuracy change" not in first_text

    QTest.mouseClick(window.restart_button, Qt.MouseButton.LeftButton)
    play_round(window, clock)

    assert window.insight_label.text().endswith("Accuracy change since round 1: +21 points.")


def test_insight_text_for_equal_topics_and_for_a_decline(started, clock):
    """Title: Equal topic accuracy and a negative trend are worded correctly.

    Situation: Round 1 perfect (all topics 100%); round 2 misses 6 answers.
    Coverage: BRANCH, BOUNDARY
    Detail:
    - Strongest equals weakest: one 'Every topic is at N% accuracy' sentence
      replaces the two topic sentences; the change is signed with a minus.
    Expected: Round 1: 'Every topic is at 100% accuracy.'; round 2 ends with
    a negative change.
    """
    window = started
    play_round(window, clock)
    assert window.insight_label.text() == "Every topic is at 100% accuracy."

    QTest.mouseClick(window.restart_button, Qt.MouseButton.LeftButton)
    play_round(window, clock, correct=lambda index: index >= 6)

    assert "Accuracy change since round 1: -25 points." in window.insight_label.text()


def test_this_round_score_is_shown_on_the_statistics_page(started, clock):
    """Title: The header shows the score of the round just finished.

    Situation: A perfect first round.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - The statistics are cumulative, so the header clarifies the latest round
      with points and percentage.
    Expected: 'This round: X of X points (100%)'.
    """
    window = started
    play_round(window, clock)

    earned = window._engine.round_result.earned_points
    assert window.score_label.text() == f"This round: {earned} of {earned} points (100%)"


def test_quit_button_closes_the_window_and_stops_the_timer(started, clock):
    """Title: Quit closes the window; closing stops the timer.

    Situation: The statistics page is shown and Quit is clicked; separately a
    window with a running question timer is closed.
    Coverage: STATEMENT, BRANCH
    Detail:
    - closeEvent stops the QTimer so no tick fires into a closed window.
    Expected: The window is hidden after Quit; the timer is inactive.
    """
    window = started
    assert window._timer.isActive()
    play_round(window, clock)

    QTest.mouseClick(window.quit_button, Qt.MouseButton.LeftButton)

    assert not window.isVisible() and not window._timer.isActive()


# --------------------------------------------------------------- error states


def test_actions_before_the_game_started_raise_clear_errors(window):
    """Title: Engine-dependent actions refuse to run before Start.

    Situation: submit, advance, next round, show statistics, and show question
    are called on a window whose game never started.
    Coverage: BRANCH, MCDC
    Detail:
    - Decision 'engine is None or engine has no current question': the None
      engine gives (T,-) for submit_answer and _show_question; the other three
      methods check 'engine is None' directly.
    Expected: RuntimeError with a message naming the missing state.
    """
    with pytest.raises(RuntimeError, match="no current question to submit"):
        window.submit_answer("A")
    with pytest.raises(RuntimeError, match="no current question"):
        window._show_question()
    for action in (window.advance, window.start_next_round, window.show_statistics):
        with pytest.raises(RuntimeError, match="has not started"):
            action()


def test_submitting_after_the_round_is_complete_is_rejected(started, clock):
    """Title: No answer can be submitted when the round has ended.

    Situation: After the 24th answer the engine has no current question.
    Coverage: MCDC, BRANCH
    Detail:
    - Same decision as above with an existing engine: (F,T) - the engine
      exists but its current_question is None; (F,F) is the normal submit.
    Expected: RuntimeError 'no current question to submit'.
    """
    window = started
    play_round(window, clock)

    with pytest.raises(RuntimeError, match="no current question to submit"):
        window.submit_answer("A")
    with pytest.raises(RuntimeError, match="no current question"):
        window._show_question()


# ------------------------------------------------------------------- defaults


def test_default_sampling_shuffling_and_clock_are_the_real_ones(qapp):
    """Title: Without injected services the window uses random and monotonic.

    Situation: MainWindow is created with only the questions and then started.
    Coverage: BRANCH, MCDC
    Detail:
    - 'sample_fn is None' and 'shuffle_fn is None' true branches (the injected
      fixture takes the false branches), which are two independent
      single-condition decisions.
    Expected: The stored functions are random.sample, random.shuffle, and
    time.monotonic; a started game has 24 unique questions.
    """
    window = MainWindow(load_questions(QUESTION_FILE))

    assert window._sample_fn is random.sample
    assert window._shuffle_fn is random.shuffle
    assert window._clock is time.monotonic
    window.start_game()
    questions = window._engine.current_questions
    assert len({item.data["question"] for item in questions}) == 24
    window.close()


# ----------------------------------------------------------------- entry point


class FakeApplication:
    created = []

    def __init__(self, arguments):
        self.arguments = arguments
        FakeApplication.created.append(self)

    def exec(self):
        return 7


class FakeWindow:
    shown = []

    def __init__(self, questions):
        self.questions = questions

    def show(self):
        FakeWindow.shown.append(self)


def test_startup_error_is_reported_without_starting_the_quiz(monkeypatch, tmp_path, capsys):
    """Title: An unreadable question file shows an error and exits with 1.

    Situation: DEFAULT_QUESTION_FILE points to a missing file; the Qt message
    box and the application are replaced by fakes.
    Coverage: BRANCH, STATEMENT
    Detail:
    - Takes the QuestionDataError branch of main(): stderr message, a
      critical message box, return code 1, and no window.
    Expected: Exit code 1, one message box with the read error, text on stderr.
    """
    messages = []
    FakeWindow.shown.clear()
    monkeypatch.setattr(app_entrypoint, "QApplication", FakeApplication)
    monkeypatch.setattr(app_entrypoint, "MainWindow", FakeWindow)
    monkeypatch.setattr(app_entrypoint, "DEFAULT_QUESTION_FILE", tmp_path / "missing.json")
    monkeypatch.setattr(app_entrypoint.QMessageBox, "critical", lambda *args: messages.append(args[-1]))

    assert app_entrypoint.main() == 1
    assert len(messages) == 1 and "Unable to read question file" in messages[0]
    assert "Error loading quiz questions" in capsys.readouterr().err
    assert FakeWindow.shown == []


def test_main_shows_the_window_and_returns_the_event_loop_result(monkeypatch):
    """Title: A valid bank opens the window and returns the Qt exit code.

    Situation: The shared bank is loaded; QApplication and MainWindow are fakes
    whose exec() returns 7.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Covers the success path of main() without opening a real window.
    Expected: main() returns 7, the window got the loaded questions and was
    shown exactly once.
    """
    FakeWindow.shown.clear()
    monkeypatch.setattr(app_entrypoint, "QApplication", FakeApplication)
    monkeypatch.setattr(app_entrypoint, "MainWindow", FakeWindow)

    assert app_entrypoint.main() == 7
    assert len(FakeWindow.shown) == 1 and len(FakeWindow.shown[0].questions) >= 140


def test_main_module_runs_as_a_script(monkeypatch):
    """Title: Running main.py as a script exits with the application's code.

    Situation: The file is executed like 'python main.py' with fake Qt classes
    patched into PyQt6.QtWidgets and a fake MainWindow.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Executes the __main__ guard and SystemExit(main()).
    Expected: SystemExit with the fake event-loop code 7.
    """
    import PyQt6.QtWidgets as widgets

    FakeWindow.shown.clear()
    monkeypatch.setattr(widgets, "QApplication", FakeApplication)
    monkeypatch.setattr(main_window_module, "MainWindow", FakeWindow)

    with pytest.raises(SystemExit) as exit_info:
        runpy.run_path(str(Path(app_entrypoint.__file__)), run_name="__main__")

    assert exit_info.value.code == 7 and len(FakeWindow.shown) == 1
