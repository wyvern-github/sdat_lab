# Stage Four - test report

**Result: FAILED**  
0 of 296 test executions passed (0.0%). 252 failed and 44 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:57:06 CET |
| Git revision | 16783ef (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 10.20 s |
| Test cases (functions) | 124 |
| Test executions (incl. parameter sets) | 296 |

Full reports of this run: [HTML](stage_four_test_report.html), [PDF](stage_four_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 0 | `....................` 0.0% |
| FAIL | 252 | `#################...` 85.1% |
| ERROR | 44 | `###.................` 14.9% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `################....` 79.3% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (0/0 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

**Coverage gate failures:**

- statement coverage 79.3% is below the required 100.0%

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_four/main.py | 11/11 | 2/2 | 0/0 |
| stage_four/main_window.py | 46/69 | 0/0 | 0/0 |
| stage_four/question_loader.py | 22/23 | 0/0 | 0/0 |
| stage_four/quiz_engine.py | 172/203 | 0/0 | 0/0 |
| stage_four/statistics_widget.py | 55/80 | 0/0 | 0/0 |

Missed in stage_four/main_window.py: lines [122, 126, 131, 134, 137, 140, 145, 148, 151, 154, 157, 160, 164, 168, 171, 174, 177, 180, 183, 186, 189, 193, 196], branches -.

Missed in stage_four/question_loader.py: lines [51], branches -.

Missed in stage_four/quiz_engine.py: lines [56, 72, 88, 106, 162, 166, 171, 175, 179, 202, 236, 245, 251, 255, 259, 265, 281, 285, 289, 293, 297, 301, 305, 310, 315, 320, 324, 333, 337, 341, 344], branches -.

Missed in stage_four/statistics_widget.py: lines [98, 102, 109, 114, 119, 122, 125, 128, 131, 136, 145, 150, 153, 157, 160, 163, 166, 169, 172, 175, 185, 197, 201, 205, 209], branches -.

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_main_window](groups/test_main_window.md) | 28 | 30 | 0 | 4 | 26 | 0 | FAIL |
| [test_question_loader](groups/test_question_loader.md) | 22 | 92 | 0 | 92 | 0 | 0 | FAIL |
| [test_quiz_engine](groups/test_quiz_engine.md) | 53 | 148 | 0 | 148 | 0 | 0 | FAIL |
| [test_statistics_widget](groups/test_statistics_widget.md) | 21 | 26 | 0 | 8 | 18 | 0 | FAIL |

Group descriptions:

- **test_main_window**: 0 of 30 executions passed across 28 test cases. Not successful: test_welcome_page_explains_topics_scoring_and_shortcuts, test_start_button_opens_the_first_question, test_question_text_is_centred_and_choices_are_wide_enough, test_click_submits_at_once_and_only_the_clicked_answer_changes, test_correct_answer_feedback_shows_points_and_time, test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus, test_slow_answer_note_starts_exactly_at_ten_seconds, test_timer_label_counts_up_and_turns_amber_at_ten_seconds, test_retry_bonus_chip_appears_in_the_next_round, test_letter_keys_answer_and_enter_or_n_advance, test_keys_do_nothing_on_the_welcome_page_except_enter_starts, test_next_key_is_ignored_on_the_statistics_page, test_long_question_shrinks_its_font_without_moving_the_choices, test_extremely_long_question_falls_back_to_the_smallest_font, test_short_question_keeps_the_base_font_and_empty_text_is_ignored, test_resizing_refits_the_question_only_when_there_is_text, test_two_rounds_reach_the_statistics_page_and_replay, test_statistics_controls_stay_visible_at_the_minimum_window_size, test_insight_text_names_best_and_worst_topics_and_the_change, test_insight_text_for_equal_topics_and_for_a_decline, test_this_round_score_is_shown_on_the_statistics_page, test_quit_button_closes_the_window_and_stops_the_timer, test_actions_before_the_game_started_raise_clear_errors, test_submitting_after_the_round_is_complete_is_rejected, test_default_sampling_shuffling_and_clock_are_the_real_ones, test_startup_error_is_reported_without_starting_the_quiz, test_main_shows_the_window_and_returns_the_event_loop_result, test_main_module_runs_as_a_script.
- **test_question_loader**: 0 of 92 executions passed across 22 test cases. Not successful: test_valid_bank_loads_unchanged, test_str_path_and_option_order_are_handled, test_shared_bank_meets_every_stage_four_target, test_missing_file_and_directory_are_unreadable, test_invalid_utf8_is_reported, test_invalid_json_reports_line_and_column, test_root_must_be_an_object, test_questions_must_be_an_array, test_total_question_count_boundary, test_each_question_must_be_an_object, test_missing_required_fields_are_listed, test_question_text_must_be_a_non_empty_string, test_duplicate_question_text_is_rejected_after_normalisation, test_options_must_be_exactly_the_labels_a_to_d, test_each_option_text_must_be_a_non_empty_string, test_option_texts_must_be_distinct, test_correct_answer_must_be_one_of_a_to_d, test_difficulty_must_be_easy_medium_or_hard, test_topic_must_be_one_of_the_six_supported_topics, test_topic_minimum_boundary, test_topic_difficulty_minimum_boundary, test_correct_answer_labels_must_be_balanced.
- **test_quiz_engine**: 0 of 148 executions passed across 53 test cases. Not successful: test_percent_of_rounds_halves_up_and_tolerates_empty_groups, test_session_has_four_unique_questions_per_topic_with_every_difficulty, test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining, test_random_sampling_keeps_the_session_rules, test_selected_questions_are_shuffled_once_by_the_injected_function, test_prompt_already_chosen_for_another_topic_is_skipped, test_a_topic_with_exactly_four_questions_is_enough, test_a_topic_below_four_questions_is_rejected, test_a_topic_without_one_difficulty_is_rejected, test_a_misbehaving_sampler_is_rejected, test_selector_checks_its_own_result_size, test_question_pool_assigns_stable_sequential_ids, test_round_needs_exactly_24_questions, test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order, test_base_weights_follow_the_brief, test_unsupported_difficulty_raises_value_error, test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer, test_weight_ignores_missing_or_foreign_previous_records, test_round_result_aggregates_every_answer, test_round_percentage_rounds_halves_up, test_round_result_rejects_an_empty_round, test_round_result_rejects_invalid_elapsed_times, test_round_result_rejects_non_positive_weights, test_elapsed_time_validation_decides_on_four_independent_conditions, test_new_engine_has_not_started, test_start_round_activates_the_first_question, test_starting_twice_or_after_a_finished_round_is_rejected, test_submitting_before_start_or_after_the_round_is_rejected, test_answers_must_follow_the_question_order, test_engine_rejects_invalid_elapsed_times_without_recording, test_answer_normalisation_and_invalid_answers, test_round_completes_after_the_last_answer, test_continuing_requires_a_finished_round, test_replay_repeats_the_same_24_questions_and_adapts_weights, test_weights_reset_when_the_previous_round_was_good, test_live_points_follow_the_answers_of_the_active_round, test_final_statistics_need_a_completed_round_and_no_active_round, test_engine_with_default_random_functions_builds_a_valid_session, test_shuffle_function_is_used_for_selection_and_every_round, test_statistics_summarise_a_hand_made_round, test_statistics_list_latest_round_answers_in_order, test_missed_questions_are_collected_with_correct_answers, test_slowest_questions_are_limited_to_five_and_sorted, test_statistics_over_several_rounds_aggregate_attempts_per_question, test_best_streak_continues_across_a_round_boundary, test_perfect_game_has_no_review_items_and_full_streak, test_all_wrong_game_is_reported_as_zero_percent, test_accuracy_change_compares_the_first_and_the_last_round, test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties, test_statistics_reject_an_empty_game, test_group_statistics_properties, test_round_statistics_percent_properties, test_real_bank_session_runs_end_to_end.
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
- `test_question_loader::test_valid_bank_loads_unchanged`
  - `no parameters`: failed
- `test_question_loader::test_str_path_and_option_order_are_handled`
  - `no parameters`: failed
- `test_question_loader::test_shared_bank_meets_every_stage_four_target`
  - `no parameters`: failed
- `test_question_loader::test_missing_file_and_directory_are_unreadable`
  - `no parameters`: failed
- `test_question_loader::test_invalid_utf8_is_reported`
  - `no parameters`: failed
- `test_question_loader::test_invalid_json_reports_line_and_column`
  - `truncated`: failed
  - `empty-file`: failed
  - `plain-text`: failed
- `test_question_loader::test_root_must_be_an_object`
  - `list`: failed
  - `str`: failed
  - `int`: failed
  - `null`: failed
- `test_question_loader::test_questions_must_be_an_array`
  - `missing`: failed
  - `null`: failed
  - `string`: failed
  - `object`: failed
- `test_question_loader::test_total_question_count_boundary`
  - `empty`: failed
  - `one-below-minimum`: failed
  - `minimum`: failed
  - `one-above-minimum`: failed
- `test_question_loader::test_each_question_must_be_an_object`
  - `text`: failed
  - `1`: failed
  - `None`: failed
  - `bad3`: failed
  - `True`: failed
- `test_question_loader::test_missing_required_fields_are_listed`
  - `question`: failed
  - `options`: failed
  - `correct_answer`: failed
  - `difficulty`: failed
  - `topic`: failed
  - `topic+difficulty`: failed
  - `question+options+correct_answer+difficulty+topic`: failed
- `test_question_loader::test_question_text_must_be_a_non_empty_string`
  - `type-null`: failed
  - `type-int`: failed
  - `type-list`: failed
  - `content-empty`: failed
  - `content-spaces`: failed
  - `content-whitespace`: failed
- `test_question_loader::test_duplicate_question_text_is_rejected_after_normalisation`
  - `lower-case`: failed
  - `padded`: failed
  - `exact`: failed
- `test_question_loader::test_options_must_be_exactly_the_labels_a_to_d`
  - `type-null`: failed
  - `type-list`: failed
  - `type-string`: failed
  - `labels-empty`: failed
  - `labels-three`: failed
  - `labels-five`: failed
  - `labels-lowercase`: failed
- `test_question_loader::test_each_option_text_must_be_a_non_empty_string`
  - `first-label-type-null`: failed
  - `first-label-type-int`: failed
  - `first-label-type-list`: failed
  - `first-label-content-empty`: failed
  - `first-label-content-spaces`: failed
  - `last-label-type-null`: failed
  - `last-label-type-int`: failed
  - `last-label-type-list`: failed
  - `last-label-content-empty`: failed
  - `last-label-content-spaces`: failed
- `test_question_loader::test_option_texts_must_be_distinct`
  - `A=B`: failed
  - `A=D`: failed
  - `C=D`: failed
- `test_question_loader::test_correct_answer_must_be_one_of_a_to_d`
  - `type-null`: failed
  - `type-int`: failed
  - `type-list`: failed
  - `label-empty`: failed
  - `label-lowercase`: failed
  - `label-after-d`: failed
  - `label-before-a`: failed
  - `label-two-letters`: failed
  - `label-padded`: failed
- `test_question_loader::test_difficulty_must_be_easy_medium_or_hard`
  - `type-null`: failed
  - `type-int`: failed
  - `type-list`: failed
  - `value-empty`: failed
  - `value-unknown`: failed
  - `value-uppercase`: failed
- `test_question_loader::test_topic_must_be_one_of_the_six_supported_topics`
  - `type-null`: failed
  - `type-int`: failed
  - `type-list`: failed
  - `value-empty`: failed
  - `value-unknown`: failed
  - `value-capitalised`: failed
- `test_question_loader::test_topic_minimum_boundary`
  - `topic-has-exactly-20`: failed
  - `topic-has-19`: failed
- `test_question_loader::test_topic_difficulty_minimum_boundary`
  - `cell-has-exactly-5`: failed
  - `cell-has-4`: failed
- `test_question_loader::test_correct_answer_labels_must_be_balanced`
  - `perfect-balance`: failed
  - `spread-1-extra-A`: failed
  - `spread-1-extra-D`: failed
  - `spread-2-extra-A`: failed
  - `spread-2-two-sided`: failed
  - `heavy-skew`: failed
- `test_quiz_engine::test_percent_of_rounds_halves_up_and_tolerates_empty_groups`
  - `zero`: failed
  - `full`: failed
  - `brief-example`: failed
  - `third-rounds-down`: failed
  - `two-thirds-rounds-up`: failed
  - `12.5-rounds-up`: failed
  - `37.5-rounds-up`: failed
  - `62.5-rounds-up`: failed
  - `0.5-rounds-up`: failed
  - `99.5-rounds-up`: failed
  - `0.497-rounds-down`: failed
  - `whole-zero-gives-zero`: failed
  - `whole-negative-gives-zero`: failed
- `test_quiz_engine::test_session_has_four_unique_questions_per_topic_with_every_difficulty`
  - `no parameters`: failed
- `test_quiz_engine::test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining`
  - `no parameters`: failed
- `test_quiz_engine::test_random_sampling_keeps_the_session_rules`
  - `0`: failed
  - `1`: failed
  - `7`: failed
  - `42`: failed
  - `2024`: failed
- `test_quiz_engine::test_selected_questions_are_shuffled_once_by_the_injected_function`
  - `no parameters`: failed
- `test_quiz_engine::test_prompt_already_chosen_for_another_topic_is_skipped`
  - `no parameters`: failed
- `test_quiz_engine::test_a_topic_with_exactly_four_questions_is_enough`
  - `no parameters`: failed
- `test_quiz_engine::test_a_topic_below_four_questions_is_rejected`
  - `0`: failed
  - `3`: failed
- `test_quiz_engine::test_a_topic_without_one_difficulty_is_rejected`
  - `no parameters`: failed
- `test_quiz_engine::test_a_misbehaving_sampler_is_rejected`
  - `empty-result`: failed
  - `two-results`: failed
  - `foreign-question`: failed
- `test_quiz_engine::test_selector_checks_its_own_result_size`
  - `no parameters`: failed
- `test_quiz_engine::test_question_pool_assigns_stable_sequential_ids`
  - `no parameters`: failed
- `test_quiz_engine::test_round_needs_exactly_24_questions`
  - `0-False`: failed
  - `23-False`: failed
  - `24-True`: failed
  - `25-False`: failed
- `test_quiz_engine::test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order`
  - `no parameters`: failed
- `test_quiz_engine::test_base_weights_follow_the_brief`
  - `easy-1`: failed
  - `medium-2`: failed
  - `hard-3`: failed
- `test_quiz_engine::test_unsupported_difficulty_raises_value_error`
  - `type-null`: failed
  - `type-int`: failed
  - `type-list`: failed
  - `type-dict`: failed
  - `value-unknown`: failed
  - `value-capital`: failed
  - `value-empty`: failed
- `test_quiz_engine::test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer`
  - `easy-1-correct-instant`: failed
  - `easy-1-correct-just-below-10s`: failed
  - `easy-1-correct-exactly-10s`: failed
  - `easy-1-correct-just-above-10s`: failed
  - `easy-1-missed-instant`: failed
  - `easy-1-missed-just-below-10s`: failed
  - `easy-1-missed-and-slow-still-plus-one`: failed
  - `easy-1-missed-very-slow`: failed
  - `medium-2-correct-instant`: failed
  - `medium-2-correct-just-below-10s`: failed
  - `medium-2-correct-exactly-10s`: failed
  - `medium-2-correct-just-above-10s`: failed
  - `medium-2-missed-instant`: failed
  - `medium-2-missed-just-below-10s`: failed
  - `medium-2-missed-and-slow-still-plus-one`: failed
  - `medium-2-missed-very-slow`: failed
  - `hard-3-correct-instant`: failed
  - `hard-3-correct-just-below-10s`: failed
  - `hard-3-correct-exactly-10s`: failed
  - `hard-3-correct-just-above-10s`: failed
  - `hard-3-missed-instant`: failed
  - `hard-3-missed-just-below-10s`: failed
  - `hard-3-missed-and-slow-still-plus-one`: failed
  - `hard-3-missed-very-slow`: failed
- `test_quiz_engine::test_weight_ignores_missing_or_foreign_previous_records`
  - `no parameters`: failed
- `test_quiz_engine::test_round_result_aggregates_every_answer`
  - `no parameters`: failed
- `test_quiz_engine::test_round_percentage_rounds_halves_up`
  - `12.5-up`: failed
  - `37.5-up`: failed
  - `full`: failed
  - `zero`: failed
- `test_quiz_engine::test_round_result_rejects_an_empty_round`
  - `no parameters`: failed
- `test_quiz_engine::test_round_result_rejects_invalid_elapsed_times`
  - `-0.001`: failed
  - `-1.0`: failed
  - `nan`: failed
  - `inf`: failed
  - `-inf`: failed
- `test_quiz_engine::test_round_result_rejects_non_positive_weights`
  - `0`: failed
  - `-1`: failed
- `test_quiz_engine::test_elapsed_time_validation_decides_on_four_independent_conditions`
  - `int-zero`: failed
  - `float-zero`: failed
  - `negative-zero`: failed
  - `float`: failed
  - `huge-finite`: failed
  - `c1-string`: failed
  - `c1-null`: failed
  - `c1-list`: failed
  - `c2-bool-true`: failed
  - `c2-bool-false`: failed
  - `c3-nan`: failed
  - `c3-inf`: failed
  - `c3-minus-inf`: failed
  - `c4-just-below-zero`: failed
  - `c4-negative-int`: failed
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
- `test_quiz_engine::test_group_statistics_properties`
  - `topic`: failed
  - `difficulty`: failed
- `test_quiz_engine::test_round_statistics_percent_properties`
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
