# Test group: test_quiz_rules

Source: `stage_two/tests/test_quiz_rules.py`  
Run: 2026-11-27 00:01:20 CET (revision 5fc7aac (working tree has uncommitted changes))

Quiz rules: answer checking, difficulty weights, weighted score, percentage.

Unit under test: the pure functions of ``quiz``. The percentage and weight functions are tested at every boundary of their input space, and the compound guard in ``difficulty_weight`` is covered with MC/DC pairs.

**Status: PASS** - 101 of 101 executions passed across 12 test cases. All test cases in this group were successful.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 101 | 0 | 0 | 0 | 101 |

`####################` 101/101 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_answer_matches_only_the_correct_label](#test_answer_matches_only_the_correct_label) | STATEMENT, BRANCH, EQUIVALENCE, MCDC | 16 | PASS |
| [test_answer_ignores_case_and_surrounding_whitespace](#test_answer_ignores_case_and_surrounding_whitespace) | EQUIVALENCE, BOUNDARY | 20 | PASS |
| [test_invalid_answers_are_incorrect_and_never_raise](#test_invalid_answers_are_incorrect_and_never_raise) | BRANCH, BOUNDARY, EQUIVALENCE | 18 | PASS |
| [test_difficulty_weights_follow_the_brief](#test_difficulty_weights_follow_the_brief) | STATEMENT, BRANCH, EQUIVALENCE, MCDC | 3 | PASS |
| [test_unsupported_difficulty_raises_value_error](#test_unsupported_difficulty_raises_value_error) | MCDC, BRANCH, EQUIVALENCE | 8 | PASS |
| [test_score_counts_correct_earned_and_maximum_points](#test_score_counts_correct_earned_and_maximum_points) | STATEMENT, BRANCH, BOUNDARY | 6 | PASS |
| [test_single_question_quiz_scores_its_weight](#test_single_question_quiz_scores_its_weight) | BOUNDARY, EQUIVALENCE | 3 | PASS |
| [test_score_rejects_mismatched_question_and_answer_counts](#test_score_rejects_mismatched_question_and_answer_counts) | BOUNDARY, BRANCH | 4 | PASS |
| [test_score_rejects_an_empty_quiz](#test_score_rejects_an_empty_quiz) | BOUNDARY, BRANCH | 1 | PASS |
| [test_score_propagates_an_invalid_difficulty](#test_score_propagates_an_invalid_difficulty) | BRANCH, INTEGRATION | 1 | PASS |
| [test_percentage_is_rounded_to_the_nearest_whole_number](#test_percentage_is_rounded_to_the_nearest_whole_number) | BOUNDARY, EQUIVALENCE, STATEMENT | 18 | PASS |
| [test_percentage_rejects_a_non_positive_maximum](#test_percentage_rejects_a_non_positive_maximum) | BOUNDARY, BRANCH | 3 | PASS |

## test_answer_matches_only_the_correct_label

**Each of the 16 answer/correct-label pairs is judged correctly.**

- Result: **PASS** (16 passed, 0 failed, 0 errors, 0 skipped of 16)
- Coverage type: STATEMENT, BRANCH, EQUIVALENCE, MCDC

Test situation:

Every label typed against every possible correct label.

Why this test exists and what it covers:

- True and false branch of the comparison statement.
- The single-condition decision's independence pair is the equal / different label cases.

Expected result:

Correct exactly when the two labels are identical.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| A-A | PASS | 0.7 ms |
| A-B | PASS | 0.6 ms |
| A-C | PASS | 0.6 ms |
| A-D | PASS | 0.6 ms |
| B-A | PASS | 0.6 ms |
| B-B | PASS | 1.1 ms |
| B-C | PASS | 0.6 ms |
| B-D | PASS | 0.6 ms |
| C-A | PASS | 0.7 ms |
| C-B | PASS | 0.6 ms |
| C-C | PASS | 0.6 ms |
| C-D | PASS | 0.6 ms |
| D-A | PASS | 0.6 ms |
| D-B | PASS | 0.6 ms |
| D-C | PASS | 0.6 ms |
| D-D | PASS | 0.6 ms |

</details>

## test_answer_ignores_case_and_surrounding_whitespace

**' b ' counts as B, as the project brief requires.**

- Result: **PASS** (20 passed, 0 failed, 0 errors, 0 skipped of 20)
- Coverage type: EQUIVALENCE, BOUNDARY

Test situation:

Lowercase and whitespace-padded forms of each correct label.

Why this test exists and what it covers:

- Boundary: no padding, one-sided padding, two-sided padding.

Expected result:

Judged correct.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 'a'-'A' | PASS | 0.6 ms |
| ' a '-'A' | PASS | 0.7 ms |
| '\\tA\\n'-'A' | PASS | 0.7 ms |
| '  A'-'A' | PASS | 0.8 ms |
| 'A   '-'A' | PASS | 0.8 ms |
| 'b'-'B' | PASS | 0.7 ms |
| ' b '-'B' | PASS | 0.7 ms |
| '\\tB\\n'-'B' | PASS | 0.6 ms |
| '  B'-'B' | PASS | 0.6 ms |
| 'B   '-'B' | PASS | 0.7 ms |
| 'c'-'C' | PASS | 0.6 ms |
| ' c '-'C' | PASS | 0.6 ms |
| '\\tC\\n'-'C' | PASS | 0.6 ms |
| '  C'-'C' | PASS | 0.6 ms |
| 'C   '-'C' | PASS | 0.7 ms |
| 'd'-'D' | PASS | 0.7 ms |
| ' d '-'D' | PASS | 0.8 ms |
| '\\tD\\n'-'D' | PASS | 0.6 ms |
| '  D'-'D' | PASS | 0.8 ms |
| 'D   '-'D' | PASS | 0.8 ms |

</details>

## test_invalid_answers_are_incorrect_and_never_raise

**Empty, malformed, out-of-range, and non-string answers are wrong.**

- Result: **PASS** (18 passed, 0 failed, 0 errors, 0 skipped of 18)
- Coverage type: BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

Strings next to the A-D range, empty text, and values of other types.

Why this test exists and what it covers:

- True branch of the isinstance(answer, str) guard for the non-strings.
- Boundary characters '@', 'E', '`', 'e' just outside the label range.

Expected result:

False without raising an exception.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| str:'' | PASS | 0.6 ms |
| str:' ' | PASS | 0.6 ms |
| str:'X' | PASS | 0.5 ms |
| str:'AA' | PASS | 0.5 ms |
| str:'A!' | PASS | 0.5 ms |
| str:'1' | PASS | 0.5 ms |
| str:'@' | PASS | 0.5 ms |
| str:'E' | PASS | 0.6 ms |
| str:'`' | PASS | 0.6 ms |
| str:'e' | PASS | 0.8 ms |
| NoneType: | PASS | 0.7 ms |
| int: | PASS | 0.7 ms |
| float: | PASS | 0.6 ms |
| bool: | PASS | 0.6 ms |
| list: | PASS | 0.6 ms |
| dict: | PASS | 0.5 ms |
| bytes: | PASS | 0.6 ms |
| object: | PASS | 0.5 ms |

</details>

## test_difficulty_weights_follow_the_brief

**easy = 1, medium = 2, hard = 3.**

- Result: **PASS** (3 passed, 0 failed, 0 errors, 0 skipped of 3)
- Coverage type: STATEMENT, BRANCH, EQUIVALENCE, MCDC

Test situation:

Each supported difficulty level.

Why this test exists and what it covers:

- Decision: 'not isinstance(d, str) or d not in WEIGHTS'. Supported values are the all-False vector that anchors the MC/DC pairs.

Expected result:

The weight from the brief's table.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| easy-1 | PASS | 0.6 ms |
| medium-2 | PASS | 0.6 ms |
| hard-3 | PASS | 0.6 ms |

</details>

## test_unsupported_difficulty_raises_value_error

**Unknown or wrongly typed difficulty raises ValueError.**

- Result: **PASS** (8 passed, 0 failed, 0 errors, 0 skipped of 8)
- Coverage type: MCDC, BRANCH, EQUIVALENCE

Test situation:

Null, number, unhashable containers, unknown or differently spelled difficulty names.

Why this test exists and what it covers:

- MC/DC for 'not isinstance(d, str) or d not in WEIGHTS': type-* make condition 1 True (short-circuit), value-* keep it False and make condition 2 True.
- Unhashable values prove the type check runs before the lookup (no TypeError leaks out).

Expected result:

ValueError 'Unsupported difficulty'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 0.8 ms |
| type-int | PASS | 0.6 ms |
| type-unhashable-list | PASS | 0.8 ms |
| type-unhashable-dict | PASS | 0.6 ms |
| value-unknown | PASS | 0.6 ms |
| value-capitalised | PASS | 0.7 ms |
| value-empty | PASS | 0.6 ms |
| value-padded | PASS | 0.6 ms |

</details>

## test_score_counts_correct_earned_and_maximum_points

**Weighted score sums only correct answers' weights.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
- Coverage type: STATEMENT, BRANCH, BOUNDARY

Test situation:

Five questions (weights 1, 2, 3, 1, 2; maximum 9) with none, some, one, or all answers correct, including first/last position.

Why this test exists and what it covers:

- Boundaries: 0 points earned, maximum earned, a single answer earned.
- Both branches of the per-answer correctness check.

Expected result:

(correct count, earned points, maximum points).

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| one-wrong | PASS | 0.7 ms |
| all-wrong | PASS | 0.7 ms |
| all-correct | PASS | 0.7 ms |
| only-last-medium | PASS | 0.7 ms |
| only-first-easy | PASS | 0.7 ms |
| only-hard | PASS | 0.7 ms |

</details>

## test_single_question_quiz_scores_its_weight

**A one-question quiz earns exactly that question's weight.**

- Result: **PASS** (3 passed, 0 failed, 0 errors, 0 skipped of 3)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

One correct answer for each difficulty.

Why this test exists and what it covers:

- Smallest non-empty input to calculate_score.

Expected result:

(1, weight, weight).

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| easy | PASS | 0.6 ms |
| medium | PASS | 1.0 ms |
| hard | PASS | 0.7 ms |

</details>

## test_score_rejects_mismatched_question_and_answer_counts

**The number of answers must equal the number of questions.**

- Result: **PASS** (4 passed, 0 failed, 0 errors, 0 skipped of 4)
- Coverage type: BOUNDARY, BRANCH

Test situation:

One answer too few/many, none at all, and an extra answer for a single-question quiz.

Why this test exists and what it covers:

- Boundary: off by one in both directions around the equal case.

Expected result:

ValueError 'same number'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| one-answer-missing | PASS | 0.8 ms |
| one-answer-extra | PASS | 0.8 ms |
| no-answers | PASS | 0.7 ms |
| extra-for-one-question | PASS | 0.7 ms |

</details>

## test_score_rejects_an_empty_quiz

**A quiz needs at least one question.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Empty question and answer lists.

Why this test exists and what it covers:

- True branch of 'not questions', the lower boundary of the input size.

Expected result:

ValueError 'at least one question'.

## test_score_propagates_an_invalid_difficulty

**A question with an unsupported difficulty is not silently scored.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, INTEGRATION

Test situation:

One of the questions has difficulty 'trivial'.

Why this test exists and what it covers:

- The brief forbids substituting default values for malformed data.

Expected result:

ValueError 'Unsupported difficulty'.

## test_percentage_is_rounded_to_the_nearest_whole_number

**Percentage = earned / maximum x 100, nearest whole number.**

- Result: **PASS** (18 passed, 0 failed, 0 errors, 0 skipped of 18)
- Coverage type: BOUNDARY, EQUIVALENCE, STATEMENT

Test situation:

Zero, full, the brief's 7 of 10, thirds, exact .5 fractions (12.5, 37.5, 62.5, 87.5, 0.5, 99.5), and values just below/above .5.

Why this test exists and what it covers:

- Boundaries: 0%, 100%, and the rounding midpoint. Python's round() uses banker's rounding (12.5 -> 12); the brief asks for the nearest whole number, so halves must round up (12.5 -> 13).

Expected result:

The documented percentage.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| zero-of-one | PASS | 0.7 ms |
| full-of-one | PASS | 0.7 ms |
| brief-example | PASS | 0.7 ms |
| zero | PASS | 0.7 ms |
| full | PASS | 0.9 ms |
| third-rounds-down | PASS | 0.8 ms |
| two-thirds-rounds-up | PASS | 0.7 ms |
| half-12.5-rounds-up | PASS | 0.7 ms |
| half-37.5-rounds-up | PASS | 0.7 ms |
| half-62.5-rounds-up | PASS | 0.8 ms |
| half-87.5-rounds-up | PASS | 0.8 ms |
| half-0.5-rounds-up | PASS | 0.8 ms |
| half-99.5-rounds-up | PASS | 0.7 ms |
| just-below-half | PASS | 0.7 ms |
| 0.497-rounds-down | PASS | 0.7 ms |
| 99-percent | PASS | 0.8 ms |
| tiny-share | PASS | 1.0 ms |
| large-values-99.95 | PASS | 1.0 ms |

</details>

## test_percentage_rejects_a_non_positive_maximum

**The maximum score must be positive.**

- Result: **PASS** (3 passed, 0 failed, 0 errors, 0 skipped of 3)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Maximum of 0 (boundary), -1 (just below), and -10.

Why this test exists and what it covers:

- True branch of 'maximum_points <= 0'; 1 is the first accepted value (see the percentage test).

Expected result:

ValueError 'maximum score must be positive'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0 | PASS | 0.9 ms |
| -1 | PASS | 1.0 ms |
| -10 | PASS | 2.6 ms |

</details>
