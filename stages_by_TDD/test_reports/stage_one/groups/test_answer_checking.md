# Test group: test_answer_checking

Source: `stage_one/tests/test_answer_checking.py`  
Run: 2026-11-26 23:54:57 CET (revision 5230e82 (working tree has uncommitted changes))

Answer checking: how a typed answer is matched against the correct label.

Unit under test: ``quiz.is_correct_answer``. The function has one type check and one comparison, so these tests cover every statement and branch, every valid and invalid input class, and the boundaries of the accepted A-D range.

**Status: FAIL** - 94 of 118 executions passed across 5 test cases. Not successful: test_case_and_surrounding_whitespace_are_ignored.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 94 | 24 | 0 | 0 | 118 |

`################....` 94/118 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_every_label_is_matched_against_every_correct_label](#test_every_label_is_matched_against_every_correct_label) | STATEMENT, BRANCH, EQUIVALENCE | 16 | PASS |
| [test_case_and_surrounding_whitespace_are_ignored](#test_case_and_surrounding_whitespace_are_ignored) | EQUIVALENCE, BOUNDARY | 24 | FAIL |
| [test_malformed_text_is_never_correct](#test_malformed_text_is_never_correct) | EQUIVALENCE, BOUNDARY, BRANCH | 60 | PASS |
| [test_characters_adjacent_to_the_label_range_are_rejected](#test_characters_adjacent_to_the_label_range_are_rejected) | BOUNDARY, EQUIVALENCE | 7 | PASS |
| [test_non_string_answers_are_incorrect_without_exception](#test_non_string_answers_are_incorrect_without_exception) | BRANCH, STATEMENT, EQUIVALENCE, MCDC | 11 | PASS |

## test_every_label_is_matched_against_every_correct_label

**All 16 answer/correct-label pairs are judged correctly.**

- Result: **PASS** (16 passed, 0 failed, 0 errors, 0 skipped of 16)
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
| A-A | PASS | 1.2 ms |
| A-B | PASS | 0.8 ms |
| A-C | PASS | 0.8 ms |
| A-D | PASS | 1.0 ms |
| B-A | PASS | 0.9 ms |
| B-B | PASS | 0.7 ms |
| B-C | PASS | 0.7 ms |
| B-D | PASS | 0.7 ms |
| C-A | PASS | 0.8 ms |
| C-B | PASS | 1.3 ms |
| C-C | PASS | 0.8 ms |
| C-D | PASS | 0.6 ms |
| D-A | PASS | 0.6 ms |
| D-B | PASS | 0.7 ms |
| D-C | PASS | 0.8 ms |
| D-D | PASS | 0.8 ms |

</details>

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
| '{lower}'-'A' | FAIL | 1.3 ms |
| ' {lower} '-'A' | FAIL | 1.0 ms |
| '\\t{upper}\\n'-'A' | FAIL | 0.8 ms |
| '  {upper}'-'A' | FAIL | 0.8 ms |
| '{lower}   '-'A' | FAIL | 1.1 ms |
| '\\n\\n{lower}\\r\\n'-'A' | FAIL | 1.1 ms |
| '{lower}'-'B' | FAIL | 1.2 ms |
| ' {lower} '-'B' | FAIL | 0.9 ms |
| '\\t{upper}\\n'-'B' | FAIL | 0.8 ms |
| '  {upper}'-'B' | FAIL | 1.1 ms |
| '{lower}   '-'B' | FAIL | 1.0 ms |
| '\\n\\n{lower}\\r\\n'-'B' | FAIL | 0.8 ms |
| '{lower}'-'C' | FAIL | 0.9 ms |
| ' {lower} '-'C' | FAIL | 0.9 ms |
| '\\t{upper}\\n'-'C' | FAIL | 0.9 ms |
| '  {upper}'-'C' | FAIL | 0.9 ms |
| '{lower}   '-'C' | FAIL | 0.8 ms |
| '\\n\\n{lower}\\r\\n'-'C' | FAIL | 0.9 ms |
| '{lower}'-'D' | FAIL | 0.8 ms |
| ' {lower} '-'D' | FAIL | 0.9 ms |
| '\\t{upper}\\n'-'D' | FAIL | 0.8 ms |
| '  {upper}'-'D' | FAIL | 1.0 ms |
| '{lower}   '-'D' | FAIL | 0.8 ms |
| '\\n\\n{lower}\\r\\n'-'D' | FAIL | 0.8 ms |

</details>

Failure `'{lower}'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('a', 'A')
```

Failure `' {lower} '-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer(' a ', 'A')
```

Failure `'\\t{upper}\\n'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\tA\n', 'A')
```

Failure `'  {upper}'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('  A', 'A')
```

Failure `'{lower}   '-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('a   ', 'A')
```

Failure `'\\n\\n{lower}\\r\\n'-'A'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\n\na\r\n', 'A')
```

Failure `'{lower}'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('b', 'B')
```

Failure `' {lower} '-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer(' b ', 'B')
```

Failure `'\\t{upper}\\n'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\tB\n', 'B')
```

Failure `'  {upper}'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('  B', 'B')
```

Failure `'{lower}   '-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('b   ', 'B')
```

Failure `'\\n\\n{lower}\\r\\n'-'B'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\n\nb\r\n', 'B')
```

Failure `'{lower}'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('c', 'C')
```

Failure `' {lower} '-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer(' c ', 'C')
```

Failure `'\\t{upper}\\n'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\tC\n', 'C')
```

Failure `'  {upper}'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('  C', 'C')
```

Failure `'{lower}   '-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('c   ', 'C')
```

Failure `'\\n\\n{lower}\\r\\n'-'C'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\n\nc\r\n', 'C')
```

Failure `'{lower}'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('d', 'D')
```

Failure `' {lower} '-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer(' d ', 'D')
```

Failure `'\\t{upper}\\n'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\tD\n', 'D')
```

Failure `'  {upper}'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('  D', 'D')
```

Failure `'{lower}   '-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('d   ', 'D')
```

Failure `'\\n\\n{lower}\\r\\n'-'D'`:

```text
tests/test_answer_checking.py:56: in test_case_and_surrounding_whitespace_are_ignored
    assert is_correct_answer(answer, correct_answer) is True
E   AssertionError: assert False is True
E    +  where False = is_correct_answer('\n\nd\r\n', 'D')
```

## test_malformed_text_is_never_correct

**Empty, multi-character, punctuation, and look-alike text is wrong.**

- Result: **PASS** (60 passed, 0 failed, 0 errors, 0 skipped of 60)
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
| ''-A | PASS | 0.6 ms |
| ''-B | PASS | 0.6 ms |
| ''-C | PASS | 1.0 ms |
| ''-D | PASS | 0.9 ms |
| ' '-A | PASS | 0.6 ms |
| ' '-B | PASS | 0.7 ms |
| ' '-C | PASS | 0.7 ms |
| ' '-D | PASS | 0.8 ms |
| '\\t\\n'-A | PASS | 1.0 ms |
| '\\t\\n'-B | PASS | 0.6 ms |
| '\\t\\n'-C | PASS | 0.6 ms |
| '\\t\\n'-D | PASS | 0.6 ms |
| 'X'-A | PASS | 0.6 ms |
| 'X'-B | PASS | 0.7 ms |
| 'X'-C | PASS | 0.8 ms |
| 'X'-D | PASS | 0.8 ms |
| 'AA'-A | PASS | 0.7 ms |
| 'AA'-B | PASS | 0.6 ms |
| 'AA'-C | PASS | 0.7 ms |
| 'AA'-D | PASS | 0.7 ms |
| 'A B'-A | PASS | 0.9 ms |
| 'A B'-B | PASS | 0.7 ms |
| 'A B'-C | PASS | 0.6 ms |
| 'A B'-D | PASS | 0.6 ms |
| 'A!'-A | PASS | 0.7 ms |
| 'A!'-B | PASS | 0.7 ms |
| 'A!'-C | PASS | 1.0 ms |
| 'A!'-D | PASS | 0.8 ms |
| '1'-A | PASS | 0.7 ms |
| '1'-B | PASS | 0.6 ms |
| '1'-C | PASS | 0.6 ms |
| '1'-D | PASS | 0.7 ms |
| 'AB'-A | PASS | 0.7 ms |
| 'AB'-B | PASS | 0.8 ms |
| 'AB'-C | PASS | 0.6 ms |
| 'AB'-D | PASS | 0.6 ms |
| 'ab'-A | PASS | 0.6 ms |
| 'ab'-B | PASS | 0.7 ms |
| 'ab'-C | PASS | 0.6 ms |
| 'ab'-D | PASS | 1.2 ms |
| 'a.'-A | PASS | 0.7 ms |
| 'a.'-B | PASS | 0.6 ms |
| 'a.'-C | PASS | 0.6 ms |
| 'a.'-D | PASS | 0.6 ms |
| '(a)'-A | PASS | 0.7 ms |
| '(a)'-B | PASS | 0.8 ms |
| '(a)'-C | PASS | 0.7 ms |
| '(a)'-D | PASS | 0.6 ms |
| '\uff41'-A | PASS | 0.6 ms |
| '\uff41'-B | PASS | 0.6 ms |
| '\uff41'-C | PASS | 0.7 ms |
| '\uff41'-D | PASS | 0.6 ms |
| '\uff21'-A | PASS | 0.9 ms |
| '\uff21'-B | PASS | 0.8 ms |
| '\uff21'-C | PASS | 0.7 ms |
| '\uff21'-D | PASS | 0.6 ms |
| '\xe9'-A | PASS | 0.7 ms |
| '\xe9'-B | PASS | 0.7 ms |
| '\xe9'-C | PASS | 0.9 ms |
| '\xe9'-D | PASS | 0.6 ms |

</details>

## test_characters_adjacent_to_the_label_range_are_rejected

**Characters just outside A-D (and a-d) are rejected.**

- Result: **PASS** (7 passed, 0 failed, 0 errors, 0 skipped of 7)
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
| @ | PASS | 0.6 ms |
| E | PASS | 0.6 ms |
| ` | PASS | 0.6 ms |
| e | PASS | 0.6 ms |
| Z | PASS | 0.6 ms |
| [ | PASS | 0.9 ms |
| / | PASS | 1.0 ms |

</details>

## test_non_string_answers_are_incorrect_without_exception

**Non-string input values are wrong, never an error.**

- Result: **PASS** (11 passed, 0 failed, 0 errors, 0 skipped of 11)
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
| none | PASS | 0.6 ms |
| integer | PASS | 0.6 ms |
| zero | PASS | 0.6 ms |
| float | PASS | 0.7 ms |
| boolean | PASS | 0.7 ms |
| list | PASS | 0.6 ms |
| list-with-label | PASS | 0.6 ms |
| dict | PASS | 0.6 ms |
| tuple | PASS | 0.6 ms |
| bytes | PASS | 0.6 ms |
| object | PASS | 0.6 ms |

</details>
