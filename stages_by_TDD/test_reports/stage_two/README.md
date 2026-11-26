# Stage Two - test report

**Result: FAILED**  
0 of 215 test executions passed (0.0%). 215 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:55:52 CET |
| Git revision | 7f3a47f (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 3.22 s |
| Test cases (functions) | 46 |
| Test executions (incl. parameter sets) | 215 |

Full reports of this run: [HTML](stage_two_test_report.html), [PDF](stage_two_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 0 | `....................` 0.0% |
| FAIL | 215 | `####################` 100.0% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 100.0% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (0/0 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_two/question_loader.py | 15/15 | 0/0 | 0/0 |
| stage_two/quiz.py | 28/28 | 2/2 | 0/0 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 0 | 99 | 0 | 0 | FAIL |
| [test_quiz_flow](groups/test_quiz_flow.md) | 11 | 15 | 0 | 15 | 0 | 0 | FAIL |
| [test_quiz_rules](groups/test_quiz_rules.md) | 12 | 101 | 0 | 101 | 0 | 0 | FAIL |

Group descriptions:

- **test_question_loader**: 0 of 99 executions passed across 23 test cases. Not successful: test_valid_file_is_loaded_unchanged, test_string_paths_and_path_objects_are_both_accepted, test_option_order_in_the_file_is_normalised_to_a_through_d, test_unknown_extra_fields_are_dropped, test_shared_question_bank_is_valid_for_stage_two, test_missing_file_is_reported_with_its_path, test_directory_instead_of_file_is_an_unreadable_file, test_invalid_utf8_is_reported, test_invalid_json_syntax_is_reported_with_position, test_root_must_be_an_object, test_questions_must_be_an_array, test_minimum_question_count_boundary, test_non_object_question_is_rejected_not_skipped, test_each_missing_required_field_is_named, test_question_text_must_be_a_non_empty_string, test_options_must_be_exactly_the_labels_a_to_d, test_each_option_text_must_be_a_non_empty_string, test_correct_answer_must_be_one_of_a_to_d, test_difficulty_must_be_easy_medium_or_hard, test_every_supported_difficulty_and_label_is_accepted, test_first_invalid_question_is_reported_by_index, test_loader_does_not_modify_its_input_file, test_loaded_questions_are_independent_copies_of_the_options.
- **test_quiz_flow**: 0 of 15 executions passed across 11 test cases. Not successful: test_file_backed_game_shows_each_question_once_and_the_weighted_result, test_result_boundaries_zero_and_full_score, test_each_question_is_asked_exactly_once_even_for_invalid_input, test_correct_answer_feedback_and_wrong_answer_reveal, test_empty_question_list_is_rejected_by_scoring, test_default_input_and_output_use_the_console, test_defaults_are_independent, test_main_plays_the_default_question_file_from_any_directory, test_main_reports_a_bad_question_file_without_starting, test_main_cancels_cleanly_on_eof_or_interrupt, test_module_runs_as_a_script.
- **test_quiz_rules**: 0 of 101 executions passed across 12 test cases. Not successful: test_answer_matches_only_the_correct_label, test_answer_ignores_case_and_surrounding_whitespace, test_invalid_answers_are_incorrect_and_never_raise, test_difficulty_weights_follow_the_brief, test_unsupported_difficulty_raises_value_error, test_score_counts_correct_earned_and_maximum_points, test_single_question_quiz_scores_its_weight, test_score_rejects_mismatched_question_and_answer_counts, test_score_rejects_an_empty_quiz, test_score_propagates_an_invalid_difficulty, test_percentage_is_rounded_to_the_nearest_whole_number, test_percentage_rejects_a_non_positive_maximum.

## Test cases by coverage technique

| Technique | Test cases | Executions | Description |
| --- | ---: | ---: | --- |
| STATEMENT | 13 | 52 | Executes every statement of the unit under test at least once. |
| BRANCH | 33 | 151 | Takes both the true and the false outcome of a decision. |
| MCDC | 10 | 70 | Modified condition/decision coverage: shows that one condition independently changes the decision outcome (an independence pair). |
| BOUNDARY | 19 | 148 | Exercises values on, just below, and just above a limit. |
| EQUIVALENCE | 27 | 180 | Represents a whole class of inputs that must behave alike. |
| INTEGRATION | 6 | 6 | Exercises several units or the user interface together. |

## Unsuccessful tests

- `test_question_loader::test_valid_file_is_loaded_unchanged`
  - `no parameters`: failed
- `test_question_loader::test_string_paths_and_path_objects_are_both_accepted`
  - `no parameters`: failed
- `test_question_loader::test_option_order_in_the_file_is_normalised_to_a_through_d`
  - `no parameters`: failed
- `test_question_loader::test_unknown_extra_fields_are_dropped`
  - `no parameters`: failed
- `test_question_loader::test_shared_question_bank_is_valid_for_stage_two`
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
- `test_quiz_flow::test_file_backed_game_shows_each_question_once_and_the_weighted_result`
  - `no parameters`: failed
- `test_quiz_flow::test_result_boundaries_zero_and_full_score`
  - `perfect`: failed
  - `nothing-correct`: failed
  - `invalid-inputs`: failed
- `test_quiz_flow::test_each_question_is_asked_exactly_once_even_for_invalid_input`
  - `no parameters`: failed
- `test_quiz_flow::test_correct_answer_feedback_and_wrong_answer_reveal`
  - `no parameters`: failed
- `test_quiz_flow::test_empty_question_list_is_rejected_by_scoring`
  - `no parameters`: failed
- `test_quiz_flow::test_default_input_and_output_use_the_console`
  - `no parameters`: failed
- `test_quiz_flow::test_defaults_are_independent`
  - `input`: failed
  - `output`: failed
- `test_quiz_flow::test_main_plays_the_default_question_file_from_any_directory`
  - `no parameters`: failed
- `test_quiz_flow::test_main_reports_a_bad_question_file_without_starting`
  - `no parameters`: failed
- `test_quiz_flow::test_main_cancels_cleanly_on_eof_or_interrupt`
  - `EOFError`: failed
  - `KeyboardInterrupt`: failed
- `test_quiz_flow::test_module_runs_as_a_script`
  - `no parameters`: failed
- `test_quiz_rules::test_answer_matches_only_the_correct_label`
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
- `test_quiz_rules::test_answer_ignores_case_and_surrounding_whitespace`
  - `'a'-'A'`: failed
  - `' a '-'A'`: failed
  - `'\\tA\\n'-'A'`: failed
  - `'  A'-'A'`: failed
  - `'A   '-'A'`: failed
  - `'b'-'B'`: failed
  - `' b '-'B'`: failed
  - `'\\tB\\n'-'B'`: failed
  - `'  B'-'B'`: failed
  - `'B   '-'B'`: failed
  - `'c'-'C'`: failed
  - `' c '-'C'`: failed
  - `'\\tC\\n'-'C'`: failed
  - `'  C'-'C'`: failed
  - `'C   '-'C'`: failed
  - `'d'-'D'`: failed
  - `' d '-'D'`: failed
  - `'\\tD\\n'-'D'`: failed
  - `'  D'-'D'`: failed
  - `'D   '-'D'`: failed
- `test_quiz_rules::test_invalid_answers_are_incorrect_and_never_raise`
  - `str:''`: failed
  - `str:' '`: failed
  - `str:'X'`: failed
  - `str:'AA'`: failed
  - `str:'A!'`: failed
  - `str:'1'`: failed
  - `str:'@'`: failed
  - `str:'E'`: failed
  - `str:'`'`: failed
  - `str:'e'`: failed
  - `NoneType:`: failed
  - `int:`: failed
  - `float:`: failed
  - `bool:`: failed
  - `list:`: failed
  - `dict:`: failed
  - `bytes:`: failed
  - `object:`: failed
- `test_quiz_rules::test_difficulty_weights_follow_the_brief`
  - `easy-1`: failed
  - `medium-2`: failed
  - `hard-3`: failed
- `test_quiz_rules::test_unsupported_difficulty_raises_value_error`
  - `type-null`: failed
  - `type-int`: failed
  - `type-unhashable-list`: failed
  - `type-unhashable-dict`: failed
  - `value-unknown`: failed
  - `value-capitalised`: failed
  - `value-empty`: failed
  - `value-padded`: failed
- `test_quiz_rules::test_score_counts_correct_earned_and_maximum_points`
  - `one-wrong`: failed
  - `all-wrong`: failed
  - `all-correct`: failed
  - `only-last-medium`: failed
  - `only-first-easy`: failed
  - `only-hard`: failed
- `test_quiz_rules::test_single_question_quiz_scores_its_weight`
  - `easy`: failed
  - `medium`: failed
  - `hard`: failed
- `test_quiz_rules::test_score_rejects_mismatched_question_and_answer_counts`
  - `one-answer-missing`: failed
  - `one-answer-extra`: failed
  - `no-answers`: failed
  - `extra-for-one-question`: failed
- `test_quiz_rules::test_score_rejects_an_empty_quiz`
  - `no parameters`: failed
- `test_quiz_rules::test_score_propagates_an_invalid_difficulty`
  - `no parameters`: failed
- `test_quiz_rules::test_percentage_is_rounded_to_the_nearest_whole_number`
  - `zero-of-one`: failed
  - `full-of-one`: failed
  - `brief-example`: failed
  - `zero`: failed
  - `full`: failed
  - `third-rounds-down`: failed
  - `two-thirds-rounds-up`: failed
  - `half-12.5-rounds-up`: failed
  - `half-37.5-rounds-up`: failed
  - `half-62.5-rounds-up`: failed
  - `half-87.5-rounds-up`: failed
  - `half-0.5-rounds-up`: failed
  - `half-99.5-rounds-up`: failed
  - `just-below-half`: failed
  - `0.497-rounds-down`: failed
  - `99-percent`: failed
  - `tiny-share`: failed
  - `large-values-99.95`: failed
- `test_quiz_rules::test_percentage_rejects_a_non_positive_maximum`
  - `0`: failed
  - `-1`: failed
  - `-10`: failed
