# Stage Four - test report

**Result: FAILED**  
260 of 296 test executions passed (87.8%). 36 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-27 00:01:30 CET |
| Git revision | 5fc7aac (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 6.13 s |
| Test cases (functions) | 124 |
| Test executions (incl. parameter sets) | 296 |

Full reports of this run: [HTML](stage_four_test_report.html), [PDF](stage_four_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 260 | `##################..` 87.8% |
| FAIL | 36 | `##..................` 12.2% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `###################.` 97.1% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 97.6% (41/42 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

**Coverage gate failures:**

- statement coverage 97.1% is below the required 100.0%
- MC/DC coverage 97.6% is below the required 100.0%

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_four/main.py | 21/21 | 2/2 | 0/0 |
| stage_four/main_window.py | 386/388 | 36/36 | 7/8 |
| stage_four/question_loader.py | 89/89 | 40/40 | 12/12 |
| stage_four/quiz_engine.py | 323/323 | 64/64 | 22/22 |
| stage_four/statistics_widget.py | 56/80 | 0/0 | 0/0 |

Missed in stage_four/main_window.py: lines [489, 572], branches -.

Missed in stage_four/statistics_widget.py: lines [98, 102, 114, 119, 122, 125, 128, 131, 136, 145, 150, 153, 157, 160, 163, 166, 169, 172, 175, 185, 197, 201, 205, 209], branches -.

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_main_window](groups/test_main_window.md) | 28 | 30 | 20 | 10 | 0 | 0 | FAIL |
| [test_question_loader](groups/test_question_loader.md) | 22 | 92 | 92 | 0 | 0 | 0 | PASS |
| [test_quiz_engine](groups/test_quiz_engine.md) | 53 | 148 | 148 | 0 | 0 | 0 | PASS |
| [test_statistics_widget](groups/test_statistics_widget.md) | 21 | 26 | 0 | 26 | 0 | 0 | FAIL |

Group descriptions:

- **test_main_window**: 20 of 30 executions passed across 28 test cases. Not successful: test_retry_bonus_chip_appears_in_the_next_round, test_next_key_is_ignored_on_the_statistics_page, test_two_rounds_reach_the_statistics_page_and_replay, test_statistics_controls_stay_visible_at_the_minimum_window_size, test_insight_text_names_best_and_worst_topics_and_the_change, test_insight_text_for_equal_topics_and_for_a_decline, test_this_round_score_is_shown_on_the_statistics_page, test_quit_button_closes_the_window_and_stops_the_timer, test_actions_before_the_game_started_raise_clear_errors, test_submitting_after_the_round_is_complete_is_rejected.
- **test_question_loader**: 92 of 92 executions passed across 22 test cases. All test cases in this group were successful.
- **test_quiz_engine**: 148 of 148 executions passed across 53 test cases. All test cases in this group were successful.
- **test_statistics_widget**: 0 of 26 executions passed across 21 test cases. Not successful: test_kpi_cards_show_the_headline_numbers_of_one_round, test_kpi_cards_show_the_change_between_rounds, test_widget_is_labelled_for_accessibility, test_tabs_are_scrollable_pages_in_a_fixed_order, test_accuracy_donut_lists_correct_and_incorrect_counts, test_difficulty_accuracy_chart_matches_the_statistics, test_topic_accuracy_chart_lists_the_first_topic_on_top, test_topic_chart_stacks_correct_and_incorrect_answers, test_topic_table_lists_every_topic, test_response_time_chart_plots_every_answer_of_the_latest_round, test_response_time_chart_separates_wrong_answers_and_scales_the_axes, test_response_time_axis_tick_interval_changes_above_twelve_answers, test_average_time_charts_use_the_statistics, test_trend_chart_plots_accuracy_and_weighted_score_per_round, test_trend_chart_with_a_single_round_keeps_its_point_visible, test_cumulative_chart_adds_up_points_round_by_round, test_round_table_lists_each_round, test_review_table_lists_missed_questions_with_their_answers, test_review_tab_celebrates_a_perfect_game, test_slowest_question_table_has_five_rows_ordered_by_time, test_every_tab_renders_offscreen.

## Test cases by coverage technique

| Technique | Test cases | Executions | Description |
| --- | ---: | ---: | --- |
| STATEMENT | 39 | 45 | Executes every statement of the unit under test at least once. |
| BRANCH | 76 | 220 | Takes both the true and the false outcome of a decision. |
| MCDC | 30 | 127 | Modified condition/decision coverage: shows that one condition independently changes the decision outcome (an independence pair). |
| BOUNDARY | 46 | 171 | Exercises values on, just below, and just above a limit. |
| EQUIVALENCE | 49 | 150 | Represents a whole class of inputs that must behave alike. |
| INTEGRATION | 29 | 37 | Exercises several units or the user interface together. |

## Unsuccessful tests

- `test_main_window::test_retry_bonus_chip_appears_in_the_next_round`
  - `no parameters`: failed
- `test_main_window::test_next_key_is_ignored_on_the_statistics_page`
  - `no parameters`: failed
- `test_main_window::test_two_rounds_reach_the_statistics_page_and_replay`
  - `no parameters`: failed
- `test_main_window::test_statistics_controls_stay_visible_at_the_minimum_window_size`
  - `no parameters`: failed
- `test_main_window::test_insight_text_names_best_and_worst_topics_and_the_change`
  - `no parameters`: failed
- `test_main_window::test_insight_text_for_equal_topics_and_for_a_decline`
  - `no parameters`: failed
- `test_main_window::test_this_round_score_is_shown_on_the_statistics_page`
  - `no parameters`: failed
- `test_main_window::test_quit_button_closes_the_window_and_stops_the_timer`
  - `no parameters`: failed
- `test_main_window::test_actions_before_the_game_started_raise_clear_errors`
  - `no parameters`: failed
- `test_main_window::test_submitting_after_the_round_is_complete_is_rejected`
  - `no parameters`: failed
- `test_statistics_widget::test_kpi_cards_show_the_headline_numbers_of_one_round`
  - `no parameters`: failed
- `test_statistics_widget::test_kpi_cards_show_the_change_between_rounds`
  - `no parameters`: failed
- `test_statistics_widget::test_widget_is_labelled_for_accessibility`
  - `no parameters`: failed
- `test_statistics_widget::test_tabs_are_scrollable_pages_in_a_fixed_order`
  - `no parameters`: failed
- `test_statistics_widget::test_accuracy_donut_lists_correct_and_incorrect_counts`
  - `no parameters`: failed
- `test_statistics_widget::test_difficulty_accuracy_chart_matches_the_statistics`
  - `no parameters`: failed
- `test_statistics_widget::test_topic_accuracy_chart_lists_the_first_topic_on_top`
  - `no parameters`: failed
- `test_statistics_widget::test_topic_chart_stacks_correct_and_incorrect_answers`
  - `no parameters`: failed
- `test_statistics_widget::test_topic_table_lists_every_topic`
  - `no parameters`: failed
- `test_statistics_widget::test_response_time_chart_plots_every_answer_of_the_latest_round`
  - `no parameters`: failed
- `test_statistics_widget::test_response_time_chart_separates_wrong_answers_and_scales_the_axes`
  - `no parameters`: failed
- `test_statistics_widget::test_response_time_axis_tick_interval_changes_above_twelve_answers`
  - `12-questions`: failed
  - `13-questions`: failed
- `test_statistics_widget::test_average_time_charts_use_the_statistics`
  - `no parameters`: failed
- `test_statistics_widget::test_trend_chart_plots_accuracy_and_weighted_score_per_round`
  - `no parameters`: failed
- `test_statistics_widget::test_trend_chart_with_a_single_round_keeps_its_point_visible`
  - `no parameters`: failed
- `test_statistics_widget::test_cumulative_chart_adds_up_points_round_by_round`
  - `no parameters`: failed
- `test_statistics_widget::test_round_table_lists_each_round`
  - `no parameters`: failed
- `test_statistics_widget::test_review_table_lists_missed_questions_with_their_answers`
  - `no parameters`: failed
- `test_statistics_widget::test_review_tab_celebrates_a_perfect_game`
  - `no parameters`: failed
- `test_statistics_widget::test_slowest_question_table_has_five_rows_ordered_by_time`
  - `no parameters`: failed
- `test_statistics_widget::test_every_tab_renders_offscreen`
  - `overview`: failed
  - `topics`: failed
  - `timing`: failed
  - `rounds`: failed
  - `review`: failed
