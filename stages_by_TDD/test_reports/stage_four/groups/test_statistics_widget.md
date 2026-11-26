# Test group: test_statistics_widget

Source: `stage_four/tests/test_statistics_widget.py`  
Run: 2026-11-27 00:01:06 CET (revision 59f854c (working tree has uncommitted changes))

Statistics dashboard: chart data, labels, tables, and rendering.

Unit under test: ``statistics_widget.StatisticsWidget`` fed with statistics of real engine games. The tests assert the numbers inside the Qt Charts series, axes, tables, and KPI cards (not pixels) and render every tab offscreen to prove that the widgets can be painted. All data comes from the pure engine with controlled answers and times, so nothing is random.

**Status: FAIL** - 0 of 26 executions passed across 21 test cases. Not successful: test_kpi_cards_show_the_headline_numbers_of_one_round, test_kpi_cards_show_the_change_between_rounds, test_widget_is_labelled_for_accessibility, test_tabs_are_scrollable_pages_in_a_fixed_order, test_accuracy_donut_lists_correct_and_incorrect_counts, test_difficulty_accuracy_chart_matches_the_statistics, test_topic_accuracy_chart_lists_the_first_topic_on_top, test_topic_chart_stacks_correct_and_incorrect_answers, test_topic_table_lists_every_topic, test_response_time_chart_plots_every_answer_of_the_latest_round, test_response_time_chart_separates_wrong_answers_and_scales_the_axes, test_response_time_axis_tick_interval_changes_above_twelve_answers, test_average_time_charts_use_the_statistics, test_trend_chart_plots_accuracy_and_weighted_score_per_round, test_trend_chart_with_a_single_round_keeps_its_point_visible, test_cumulative_chart_adds_up_points_round_by_round, test_round_table_lists_each_round, test_review_table_lists_missed_questions_with_their_answers, test_review_tab_celebrates_a_perfect_game, test_slowest_question_table_has_five_rows_ordered_by_time, test_every_tab_renders_offscreen.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | 18 | 0 | 26 |

`....................` 0/26 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_kpi_cards_show_the_headline_numbers_of_one_round](#test_kpi_cards_show_the_headline_numbers_of_one_round) | STATEMENT, BRANCH, INTEGRATION | 1 | FAIL |
| [test_kpi_cards_show_the_change_between_rounds](#test_kpi_cards_show_the_change_between_rounds) | BRANCH, INTEGRATION | 1 | ERROR |
| [test_widget_is_labelled_for_accessibility](#test_widget_is_labelled_for_accessibility) | STATEMENT, EQUIVALENCE | 1 | ERROR |
| [test_tabs_are_scrollable_pages_in_a_fixed_order](#test_tabs_are_scrollable_pages_in_a_fixed_order) | STATEMENT, EQUIVALENCE | 1 | FAIL |
| [test_accuracy_donut_lists_correct_and_incorrect_counts](#test_accuracy_donut_lists_correct_and_incorrect_counts) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_difficulty_accuracy_chart_matches_the_statistics](#test_difficulty_accuracy_chart_matches_the_statistics) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_topic_accuracy_chart_lists_the_first_topic_on_top](#test_topic_accuracy_chart_lists_the_first_topic_on_top) | EQUIVALENCE, INTEGRATION | 1 | ERROR |
| [test_topic_chart_stacks_correct_and_incorrect_answers](#test_topic_chart_stacks_correct_and_incorrect_answers) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_topic_table_lists_every_topic](#test_topic_table_lists_every_topic) | STATEMENT, BRANCH, MCDC | 1 | ERROR |
| [test_response_time_chart_plots_every_answer_of_the_latest_round](#test_response_time_chart_plots_every_answer_of_the_latest_round) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_response_time_chart_separates_wrong_answers_and_scales_the_axes](#test_response_time_chart_separates_wrong_answers_and_scales_the_axes) | BOUNDARY, EQUIVALENCE | 1 | FAIL |
| [test_response_time_axis_tick_interval_changes_above_twelve_answers](#test_response_time_axis_tick_interval_changes_above_twelve_answers) | BOUNDARY, BRANCH | 2 | FAIL |
| [test_average_time_charts_use_the_statistics](#test_average_time_charts_use_the_statistics) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_trend_chart_plots_accuracy_and_weighted_score_per_round](#test_trend_chart_plots_accuracy_and_weighted_score_per_round) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_trend_chart_with_a_single_round_keeps_its_point_visible](#test_trend_chart_with_a_single_round_keeps_its_point_visible) | BOUNDARY | 1 | FAIL |
| [test_cumulative_chart_adds_up_points_round_by_round](#test_cumulative_chart_adds_up_points_round_by_round) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_round_table_lists_each_round](#test_round_table_lists_each_round) | STATEMENT, EQUIVALENCE | 1 | ERROR |
| [test_review_table_lists_missed_questions_with_their_answers](#test_review_table_lists_missed_questions_with_their_answers) | STATEMENT, BRANCH, MCDC | 1 | FAIL |
| [test_review_tab_celebrates_a_perfect_game](#test_review_tab_celebrates_a_perfect_game) | BRANCH, BOUNDARY | 1 | FAIL |
| [test_slowest_question_table_has_five_rows_ordered_by_time](#test_slowest_question_table_has_five_rows_ordered_by_time) | BOUNDARY, EQUIVALENCE | 1 | ERROR |
| [test_every_tab_renders_offscreen](#test_every_tab_renders_offscreen) | INTEGRATION, STATEMENT | 5 | ERROR |

## test_kpi_cards_show_the_headline_numbers_of_one_round

**The six KPI cards summarise a single perfect round.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, INTEGRATION

Test situation:

One round, all 24 answers correct at 2.0 s each.

Why this test exists and what it covers:

- Accuracy, weighted score, average time, fastest/slowest, streak, and round count come straight from GameStatistics.
- A single round has no accuracy change, so the caption says 'first round' (true branch of the change-is-None conditional).

Expected result:

100%, 100%, '2.0 s', '2.0 / 2.0 s', '24', '1', 'first round'.

Failure ``:

```text
tests/test_statistics_widget.py:115: in test_kpi_cards_show_the_headline_numbers_of_one_round
    widget = build(qapp, play_game())
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_kpi_cards_show_the_change_between_rounds

**With two rounds the rounds card shows the accuracy change.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH, INTEGRATION

Test situation:

Round 1 had 18 of 24 correct (75%), round 2 24 of 24 (100%).

Why this test exists and what it covers:

- False branch of the change-is-None conditional: '+25 pts vs round 1'.

Expected result:

Rounds card '2' with '+25 pts vs round 1'; accuracy 88% (42 of 48).

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_widget_is_labelled_for_accessibility

**The dashboard has an accessible name and description.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

A two-round dashboard.

Why this test exists and what it covers:

- Screen readers and tests rely on the names instead of pixels; the description lists the charts and every completed round.

Expected result:

Name 'Final quiz statistics charts'; description mentions the accuracy, topic, timing charts and 'Round 2'.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_tabs_are_scrollable_pages_in_a_fixed_order

**Five tabs, each a scroll area that never clips its charts.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

A fresh dashboard.

Why this test exists and what it covers:

- Small windows must scroll instead of hiding charts or pushing the window controls out of view.

Expected result:

Overview, Topics, Timing, Rounds, Review; every page is a resizable QScrollArea.

Failure ``:

```text
tests/test_statistics_widget.py:178: in test_tabs_are_scrollable_pages_in_a_fixed_order
    widget = build(qapp, play_game())
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_accuracy_donut_lists_correct_and_incorrect_counts

**The donut shows correct versus incorrect answers.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

42 correct and 6 incorrect answers over two rounds.

Why this test exists and what it covers:

- Slice labels carry the counts and the chart title the percentage.

Expected result:

Slices 'Correct: 42' (42) and 'Incorrect: 6' (6); title 'Overall accuracy: 88%'.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_difficulty_accuracy_chart_matches_the_statistics

**The difficulty chart plots accuracy per level.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Misses fall on the first six questions (two per level).

Why this test exists and what it covers:

- Categories are Easy, Medium, Hard; values are whole percentages.

Expected result:

Bars equal the DifficultyStatistics accuracy values.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_topic_accuracy_chart_lists_the_first_topic_on_top

**The horizontal topic chart is reversed so topic 1 is on top.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE, INTEGRATION

Test situation:

Six topics with different accuracies.

Why this test exists and what it covers:

- Horizontal bar charts draw bottom-up; the data are reversed to keep the topic order of the rest of the UI.

Expected result:

Categories and values are in reverse topic order.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_topic_chart_stacks_correct_and_incorrect_answers

**The topic chart stacks correct and incorrect counts per topic.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Two rounds; every topic answered 8 times.

Why this test exists and what it covers:

- Categories use the compact topic names; the value axis covers the largest topic total.

Expected result:

Series 'Correct' and 'Incorrect' equal the TopicStatistics values and every stack adds up to 8.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_topic_table_lists_every_topic

**The topic table repeats the chart numbers as text.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, MCDC

Test situation:

Two rounds, six topics.

Why this test exists and what it covers:

- Table decisions 'stretch = not wide_first or column in (0, last)' and 'column > 0 and not (wide_first and column == last)': this table has wide_first False, giving (T,-) for stretching of every column and the centre-aligned numeric columns.

Expected result:

Six rows with topic name, counts, accuracy, and average time; all columns stretch.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_response_time_chart_plots_every_answer_of_the_latest_round

**The timeline shows one point per answer with threshold lines.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Round 2 times are 1.0, 1.5, ... 12.5 s (0.5 s steps).

Why this test exists and what it covers:

- Connecting line, correct and incorrect markers (round 2 has no wrong answers), the 10-second slow threshold, and the average line.

Expected result:

24 timeline points with the real times; 24 correct, 0 incorrect markers; threshold at y = 10; average line at the mean; legend entries.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_response_time_chart_separates_wrong_answers_and_scales_the_axes

**Wrong answers get their own markers; the axes fit extreme times.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

One round where answers 0 and 5 are wrong and one answer takes 600 s (beyond the default 12-second scale).

Why this test exists and what it covers:

- The y-axis must grow with the slowest answer; the x-axis spans questions 0.5 to 24.5 so edge markers are not clipped.

Expected result:

Two incorrect markers at x = 1 and 6; y maximum >= 600; x range 0.5-24.5 with a tick interval of 2 for 24 questions.

Failure ``:

```text
tests/test_statistics_widget.py:344: in test_response_time_chart_separates_wrong_answers_and_scales_the_axes
    stats = play_game((frozenset({0, 5}),), lambda r, i: 600.0 if i == 9 else 2.0)
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_response_time_axis_tick_interval_changes_above_twelve_answers

**The question axis labels every question up to 12, then every second.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Rounds with 12 and 13 answers (boundary of the 'count <= 12' decision).

Why this test exists and what it covers:

- Built from hand-made records, because a real session always has 24.

Expected result:

Tick interval 1.0 for 12 answers and 2.0 for 13.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 12-questions | FAIL | 1.1 ms |
| 13-questions | FAIL | 1.2 ms |

</details>

Failure `12-questions`:

```text
tests/test_statistics_widget.py:374: in test_response_time_axis_tick_interval_changes_above_twelve_answers
    widget = StatisticsWidget(build_game_statistics([result]))
quiz_engine.py:339: in build_game_statistics
    raise NotImplementedError("build_game_statistics is not implemented yet.")
E   NotImplementedError: build_game_statistics is not implemented yet.
```

Failure `13-questions`:

```text
tests/test_statistics_widget.py:374: in test_response_time_axis_tick_interval_changes_above_twelve_answers
    widget = StatisticsWidget(build_game_statistics([result]))
quiz_engine.py:339: in build_game_statistics
    raise NotImplementedError("build_game_statistics is not implemented yet.")
E   NotImplementedError: build_game_statistics is not implemented yet.
```

## test_average_time_charts_use_the_statistics

**Topic and difficulty time charts show mean response times.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Two rounds with growing times.

Why this test exists and what it covers:

- Values are rounded to two decimals for display; the topic chart is reversed for the horizontal layout; the value axis covers at least the 10-second slow threshold.

Expected result:

Series values equal the rounded averages; axis max >= 10.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_trend_chart_plots_accuracy_and_weighted_score_per_round

**The trend chart has one point per round for two measures.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Round 1 at 75% accuracy, round 2 at 100%.

Why this test exists and what it covers:

- Only the accuracy line shows point labels (the weighted line would overlap them); both lines mark their points.

Expected result:

Accuracy points (1, 75) and (2, 100); weighted points equal the round weighted percentages; x range 0.5-2.5.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_trend_chart_with_a_single_round_keeps_its_point_visible

**One round gives one centred point, not an empty chart.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY

Test situation:

A single completed round.

Why this test exists and what it covers:

- The x range is 0.5-1.5 so the lone point is not on the axis edge.

Expected result:

One point per line at x = 1; range 0.5-1.5.

Failure ``:

```text
tests/test_statistics_widget.py:445: in test_trend_chart_with_a_single_round_keeps_its_point_visible
    widget = build(qapp, play_game())
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_cumulative_chart_adds_up_points_round_by_round

**Cumulative earned and possible points grow with each round.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Two rounds; round 2 earns the full possible points.

Why this test exists and what it covers:

- The 'Earned' and 'Possible' bars are running totals after each round.

Expected result:

Earned [r1, r1 + r2], possible [m1, m1 + m2]; the second earned value is higher than the first; categories 'After round N'.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_round_table_lists_each_round

**The round table gives the exact numbers of every round.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

Two rounds (18/24 then 24/24).

Why this test exists and what it covers:

- Columns: round, correct, accuracy, points, weighted percent, mean time.

Expected result:

Row 1 starts 'Round 1', '18 of 24', '75%'; row 2 'Round 2', '24 of 24', '100%'.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_review_table_lists_missed_questions_with_their_answers

**The review tab shows what was missed and the right answer.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, MCDC

Test situation:

One round with questions 0 and 1 answered wrongly.

Why this test exists and what it covers:

- Table decisions: with wide_first True the first and last columns stretch (column in (0, last)) and the middle ones size to content: the (F,T) and (F,F) vectors of 'not wide_first or column in (...)', plus the last column is left-aligned (wide text) while the middle ones are centred - the independence pairs of the alignment decision.

Expected result:

Two rows; level, 'miss of attempts', and 'X) text' correct answer; the note says the list holds missed questions.

Failure ``:

```text
tests/test_statistics_widget.py:509: in test_review_table_lists_missed_questions_with_their_answers
    widget = build(qapp, play_game((frozenset({0, 1}),)))
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_review_tab_celebrates_a_perfect_game

**Without misses the review tab says so.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, BOUNDARY

Test situation:

A perfect single round.

Why this test exists and what it covers:

- False branch of the 'missed questions exist' conditional and the empty table boundary.

Expected result:

Zero review rows and the 'No missed questions' note.

Failure ``:

```text
tests/test_statistics_widget.py:539: in test_review_tab_celebrates_a_perfect_game
    widget = build(qapp, play_game())
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_slowest_question_table_has_five_rows_ordered_by_time

**The slowest-question table lists the five slowest questions.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

Two rounds; later questions are slower.

Why this test exists and what it covers:

- Boundary: 24 candidates, 5 rows, longest average time first.

Expected result:

Five rows with decreasing 'N.N s' values.

Failure ``:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_every_tab_renders_offscreen

**Each tab can be painted into an image without errors.**

- Result: **ERROR** (0 passed, 0 failed, 5 errors, 0 skipped of 5)
- Coverage type: INTEGRATION, STATEMENT

Test situation:

The two-round dashboard is rendered at 960x640 per tab.

Why this test exists and what it covers:

- Painting exercises the Qt Charts layout of every series type (pie, bars, stacked bars, horizontal bars, lines, scatter) and the tables, without comparing fragile pixels - only that the image has more than one colour.

Expected result:

A non-null image containing at least two distinct pixel colours.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| overview | ERROR | 0.6 ms |
| topics | ERROR | 0.6 ms |
| timing | ERROR | 0.7 ms |
| rounds | ERROR | 0.6 ms |
| review | ERROR | 2.1 ms |

</details>

Failure `overview`:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `topics`:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `timing`:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `rounds`:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `review`:

```text
tests/test_statistics_widget.py:68: in two_round_stats
    return play_game(
tests/test_statistics_widget.py:53: in play_game
    engine = QuizEngine(make_bank(), lambda items, count: list(items[:count]), lambda items: None)
quiz_engine.py:375: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```
