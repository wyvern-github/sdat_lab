# Stage Two - test report

**Result: FAILED**  
207 of 215 test executions passed (96.3%). 8 failed and 0 ended with an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 23:57:57 CET |
| Git revision | 3fd1ea1 (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 0.88 s |
| Test cases (functions) | 46 |
| Test executions (incl. parameter sets) | 215 |

Full reports of this run: [HTML](stage_two_test_report.html), [PDF](stage_two_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 207 | `###################.` 96.3% |
| FAIL | 8 | `#...................` 3.7% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 100.0% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (12/12 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_two/question_loader.py | 55/55 | 22/22 | 10/10 |
| stage_two/quiz.py | 65/65 | 22/22 | 2/2 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 99 | 0 | 0 | 0 | PASS |
| [test_quiz_flow](groups/test_quiz_flow.md) | 11 | 15 | 7 | 8 | 0 | 0 | FAIL |
| [test_quiz_rules](groups/test_quiz_rules.md) | 12 | 101 | 101 | 0 | 0 | 0 | PASS |

Group descriptions:

- **test_question_loader**: 99 of 99 executions passed across 23 test cases. All test cases in this group were successful.
- **test_quiz_flow**: 7 of 15 executions passed across 11 test cases. Not successful: test_default_input_and_output_use_the_console, test_defaults_are_independent, test_main_plays_the_default_question_file_from_any_directory, test_main_reports_a_bad_question_file_without_starting, test_main_cancels_cleanly_on_eof_or_interrupt, test_module_runs_as_a_script.
- **test_quiz_rules**: 101 of 101 executions passed across 12 test cases. All test cases in this group were successful.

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
