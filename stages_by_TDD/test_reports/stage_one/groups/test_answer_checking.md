# Test group: test_answer_checking

Source: `stage_one/tests/test_answer_checking.py`  
Run: 2026-11-26 23:54:27 CET (revision f29345b)

Answer checking: how a typed answer is matched against the correct label.

Unit under test: ``quiz.is_correct_answer``. The function has one type check and one comparison, so these tests cover every statement and branch, every valid and invalid input class, and the boundaries of the accepted A-D range.

**Status: FAIL** - 0 of 118 executions passed across 5 test cases. Not successful: test_every_label_is_matched_against_every_correct_label, test_case_and_surrounding_whitespace_are_ignored, test_malformed_text_is_never_correct, test_characters_adjacent_to_the_label_range_are_rejected, test_non_string_answers_are_incorrect_without_exception.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 118 | 0 | 0 | 118 |

`....................` 0/118 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_every_label_is_matched_against_every_correct_label](#test_every_label_is_matched_against_every_correct_label) | STATEMENT, BRANCH, EQUIVALENCE | 16 | FAIL |
| [test_case_and_surrounding_whitespace_are_ignored](#test_case_and_surrounding_whitespace_are_ignored) | EQUIVALENCE, BOUNDARY | 24 | FAIL |
| [test_malformed_text_is_never_correct](#test_malformed_text_is_never_correct) | EQUIVALENCE, BOUNDARY, BRANCH | 60 | FAIL |
| [test_characters_adjacent_to_the_label_range_are_rejected](#test_characters_adjacent_to_the_label_range_are_rejected) | BOUNDARY, EQUIVALENCE | 7 | FAIL |
| [test_non_string_answers_are_incorrect_without_exception](#test_non_string_answers_are_incorrect_without_exception) | BRANCH, STATEMENT, EQUIVALENCE, MCDC | 11 | FAIL |

## test_every_label_is_matched_against_every_correct_label

**All 16 answer/correct-label pairs are judged correctly.**

- Result: **FAIL** (0 passed, 16 failed, 0 errors, 0 skipped of 16)
- Coverage type: STATEMENT, BRANCH, EQUIVALENCE

Test situation:

The player types one of the four labels and the question's correct label is any of the four labels (full 4 x 4 cross product).

Why this test exists and what it covers:

- Executes the comparison statement and its true branch (answer equals the correct label) and its false branch (answer differs).
- Protects against hard-coded or swapped labels such as always accepting B.

Expected result:

The answer is correct exactly when both labels are identical.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| A-A | FAIL | 0.9 ms |
| A-B | FAIL | 0.8 ms |
| A-C | FAIL | 0.8 ms |
| A-D | FAIL | 0.7 ms |
| B-A | FAIL | 0.7 ms |
| B-B | FAIL | 0.8 ms |
| B-C | FAIL | 0.7 ms |
| B-D | FAIL | 0.7 ms |
| C-A | FAIL | 0.7 ms |
| C-B | FAIL | 0.7 ms |
| C-C | FAIL | 0.7 ms |
| C-D | FAIL | 0.7 ms |
| D-A | FAIL | 0.7 ms |
| D-B | FAIL | 0.7 ms |
| D-C | FAIL | 1.1 ms |
| D-D | FAIL | 0.7 ms |

</details>

Failure `A-A`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-B`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-C`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-D`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-A`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-B`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-C`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-D`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-A`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-B`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-C`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-D`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-A`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-B`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-C`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-D`:

```text
tests/test_answer_checking.py:32: in test_every_label_is_matched_against_every_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_case_and_surrounding_whitespace_are_ignored

**Lowercase labels and surrounding whitespace are accepted.**

- Result: **FAIL** (0 passed, 24 failed, 0 errors, 0 skipped of 24)
- Coverage type: EQUIVALENCE, BOUNDARY

Test situation:

The player types the right label in lowercase and/or with spaces, tabs, or line breaks around it, as the project brief requires.

Why this test exists and what it covers:

- Equivalence class: every case/whitespace variant of a correct label.
- Boundary: zero, one, and several whitespace characters on either side.

Expected result:

Every variant of the correct label is judged correct.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| '{lower}'-'A' | FAIL | 0.8 ms |
| ' {lower} '-'A' | FAIL | 0.8 ms |
| '\\t{upper}\\n'-'A' | FAIL | 0.7 ms |
| '  {upper}'-'A' | FAIL | 0.8 ms |
| '{lower}   '-'A' | FAIL | 0.8 ms |
| '\\n\\n{lower}\\r\\n'-'A' | FAIL | 0.8 ms |
| '{lower}'-'B' | FAIL | 0.7 ms |
| ' {lower} '-'B' | FAIL | 0.7 ms |
| '\\t{upper}\\n'-'B' | FAIL | 0.8 ms |
| '  {upper}'-'B' | FAIL | 0.7 ms |
| '{lower}   '-'B' | FAIL | 0.7 ms |
| '\\n\\n{lower}\\r\\n'-'B' | FAIL | 0.7 ms |
| '{lower}'-'C' | FAIL | 0.7 ms |
| ' {lower} '-'C' | FAIL | 0.7 ms |
| '\\t{upper}\\n'-'C' | FAIL | 0.7 ms |
| '  {upper}'-'C' | FAIL | 0.7 ms |
| '{lower}   '-'C' | FAIL | 0.7 ms |
| '\\n\\n{lower}\\r\\n'-'C' | FAIL | 1.0 ms |
| '{lower}'-'D' | FAIL | 0.8 ms |
| ' {lower} '-'D' | FAIL | 0.8 ms |
| '\\t{upper}\\n'-'D' | FAIL | 1.0 ms |
| '  {upper}'-'D' | FAIL | 0.8 ms |
| '{lower}   '-'D' | FAIL | 0.7 ms |
| '\\n\\n{lower}\\r\\n'-'D' | FAIL | 0.7 ms |

</details>

Failure `'{lower}'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' {lower} '-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t{upper}\\n'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  {upper}'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'{lower}   '-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\n\\n{lower}\\r\\n'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'{lower}'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' {lower} '-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t{upper}\\n'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  {upper}'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'{lower}   '-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\n\\n{lower}\\r\\n'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'{lower}'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' {lower} '-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t{upper}\\n'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  {upper}'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'{lower}   '-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\n\\n{lower}\\r\\n'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'{lower}'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' {lower} '-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t{upper}\\n'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  {upper}'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'{lower}   '-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\n\\n{lower}\\r\\n'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_malformed_text_is_never_correct

**Empty, multi-character, punctuation, and look-alike text is wrong.**

- Result: **FAIL** (0 passed, 60 failed, 0 errors, 0 skipped of 60)
- Coverage type: EQUIVALENCE, BOUNDARY, BRANCH

Test situation:

The player presses Enter, types whitespace only, two labels, punctuation, digits, or full-width look-alike letters.

Why this test exists and what it covers:

- Equivalence class: strings that are not a single A-D letter after trimming. Includes the empty-string and whitespace-only boundaries and the length-two boundary just above a valid label.
- Takes the false branch of the comparison for all four correct labels.

Expected result:

The answer is judged incorrect, without raising an exception.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| ''-A | FAIL | 0.9 ms |
| ''-B | FAIL | 0.7 ms |
| ''-C | FAIL | 0.8 ms |
| ''-D | FAIL | 0.8 ms |
| ' '-A | FAIL | 0.7 ms |
| ' '-B | FAIL | 0.7 ms |
| ' '-C | FAIL | 0.8 ms |
| ' '-D | FAIL | 0.8 ms |
| '\\t\\n'-A | FAIL | 0.7 ms |
| '\\t\\n'-B | FAIL | 0.7 ms |
| '\\t\\n'-C | FAIL | 0.7 ms |
| '\\t\\n'-D | FAIL | 0.7 ms |
| 'X'-A | FAIL | 0.7 ms |
| 'X'-B | FAIL | 0.7 ms |
| 'X'-C | FAIL | 0.7 ms |
| 'X'-D | FAIL | 0.7 ms |
| 'AA'-A | FAIL | 0.8 ms |
| 'AA'-B | FAIL | 0.7 ms |
| 'AA'-C | FAIL | 0.7 ms |
| 'AA'-D | FAIL | 0.8 ms |
| 'A B'-A | FAIL | 0.8 ms |
| 'A B'-B | FAIL | 0.7 ms |
| 'A B'-C | FAIL | 1.0 ms |
| 'A B'-D | FAIL | 0.7 ms |
| 'A!'-A | FAIL | 0.8 ms |
| 'A!'-B | FAIL | 0.8 ms |
| 'A!'-C | FAIL | 0.8 ms |
| 'A!'-D | FAIL | 0.9 ms |
| '1'-A | FAIL | 0.9 ms |
| '1'-B | FAIL | 0.7 ms |
| '1'-C | FAIL | 0.8 ms |
| '1'-D | FAIL | 0.7 ms |
| 'AB'-A | FAIL | 0.9 ms |
| 'AB'-B | FAIL | 0.7 ms |
| 'AB'-C | FAIL | 0.7 ms |
| 'AB'-D | FAIL | 0.7 ms |
| 'ab'-A | FAIL | 0.8 ms |
| 'ab'-B | FAIL | 0.8 ms |
| 'ab'-C | FAIL | 0.8 ms |
| 'ab'-D | FAIL | 1.0 ms |
| 'a.'-A | FAIL | 0.7 ms |
| 'a.'-B | FAIL | 0.9 ms |
| 'a.'-C | FAIL | 0.9 ms |
| 'a.'-D | FAIL | 0.8 ms |
| '(a)'-A | FAIL | 0.8 ms |
| '(a)'-B | FAIL | 0.7 ms |
| '(a)'-C | FAIL | 0.8 ms |
| '(a)'-D | FAIL | 0.7 ms |
| '\uff41'-A | FAIL | 0.8 ms |
| '\uff41'-B | FAIL | 0.8 ms |
| '\uff41'-C | FAIL | 0.7 ms |
| '\uff41'-D | FAIL | 0.7 ms |
| '\uff21'-A | FAIL | 0.8 ms |
| '\uff21'-B | FAIL | 0.8 ms |
| '\uff21'-C | FAIL | 0.7 ms |
| '\uff21'-D | FAIL | 0.8 ms |
| '\xe9'-A | FAIL | 0.7 ms |
| '\xe9'-B | FAIL | 0.7 ms |
| '\xe9'-C | FAIL | 0.7 ms |
| '\xe9'-D | FAIL | 0.7 ms |

</details>

Failure `''-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `''-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `''-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `''-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' '-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' '-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' '-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `' '-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t\\n'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t\\n'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t\\n'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\t\\n'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'X'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'X'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'X'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'X'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AA'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AA'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AA'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AA'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A B'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A B'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A B'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A B'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A!'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A!'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A!'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'A!'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'1'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'1'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'1'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'1'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AB'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AB'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AB'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'AB'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'ab'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'ab'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'ab'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'ab'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'a.'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'a.'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'a.'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'a.'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'(a)'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'(a)'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'(a)'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'(a)'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff41'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff41'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff41'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff41'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff21'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff21'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff21'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\uff21'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\xe9'-A`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\xe9'-B`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\xe9'-C`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\xe9'-D`:

```text
tests/test_answer_checking.py:78: in test_malformed_text_is_never_correct
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_characters_adjacent_to_the_label_range_are_rejected

**Characters just outside A-D (and a-d) are rejected.**

- Result: **FAIL** (0 passed, 7 failed, 0 errors, 0 skipped of 7)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

The player types '@' (just below 'A'), 'E' (just above 'D'), '`' (just below 'a'), 'e' (just above 'd'), and other neighbours.

Why this test exists and what it covers:

- Boundary values of the valid label alphabet in both upper and lower case; catches range-based comparisons with an off-by-one error.

Expected result:

None of them is correct for any correct label.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| @ | FAIL | 0.7 ms |
| E | FAIL | 0.6 ms |
| ` | FAIL | 0.7 ms |
| e | FAIL | 0.7 ms |
| Z | FAIL | 0.7 ms |
| [ | FAIL | 0.9 ms |
| / | FAIL | 0.7 ms |

</details>

Failure `@`:

```text
tests/test_answer_checking.py:94: in test_characters_adjacent_to_the_label_range_are_rejected
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `E`:

```text
tests/test_answer_checking.py:94: in test_characters_adjacent_to_the_label_range_are_rejected
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure ```:

```text
tests/test_answer_checking.py:94: in test_characters_adjacent_to_the_label_range_are_rejected
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `e`:

```text
tests/test_answer_checking.py:94: in test_characters_adjacent_to_the_label_range_are_rejected
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `Z`:

```text
tests/test_answer_checking.py:94: in test_characters_adjacent_to_the_label_range_are_rejected
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `[`:

```text
tests/test_answer_checking.py:94: in test_characters_adjacent_to_the_label_range_are_rejected
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `/`:

```text
tests/test_answer_checking.py:94: in test_characters_adjacent_to_the_label_range_are_rejected
    assert is_correct_answer(answer, correct_answer) is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_non_string_answers_are_incorrect_without_exception

**Non-string input values are wrong, never an error.**

- Result: **FAIL** (0 passed, 11 failed, 0 errors, 0 skipped of 11)
- Coverage type: BRANCH, STATEMENT, EQUIVALENCE, MCDC

Test situation:

An injected input function returns None, numbers, containers, bytes, or an arbitrary object instead of text.

Why this test exists and what it covers:

- Takes the true branch of the isinstance(answer, str) guard, which returns False before any string method (strip/upper) could crash.
- MC/DC: the decision has one condition, so the str / non-str pair (this test versus the label tests) is its independence pair.

Expected result:

The result is False and no exception is raised.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| none | FAIL | 0.7 ms |
| integer | FAIL | 0.9 ms |
| zero | FAIL | 0.7 ms |
| float | FAIL | 0.7 ms |
| boolean | FAIL | 1.0 ms |
| list | FAIL | 0.7 ms |
| list-with-label | FAIL | 0.7 ms |
| dict | FAIL | 0.8 ms |
| tuple | FAIL | 0.7 ms |
| bytes | FAIL | 0.8 ms |
| object | FAIL | 0.9 ms |

</details>

Failure `none`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `integer`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `zero`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `float`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `boolean`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `list`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `list-with-label`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `dict`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `tuple`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `bytes`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `object`:

```text
tests/test_answer_checking.py:126: in test_non_string_answers_are_incorrect_without_exception
    assert is_correct_answer(answer, "A") is False
quiz.py:20: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```
