# Stage Three - test report

**Result: PASSED**  
283 of 283 test executions passed (100.0%). No test failed and no test raised an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-27 00:00:19 CET |
| Git revision | aa7ca48 (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 1.29 s |
| Test cases (functions) | 73 |
| Test executions (incl. parameter sets) | 283 |

Full reports of this run: [HTML](stage_three_test_report.html), [PDF](stage_three_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 283 | `####################` 100.0% |
| FAIL | 0 | `....................` 0.0% |
| ERROR | 0 | `....................` 0.0% |
| SKIP | 0 | `....................` 0.0% |

## Coverage metrics

| Metric | Result | Required | Meaning |
| --- | --- | ---: | --- |
| Statement | `####################` 100.0% | 100% | Share of executable statements run by the tests. |
| Branch | `####################` 100.0% | 100% | Share of decision outcomes (true/false jumps) taken. |
| MC/DC | `####################` 100.0% (22/22 conditions) | 100% | Conditions of multi-condition decisions with a measured independence pair. |

### Coverage per source file

| File | Statements | Branches | MC/DC conditions |
| --- | --- | --- | --- |
| stage_three/question_loader.py | 55/55 | 22/22 | 10/10 |
| stage_three/quiz.py | 86/86 | 26/26 | 0/0 |
| stage_three/round_engine.py | 75/75 | 24/24 | 12/12 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 99 | 0 | 0 | 0 | PASS |
| [test_quiz_flow](groups/test_quiz_flow.md) | 28 | 90 | 90 | 0 | 0 | 0 | PASS |
| [test_round_engine](groups/test_round_engine.md) | 22 | 94 | 94 | 0 | 0 | 0 | PASS |

Group descriptions:

- **test_question_loader**: 99 of 99 executions passed across 23 test cases. All test cases in this group were successful.
- **test_quiz_flow**: 90 of 90 executions passed across 28 test cases. All test cases in this group were successful.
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

None. Every executed test passed.
