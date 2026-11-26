"""Statistics dashboard: chart data, labels, tables, and rendering.

Unit under test: ``statistics_widget.StatisticsWidget`` fed with statistics of
real engine games. The tests assert the numbers inside the Qt Charts series,
axes, tables, and KPI cards (not pixels) and render every tab offscreen to
prove that the widgets can be painted. All data comes from the pure engine
with controlled answers and times, so nothing is random.
"""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest
from PyQt6.QtCharts import QValueAxis
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QImage, QPainter
from PyQt6.QtWidgets import QHeaderView, QLabel, QScrollArea

from question_loader import OPTION_LABELS, SUPPORTED_DIFFICULTIES, SUPPORTED_TOPICS
from quiz_engine import (
    AnswerRecord,
    QuestionItem,
    QuizEngine,
    build_game_statistics,
    calculate_round_result,
)
from statistics_widget import (
    DIFFICULTY_NAMES,
    TOPIC_CHART_NAMES,
    TOPIC_NAMES,
    StatisticsWidget,
)


def make_bank():
    return [
        {
            "question": f"{topic} {difficulty} {number}?",
            "options": {label: f"{topic}-{difficulty}-{number}-{label}" for label in OPTION_LABELS},
            "correct_answer": OPTION_LABELS[number % 4],
            "difficulty": difficulty,
            "topic": topic,
        }
        for topic in SUPPORTED_TOPICS
        for difficulty in SUPPORTED_DIFFICULTIES
        for number in range(2)
    ]


def play_game(wrong_per_round=((),), time_of=lambda round_index, index: 2.0):
    """Play rounds; question numbers in wrong_per_round[r] are answered wrongly."""
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
    engine.start_round()
    for round_index, wrong in enumerate(wrong_per_round):
        if round_index:
            engine.continue_round()
        for index, item in enumerate(list(engine.current_questions)):
            right = item.data["correct_answer"]
            label = next(l for l in OPTION_LABELS if l != right) if index in wrong else right
            engine.submit_answer(item.question_id, label, time_of(round_index, index))
    return engine.final_statistics()


@pytest.fixture
def two_round_stats():
    """Round 1: 6 wrong (75%); round 2: none wrong (100%). Times grow with index."""
    return play_game(
        (set(range(6)), set()),
        lambda round_index, index: 1.0 + index * (0.5 if round_index else 1.0),
    )


def build(qapp, stats):
    widget = StatisticsWidget(stats)
    widget.resize(960, 640)
    return widget


def series_of(view):
    return view.chart().series()


def bar_values(bar_set):
    return [bar_set.at(i) for i in range(bar_set.count())]


def points(series):
    return [(p.x(), p.y()) for p in series.points()]


def axes_of(view, orientation):
    return view.chart().axes(orientation)


def captions(widget):
    return [label.text() for label in widget.findChildren(QLabel, "kpiCaption")]


# ----------------------------------------------------------------------- KPIs


def test_kpi_cards_show_the_headline_numbers_of_one_round(qapp):
    """Title: The six KPI cards summarise a single perfect round.

    Situation: One round, all 24 answers correct at 2.0 s each.
    Coverage: STATEMENT, BRANCH, INTEGRATION
    Detail:
    - Accuracy, weighted score, average time, fastest/slowest, streak, and
      round count come straight from GameStatistics.
    - A single round has no accuracy change, so the caption says 'first round'
      (true branch of the change-is-None conditional).
    Expected: 100%, 100%, '2.0 s', '2.0 / 2.0 s', '24', '1', 'first round'.
    """
    widget = build(qapp, play_game())

    labels = {key: label.text() for key, label in widget.kpi_labels.items()}
    assert labels == {
        "accuracy": "100%",
        "weighted": "100%",
        "average_time": "2.0 s",
        "range": "2.0 / 2.0 s",
        "streak": "24",
        "rounds": "1",
    }
    assert "first round" in captions(widget)
    assert "24 of 24 correct" in captions(widget)


def test_kpi_cards_show_the_change_between_rounds(qapp, two_round_stats):
    """Title: With two rounds the rounds card shows the accuracy change.

    Situation: Round 1 had 18 of 24 correct (75%), round 2 24 of 24 (100%).
    Coverage: BRANCH, INTEGRATION
    Detail:
    - False branch of the change-is-None conditional: '+25 pts vs round 1'.
    Expected: Rounds card '2' with '+25 pts vs round 1'; accuracy 88%
    (42 of 48).
    """
    widget = build(qapp, two_round_stats)

    assert widget.kpi_labels["rounds"].text() == "2"
    assert "+25 pts vs round 1" in captions(widget)
    assert widget.kpi_labels["accuracy"].text() == "88%"
    assert "42 of 48 correct" in captions(widget)


def test_widget_is_labelled_for_accessibility(qapp, two_round_stats):
    """Title: The dashboard has an accessible name and description.

    Situation: A two-round dashboard.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - Screen readers and tests rely on the names instead of pixels; the
      description lists the charts and every completed round.
    Expected: Name 'Final quiz statistics charts'; description mentions the
    accuracy, topic, timing charts and 'Round 2'.
    """
    widget = build(qapp, two_round_stats)

    assert widget.accessibleName() == "Final quiz statistics charts"
    description = widget.accessibleDescription()
    for phrase in ("Overall answer accuracy", "by topic", "Response times", "Round 1, Round 2"):
        assert phrase in description


def test_tabs_are_scrollable_pages_in_a_fixed_order(qapp):
    """Title: Five tabs, each a scroll area that never clips its charts.

    Situation: A fresh dashboard.
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - Small windows must scroll instead of hiding charts or pushing the
      window controls out of view.
    Expected: Overview, Topics, Timing, Rounds, Review; every page is a
    resizable QScrollArea.
    """
    widget = build(qapp, play_game())

    titles = [widget.tabs.tabText(i) for i in range(widget.tabs.count())]
    assert titles == ["Overview", "Topics", "Timing", "Rounds", "Review"]
    for index in range(widget.tabs.count()):
        page = widget.tabs.widget(index)
        assert isinstance(page, QScrollArea) and page.widgetResizable()


# --------------------------------------------------------------- overview tab


def test_accuracy_donut_lists_correct_and_incorrect_counts(qapp, two_round_stats):
    """Title: The donut shows correct versus incorrect answers.

    Situation: 42 correct and 6 incorrect answers over two rounds.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Slice labels carry the counts and the chart title the percentage.
    Expected: Slices 'Correct: 42' (42) and 'Incorrect: 6' (6); title
    'Overall accuracy: 88%'.
    """
    widget = build(qapp, two_round_stats)
    view = widget.accuracy_chart_view

    slices = series_of(view)[0].slices()
    assert [(s.label(), s.value()) for s in slices] == [("Correct: 42", 42.0), ("Incorrect: 6", 6.0)]
    assert view.chart().title() == "Overall accuracy: 88%"
    assert view.accessibleName() == "Overall answer accuracy"


def test_difficulty_accuracy_chart_matches_the_statistics(qapp, two_round_stats):
    """Title: The difficulty chart plots accuracy per level.

    Situation: Misses fall on the first six questions (two per level).
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Categories are Easy, Medium, Hard; values are whole percentages.
    Expected: Bars equal the DifficultyStatistics accuracy values.
    """
    widget = build(qapp, two_round_stats)
    view = widget.difficulty_chart_view

    expected = [float(d.accuracy_percent) for d in two_round_stats.difficulty_results]
    assert bar_values(series_of(view)[0].barSets()[0]) == expected
    assert axes_of(view, Qt.Orientation.Horizontal)[0].categories() == [
        DIFFICULTY_NAMES[d] for d in SUPPORTED_DIFFICULTIES
    ]
    assert series_of(view)[0].isLabelsVisible()


def test_topic_accuracy_chart_lists_the_first_topic_on_top(qapp, two_round_stats):
    """Title: The horizontal topic chart is reversed so topic 1 is on top.

    Situation: Six topics with different accuracies.
    Coverage: EQUIVALENCE, INTEGRATION
    Detail:
    - Horizontal bar charts draw bottom-up; the data are reversed to keep the
      topic order of the rest of the UI.
    Expected: Categories and values are in reverse topic order.
    """
    widget = build(qapp, two_round_stats)
    view = widget.topic_accuracy_chart_view

    results = list(reversed(two_round_stats.topic_results))
    assert axes_of(view, Qt.Orientation.Vertical)[0].categories() == [TOPIC_NAMES[r.topic] for r in results]
    assert bar_values(series_of(view)[0].barSets()[0]) == [float(r.accuracy_percent) for r in results]


# ------------------------------------------------------------------ topics tab


def test_topic_chart_stacks_correct_and_incorrect_answers(qapp, two_round_stats):
    """Title: The topic chart stacks correct and incorrect counts per topic.

    Situation: Two rounds; every topic answered 8 times.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Categories use the compact topic names; the value axis covers the
      largest topic total.
    Expected: Series 'Correct' and 'Incorrect' equal the TopicStatistics
    values and every stack adds up to 8.
    """
    widget = build(qapp, two_round_stats)
    view = widget.topic_chart_view

    bar_sets = {s.label(): bar_values(s) for s in series_of(view)[0].barSets()}
    assert bar_sets["Correct"] == [r.correct_count for r in two_round_stats.topic_results]
    assert bar_sets["Incorrect"] == [r.incorrect_count for r in two_round_stats.topic_results]
    assert all(c + i == 8 for c, i in zip(bar_sets["Correct"], bar_sets["Incorrect"]))
    assert axes_of(view, Qt.Orientation.Horizontal)[0].categories() == [
        TOPIC_CHART_NAMES[t] for t in SUPPORTED_TOPICS
    ]
    assert axes_of(view, Qt.Orientation.Vertical)[0].max() >= 8
    assert view.accessibleDescription() == ", ".join(TOPIC_NAMES[t] for t in SUPPORTED_TOPICS)


def test_topic_table_lists_every_topic(qapp, two_round_stats):
    """Title: The topic table repeats the chart numbers as text.

    Situation: Two rounds, six topics.
    Coverage: STATEMENT, BRANCH, MCDC
    Detail:
    - Table decisions 'stretch = not wide_first or column in (0, last)' and
      'column > 0 and not (wide_first and column == last)': this table has
      wide_first False, giving (T,-) for stretching of every column and the
      centre-aligned numeric columns.
    Expected: Six rows with topic name, counts, accuracy, and average time;
    all columns stretch.
    """
    widget = build(qapp, two_round_stats)
    table = widget.topic_table

    assert table.rowCount() == 6 and table.columnCount() == 5
    first = [table.item(0, c).text() for c in range(5)]
    result = two_round_stats.topic_results[0]
    assert first == [
        "Testing", str(result.correct_count), str(result.incorrect_count),
        f"{result.accuracy_percent}%", f"{result.average_response_time:.1f} s",
    ]
    header = table.horizontalHeader()
    assert all(header.sectionResizeMode(c) == QHeaderView.ResizeMode.Stretch for c in range(5))
    assert table.item(0, 1).textAlignment() & Qt.AlignmentFlag.AlignCenter
    assert not (table.item(0, 0).textAlignment() & Qt.AlignmentFlag.AlignHCenter)


# ------------------------------------------------------------------ timing tab


def test_response_time_chart_plots_every_answer_of_the_latest_round(qapp, two_round_stats):
    """Title: The timeline shows one point per answer with threshold lines.

    Situation: Round 2 times are 1.0, 1.5, ... 12.5 s (0.5 s steps).
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Connecting line, correct and incorrect markers (round 2 has no wrong
      answers), the 10-second slow threshold, and the average line.
    Expected: 24 timeline points with the real times; 24 correct, 0 incorrect
    markers; threshold at y = 10; average line at the mean; legend entries.
    """
    widget = build(qapp, two_round_stats)
    view = widget.question_time_chart_view

    by_name = {s.name(): s for s in series_of(view)}
    times = [1.0 + i * 0.5 for i in range(24)]
    assert [p[1] for p in points(by_name["Response time"])] == times
    assert len(points(by_name["Correct"])) == 24 and points(by_name["Incorrect"]) == []
    assert {y for _x, y in points(by_name["Slow answer (10 s)"])} == {10.0}
    average = sum(times) / 24
    average_name = f"Average ({average:.1f} s)"
    assert {round(y, 6) for _x, y in points(by_name[average_name])} == {round(average, 6)}
    assert "round 2" in view.chart().title()


def test_response_time_chart_separates_wrong_answers_and_scales_the_axes(qapp):
    """Title: Wrong answers get their own markers; the axes fit extreme times.

    Situation: One round where answers 0 and 5 are wrong and one answer takes
    600 s (beyond the default 12-second scale).
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - The y-axis must grow with the slowest answer; the x-axis spans
      questions 0.5 to 24.5 so edge markers are not clipped.
    Expected: Two incorrect markers at x = 1 and 6; y maximum >= 600; x range
    0.5-24.5 with a tick interval of 2 for 24 questions.
    """
    stats = play_game((frozenset({0, 5}),), lambda r, i: 600.0 if i == 9 else 2.0)
    widget = build(qapp, stats)
    view = widget.question_time_chart_view

    incorrect = next(s for s in series_of(view) if s.name() == "Incorrect")
    assert [x for x, _y in points(incorrect)] == [1.0, 6.0]
    x_axis = axes_of(view, Qt.Orientation.Horizontal)[0]
    y_axis = axes_of(view, Qt.Orientation.Vertical)[0]
    assert (x_axis.min(), x_axis.max(), x_axis.tickInterval()) == (0.5, 24.5, 2.0)
    assert y_axis.max() >= 600.0


@pytest.mark.parametrize(
    ("answer_count", "interval"), [(12, 1.0), (13, 2.0)], ids=["12-questions", "13-questions"]
)
def test_response_time_axis_tick_interval_changes_above_twelve_answers(qapp, answer_count, interval):
    """Title: The question axis labels every question up to 12, then every second.

    Situation: Rounds with 12 and 13 answers (boundary of the 'count <= 12'
    decision).
    Coverage: BOUNDARY, BRANCH
    Detail:
    - Built from hand-made records, because a real session always has 24.
    Expected: Tick interval 1.0 for 12 answers and 2.0 for 13.
    """
    bank = make_bank()
    items = [QuestionItem(i, bank[i % len(bank)]) for i in range(answer_count)]
    result = calculate_round_result(
        tuple(AnswerRecord(item, "A", True, 1.0 + i, 1) for i, item in enumerate(items))
    )
    widget = StatisticsWidget(build_game_statistics([result]))

    x_axis = axes_of(widget.question_time_chart_view, Qt.Orientation.Horizontal)[0]
    assert x_axis.tickInterval() == interval


def test_average_time_charts_use_the_statistics(qapp, two_round_stats):
    """Title: Topic and difficulty time charts show mean response times.

    Situation: Two rounds with growing times.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Values are rounded to two decimals for display; the topic chart is
      reversed for the horizontal layout; the value axis covers at least the
      10-second slow threshold.
    Expected: Series values equal the rounded averages; axis max >= 10.
    """
    widget = build(qapp, two_round_stats)

    topic_values = bar_values(series_of(widget.topic_time_chart_view)[0].barSets()[0])
    expected = [round(r.average_response_time, 2) for r in reversed(two_round_stats.topic_results)]
    assert topic_values == pytest.approx(expected)
    assert axes_of(widget.topic_time_chart_view, Qt.Orientation.Vertical)[0].categories() == [
        TOPIC_CHART_NAMES[r.topic] for r in reversed(two_round_stats.topic_results)
    ]
    difficulty_values = bar_values(series_of(widget.difficulty_time_chart_view)[0].barSets()[0])
    assert difficulty_values == pytest.approx(
        [round(d.average_response_time, 2) for d in two_round_stats.difficulty_results]
    )
    for view in (widget.topic_time_chart_view, widget.difficulty_time_chart_view):
        value_axis = [a for a in view.chart().axes() if isinstance(a, QValueAxis)][0]
        assert value_axis.max() >= 10.0


# ------------------------------------------------------------------ rounds tab


def test_trend_chart_plots_accuracy_and_weighted_score_per_round(qapp, two_round_stats):
    """Title: The trend chart has one point per round for two measures.

    Situation: Round 1 at 75% accuracy, round 2 at 100%.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - Only the accuracy line shows point labels (the weighted line would
      overlap them); both lines mark their points.
    Expected: Accuracy points (1, 75) and (2, 100); weighted points equal the
    round weighted percentages; x range 0.5-2.5.
    """
    widget = build(qapp, two_round_stats)
    view = widget.trend_chart_view

    by_name = {s.name(): s for s in series_of(view)}
    assert points(by_name["Accuracy (%)"]) == [(1.0, 75.0), (2.0, 100.0)]
    assert [y for _x, y in points(by_name["Weighted score (%)"])] == [
        float(r.weighted_percent) for r in two_round_stats.round_scores
    ]
    assert by_name["Accuracy (%)"].pointLabelsVisible()
    assert not by_name["Weighted score (%)"].pointLabelsVisible()
    x_axis = axes_of(view, Qt.Orientation.Horizontal)[0]
    assert (x_axis.min(), x_axis.max()) == (0.5, 2.5)


def test_trend_chart_with_a_single_round_keeps_its_point_visible(qapp):
    """Title: One round gives one centred point, not an empty chart.

    Situation: A single completed round.
    Coverage: BOUNDARY
    Detail:
    - The x range is 0.5-1.5 so the lone point is not on the axis edge.
    Expected: One point per line at x = 1; range 0.5-1.5.
    """
    widget = build(qapp, play_game())
    view = widget.trend_chart_view

    assert [len(points(s)) for s in series_of(view)] == [1, 1]
    x_axis = axes_of(view, Qt.Orientation.Horizontal)[0]
    assert (x_axis.min(), x_axis.max()) == (0.5, 1.5)


def test_cumulative_chart_adds_up_points_round_by_round(qapp, two_round_stats):
    """Title: Cumulative earned and possible points grow with each round.

    Situation: Two rounds; round 2 earns the full possible points.
    Coverage: STATEMENT, INTEGRATION
    Detail:
    - The 'Earned' and 'Possible' bars are running totals after each round.
    Expected: Earned [r1, r1 + r2], possible [m1, m1 + m2]; the second
    earned value is higher than the first; categories 'After round N'.
    """
    widget = build(qapp, two_round_stats)
    view = widget.cumulative_chart_view

    rounds = two_round_stats.round_scores
    sets = {s.label(): bar_values(s) for s in series_of(view)[0].barSets()}
    assert sets["Earned"] == [rounds[0].earned_points, rounds[0].earned_points + rounds[1].earned_points]
    assert sets["Possible"] == [rounds[0].maximum_points, rounds[0].maximum_points + rounds[1].maximum_points]
    assert sets["Earned"][1] > sets["Earned"][0]
    assert axes_of(view, Qt.Orientation.Horizontal)[0].categories() == ["After round 1", "After round 2"]


def test_round_table_lists_each_round(qapp, two_round_stats):
    """Title: The round table gives the exact numbers of every round.

    Situation: Two rounds (18/24 then 24/24).
    Coverage: STATEMENT, EQUIVALENCE
    Detail:
    - Columns: round, correct, accuracy, points, weighted percent, mean time.
    Expected: Row 1 starts 'Round 1', '18 of 24', '75%'; row 2 'Round 2',
    '24 of 24', '100%'.
    """
    widget = build(qapp, two_round_stats)
    table = widget.round_table

    assert table.rowCount() == 2
    assert [table.item(0, c).text() for c in range(3)] == ["Round 1", "18 of 24", "75%"]
    assert [table.item(1, c).text() for c in range(3)] == ["Round 2", "24 of 24", "100%"]


# ------------------------------------------------------------------ review tab


def test_review_table_lists_missed_questions_with_their_answers(qapp):
    """Title: The review tab shows what was missed and the right answer.

    Situation: One round with questions 0 and 1 answered wrongly.
    Coverage: STATEMENT, BRANCH, MCDC
    Detail:
    - Table decisions: with wide_first True the first and last columns stretch
      (column in (0, last)) and the middle ones size to content: the
      (F,T) and (F,F) vectors of 'not wide_first or column in (...)', plus
      the last column is left-aligned (wide text) while the middle ones are
      centred - the independence pairs of the alignment decision.
    Expected: Two rows; level, 'miss of attempts', and 'X) text' correct
    answer; the note says the list holds missed questions.
    """
    widget = build(qapp, play_game((frozenset({0, 1}),)))

    table = widget.review_table
    assert table.rowCount() == 2
    row = [table.item(0, c).text() for c in range(5)]
    assert row[3] == "1 of 1" and row[4].startswith(("A)", "B)", "C)", "D)"))
    header = table.horizontalHeader()
    modes = [header.sectionResizeMode(c) for c in range(5)]
    assert modes == [
        QHeaderView.ResizeMode.Stretch,
        QHeaderView.ResizeMode.ResizeToContents,
        QHeaderView.ResizeMode.ResizeToContents,
        QHeaderView.ResizeMode.ResizeToContents,
        QHeaderView.ResizeMode.Stretch,
    ]
    assert table.item(0, 1).textAlignment() & Qt.AlignmentFlag.AlignCenter
    assert not (table.item(0, 4).textAlignment() & Qt.AlignmentFlag.AlignHCenter)
    assert widget.review_note.text().startswith("Review list")


def test_review_tab_celebrates_a_perfect_game(qapp):
    """Title: Without misses the review tab says so.

    Situation: A perfect single round.
    Coverage: BRANCH, BOUNDARY
    Detail:
    - False branch of the 'missed questions exist' conditional and the empty
      table boundary.
    Expected: Zero review rows and the 'No missed questions' note.
    """
    widget = build(qapp, play_game())

    assert widget.review_table.rowCount() == 0
    assert "No missed questions" in widget.review_note.text()


def test_slowest_question_table_has_five_rows_ordered_by_time(qapp, two_round_stats):
    """Title: The slowest-question table lists the five slowest questions.

    Situation: Two rounds; later questions are slower.
    Coverage: BOUNDARY, EQUIVALENCE
    Detail:
    - Boundary: 24 candidates, 5 rows, longest average time first.
    Expected: Five rows with decreasing 'N.N s' values.
    """
    widget = build(qapp, two_round_stats)
    table = widget.slow_table

    assert table.rowCount() == 5
    times = [float(table.item(r, 3).text().split()[0]) for r in range(5)]
    assert times == sorted(times, reverse=True)


# --------------------------------------------------------------------- render


@pytest.mark.parametrize(
    "tab_index", [0, 1, 2, 3, 4], ids=["overview", "topics", "timing", "rounds", "review"]
)
def test_every_tab_renders_offscreen(qapp, two_round_stats, tab_index):
    """Title: Each tab can be painted into an image without errors.

    Situation: The two-round dashboard is rendered at 960x640 per tab.
    Coverage: INTEGRATION, STATEMENT
    Detail:
    - Painting exercises the Qt Charts layout of every series type (pie, bars,
      stacked bars, horizontal bars, lines, scatter) and the tables, without
      comparing fragile pixels - only that the image has more than one colour.
    Expected: A non-null image containing at least two distinct pixel colours.
    """
    widget = build(qapp, two_round_stats)
    widget.show()
    widget.tabs.setCurrentIndex(tab_index)
    qapp.processEvents()
    image = QImage(widget.size(), QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.white)
    painter = QPainter(image)
    widget.render(painter)
    painter.end()

    assert not image.isNull()
    colours = {
        image.pixel(x, y) for x in range(0, image.width(), 37) for y in range(0, image.height(), 29)
    }
    assert len(colours) > 1
    widget.close()
