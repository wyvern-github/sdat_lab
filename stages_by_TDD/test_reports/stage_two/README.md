# Stage Two - test report

**Result: PASSED**  
215 of 215 test executions passed (100.0%). No test failed and no test raised an error.

| Item | Value |
| --- | --- |
| Generated | 2026-11-27 00:00:16 CET |
| Git revision | aa7ca48 (working tree has uncommitted changes) |
| Python | 3.9.6 |
| Platform | macOS-15.8.3-x86_64-i386-64bit |
| Duration | 0.90 s |
| Test cases (functions) | 46 |
| Test executions (incl. parameter sets) | 215 |

Full reports of this run: [HTML](stage_two_test_report.html), [PDF](stage_two_test_report.pdf), [MC/DC analysis](mcdc_analysis.md).

## Overall metrics

| Outcome | Executions | Share |
| --- | ---: | --- |
| PASS | 215 | `####################` 100.0% |
| FAIL | 0 | `....................` 0.0% |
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
| stage_two/quiz.py | 79/79 | 26/26 | 2/2 |

## Test groups

| Group | Cases | Executions | Passed | Failed | Errors | Skipped | Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [test_question_loader](groups/test_question_loader.md) | 23 | 99 | 99 | 0 | 0 | 0 | PASS |
| [test_quiz_flow](groups/test_quiz_flow.md) | 11 | 15 | 15 | 0 | 0 | 0 | PASS |
| [test_quiz_rules](groups/test_quiz_rules.md) | 12 | 101 | 101 | 0 | 0 | 0 | PASS |

Group descriptions:

- **test_question_loader**: 99 of 99 executions passed across 23 test cases. All test cases in this group were successful.
- **test_quiz_flow**: 15 of 15 executions passed across 11 test cases. All test cases in this group were successful.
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

None. Every executed test passed.
