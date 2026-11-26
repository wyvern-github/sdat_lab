# Test group: test_quiz_rules

Source: `stage_two/tests/test_quiz_rules.py`  
Run: 2026-11-26 23:57:12 CET (revision a1b915d (working tree has uncommitted changes))

Quiz rules: answer checking, difficulty weights, weighted score, percentage.

Unit under test: the pure functions of ``quiz``. The percentage and weight functions are tested at every boundary of their input space, and the compound guard in ``difficulty_weight`` is covered with MC/DC pairs.

**Status: FAIL** - 0 of 101 executions passed across 12 test cases. Not successful: test_answer_matches_only_the_correct_label, test_answer_ignores_case_and_surrounding_whitespace, test_invalid_answers_are_incorrect_and_never_raise, test_difficulty_weights_follow_the_brief, test_unsupported_difficulty_raises_value_error, test_score_counts_correct_earned_and_maximum_points, test_single_question_quiz_scores_its_weight, test_score_rejects_mismatched_question_and_answer_counts, test_score_rejects_an_empty_quiz, test_score_propagates_an_invalid_difficulty, test_percentage_is_rounded_to_the_nearest_whole_number, test_percentage_rejects_a_non_positive_maximum.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 101 | 0 | 0 | 101 |

`....................` 0/101 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_answer_matches_only_the_correct_label](#test_answer_matches_only_the_correct_label) | STATEMENT, BRANCH, EQUIVALENCE, MCDC | 16 | FAIL |
| [test_answer_ignores_case_and_surrounding_whitespace](#test_answer_ignores_case_and_surrounding_whitespace) | EQUIVALENCE, BOUNDARY | 20 | FAIL |
| [test_invalid_answers_are_incorrect_and_never_raise](#test_invalid_answers_are_incorrect_and_never_raise) | BRANCH, BOUNDARY, EQUIVALENCE | 18 | FAIL |
| [test_difficulty_weights_follow_the_brief](#test_difficulty_weights_follow_the_brief) | STATEMENT, BRANCH, EQUIVALENCE, MCDC | 3 | FAIL |
| [test_unsupported_difficulty_raises_value_error](#test_unsupported_difficulty_raises_value_error) | MCDC, BRANCH, EQUIVALENCE | 8 | FAIL |
| [test_score_counts_correct_earned_and_maximum_points](#test_score_counts_correct_earned_and_maximum_points) | STATEMENT, BRANCH, BOUNDARY | 6 | FAIL |
| [test_single_question_quiz_scores_its_weight](#test_single_question_quiz_scores_its_weight) | BOUNDARY, EQUIVALENCE | 3 | FAIL |
| [test_score_rejects_mismatched_question_and_answer_counts](#test_score_rejects_mismatched_question_and_answer_counts) | BOUNDARY, BRANCH | 4 | FAIL |
| [test_score_rejects_an_empty_quiz](#test_score_rejects_an_empty_quiz) | BOUNDARY, BRANCH | 1 | FAIL |
| [test_score_propagates_an_invalid_difficulty](#test_score_propagates_an_invalid_difficulty) | BRANCH, INTEGRATION | 1 | FAIL |
| [test_percentage_is_rounded_to_the_nearest_whole_number](#test_percentage_is_rounded_to_the_nearest_whole_number) | BOUNDARY, EQUIVALENCE, STATEMENT | 18 | FAIL |
| [test_percentage_rejects_a_non_positive_maximum](#test_percentage_rejects_a_non_positive_maximum) | BOUNDARY, BRANCH | 3 | FAIL |

## test_answer_matches_only_the_correct_label

**Each of the 16 answer/correct-label pairs is judged correctly.**

- Result: **FAIL** (0 passed, 16 failed, 0 errors, 0 skipped of 16)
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
| A-A | FAIL | 0.8 ms |
| A-B | FAIL | 0.9 ms |
| A-C | FAIL | 0.8 ms |
| A-D | FAIL | 0.7 ms |
| B-A | FAIL | 0.9 ms |
| B-B | FAIL | 0.8 ms |
| B-C | FAIL | 0.8 ms |
| B-D | FAIL | 0.7 ms |
| C-A | FAIL | 0.7 ms |
| C-B | FAIL | 0.7 ms |
| C-C | FAIL | 0.7 ms |
| C-D | FAIL | 0.7 ms |
| D-A | FAIL | 0.8 ms |
| D-B | FAIL | 0.8 ms |
| D-C | FAIL | 0.7 ms |
| D-D | FAIL | 0.7 ms |

</details>

Failure `A-A`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-B`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-C`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-D`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-A`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-B`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-C`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-D`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-A`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-B`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-C`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-D`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-A`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-B`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-C`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-D`:

```text
tests/test_quiz_rules.py:47: in test_answer_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_answer_ignores_case_and_surrounding_whitespace

**' b ' counts as B, as the project brief requires.**

- Result: **FAIL** (0 passed, 20 failed, 0 errors, 0 skipped of 20)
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
| 'a'-'A' | FAIL | 0.8 ms |
| ' a '-'A' | FAIL | 0.8 ms |
| '\\tA\\n'-'A' | FAIL | 0.7 ms |
| '  A'-'A' | FAIL | 0.7 ms |
| 'A   '-'A' | FAIL | 0.7 ms |
| 'b'-'B' | FAIL | 0.7 ms |
| ' b '-'B' | FAIL | 0.8 ms |
| '\\tB\\n'-'B' | FAIL | 0.7 ms |
| '  B'-'B' | FAIL | 0.8 ms |
| 'B   '-'B' | FAIL | 0.7 ms |
| 'c'-'C' | FAIL | 0.8 ms |
| ' c '-'C' | FAIL | 0.7 ms |
| '\\tC\\n'-'C' | FAIL | 1.1 ms |
| '  C'-'C' | FAIL | 0.9 ms |
| 'C   '-'C' | FAIL | 2.0 ms |
| 'd'-'D' | FAIL | 2.6 ms |
| ' d '-'D' | FAIL | 2.2 ms |
| '\\tD\\n'-'D' | FAIL | 0.9 ms |
| '  D'-'D' | FAIL | 0.7 ms |
| 'D   '-'D' | FAIL | 0.7 ms |

</details>

Failure `'a'-'A'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' a '-'A'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\tA\\n'-'A'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  A'-'A'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A   '-'A'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'b'-'B'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' b '-'B'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\tB\\n'-'B'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  B'-'B'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'B   '-'B'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'c'-'C'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' c '-'C'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\tC\\n'-'C'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  C'-'C'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'C   '-'C'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'d'-'D'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' d '-'D'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\tD\\n'-'D'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  D'-'D'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'D   '-'D'`:

```text
tests/test_quiz_rules.py:65: in test_answer_ignores_case_and_surrounding_whitespace
    assert is_correct_answer(typed, correct_answer) is True
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_invalid_answers_are_incorrect_and_never_raise

**Empty, malformed, out-of-range, and non-string answers are wrong.**

- Result: **FAIL** (0 passed, 18 failed, 0 errors, 0 skipped of 18)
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
| str:'' | FAIL | 0.7 ms |
| str:' ' | FAIL | 0.7 ms |
| str:'X' | FAIL | 0.7 ms |
| str:'AA' | FAIL | 0.7 ms |
| str:'A!' | FAIL | 0.7 ms |
| str:'1' | FAIL | 0.7 ms |
| str:'@' | FAIL | 0.7 ms |
| str:'E' | FAIL | 0.7 ms |
| str:'`' | FAIL | 0.7 ms |
| str:'e' | FAIL | 0.7 ms |
| NoneType: | FAIL | 0.7 ms |
| int: | FAIL | 0.7 ms |
| float: | FAIL | 0.7 ms |
| bool: | FAIL | 0.7 ms |
| list: | FAIL | 0.7 ms |
| dict: | FAIL | 0.7 ms |
| bytes: | FAIL | 0.8 ms |
| object: | FAIL | 1.1 ms |

</details>

Failure `str:''`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:' '`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'X'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'AA'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'A!'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'1'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'@'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'E'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'`'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'e'`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `NoneType:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `int:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `float:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `bool:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `list:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `dict:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `bytes:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `object:`:

```text
tests/test_quiz_rules.py:84: in test_invalid_answers_are_incorrect_and_never_raise
    assert is_correct_answer(answer, "A") is False
quiz.py:27: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_difficulty_weights_follow_the_brief

**easy = 1, medium = 2, hard = 3.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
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
| easy-1 | FAIL | 1.0 ms |
| medium-2 | FAIL | 0.8 ms |
| hard-3 | FAIL | 0.7 ms |

</details>

Failure `easy-1`:

```text
tests/test_quiz_rules.py:98: in test_difficulty_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `medium-2`:

```text
tests/test_quiz_rules.py:98: in test_difficulty_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `hard-3`:

```text
tests/test_quiz_rules.py:98: in test_difficulty_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

## test_unsupported_difficulty_raises_value_error

**Unknown or wrongly typed difficulty raises ValueError.**

- Result: **FAIL** (0 passed, 8 failed, 0 errors, 0 skipped of 8)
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
| type-null | FAIL | 0.9 ms |
| type-int | FAIL | 0.7 ms |
| type-unhashable-list | FAIL | 0.8 ms |
| type-unhashable-dict | FAIL | 1.1 ms |
| value-unknown | FAIL | 0.7 ms |
| value-capitalised | FAIL | 0.8 ms |
| value-empty | FAIL | 1.1 ms |
| value-padded | FAIL | 1.0 ms |

</details>

Failure `type-null`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-int`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-unhashable-list`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-unhashable-dict`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-unknown`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-capitalised`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-empty`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-padded`:

```text
tests/test_quiz_rules.py:129: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

## test_score_counts_correct_earned_and_maximum_points

**Weighted score sums only correct answers' weights.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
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
| one-wrong | FAIL | 0.8 ms |
| all-wrong | FAIL | 1.0 ms |
| all-correct | FAIL | 0.8 ms |
| only-last-medium | FAIL | 0.7 ms |
| only-first-easy | FAIL | 0.8 ms |
| only-hard | FAIL | 0.7 ms |

</details>

Failure `one-wrong`:

```text
tests/test_quiz_rules.py:154: in test_score_counts_correct_earned_and_maximum_points
    assert calculate_score(make_questions(), answers) == expected
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `all-wrong`:

```text
tests/test_quiz_rules.py:154: in test_score_counts_correct_earned_and_maximum_points
    assert calculate_score(make_questions(), answers) == expected
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `all-correct`:

```text
tests/test_quiz_rules.py:154: in test_score_counts_correct_earned_and_maximum_points
    assert calculate_score(make_questions(), answers) == expected
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `only-last-medium`:

```text
tests/test_quiz_rules.py:154: in test_score_counts_correct_earned_and_maximum_points
    assert calculate_score(make_questions(), answers) == expected
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `only-first-easy`:

```text
tests/test_quiz_rules.py:154: in test_score_counts_correct_earned_and_maximum_points
    assert calculate_score(make_questions(), answers) == expected
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `only-hard`:

```text
tests/test_quiz_rules.py:154: in test_score_counts_correct_earned_and_maximum_points
    assert calculate_score(make_questions(), answers) == expected
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

## test_single_question_quiz_scores_its_weight

**A one-question quiz earns exactly that question's weight.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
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
| easy | FAIL | 0.7 ms |
| medium | FAIL | 0.7 ms |
| hard | FAIL | 0.7 ms |

</details>

Failure `easy`:

```text
tests/test_quiz_rules.py:169: in test_single_question_quiz_scores_its_weight
    weight = difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `medium`:

```text
tests/test_quiz_rules.py:169: in test_single_question_quiz_scores_its_weight
    weight = difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `hard`:

```text
tests/test_quiz_rules.py:169: in test_single_question_quiz_scores_its_weight
    weight = difficulty_weight(difficulty)
quiz.py:32: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

## test_score_rejects_mismatched_question_and_answer_counts

**The number of answers must equal the number of questions.**

- Result: **FAIL** (0 passed, 4 failed, 0 errors, 0 skipped of 4)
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
| one-answer-missing | FAIL | 1.1 ms |
| one-answer-extra | FAIL | 1.1 ms |
| no-answers | FAIL | 0.8 ms |
| extra-for-one-question | FAIL | 0.9 ms |

</details>

Failure `one-answer-missing`:

```text
tests/test_quiz_rules.py:191: in test_score_rejects_mismatched_question_and_answer_counts
    calculate_score(questions, ["A"] * answer_count)
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `one-answer-extra`:

```text
tests/test_quiz_rules.py:191: in test_score_rejects_mismatched_question_and_answer_counts
    calculate_score(questions, ["A"] * answer_count)
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `no-answers`:

```text
tests/test_quiz_rules.py:191: in test_score_rejects_mismatched_question_and_answer_counts
    calculate_score(questions, ["A"] * answer_count)
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

Failure `extra-for-one-question`:

```text
tests/test_quiz_rules.py:191: in test_score_rejects_mismatched_question_and_answer_counts
    calculate_score(questions, ["A"] * answer_count)
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

## test_score_rejects_an_empty_quiz

**A quiz needs at least one question.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Empty question and answer lists.

Why this test exists and what it covers:

- True branch of 'not questions', the lower boundary of the input size.

Expected result:

ValueError 'at least one question'.

Failure ``:

```text
tests/test_quiz_rules.py:204: in test_score_rejects_an_empty_quiz
    calculate_score([], [])
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

## test_score_propagates_an_invalid_difficulty

**A question with an unsupported difficulty is not silently scored.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, INTEGRATION

Test situation:

One of the questions has difficulty 'trivial'.

Why this test exists and what it covers:

- The brief forbids substituting default values for malformed data.

Expected result:

ValueError 'Unsupported difficulty'.

Failure ``:

```text
tests/test_quiz_rules.py:220: in test_score_propagates_an_invalid_difficulty
    calculate_score(questions, ["A"] * 5)
quiz.py:44: in calculate_score
    raise NotImplementedError("calculate_score is not implemented yet.")
E   NotImplementedError: calculate_score is not implemented yet.
```

## test_percentage_is_rounded_to_the_nearest_whole_number

**Percentage = earned / maximum x 100, nearest whole number.**

- Result: **FAIL** (0 passed, 18 failed, 0 errors, 0 skipped of 18)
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
| zero-of-one | FAIL | 0.9 ms |
| full-of-one | FAIL | 1.1 ms |
| brief-example | FAIL | 0.9 ms |
| zero | FAIL | 0.9 ms |
| full | FAIL | 0.9 ms |
| third-rounds-down | FAIL | 0.8 ms |
| two-thirds-rounds-up | FAIL | 0.9 ms |
| half-12.5-rounds-up | FAIL | 0.8 ms |
| half-37.5-rounds-up | FAIL | 0.8 ms |
| half-62.5-rounds-up | FAIL | 0.9 ms |
| half-87.5-rounds-up | FAIL | 0.8 ms |
| half-0.5-rounds-up | FAIL | 0.8 ms |
| half-99.5-rounds-up | FAIL | 1.4 ms |
| just-below-half | FAIL | 0.8 ms |
| 0.497-rounds-down | FAIL | 0.9 ms |
| 99-percent | FAIL | 0.8 ms |
| tiny-share | FAIL | 0.8 ms |
| large-values-99.95 | FAIL | 0.8 ms |

</details>

Failure `zero-of-one`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `full-of-one`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `brief-example`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `zero`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `full`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `third-rounds-down`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `two-thirds-rounds-up`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `half-12.5-rounds-up`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `half-37.5-rounds-up`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `half-62.5-rounds-up`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `half-87.5-rounds-up`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `half-0.5-rounds-up`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `half-99.5-rounds-up`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `just-below-half`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `0.497-rounds-down`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `99-percent`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `tiny-share`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `large-values-99.95`:

```text
tests/test_quiz_rules.py:258: in test_percentage_is_rounded_to_the_nearest_whole_number
    assert calculate_percentage(earned, maximum) == expected
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

## test_percentage_rejects_a_non_positive_maximum

**The maximum score must be positive.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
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
| 0 | FAIL | 1.1 ms |
| -1 | FAIL | 0.8 ms |
| -10 | FAIL | 2.1 ms |

</details>

Failure `0`:

```text
tests/test_quiz_rules.py:273: in test_percentage_rejects_a_non_positive_maximum
    calculate_percentage(0, maximum)
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `-1`:

```text
tests/test_quiz_rules.py:273: in test_percentage_rejects_a_non_positive_maximum
    calculate_percentage(0, maximum)
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```

Failure `-10`:

```text
tests/test_quiz_rules.py:273: in test_percentage_rejects_a_non_positive_maximum
    calculate_percentage(0, maximum)
quiz.py:37: in calculate_percentage
    raise NotImplementedError("calculate_percentage is not implemented yet.")
E   NotImplementedError: calculate_percentage is not implemented yet.
```
