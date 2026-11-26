# Stage Three - test report

**Result: FAILED**  
175 of 283 test executions passed (61.8%). 108 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:59:39 CET |
| Git revision | 3b69ba0 (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 3.44 s |
| Test cases (functions) | 73 |
| Test executions (incl. parameter sets) | 283 |

Full reports of this run: [HTML](stage_three_test_report.html), [PDF](stage_three_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 175 | `############........` 61.8% |
| FAIL | 108 | `########............` 38.2% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 99.3% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (18/18 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

**Coverage gate failures:**

- statement coverage 99.3% is below the required 100.0%

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_three/question_loader.py | 55/55 | 22/22 | 10/10 |
| stage_three/quiz.py | 20/21 | 2/2 | 0/0 |
| stage_three/round_engine.py | 66/66 | 18/18 | 8/8 |

Missed in stage_three/quiz.py: lines [50], branches -.

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 99 | 0 | 0 | 0 | PASS |
| [test_quiz_flow](groups/test_quiz_flow.md) | 28 | 90 | 0 | 90 | 0 | 0 | FAIL |
| [test_round_engine](groups/test_round_engine.md) | 22 | 94 | 76 | 18 | 0 | 0 | FAIL |

Group descriptions:

- **test_question_loader**: 99 of 99 executions passed across 23 test cases. All test cases in this group were successful.
- **test_quiz_flow**: 0 of 90 executions passed across 28 test cases. Not successful: test_answer_checking_matches_only_the_correct_label, test_answer_checking_normalises_case_and_whitespace, test_invalid_answers_are_incorrect, test_round_presents_every_question_once_in_the_shuffled_order, test_timer_runs_from_display_to_submission, test_elapsed_time_is_recorded_for_every_kind_of_answer, test_round_summary_lines_show_counts_weighted_score_and_average_time, test_later_round_weights_come_from_the_previous_round_only, test_previous_round_without_a_matching_question_keeps_base_weights, test_round_label_uses_the_given_round_number, test_round_uses_real_clock_random_shuffle_and_console_by_default, test_round_defaults_are_independent, test_declining_replay_finishes_after_one_round, test_affirmative_replies_start_another_round, test_negative_replies_end_the_game, test_invalid_replay_answers_are_asked_again, test_fast_correct_questions_are_retired_but_five_always_remain, test_retired_questions_never_return_in_later_rounds, test_five_question_pool_is_never_reduced, test_weights_depend_only_on_the_immediately_previous_round, test_game_needs_at_least_five_questions, test_pool_falling_below_five_is_a_hard_error, test_game_uses_console_and_real_services_by_default, test_game_defaults_are_independent, test_main_plays_the_shared_question_file_from_any_directory, test_main_reports_question_file_errors, test_main_cancels_cleanly_on_eof_or_interrupt, test_module_runs_as_a_script.
- **test_round_engine**: 76 of 94 executions passed across 22 test cases. Not successful: test_only_correct_answers_strictly_faster_than_average_are_eligible, test_equal_to_average_is_not_faster_than_average, test_retirement_never_leaves_fewer_than_five_questions, test_retirement_follows_pool_order_not_answer_order, test_retirement_ignores_answers_for_questions_not_in_the_pool, test_update_pool_rejects_pools_below_the_minimum.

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
