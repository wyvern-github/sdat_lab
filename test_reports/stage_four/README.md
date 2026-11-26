# Stage Four - test report

**Result: PASSED**  
296 of 296 test executions passed (100.0%). No test failed and no test raised an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-26 13:08:23 CET |
| Git revision | de23c6a (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 8.62 s |
| Test cases (functions) | 124 |
| Test executions (incl. parameter sets) | 296 |

Full reports of this run: [HTML](stage_four_test_report.html), [PDF](stage_four_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 296 | `####################` 100.0% |
| FAIL | 0 | `....................` 0.0% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 100.0% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (48/48 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_four/main.py | 21/21 | 2/2 | 0/0 |
| stage_four/main_window.py | 415/415 | 46/46 | 8/8 |
| stage_four/question_loader.py | 89/89 | 40/40 | 12/12 |
| stage_four/quiz_engine.py | 323/323 | 64/64 | 22/22 |
| stage_four/statistics_widget.py | 426/426 | 40/40 | 6/6 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_main_window](groups/test_main_window.md) | 28 | 30 | 30 | 0 | 0 | 0 | PASS |
| [test_question_loader](groups/test_question_loader.md) | 22 | 92 | 92 | 0 | 0 | 0 | PASS |
| [test_quiz_engine](groups/test_quiz_engine.md) | 53 | 148 | 148 | 0 | 0 | 0 | PASS |
| [test_statistics_widget](groups/test_statistics_widget.md) | 21 | 26 | 26 | 0 | 0 | 0 | PASS |

Group descriptions:

- **test_main_window**: 30 of 30 executions passed across 28 test cases. All test cases in this group were successful.
- **test_question_loader**: 92 of 92 executions passed across 22 test cases. All test cases in this group were successful.
- **test_quiz_engine**: 148 of 148 executions passed across 53 test cases. All test cases in this group were successful.
- **test_statistics_widget**: 26 of 26 executions passed across 21 test cases. All test cases in this group were successful.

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

None. Every executed test passed.
