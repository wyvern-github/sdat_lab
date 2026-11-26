# Test group: test_scoring_and_data

Source: `stage_one/tests/test_scoring_and_data.py`  
Run: 2026-11-26 23:54:27 CET (revision f29345b)

Scoring and question data: score counting and integrity of ``QUESTIONS``.

Unit under test: ``quiz.calculate_score`` and the built-in ``quiz.QUESTIONS`` tuple. The tests cover the empty, single, and full-quiz boundaries of scoring and the structural rules of the project brief for the question data.

**Status: FAIL** - 1 of 12 executions passed across 4 test cases. Not successful: test_calculate_score_counts_correct_and_total, test_calculate_score_accepts_a_one_shot_iterator, test_built_in_questions_meet_the_brief.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 11 | 0 | 0 | 12 |

`##..................` 1/12 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_calculate_score_counts_correct_and_total](#test_calculate_score_counts_correct_and_total) | STATEMENT, BOUNDARY, EQUIVALENCE | 9 | FAIL |
| [test_calculate_score_accepts_a_one_shot_iterator](#test_calculate_score_accepts_a_one_shot_iterator) | STATEMENT, EQUIVALENCE | 1 | FAIL |
| [test_built_in_questions_meet_the_brief](#test_built_in_questions_meet_the_brief) | BOUNDARY, EQUIVALENCE | 1 | FAIL |
| [test_built_in_questions_are_unique_and_have_distinct_choices](#test_built_in_questions_are_unique_and_have_distinct_choices) | EQUIVALENCE | 1 | PASS |

## test_calculate_score_counts_correct_and_total

**Score is the number of correct answers and the total asked.**

- Result: **FAIL** (0 passed, 9 failed, 0 errors, 0 skipped of 9)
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
| empty-quiz | FAIL | 0.8 ms |
| one-correct | FAIL | 0.8 ms |
| one-wrong | FAIL | 0.7 ms |
| mixed-two | FAIL | 0.8 ms |
| all-wrong | FAIL | 0.8 ms |
| all-correct | FAIL | 0.8 ms |
| alternating | FAIL | 0.8 ms |
| last-only | FAIL | 0.7 ms |
| first-only | FAIL | 0.7 ms |

</details>

Failure `empty-quiz`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `one-correct`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `one-wrong`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `mixed-two`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `all-wrong`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `all-correct`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `alternating`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `last-only`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `first-only`:

```text
tests/test_scoring_and_data.py:39: in test_calculate_score_counts_correct_and_total
    assert calculate_score(results) == expected
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

## test_calculate_score_accepts_a_one_shot_iterator

**A generator of results is consumed exactly once.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

The caller passes a generator instead of a list, so iterating it twice (once for the sum, once for the length) would lose data.

Why this test exists and what it covers:

- Equivalence class: any iterable, not only sequences.

Expected result:

The generator yields (2, 3) for True, False, True.

Failure ``:

```text
tests/test_scoring_and_data.py:52: in test_calculate_score_accepts_a_one_shot_iterator
    assert calculate_score(value for value in (True, False, True)) == (2, 3)
quiz.py:25: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

## test_built_in_questions_meet_the_brief

**The built-in question set follows the project brief.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

The shipped QUESTIONS tuple is inspected without playing.

Why this test exists and what it covers:

- Boundary: the brief requires at least five questions.
- Each question has text, exactly the labels A-D with non-empty choices, and a correct answer that is one of those labels.

Expected result:

All structural rules hold for every question.

Failure ``:

```text
tests/test_scoring_and_data.py:66: in test_built_in_questions_meet_the_brief
    assert len(QUESTIONS) >= 5
E   assert 0 >= 5
E    +  where 0 = len(())
```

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
