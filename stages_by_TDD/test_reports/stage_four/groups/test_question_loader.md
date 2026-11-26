# Test group: test_question_loader

Source: `stage_four/tests/test_question_loader.py`  
Run: 2026-11-27 00:00:53 CET (revision 84787a6 (working tree has uncommitted changes))

Question loader: file, schema, and whole-bank validation for Stage Four.

Unit under test: ``question_loader.load_questions``. The Stage Four bank is strict data: every record is validated field by field (compound decisions are covered with MC/DC pairs) and the bank as a whole must meet its size, topic, difficulty, and answer-balance minimums (each limit is tested one below, on, and one above). A synthetic 144-question bank is written to temporary files; the real shared bank is only audited, never changed.

**Status: FAIL** - 87 of 92 executions passed across 22 test cases. Not successful: test_topic_minimum_boundary, test_topic_difficulty_minimum_boundary, test_correct_answer_labels_must_be_balanced.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 87 | 5 | 0 | 0 | 92 |

`###################.` 87/92 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_valid_bank_loads_unchanged](#test_valid_bank_loads_unchanged) | STATEMENT, BRANCH, MCDC | 1 | PASS |
| [test_str_path_and_option_order_are_handled](#test_str_path_and_option_order_are_handled) | EQUIVALENCE | 1 | PASS |
| [test_shared_bank_meets_every_stage_four_target](#test_shared_bank_meets_every_stage_four_target) | INTEGRATION, BOUNDARY | 1 | PASS |
| [test_missing_file_and_directory_are_unreadable](#test_missing_file_and_directory_are_unreadable) | BRANCH, EQUIVALENCE | 1 | PASS |
| [test_invalid_utf8_is_reported](#test_invalid_utf8_is_reported) | BRANCH, STATEMENT | 1 | PASS |
| [test_invalid_json_reports_line_and_column](#test_invalid_json_reports_line_and_column) | BRANCH, BOUNDARY, EQUIVALENCE | 3 | PASS |
| [test_root_must_be_an_object](#test_root_must_be_an_object) | BRANCH, EQUIVALENCE | 4 | PASS |
| [test_questions_must_be_an_array](#test_questions_must_be_an_array) | BRANCH, EQUIVALENCE | 4 | PASS |
| [test_total_question_count_boundary](#test_total_question_count_boundary) | BOUNDARY, BRANCH | 4 | PASS |
| [test_each_question_must_be_an_object](#test_each_question_must_be_an_object) | BRANCH, EQUIVALENCE | 5 | PASS |
| [test_missing_required_fields_are_listed](#test_missing_required_fields_are_listed) | BRANCH, BOUNDARY, EQUIVALENCE | 7 | PASS |
| [test_question_text_must_be_a_non_empty_string](#test_question_text_must_be_a_non_empty_string) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 6 | PASS |
| [test_duplicate_question_text_is_rejected_after_normalisation](#test_duplicate_question_text_is_rejected_after_normalisation) | BRANCH, EQUIVALENCE | 3 | PASS |
| [test_options_must_be_exactly_the_labels_a_to_d](#test_options_must_be_exactly_the_labels_a_to_d) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 7 | PASS |
| [test_each_option_text_must_be_a_non_empty_string](#test_each_option_text_must_be_a_non_empty_string) | MCDC, BRANCH, BOUNDARY | 10 | PASS |
| [test_option_texts_must_be_distinct](#test_option_texts_must_be_distinct) | BRANCH, EQUIVALENCE | 3 | PASS |
| [test_correct_answer_must_be_one_of_a_to_d](#test_correct_answer_must_be_one_of_a_to_d) | MCDC, BRANCH, BOUNDARY | 9 | PASS |
| [test_difficulty_must_be_easy_medium_or_hard](#test_difficulty_must_be_easy_medium_or_hard) | MCDC, BRANCH, EQUIVALENCE | 6 | PASS |
| [test_topic_must_be_one_of_the_six_supported_topics](#test_topic_must_be_one_of_the_six_supported_topics) | MCDC, BRANCH, EQUIVALENCE | 6 | PASS |
| [test_topic_minimum_boundary](#test_topic_minimum_boundary) | BOUNDARY, BRANCH | 2 | FAIL |
| [test_topic_difficulty_minimum_boundary](#test_topic_difficulty_minimum_boundary) | BOUNDARY, BRANCH | 2 | FAIL |
| [test_correct_answer_labels_must_be_balanced](#test_correct_answer_labels_must_be_balanced) | BOUNDARY, BRANCH | 6 | FAIL |

## test_valid_bank_loads_unchanged

**A bank that meets every rule loads exactly as written.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, MCDC

Test situation:

A synthetic 144-question bank (6 topics x 3 levels x 8).

Why this test exists and what it covers:

- Runs the full success path through every per-field validation and the bank-level requirements.
- MC/DC: all conditions of every compound validation decision are False, the base vector of each independence pair in the tests below.

Expected result:

The returned list equals the file content.

## test_str_path_and_option_order_are_handled

**String paths work and option keys are normalised to A-D order.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

The first question lists its options as D, C, B, A; the path is passed as str.

Why this test exists and what it covers:

- The UI iterates labels in order; label-to-text mapping must be kept.

Expected result:

Keys come back as A, B, C, D with unchanged texts.

## test_shared_bank_meets_every_stage_four_target

**The repository's real bank satisfies all Stage Four rules.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, BOUNDARY

Test situation:

quiz_questions.json is loaded and audited.

Why this test exists and what it covers:

- Audits total size (>= 140), every topic (>= 20), every topic/difficulty cell (>= 5), unique prompts, and A-D balance within one question.

Expected result:

All limits hold; the loader accepts the file.

## test_missing_file_and_directory_are_unreadable

**Missing files and directories raise a clear read error.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

A path that does not exist and a path that is a directory.

Why this test exists and what it covers:

- Both operating-system failures take the OSError branch.

Expected result:

QuestionDataError 'Unable to read question file'.

## test_invalid_utf8_is_reported

**A non UTF-8 file is rejected.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

The file starts with the bytes 0xFF 0xFE.

Why this test exists and what it covers:

- Takes the UnicodeError exception branch.

Expected result:

QuestionDataError 'not valid UTF-8'.

## test_invalid_json_reports_line_and_column

**Malformed JSON is reported with its position.**

- Result: **PASS** (3 passed, 0 failed, 0 errors, 0 skipped of 3)
- Coverage type: BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

Truncated JSON, an empty file (lower boundary), and plain text.

Why this test exists and what it covers:

- Takes the JSONDecodeError branch.

Expected result:

QuestionDataError 'Invalid JSON ... line N, column M'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| truncated | PASS | 1.7 ms |
| empty-file | PASS | 1.4 ms |
| plain-text | PASS | 1.6 ms |

</details>

## test_root_must_be_an_object

**The JSON root must be an object.**

- Result: **PASS** (4 passed, 0 failed, 0 errors, 0 skipped of 4)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The root is an array, string, number, or null.

Why this test exists and what it covers:

- True branch of the root type check.

Expected result:

QuestionDataError 'root must be a JSON object'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| list | PASS | 2.2 ms |
| str | PASS | 1.8 ms |
| int | PASS | 1.7 ms |
| null | PASS | 1.5 ms |

</details>

## test_questions_must_be_an_array

**'questions' must be a JSON array.**

- Result: **PASS** (4 passed, 0 failed, 0 errors, 0 skipped of 4)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The member is missing, null, a string, or an object.

Why this test exists and what it covers:

- True branch of the 'questions is not a list' check.

Expected result:

QuestionDataError "'questions' must be a JSON array".

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| missing | PASS | 1.6 ms |
| null | PASS | 1.5 ms |
| string | PASS | 1.5 ms |
| object | PASS | 2.0 ms |

</details>

## test_total_question_count_boundary

**The bank needs at least 140 questions (139 fails, 140 passes).**

- Result: **PASS** (4 passed, 0 failed, 0 errors, 0 skipped of 4)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Banks of 0, 139, 140, and 141 questions; the 140 and 141 banks keep every topic, difficulty, and answer-balance rule satisfied.

Why this test exists and what it covers:

- Boundary values around MINIMUM_QUESTION_COUNT: just below (139), on (140), just above (141), plus the empty bank.

Expected result:

Fewer than 140 raise 'at least 140 questions'; 140+ load.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| empty | PASS | 2.1 ms |
| one-below-minimum | PASS | 3.2 ms |
| minimum | PASS | 9.7 ms |
| one-above-minimum | PASS | 8.9 ms |

</details>

## test_each_question_must_be_an_object

**A question that is not an object stops loading.**

- Result: **PASS** (5 passed, 0 failed, 0 errors, 0 skipped of 5)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The third question is a string, number, null, list, or bool.

Why this test exists and what it covers:

- The loader must not skip malformed questions silently.

Expected result:

QuestionDataError naming questions[2] and 'JSON object'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| text | PASS | 3.2 ms |
| 1 | PASS | 3.6 ms |
| None | PASS | 3.2 ms |
| bad3 | PASS | 2.9 ms |
| True | PASS | 2.7 ms |

</details>

## test_missing_required_fields_are_listed

**Every required field must be present, and missing ones are named.**

- Result: **PASS** (7 passed, 0 failed, 0 errors, 0 skipped of 7)
- Coverage type: BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

One, two, or all five required fields are removed from a record.

Why this test exists and what it covers:

- Boundary: exactly one missing field versus all of them. 'topic' is the Stage Four addition and must be required.

Expected result:

Error names questions[1] and every missing field.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| question | PASS | 2.9 ms |
| options | PASS | 3.2 ms |
| correct_answer | PASS | 3.2 ms |
| difficulty | PASS | 3.1 ms |
| topic | PASS | 3.0 ms |
| topic+difficulty | PASS | 3.6 ms |
| question+options+correct_answer+difficulty+topic | PASS | 3.6 ms |

</details>

## test_question_text_must_be_a_non_empty_string

**Question text must be a string with visible characters.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
- Coverage type: MCDC, BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

Null, number, list, empty, or whitespace-only text.

Why this test exists and what it covers:

- Decision: 'not isinstance(text, str) or not text.strip()'. type-* flip condition 1; content-* keep it False and flip condition 2; the valid bank is the all-False vector.
- Boundary: the empty string and whitespace-only strings.

Expected result:

QuestionDataError 'question must be a non-empty string'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 4.1 ms |
| type-int | PASS | 3.0 ms |
| type-list | PASS | 3.2 ms |
| content-empty | PASS | 3.1 ms |
| content-spaces | PASS | 2.7 ms |
| content-whitespace | PASS | 2.8 ms |

</details>

## test_duplicate_question_text_is_rejected_after_normalisation

**Repeated prompts are rejected, ignoring case and padding.**

- Result: **PASS** (3 passed, 0 failed, 0 errors, 0 skipped of 3)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

Question 5 repeats question 4's prompt exactly, in lower case, or with surrounding spaces.

Why this test exists and what it covers:

- True branch of the 'already seen' check on the strip().casefold() key.

Expected result:

QuestionDataError 'questions[5].question is duplicated'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| lower-case | PASS | 3.6 ms |
| padded | PASS | 3.3 ms |
| exact | PASS | 3.0 ms |

</details>

## test_options_must_be_exactly_the_labels_a_to_d

**Options must be an object with exactly the labels A, B, C, D.**

- Result: **PASS** (7 passed, 0 failed, 0 errors, 0 skipped of 7)
- Coverage type: MCDC, BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

Null/list/string, empty, three labels, five labels, lowercase.

Why this test exists and what it covers:

- Decision: 'not isinstance(options, dict) or set(options) != labels'. type-* flip condition 1; labels-* flip condition 2.
- Boundary: three labels (one too few) and five (one too many).

Expected result:

QuestionDataError 'options must contain exactly the labels'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 3.1 ms |
| type-list | PASS | 3.1 ms |
| type-string | PASS | 3.8 ms |
| labels-empty | PASS | 2.8 ms |
| labels-three | PASS | 2.8 ms |
| labels-five | PASS | 2.8 ms |
| labels-lowercase | PASS | 3.8 ms |

</details>

## test_each_option_text_must_be_a_non_empty_string

**Every option text must be a non-empty string.**

- Result: **PASS** (10 passed, 0 failed, 0 errors, 0 skipped of 10)
- Coverage type: MCDC, BRANCH, BOUNDARY

Test situation:

The first or last option is null, a number, a list, empty, or spaces.

Why this test exists and what it covers:

- Decision: 'not isinstance(option, str) or not option.strip()'; type-* flip condition 1, content-* flip condition 2.
- Boundary: first and last label (first and last loop iteration).

Expected result:

QuestionDataError 'options values must be non-empty strings'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| first-label-type-null | PASS | 3.9 ms |
| first-label-type-int | PASS | 3.1 ms |
| first-label-type-list | PASS | 3.1 ms |
| first-label-content-empty | PASS | 3.6 ms |
| first-label-content-spaces | PASS | 3.5 ms |
| last-label-type-null | PASS | 3.2 ms |
| last-label-type-int | PASS | 3.4 ms |
| last-label-type-list | PASS | 3.9 ms |
| last-label-content-empty | PASS | 4.3 ms |
| last-label-content-spaces | PASS | 4.1 ms |

</details>

## test_option_texts_must_be_distinct

**Four answers must be four different texts.**

- Result: **PASS** (3 passed, 0 failed, 0 errors, 0 skipped of 3)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

Two options share the same text, or differ only by padding.

Why this test exists and what it covers:

- True branch of 'len(set(texts)) != 4' for different label pairs; one copy gets surrounding spaces to prove the comparison is stripped.

Expected result:

QuestionDataError 'four distinct answers'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| A=B | PASS | 4.4 ms |
| A=D | PASS | 3.5 ms |
| C=D | PASS | 3.0 ms |

</details>

## test_correct_answer_must_be_one_of_a_to_d

**correct_answer must be exactly one of A, B, C, D.**

- Result: **PASS** (9 passed, 0 failed, 0 errors, 0 skipped of 9)
- Coverage type: MCDC, BRANCH, BOUNDARY

Test situation:

Null/number/list, empty, lowercase, '@' and 'E' (just outside the range), two letters, padded.

Why this test exists and what it covers:

- Decision: 'not isinstance(value, str) or value not in labels'. type-* flip condition 1; label-* flip condition 2.
- Boundary: the characters adjacent to the valid range.

Expected result:

QuestionDataError 'correct_answer must be one of A, B, C, or D'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 3.0 ms |
| type-int | PASS | 3.3 ms |
| type-list | PASS | 3.2 ms |
| label-empty | PASS | 3.1 ms |
| label-lowercase | PASS | 2.7 ms |
| label-after-d | PASS | 2.9 ms |
| label-before-a | PASS | 3.7 ms |
| label-two-letters | PASS | 3.1 ms |
| label-padded | PASS | 2.7 ms |

</details>

## test_difficulty_must_be_easy_medium_or_hard

**difficulty must be exactly easy, medium, or hard.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
- Coverage type: MCDC, BRANCH, EQUIVALENCE

Test situation:

Null/number/list, empty, unknown, or upper-case text.

Why this test exists and what it covers:

- Decision: 'not isinstance(value, str) or value not in supported'.

Expected result:

QuestionDataError 'difficulty must be easy, medium, or hard'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 3.1 ms |
| type-int | PASS | 3.3 ms |
| type-list | PASS | 3.3 ms |
| value-empty | PASS | 3.1 ms |
| value-unknown | PASS | 2.7 ms |
| value-uppercase | PASS | 3.2 ms |

</details>

## test_topic_must_be_one_of_the_six_supported_topics

**topic must be one of the six supported topic keys.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
- Coverage type: MCDC, BRANCH, EQUIVALENCE

Test situation:

Null/number/list, empty, unknown, or capitalised text.

Why this test exists and what it covers:

- Decision: 'not isinstance(value, str) or value not in SUPPORTED_TOPICS'.

Expected result:

QuestionDataError 'topic must be one of ...' listing the keys.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 3.5 ms |
| type-int | PASS | 3.0 ms |
| type-list | PASS | 2.8 ms |
| value-empty | PASS | 2.9 ms |
| value-unknown | PASS | 3.4 ms |
| value-capitalised | PASS | 3.4 ms |

</details>

## test_topic_minimum_boundary

**Every topic needs at least 20 questions (19 fails, 20 passes).**

- Result: **FAIL** (1 passed, 1 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, BRANCH

Test situation:

The 24-question 'testing' topic is reduced to 20 or 19 by moving questions to 'git_github' (the total stays 144 and every topic/difficulty cell stays above its minimum).

Why this test exists and what it covers:

- Boundary around MINIMUM_PER_TOPIC (20): 19 fails, 20 passes.

Expected result:

20 loads; 19 raises "Topic 'testing' must contain at least 20".

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| topic-has-exactly-20 | PASS | 8.8 ms |
| topic-has-19 | FAIL | 10.2 ms |

</details>

Failure `topic-has-19`:

```text
tests/test_question_loader.py:531: in test_topic_minimum_boundary
    expect_error(tmp_path, data, "Topic 'testing' must contain at least 20 questions; found 19")
tests/test_question_loader.py:60: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_topic_difficulty_minimum_boundary

**Each topic needs at least 5 questions per difficulty.**

- Result: **FAIL** (1 passed, 1 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, BRANCH

Test situation:

3 or 4 of the 8 'testing' hard questions are relabelled 'medium', leaving 5 or 4 hard questions (topic total unchanged).

Why this test exists and what it covers:

- Boundary around MINIMUM_PER_TOPIC_DIFFICULTY (5): 4 fails, 5 passes.

Expected result:

5 loads; 4 raises 'at least 5 hard questions; found 4'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| cell-has-exactly-5 | PASS | 9.6 ms |
| cell-has-4 | FAIL | 10.5 ms |

</details>

Failure `cell-has-4`:

```text
tests/test_question_loader.py:557: in test_topic_difficulty_minimum_boundary
    expect_error(
tests/test_question_loader.py:60: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_correct_answer_labels_must_be_balanced

**A-D answer counts may differ by at most one question.**

- Result: **FAIL** (3 passed, 3 failed, 0 errors, 0 skipped of 6)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Banks whose label counts differ by 0, 1, 2 (one above the limit), and a heavy skew, with the extra answers on different labels.

Why this test exists and what it covers:

- Boundary: max - min == 1 passes, max - min == 2 fails. Counts are set by rewriting the correct_answer of an otherwise valid bank whose size equals the sum of the counts (144-146, above the 140 minimum).

Expected result:

Accepted when the spread is <= 1; otherwise 'balanced within one question'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| perfect-balance | PASS | 9.0 ms |
| spread-1-extra-A | PASS | 10.4 ms |
| spread-1-extra-D | PASS | 9.8 ms |
| spread-2-extra-A | FAIL | 10.2 ms |
| spread-2-two-sided | FAIL | 9.4 ms |
| heavy-skew | FAIL | 9.1 ms |

</details>

Failure `spread-2-extra-A`:

```text
tests/test_question_loader.py:594: in test_correct_answer_labels_must_be_balanced
    expect_error(tmp_path, data, "balanced within one question")
tests/test_question_loader.py:60: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `spread-2-two-sided`:

```text
tests/test_question_loader.py:594: in test_correct_answer_labels_must_be_balanced
    expect_error(tmp_path, data, "balanced within one question")
tests/test_question_loader.py:60: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `heavy-skew`:

```text
tests/test_question_loader.py:594: in test_correct_answer_labels_must_be_balanced
    expect_error(tmp_path, data, "balanced within one question")
tests/test_question_loader.py:60: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```
