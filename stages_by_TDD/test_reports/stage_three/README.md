# Stage Three - test report

**Result: FAILED**  
244 of 283 test executions passed (86.2%). 39 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:59:59 CET |
| Git revision | fdf884e (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 2.21 s |
| Test cases (functions) | 73 |
| Test executions (incl. parameter sets) | 283 |

Full reports of this run: [HTML](stage_three_test_report.html), [PDF](stage_three_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 244 | `#################...` 86.2% |
| FAIL | 39 | `###.................` 13.8% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 99.4% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (22/22 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

**Coverage gate failures:**

- statement coverage 99.4% is below the required 100.0%

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_three/question_loader.py | 55/55 | 22/22 | 10/10 |
| stage_three/quiz.py | 50/51 | 14/14 | 0/0 |
| stage_three/round_engine.py | 75/75 | 24/24 | 12/12 |

Missed in stage_three/quiz.py: lines [113], branches -.

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 99 | 0 | 0 | 0 | PASS |
| [test_quiz_flow](groups/test_quiz_flow.md) | 28 | 90 | 51 | 39 | 0 | 0 | FAIL |
| [test_round_engine](groups/test_round_engine.md) | 22 | 94 | 94 | 0 | 0 | 0 | PASS |

Group descriptions:

- **test_question_loader**: 99 of 99 executions passed across 23 test cases. All test cases in this group were successful.
- **test_quiz_flow**: 51 of 90 executions passed across 28 test cases. Not successful: test_declining_replay_finishes_after_one_round, test_affirmative_replies_start_another_round, test_negative_replies_end_the_game, test_invalid_replay_answers_are_asked_again, test_fast_correct_questions_are_retired_but_five_always_remain, test_retired_questions_never_return_in_later_rounds, test_five_question_pool_is_never_reduced, test_weights_depend_only_on_the_immediately_previous_round, test_game_needs_at_least_five_questions, test_pool_falling_below_five_is_a_hard_error, test_game_uses_console_and_real_services_by_default, test_game_defaults_are_independent, test_main_plays_the_shared_question_file_from_any_directory, test_main_reports_question_file_errors, test_main_cancels_cleanly_on_eof_or_interrupt, test_module_runs_as_a_script.
- **test_round_engine**: 94 of 94 executions passed across 22 test cases. All test cases in this group were successful.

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
