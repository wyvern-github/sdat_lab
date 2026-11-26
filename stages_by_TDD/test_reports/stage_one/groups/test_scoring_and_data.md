# Test group: test_scoring_and_data

Source: `stage_one/tests/test_scoring_and_data.py`  
Run: 2026-11-27 00:01:32 CET (revision 89683b4 (working tree has uncommitted changes))

Scoring and question data: score counting and integrity of ``QUESTIONS``.

Unit under test: ``quiz.calculate_score`` and the built-in ``quiz.QUESTIONS`` tuple. The tests cover the empty, single, and full-quiz boundaries of scoring and the structural rules of the project brief for the question data.

**Status: PASS** - 12 of 12 executions passed across 4 test cases. All test cases in this group were successful.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 12 | 0 | 0 | 0 | 12 |

`####################` 12/12 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_calculate_score_counts_correct_and_total](#test_calculate_score_counts_correct_and_total) | STATEMENT, BOUNDARY, EQUIVALENCE | 9 | PASS |
| [test_calculate_score_accepts_a_one_shot_iterator](#test_calculate_score_accepts_a_one_shot_iterator) | STATEMENT, EQUIVALENCE | 1 | PASS |
| [test_built_in_questions_meet_the_brief](#test_built_in_questions_meet_the_brief) | BOUNDARY, EQUIVALENCE | 1 | PASS |
| [test_built_in_questions_are_unique_and_have_distinct_choices](#test_built_in_questions_are_unique_and_have_distinct_choices) | EQUIVALENCE | 1 | PASS |

## test_calculate_score_counts_correct_and_total

**Score is the number of correct answers and the total asked.**

- Result: **PASS** (9 passed, 0 failed, 0 errors, 0 skipped of 9)
- Coverage type: STATEMENT, BOUNDARY, EQUIVALENCE

Test situation:

Result lists of length 0, 1, 2, and 5 with none, some, and all answers correct, and with the correct answer first or last.

Why this test exists and what it covers:

- Boundaries: empty quiz (0 of 0), smallest non-empty quiz (1), minimum brief-sized quiz (5), score 0 and score == total.
- Position cases guard against off-by-one errors in the counting.

Expected result:

calculate_score returns (correct_count, total_count).

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| empty-quiz | PASS | 0.6 ms |
| one-correct | PASS | 0.6 ms |
| one-wrong | PASS | 0.6 ms |
| mixed-two | PASS | 0.8 ms |
| all-wrong | PASS | 0.8 ms |
| all-correct | PASS | 0.6 ms |
| alternating | PASS | 0.7 ms |
| last-only | PASS | 0.7 ms |
| first-only | PASS | 0.6 ms |

</details>

## test_calculate_score_accepts_a_one_shot_iterator

**A generator of results is consumed exactly once.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

The caller passes a generator instead of a list, so iterating it twice (once for the sum, once for the length) would lose data.

Why this test exists and what it covers:

- Equivalence class: any iterable, not only sequences.

Expected result:

The generator yields (2, 3) for True, False, True.

## test_built_in_questions_meet_the_brief

**The built-in question set follows the project brief.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

The shipped QUESTIONS tuple is inspected without playing.

Why this test exists and what it covers:

- Boundary: the brief requires at least five questions.
- Each question has text, exactly the labels A-D with non-empty choices, and a correct answer that is one of those labels.

Expected result:

All structural rules hold for every question.

## test_built_in_questions_are_unique_and_have_distinct_choices

**Questions and their choices are not duplicated.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

The shipped QUESTIONS are checked for repeated prompts and for repeated choices inside one question (an ambiguous item).

Why this test exists and what it covers:

- Each question must be asked only once and have four distinguishable choices so that exactly one answer can be correct.

Expected result:

Prompts are unique and each question has four distinct choices.
