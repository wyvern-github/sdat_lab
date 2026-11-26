# Stage Four - test report

**Result: FAILED**  
194 of 296 test executions passed (65.5%). 58 failed and 44 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-27 00:01:06 CET |
| Git revision | 59f854c (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 5.22 s |
| Test cases (functions) | 124 |
| Test executions (incl. parameter sets) | 296 |

Full reports of this run: [HTML](stage_four_test_report.html), [PDF](stage_four_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 194 | `#############.......` 65.5% |
| FAIL | 58 | `####................` 19.6% |
| ERROR | 44 | `###.................` 14.9% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `#################...` 85.1% | 100% | Share of executable statements run by the tests. |
| Branch | `###################.` 97.3% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (26/26 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

**Coverage gate failures:**

- statement coverage 85.1% is below the required 100.0%
- branch coverage 97.3% is below the required 100.0%

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_four/main.py | 11/11 | 2/2 | 0/0 |
| stage_four/main_window.py | 47/69 | 0/0 | 0/0 |
| stage_four/question_loader.py | 89/89 | 40/40 | 12/12 |
| stage_four/quiz_engine.py | 225/253 | 30/32 | 14/14 |
| stage_four/statistics_widget.py | 55/80 | 0/0 | 0/0 |

Missed in stage_four/main_window.py: lines [126, 131, 134, 137, 140, 145, 148, 151, 154, 157, 160, 164, 168, 171, 174, 177, 180, 183, 186, 189, 193, 196], branches -.

Missed in stage_four/quiz_engine.py: lines [164, 168, 173, 174, 175, 179, 183, 334, 343, 349, 353, 357, 363, 379, 383, 387, 391, 395, 399, 403, 408, 413, 418, 422, 431, 435, 439, 442], branches [(173, 174), (173, 175)].

Missed in stage_four/statistics_widget.py: lines [98, 102, 109, 114, 119, 122, 125, 128, 131, 136, 145, 150, 153, 157, 160, 163, 166, 169, 172, 175, 185, 197, 201, 205, 209], branches -.

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_main_window](groups/test_main_window.md) | 28 | 30 | 0 | 4 | 26 | 0 | FAIL |
| [test_question_loader](groups/test_question_loader.md) | 22 | 92 | 92 | 0 | 0 | 0 | PASS |
| [test_quiz_engine](groups/test_quiz_engine.md) | 53 | 148 | 102 | 46 | 0 | 0 | FAIL |
| [test_statistics_widget](groups/test_statistics_widget.md) | 21 | 26 | 0 | 8 | 18 | 0 | FAIL |

Group descriptions:

- **test_main_window**: 0 of 30 executions passed across 28 test cases. Not successful: test_welcome_page_explains_topics_scoring_and_shortcuts, test_start_button_opens_the_first_question, test_question_text_is_centred_and_choices_are_wide_enough, test_click_submits_at_once_and_only_the_clicked_answer_changes, test_correct_answer_feedback_shows_points_and_time, test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus, test_slow_answer_note_starts_exactly_at_ten_seconds, test_timer_label_counts_up_and_turns_amber_at_ten_seconds, test_retry_bonus_chip_appears_in_the_next_round, test_letter_keys_answer_and_enter_or_n_advance, test_keys_do_nothing_on_the_welcome_page_except_enter_starts, test_next_key_is_ignored_on_the_statistics_page, test_long_question_shrinks_its_font_without_moving_the_choices, test_extremely_long_question_falls_back_to_the_smallest_font, test_short_question_keeps_the_base_font_and_empty_text_is_ignored, test_resizing_refits_the_question_only_when_there_is_text, test_two_rounds_reach_the_statistics_page_and_replay, test_statistics_controls_stay_visible_at_the_minimum_window_size, test_insight_text_names_best_and_worst_topics_and_the_change, test_insight_text_for_equal_topics_and_for_a_decline, test_this_round_score_is_shown_on_the_statistics_page, test_quit_button_closes_the_window_and_stops_the_timer, test_actions_before_the_game_started_raise_clear_errors, test_submitting_after_the_round_is_complete_is_rejected, test_default_sampling_shuffling_and_clock_are_the_real_ones, test_startup_error_is_reported_without_starting_the_quiz, test_main_shows_the_window_and_returns_the_event_loop_result, test_main_module_runs_as_a_script.
- **test_question_loader**: 92 of 92 executions passed across 22 test cases. All test cases in this group were successful.
- **test_quiz_engine**: 102 of 148 executions passed across 53 test cases. Not successful: test_new_engine_has_not_started, test_start_round_activates_the_first_question, test_starting_twice_or_after_a_finished_round_is_rejected, test_submitting_before_start_or_after_the_round_is_rejected, test_answers_must_follow_the_question_order, test_engine_rejects_invalid_elapsed_times_without_recording, test_answer_normalisation_and_invalid_answers, test_round_completes_after_the_last_answer, test_continuing_requires_a_finished_round, test_replay_repeats_the_same_24_questions_and_adapts_weights, test_weights_reset_when_the_previous_round_was_good, test_live_points_follow_the_answers_of_the_active_round, test_final_statistics_need_a_completed_round_and_no_active_round, test_engine_with_default_random_functions_builds_a_valid_session, test_shuffle_function_is_used_for_selection_and_every_round, test_statistics_summarise_a_hand_made_round, test_statistics_list_latest_round_answers_in_order, test_missed_questions_are_collected_with_correct_answers, test_slowest_questions_are_limited_to_five_and_sorted, test_statistics_over_several_rounds_aggregate_attempts_per_question, test_best_streak_continues_across_a_round_boundary, test_perfect_game_has_no_review_items_and_full_streak, test_all_wrong_game_is_reported_as_zero_percent, test_accuracy_change_compares_the_first_and_the_last_round, test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties, test_statistics_reject_an_empty_game, test_real_bank_session_runs_end_to_end.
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

- `test_main_window::test_welcome_page_explains_topics_scoring_and_shortcuts`
  - `no parameters`: error
- `test_main_window::test_start_button_opens_the_first_question`
  - `no parameters`: error
- `test_main_window::test_question_text_is_centred_and_choices_are_wide_enough`
  - `no parameters`: error
- `test_main_window::test_click_submits_at_once_and_only_the_clicked_answer_changes`
  - `no parameters`: error
- `test_main_window::test_correct_answer_feedback_shows_points_and_time`
  - `no parameters`: error
- `test_main_window::test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus`
  - `no parameters`: error
- `test_main_window::test_slow_answer_note_starts_exactly_at_ten_seconds`
  - `9.9s`: error
  - `10.0s`: error
  - `10.1s`: error
- `test_main_window::test_timer_label_counts_up_and_turns_amber_at_ten_seconds`
  - `no parameters`: error
- `test_main_window::test_retry_bonus_chip_appears_in_the_next_round`
  - `no parameters`: error
- `test_main_window::test_letter_keys_answer_and_enter_or_n_advance`
  - `no parameters`: error
- `test_main_window::test_keys_do_nothing_on_the_welcome_page_except_enter_starts`
  - `no parameters`: error
- `test_main_window::test_next_key_is_ignored_on_the_statistics_page`
  - `no parameters`: error
- `test_main_window::test_long_question_shrinks_its_font_without_moving_the_choices`
  - `no parameters`: error
- `test_main_window::test_extremely_long_question_falls_back_to_the_smallest_font`
  - `no parameters`: error
- `test_main_window::test_short_question_keeps_the_base_font_and_empty_text_is_ignored`
  - `no parameters`: error
- `test_main_window::test_resizing_refits_the_question_only_when_there_is_text`
  - `no parameters`: error
- `test_main_window::test_two_rounds_reach_the_statistics_page_and_replay`
  - `no parameters`: error
- `test_main_window::test_statistics_controls_stay_visible_at_the_minimum_window_size`
  - `no parameters`: error
- `test_main_window::test_insight_text_names_best_and_worst_topics_and_the_change`
  - `no parameters`: error
- `test_main_window::test_insight_text_for_equal_topics_and_for_a_decline`
  - `no parameters`: error
- `test_main_window::test_this_round_score_is_shown_on_the_statistics_page`
  - `no parameters`: error
- `test_main_window::test_quit_button_closes_the_window_and_stops_the_timer`
  - `no parameters`: error
- `test_main_window::test_actions_before_the_game_started_raise_clear_errors`
  - `no parameters`: error
- `test_main_window::test_submitting_after_the_round_is_complete_is_rejected`
  - `no parameters`: error
- `test_main_window::test_default_sampling_shuffling_and_clock_are_the_real_ones`
  - `no parameters`: failed
- `test_main_window::test_startup_error_is_reported_without_starting_the_quiz`
  - `no parameters`: failed
- `test_main_window::test_main_shows_the_window_and_returns_the_event_loop_result`
  - `no parameters`: failed
- `test_main_window::test_main_module_runs_as_a_script`
  - `no parameters`: failed
- `test_quiz_engine::test_new_engine_has_not_started`
  - `no parameters`: failed
- `test_quiz_engine::test_start_round_activates_the_first_question`
  - `no parameters`: failed
- `test_quiz_engine::test_starting_twice_or_after_a_finished_round_is_rejected`
  - `no parameters`: failed
- `test_quiz_engine::test_submitting_before_start_or_after_the_round_is_rejected`
  - `no parameters`: failed
- `test_quiz_engine::test_answers_must_follow_the_question_order`
  - `no parameters`: failed
- `test_quiz_engine::test_engine_rejects_invalid_elapsed_times_without_recording`
  - `-1.0`: failed
  - `nan`: failed
  - `inf`: failed
  - `True`: failed
  - `2`: failed
  - `None`: failed
- `test_quiz_engine::test_answer_normalisation_and_invalid_answers`
  - `lowercase`: failed
  - `padded`: failed
  - `tab-newline`: failed
  - `uppercase`: failed
  - `empty`: failed
  - `e`: failed
  - `at-sign`: failed
  - `two-letters`: failed
  - `null`: failed
  - `int`: failed
  - `list`: failed
  - `dict`: failed
  - `bytes`: failed
- `test_quiz_engine::test_round_completes_after_the_last_answer`
  - `no parameters`: failed
- `test_quiz_engine::test_continuing_requires_a_finished_round`
  - `no parameters`: failed
- `test_quiz_engine::test_replay_repeats_the_same_24_questions_and_adapts_weights`
  - `no parameters`: failed
- `test_quiz_engine::test_weights_reset_when_the_previous_round_was_good`
  - `no parameters`: failed
- `test_quiz_engine::test_live_points_follow_the_answers_of_the_active_round`
  - `no parameters`: failed
- `test_quiz_engine::test_final_statistics_need_a_completed_round_and_no_active_round`
  - `no parameters`: failed
- `test_quiz_engine::test_engine_with_default_random_functions_builds_a_valid_session`
  - `no parameters`: failed
- `test_quiz_engine::test_shuffle_function_is_used_for_selection_and_every_round`
  - `no parameters`: failed
- `test_quiz_engine::test_statistics_summarise_a_hand_made_round`
  - `no parameters`: failed
- `test_quiz_engine::test_statistics_list_latest_round_answers_in_order`
  - `no parameters`: failed
- `test_quiz_engine::test_missed_questions_are_collected_with_correct_answers`
  - `no parameters`: failed
- `test_quiz_engine::test_slowest_questions_are_limited_to_five_and_sorted`
  - `no parameters`: failed
- `test_quiz_engine::test_statistics_over_several_rounds_aggregate_attempts_per_question`
  - `no parameters`: failed
- `test_quiz_engine::test_best_streak_continues_across_a_round_boundary`
  - `no parameters`: failed
- `test_quiz_engine::test_perfect_game_has_no_review_items_and_full_streak`
  - `no parameters`: failed
- `test_quiz_engine::test_all_wrong_game_is_reported_as_zero_percent`
  - `no parameters`: failed
- `test_quiz_engine::test_accuracy_change_compares_the_first_and_the_last_round`
  - `improvement`: failed
  - `decline`: failed
  - `unchanged`: failed
- `test_quiz_engine::test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties`
  - `no parameters`: failed
- `test_quiz_engine::test_statistics_reject_an_empty_game`
  - `no parameters`: failed
- `test_quiz_engine::test_real_bank_session_runs_end_to_end`
  - `no parameters`: failed
- `test_statistics_widget::test_kpi_cards_show_the_headline_numbers_of_one_round`
  - `no parameters`: failed
- `test_statistics_widget::test_kpi_cards_show_the_change_between_rounds`
  - `no parameters`: error
- `test_statistics_widget::test_widget_is_labelled_for_accessibility`
  - `no parameters`: error
- `test_statistics_widget::test_tabs_are_scrollable_pages_in_a_fixed_order`
  - `no parameters`: failed
- `test_statistics_widget::test_accuracy_donut_lists_correct_and_incorrect_counts`
  - `no parameters`: error
- `test_statistics_widget::test_difficulty_accuracy_chart_matches_the_statistics`
  - `no parameters`: error
- `test_statistics_widget::test_topic_accuracy_chart_lists_the_first_topic_on_top`
  - `no parameters`: error
- `test_statistics_widget::test_topic_chart_stacks_correct_and_incorrect_answers`
  - `no parameters`: error
- `test_statistics_widget::test_topic_table_lists_every_topic`
  - `no parameters`: error
- `test_statistics_widget::test_response_time_chart_plots_every_answer_of_the_latest_round`
  - `no parameters`: error
- `test_statistics_widget::test_response_time_chart_separates_wrong_answers_and_scales_the_axes`
  - `no parameters`: failed
- `test_statistics_widget::test_response_time_axis_tick_interval_changes_above_twelve_answers`
  - `12-questions`: failed
  - `13-questions`: failed
- `test_statistics_widget::test_average_time_charts_use_the_statistics`
  - `no parameters`: error
- `test_statistics_widget::test_trend_chart_plots_accuracy_and_weighted_score_per_round`
  - `no parameters`: error
- `test_statistics_widget::test_trend_chart_with_a_single_round_keeps_its_point_visible`
  - `no parameters`: failed
- `test_statistics_widget::test_cumulative_chart_adds_up_points_round_by_round`
  - `no parameters`: error
- `test_statistics_widget::test_round_table_lists_each_round`
  - `no parameters`: error
- `test_statistics_widget::test_review_table_lists_missed_questions_with_their_answers`
  - `no parameters`: failed
- `test_statistics_widget::test_review_tab_celebrates_a_perfect_game`
  - `no parameters`: failed
- `test_statistics_widget::test_slowest_question_table_has_five_rows_ordered_by_time`
  - `no parameters`: error
- `test_statistics_widget::test_every_tab_renders_offscreen`
  - `overview`: error
  - `topics`: error
  - `timing`: error
  - `rounds`: error
  - `review`: error
