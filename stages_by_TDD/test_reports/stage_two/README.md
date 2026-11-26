# Stage Two - test report

**Result: FAILED**  
99 of 215 test executions passed (46.0%). 116 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:57:12 CET |
| Git revision | a1b915d (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 1.84 s |
| Test cases (functions) | 46 |
| Test executions (incl. parameter sets) | 215 |

Full reports of this run: [HTML](stage_two_test_report.html), [PDF](stage_two_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 99 | `#########...........` 46.0% |
| FAIL | 116 | `###########.........` 54.0% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 100.0% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (10/10 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_two/question_loader.py | 55/55 | 22/22 | 10/10 |
| stage_two/quiz.py | 28/28 | 2/2 | 0/0 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 99 | 0 | 0 | 0 | PASS |
| [test_quiz_flow](groups/test_quiz_flow.md) | 11 | 15 | 0 | 15 | 0 | 0 | FAIL |
| [test_quiz_rules](groups/test_quiz_rules.md) | 12 | 101 | 0 | 101 | 0 | 0 | FAIL |

Group descriptions:

- **test_question_loader**: 99 of 99 executions passed across 23 test cases. All test cases in this group were successful.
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
