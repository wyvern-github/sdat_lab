# Stage Three - test report

**Result: FAILED**  
0 of 283 test executions passed (0.0%). 283 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:58:26 CET |
| Git revision | a48ddce (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 5.60 s |
| Test cases (functions) | 73 |
| Test executions (incl. parameter sets) | 283 |

Full reports of this run: [HTML](stage_three_test_report.html), [PDF](stage_three_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 0 | `....................` 0.0% |
| FAIL | 283 | `####################` 100.0% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `###################.` 93.6% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (0/0 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

**Coverage gate failures:**

- statement coverage 93.6% is below the required 100.0%

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_three/question_loader.py | 15/15 | 0/0 | 0/0 |
| stage_three/quiz.py | 19/21 | 2/2 | 0/0 |
| stage_three/round_engine.py | 39/42 | 0/0 | 0/0 |

Missed in stage_three/quiz.py: lines [43, 50], branches -.

Missed in stage_three/round_engine.py: lines [42, 78, 86], branches -.

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 0 | 99 | 0 | 0 | FAIL |
| [test_quiz_flow](groups/test_quiz_flow.md) | 28 | 90 | 0 | 90 | 0 | 0 | FAIL |
| [test_round_engine](groups/test_round_engine.md) | 22 | 94 | 0 | 94 | 0 | 0 | FAIL |

Group descriptions:

- **test_question_loader**: 0 of 99 executions passed across 23 test cases. Not successful: test_valid_file_is_loaded_unchanged, test_string_paths_and_path_objects_are_both_accepted, test_option_order_in_the_file_is_normalised_to_a_through_d, test_unknown_extra_fields_are_dropped, test_shared_question_bank_is_valid_for_stage_three, test_missing_file_is_reported_with_its_path, test_directory_instead_of_file_is_an_unreadable_file, test_invalid_utf8_is_reported, test_invalid_json_syntax_is_reported_with_position, test_root_must_be_an_object, test_questions_must_be_an_array, test_minimum_question_count_boundary, test_non_object_question_is_rejected_not_skipped, test_each_missing_required_field_is_named, test_question_text_must_be_a_non_empty_string, test_options_must_be_exactly_the_labels_a_to_d, test_each_option_text_must_be_a_non_empty_string, test_correct_answer_must_be_one_of_a_to_d, test_difficulty_must_be_easy_medium_or_hard, test_every_supported_difficulty_and_label_is_accepted, test_first_invalid_question_is_reported_by_index, test_loader_does_not_modify_its_input_file, test_loaded_questions_are_independent_copies_of_the_options.
- **test_quiz_flow**: 0 of 90 executions passed across 28 test cases. Not successful: test_answer_checking_matches_only_the_correct_label, test_answer_checking_normalises_case_and_whitespace, test_invalid_answers_are_incorrect, test_round_presents_every_question_once_in_the_shuffled_order, test_timer_runs_from_display_to_submission, test_elapsed_time_is_recorded_for_every_kind_of_answer, test_round_summary_lines_show_counts_weighted_score_and_average_time, test_later_round_weights_come_from_the_previous_round_only, test_previous_round_without_a_matching_question_keeps_base_weights, test_round_label_uses_the_given_round_number, test_round_uses_real_clock_random_shuffle_and_console_by_default, test_round_defaults_are_independent, test_declining_replay_finishes_after_one_round, test_affirmative_replies_start_another_round, test_negative_replies_end_the_game, test_invalid_replay_answers_are_asked_again, test_fast_correct_questions_are_retired_but_five_always_remain, test_retired_questions_never_return_in_later_rounds, test_five_question_pool_is_never_reduced, test_weights_depend_only_on_the_immediately_previous_round, test_game_needs_at_least_five_questions, test_pool_falling_below_five_is_a_hard_error, test_game_uses_console_and_real_services_by_default, test_game_defaults_are_independent, test_main_plays_the_shared_question_file_from_any_directory, test_main_reports_question_file_errors, test_main_cancels_cleanly_on_eof_or_interrupt, test_module_runs_as_a_script.
- **test_round_engine**: 0 of 94 executions passed across 22 test cases. Not successful: test_pool_needs_at_least_five_questions, test_base_weights_follow_the_brief, test_unsupported_difficulty_is_rejected, test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool, test_prepare_round_calls_the_shuffle_function_once_with_a_list, test_prepare_round_enforces_the_five_question_minimum, test_first_round_weight_is_the_base_weight, test_record_of_another_question_does_not_change_the_weight, test_adaptive_weight_adds_at_most_one_point, test_round_result_summarises_times_counts_and_points, test_round_result_of_a_single_answer_is_valid, test_round_result_of_all_wrong_answers_earns_zero, test_percentage_rounds_halves_up, test_round_result_rejects_an_empty_round, test_round_result_rejects_invalid_elapsed_times, test_round_result_rejects_non_positive_weights, test_only_correct_answers_strictly_faster_than_average_are_eligible, test_equal_to_average_is_not_faster_than_average, test_retirement_never_leaves_fewer_than_five_questions, test_retirement_follows_pool_order_not_answer_order, test_retirement_ignores_answers_for_questions_not_in_the_pool, test_update_pool_rejects_pools_below_the_minimum.

## Test cases by coverage technique

| Technique | Test cases | Executions | Description |
| --- | ---: | ---: | --- |
| STATEMENT | 18 | 35 | Executes every statement of the unit under test at least once. |
| BRANCH | 52 | 237 | Takes both the true and the false outcome of a decision. |
| MCDC | 18 | 121 | Modified condition/decision coverage: shows that one condition independently changes the decision outcome (an independence pair). |
| BOUNDARY | 30 | 178 | Exercises values on, just below, and just above a limit. |
| EQUIVALENCE | 34 | 178 | Represents a whole class of inputs that must behave alike. |
| INTEGRATION | 10 | 10 | Exercises several units or the user interface together. |

## Unsuccessful tests

- `test_question_loader::test_valid_file_is_loaded_unchanged`
  - `no parameters`: failed
- `test_question_loader::test_string_paths_and_path_objects_are_both_accepted`
  - `no parameters`: failed
- `test_question_loader::test_option_order_in_the_file_is_normalised_to_a_through_d`
  - `no parameters`: failed
- `test_question_loader::test_unknown_extra_fields_are_dropped`
  - `no parameters`: failed
- `test_question_loader::test_shared_question_bank_is_valid_for_stage_three`
  - `no parameters`: failed
- `test_question_loader::test_missing_file_is_reported_with_its_path`
  - `no parameters`: failed
- `test_question_loader::test_directory_instead_of_file_is_an_unreadable_file`
  - `no parameters`: failed
- `test_question_loader::test_invalid_utf8_is_reported`
  - `no parameters`: failed
- `test_question_loader::test_invalid_json_syntax_is_reported_with_position`
  - `truncated`: failed
  - `empty-file`: failed
  - `plain-text`: failed
  - `byte-order-mark`: failed
- `test_question_loader::test_root_must_be_an_object`
  - `list`: failed
  - `str`: failed
  - `int`: failed
  - `null`: failed
  - `bool`: failed
- `test_question_loader::test_questions_must_be_an_array`
  - `no-key`: failed
  - `null`: failed
  - `string`: failed
  - `object`: failed
  - `wrong-key`: failed
- `test_question_loader::test_minimum_question_count_boundary`
  - `0-False`: failed
  - `1-False`: failed
  - `4-False`: failed
  - `5-True`: failed
  - `6-True`: failed
  - `146-True`: failed
- `test_question_loader::test_non_object_question_is_rejected_not_skipped`
  - `first-malformed`: failed
  - `first-5`: failed
  - `first-None`: failed
  - `first-bad3`: failed
  - `first-True`: failed
  - `last-malformed`: failed
  - `last-5`: failed
  - `last-None`: failed
  - `last-bad3`: failed
  - `last-True`: failed
- `test_question_loader::test_each_missing_required_field_is_named`
  - `question`: failed
  - `options`: failed
  - `correct_answer`: failed
  - `difficulty`: failed
  - `question+options`: failed
  - `question+options+correct_answer+difficulty`: failed
- `test_question_loader::test_question_text_must_be_a_non_empty_string`
  - `type-null`: failed
  - `type-int`: failed
  - `type-list`: failed
  - `content-empty`: failed
  - `content-spaces`: failed
  - `content-whitespace`: failed
- `test_question_loader::test_options_must_be_exactly_the_labels_a_to_d`
  - `type-null`: failed
  - `type-list`: failed
  - `type-string`: failed
  - `labels-empty`: failed
  - `labels-three`: failed
  - `labels-five`: failed
  - `labels-wrong`: failed
  - `labels-lowercase`: failed
- `test_question_loader::test_each_option_text_must_be_a_non_empty_string`
  - `first-label-type-null`: failed
  - `first-label-type-int`: failed
  - `first-label-type-list`: failed
  - `first-label-content-empty`: failed
  - `first-label-content-space`: failed
  - `last-label-type-null`: failed
  - `last-label-type-int`: failed
  - `last-label-type-list`: failed
  - `last-label-content-empty`: failed
  - `last-label-content-space`: failed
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
  - `value-padded`: failed
- `test_question_loader::test_every_supported_difficulty_and_label_is_accepted`
  - `A-easy`: failed
  - `A-medium`: failed
  - `A-hard`: failed
  - `B-easy`: failed
  - `B-medium`: failed
  - `B-hard`: failed
  - `C-easy`: failed
  - `C-medium`: failed
  - `C-hard`: failed
  - `D-easy`: failed
  - `D-medium`: failed
  - `D-hard`: failed
- `test_question_loader::test_first_invalid_question_is_reported_by_index`
  - `no parameters`: failed
- `test_question_loader::test_loader_does_not_modify_its_input_file`
  - `no parameters`: failed
- `test_question_loader::test_loaded_questions_are_independent_copies_of_the_options`
  - `no parameters`: failed
- `test_quiz_flow::test_answer_checking_matches_only_the_correct_label`
  - `A-A`: failed
  - `A-B`: failed
  - `A-C`: failed
  - `A-D`: failed
  - `B-A`: failed
  - `B-B`: failed
  - `B-C`: failed
  - `B-D`: failed
  - `C-A`: failed
  - `C-B`: failed
  - `C-C`: failed
  - `C-D`: failed
  - `D-A`: failed
  - `D-B`: failed
  - `D-C`: failed
  - `D-D`: failed
- `test_quiz_flow::test_answer_checking_normalises_case_and_whitespace`
  - `' b '`: failed
  - `'b'`: failed
  - `'\\tB\\n'`: failed
  - `'  B'`: failed
  - `'B   '`: failed
- `test_quiz_flow::test_invalid_answers_are_incorrect`
  - `str:''`: failed
  - `str:' '`: failed
  - `str:'X'`: failed
  - `str:'AB'`: failed
  - `str:'@'`: failed
  - `str:'E'`: failed
  - `str:'`'`: failed
  - `str:'e'`: failed
  - `NoneType`: failed
  - `int`: failed
  - `float`: failed
  - `bool`: failed
  - `list`: failed
  - `dict`: failed
  - `bytes`: failed
  - `object`: failed
- `test_quiz_flow::test_round_presents_every_question_once_in_the_shuffled_order`
  - `no parameters`: failed
- `test_quiz_flow::test_timer_runs_from_display_to_submission`
  - `no parameters`: failed
- `test_quiz_flow::test_elapsed_time_is_recorded_for_every_kind_of_answer`
  - `correct`: failed
  - `wrong`: failed
  - `empty`: failed
  - `none`: failed
  - `int`: failed
- `test_quiz_flow::test_round_summary_lines_show_counts_weighted_score_and_average_time`
  - `no parameters`: failed
- `test_quiz_flow::test_later_round_weights_come_from_the_previous_round_only`
  - `no parameters`: failed
- `test_quiz_flow::test_previous_round_without_a_matching_question_keeps_base_weights`
  - `no parameters`: failed
- `test_quiz_flow::test_round_label_uses_the_given_round_number`
  - `no parameters`: failed
- `test_quiz_flow::test_round_uses_real_clock_random_shuffle_and_console_by_default`
  - `no parameters`: failed
- `test_quiz_flow::test_round_defaults_are_independent`
  - `input`: failed
  - `output`: failed
- `test_quiz_flow::test_declining_replay_finishes_after_one_round`
  - `no parameters`: failed
- `test_quiz_flow::test_affirmative_replies_start_another_round`
  - `'y'`: failed
  - `'Y'`: failed
  - `'yes'`: failed
  - `'YES'`: failed
  - `' Yes '`: failed
  - `'\\ty\\n'`: failed
- `test_quiz_flow::test_negative_replies_end_the_game`
  - `'n'`: failed
  - `'N'`: failed
  - `'no'`: failed
  - `'NO'`: failed
  - `' No '`: failed
  - `'\\tn\\n'`: failed
- `test_quiz_flow::test_invalid_replay_answers_are_asked_again`
  - `str:''`: failed
  - `str:' '`: failed
  - `str:'maybe'`: failed
  - `str:'yy'`: failed
  - `str:'ye'`: failed
  - `str:'nn'`: failed
  - `str:'y n'`: failed
  - `str:'1'`: failed
  - `NoneType`: failed
  - `int`: failed
  - `list`: failed
  - `bytes`: failed
- `test_quiz_flow::test_fast_correct_questions_are_retired_but_five_always_remain`
  - `no parameters`: failed
- `test_quiz_flow::test_retired_questions_never_return_in_later_rounds`
  - `no parameters`: failed
- `test_quiz_flow::test_five_question_pool_is_never_reduced`
  - `no parameters`: failed
- `test_quiz_flow::test_weights_depend_only_on_the_immediately_previous_round`
  - `no parameters`: failed
- `test_quiz_flow::test_game_needs_at_least_five_questions`
  - `no parameters`: failed
- `test_quiz_flow::test_pool_falling_below_five_is_a_hard_error`
  - `no parameters`: failed
- `test_quiz_flow::test_game_uses_console_and_real_services_by_default`
  - `no parameters`: failed
- `test_quiz_flow::test_game_defaults_are_independent`
  - `input`: failed
  - `output`: failed
- `test_quiz_flow::test_main_plays_the_shared_question_file_from_any_directory`
  - `no parameters`: failed
- `test_quiz_flow::test_main_reports_question_file_errors`
  - `no parameters`: failed
- `test_quiz_flow::test_main_cancels_cleanly_on_eof_or_interrupt`
  - `EOFError`: failed
  - `KeyboardInterrupt`: failed
- `test_quiz_flow::test_module_runs_as_a_script`
  - `no parameters`: failed
- `test_round_engine::test_pool_needs_at_least_five_questions`
  - `0-False`: failed
  - `1-False`: failed
  - `4-False`: failed
  - `5-True`: failed
  - `6-True`: failed
  - `146-True`: failed
- `test_round_engine::test_base_weights_follow_the_brief`
  - `easy-1`: failed
  - `medium-2`: failed
  - `hard-3`: failed
- `test_round_engine::test_unsupported_difficulty_is_rejected`
  - `type-null`: failed
  - `type-int`: failed
  - `type-unhashable-list`: failed
  - `value-unknown`: failed
  - `value-capitalised`: failed
  - `value-empty`: failed
- `test_round_engine::test_prepare_round_returns_the_shuffled_copy_and_keeps_the_pool`
  - `no parameters`: failed
- `test_round_engine::test_prepare_round_calls_the_shuffle_function_once_with_a_list`
  - `no parameters`: failed
- `test_round_engine::test_prepare_round_enforces_the_five_question_minimum`
  - `0-False`: failed
  - `4-False`: failed
  - `5-True`: failed
  - `6-True`: failed
- `test_round_engine::test_first_round_weight_is_the_base_weight`
  - `easy`: failed
  - `medium`: failed
  - `hard`: failed
- `test_round_engine::test_record_of_another_question_does_not_change_the_weight`
  - `no parameters`: failed
- `test_round_engine::test_adaptive_weight_adds_at_most_one_point`
  - `easy-1-correct-instant`: failed
  - `easy-1-correct-fast`: failed
  - `easy-1-correct-just-below-10s`: failed
  - `easy-1-correct-exactly-10s`: failed
  - `easy-1-correct-just-above-10s`: failed
  - `easy-1-correct-very-slow`: failed
  - `easy-1-missed-instant`: failed
  - `easy-1-missed-fast`: failed
  - `easy-1-missed-just-below-10s`: failed
  - `easy-1-missed-and-exactly-slow`: failed
  - `easy-1-missed-and-very-slow`: failed
  - `medium-2-correct-instant`: failed
  - `medium-2-correct-fast`: failed
  - `medium-2-correct-just-below-10s`: failed
  - `medium-2-correct-exactly-10s`: failed
  - `medium-2-correct-just-above-10s`: failed
  - `medium-2-correct-very-slow`: failed
  - `medium-2-missed-instant`: failed
  - `medium-2-missed-fast`: failed
  - `medium-2-missed-just-below-10s`: failed
  - `medium-2-missed-and-exactly-slow`: failed
  - `medium-2-missed-and-very-slow`: failed
  - `hard-3-correct-instant`: failed
  - `hard-3-correct-fast`: failed
  - `hard-3-correct-just-below-10s`: failed
  - `hard-3-correct-exactly-10s`: failed
  - `hard-3-correct-just-above-10s`: failed
  - `hard-3-correct-very-slow`: failed
  - `hard-3-missed-instant`: failed
  - `hard-3-missed-fast`: failed
  - `hard-3-missed-just-below-10s`: failed
  - `hard-3-missed-and-exactly-slow`: failed
  - `hard-3-missed-and-very-slow`: failed
- `test_round_engine::test_round_result_summarises_times_counts_and_points`
  - `no parameters`: failed
- `test_round_engine::test_round_result_of_a_single_answer_is_valid`
  - `no parameters`: failed
- `test_round_engine::test_round_result_of_all_wrong_answers_earns_zero`
  - `no parameters`: failed
- `test_round_engine::test_percentage_rounds_halves_up`
  - `12.5-rounds-up`: failed
  - `37.5-rounds-up`: failed
  - `62.5-rounds-up`: failed
  - `87.5-rounds-up`: failed
  - `33.3-rounds-down`: failed
  - `66.7-rounds-up`: failed
  - `full`: failed
- `test_round_engine::test_round_result_rejects_an_empty_round`
  - `no parameters`: failed
- `test_round_engine::test_round_result_rejects_invalid_elapsed_times`
  - `type-nan`: failed
  - `type-inf`: failed
  - `type-minus-inf`: failed
  - `value-just-below-zero`: failed
  - `value-negative`: failed
- `test_round_engine::test_round_result_rejects_non_positive_weights`
  - `0`: failed
  - `-1`: failed
- `test_round_engine::test_only_correct_answers_strictly_faster_than_average_are_eligible`
  - `no parameters`: failed
- `test_round_engine::test_equal_to_average_is_not_faster_than_average`
  - `all-equal-to-average`: failed
  - `one-below-one-above`: failed
  - `just-below-and-above-average`: failed
  - `equal-to-average-excluded`: failed
  - `all-wrong`: failed
  - `single-answer-equals-average`: failed
- `test_round_engine::test_retirement_never_leaves_fewer_than_five_questions`
  - `pool-5-minimum-keeps-all`: failed
  - `pool-6-one-eligible-leaves-5`: failed
  - `pool-6-two-eligible-retires-only-first`: failed
  - `pool-7-three-eligible-retires-two`: failed
  - `pool-8-three-eligible-leaves-5`: failed
  - `pool-10-many-eligible`: failed
  - `no-eligible-keeps-all`: failed
- `test_round_engine::test_retirement_follows_pool_order_not_answer_order`
  - `no parameters`: failed
- `test_round_engine::test_retirement_ignores_answers_for_questions_not_in_the_pool`
  - `no parameters`: failed
- `test_round_engine::test_update_pool_rejects_pools_below_the_minimum`
  - `0`: failed
  - `4`: failed
