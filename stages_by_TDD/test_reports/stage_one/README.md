# Stage One - test report

**Result: FAILED**  
145 of 152 test executions passed (95.4%). 7 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:55:48 CET |
| Git revision | 7f3a47f (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 0.57 s |
| Test cases (functions) | 19 |
| Test executions (incl. parameter sets) | 152 |

Full reports of this run: [HTML](stage_one_test_report.html), [PDF](stage_one_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 145 | `###################.` 95.4% |
| FAIL | 7 | `#...................` 4.6% |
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
| stage_one/quiz.py | 37/37 | 10/10 | 0/0 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_answer_checking](groups/test_answer_checking.md) | 5 | 118 | 118 | 0 | 0 | 0 | PASS |
| [test_quiz_flow](groups/test_quiz_flow.md) | 10 | 22 | 15 | 7 | 0 | 0 | FAIL |
| [test_scoring_and_data](groups/test_scoring_and_data.md) | 4 | 12 | 12 | 0 | 0 | 0 | PASS |

Group descriptions:

- **test_answer_checking**: 118 of 118 executions passed across 5 test cases. All test cases in this group were successful.
- **test_quiz_flow**: 15 of 22 executions passed across 10 test cases. Not successful: test_default_input_and_output_use_the_console, test_each_default_is_independent_of_the_other, test_main_returns_zero_after_a_completed_quiz, test_main_cancels_cleanly_when_input_ends_or_is_interrupted, test_module_runs_as_a_script.
- **test_scoring_and_data**: 12 of 12 executions passed across 4 test cases. All test cases in this group were successful.

## Test cases by coverage technique

| Technique | Test cases | Executions | Description |
| --- | ---: | ---: | --- |
| STATEMENT | 8 | 41 | Executes every statement of the unit under test at least once. |
| BRANCH | 11 | 107 | Takes both the true and the false outcome of a decision. |
| MCDC | 2 | 13 | Modified condition/decision coverage: shows that one condition independently changes the decision outcome (an independence pair). |
| BOUNDARY | 7 | 103 | Exercises values on, just below, and just above a limit. |
| EQUIVALENCE | 12 | 144 | Represents a whole class of inputs that must behave alike. |
| INTEGRATION | 3 | 10 | Exercises several units or the user interface together. |

## Unsuccessful tests

- `test_quiz_flow::test_default_input_and_output_use_the_console`
  - `no parameters`: failed
- `test_quiz_flow::test_each_default_is_independent_of_the_other`
  - `default-input-only`: failed
  - `default-output-only`: failed
- `test_quiz_flow::test_main_returns_zero_after_a_completed_quiz`
  - `no parameters`: failed
- `test_quiz_flow::test_main_cancels_cleanly_when_input_ends_or_is_interrupted`
  - `EOFError`: failed
  - `KeyboardInterrupt`: failed
- `test_quiz_flow::test_module_runs_as_a_script`
  - `no parameters`: failed
