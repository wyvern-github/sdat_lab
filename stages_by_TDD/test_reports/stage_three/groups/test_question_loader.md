# Test group: test_question_loader

Source: `stage_three/tests/test_question_loader.py`  
Run: 2026-11-26 23:59:39 CET (revision 3b69ba0 (working tree has uncommitted changes))

Question loader: reading and strictly validating the JSON question file.

Unit under test: ``question_loader.load_questions``. Every validation rule has its own decision, so the tests give each condition of each compound decision a pair of cases that flips only that condition (MC/DC), cover both outcomes of every branch, and test the boundary of the five-question minimum. Temporary files are used; the real bank is only read, never changed.

**Status: PASS** - 99 of 99 executions passed across 23 test cases. All test cases in this group were successful.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 99 | 0 | 0 | 0 | 99 |

`####################` 99/99 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_valid_file_is_loaded_unchanged](#test_valid_file_is_loaded_unchanged) | STATEMENT, BRANCH, MCDC | 1 | PASS |
| [test_string_paths_and_path_objects_are_both_accepted](#test_string_paths_and_path_objects_are_both_accepted) | EQUIVALENCE | 1 | PASS |
| [test_option_order_in_the_file_is_normalised_to_a_through_d](#test_option_order_in_the_file_is_normalised_to_a_through_d) | EQUIVALENCE | 1 | PASS |
| [test_unknown_extra_fields_are_dropped](#test_unknown_extra_fields_are_dropped) | EQUIVALENCE | 1 | PASS |
| [test_shared_question_bank_is_valid_for_stage_three](#test_shared_question_bank_is_valid_for_stage_three) | INTEGRATION, EQUIVALENCE | 1 | PASS |
| [test_missing_file_is_reported_with_its_path](#test_missing_file_is_reported_with_its_path) | BRANCH, STATEMENT | 1 | PASS |
| [test_directory_instead_of_file_is_an_unreadable_file](#test_directory_instead_of_file_is_an_unreadable_file) | EQUIVALENCE, BRANCH | 1 | PASS |
| [test_invalid_utf8_is_reported](#test_invalid_utf8_is_reported) | BRANCH, STATEMENT | 1 | PASS |
| [test_invalid_json_syntax_is_reported_with_position](#test_invalid_json_syntax_is_reported_with_position) | BRANCH, EQUIVALENCE, BOUNDARY | 4 | PASS |
| [test_root_must_be_an_object](#test_root_must_be_an_object) | BRANCH, EQUIVALENCE | 5 | PASS |
| [test_questions_must_be_an_array](#test_questions_must_be_an_array) | BRANCH, EQUIVALENCE | 5 | PASS |
| [test_minimum_question_count_boundary](#test_minimum_question_count_boundary) | BOUNDARY, BRANCH | 6 | PASS |
| [test_non_object_question_is_rejected_not_skipped](#test_non_object_question_is_rejected_not_skipped) | BRANCH, BOUNDARY, EQUIVALENCE | 10 | PASS |
| [test_each_missing_required_field_is_named](#test_each_missing_required_field_is_named) | BRANCH, EQUIVALENCE, BOUNDARY | 6 | PASS |
| [test_question_text_must_be_a_non_empty_string](#test_question_text_must_be_a_non_empty_string) | MCDC, BRANCH, EQUIVALENCE, BOUNDARY | 6 | PASS |
| [test_options_must_be_exactly_the_labels_a_to_d](#test_options_must_be_exactly_the_labels_a_to_d) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 8 | PASS |
| [test_each_option_text_must_be_a_non_empty_string](#test_each_option_text_must_be_a_non_empty_string) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 10 | PASS |
| [test_correct_answer_must_be_one_of_a_to_d](#test_correct_answer_must_be_one_of_a_to_d) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 9 | PASS |
| [test_difficulty_must_be_easy_medium_or_hard](#test_difficulty_must_be_easy_medium_or_hard) | MCDC, BRANCH, EQUIVALENCE | 7 | PASS |
| [test_every_supported_difficulty_and_label_is_accepted](#test_every_supported_difficulty_and_label_is_accepted) | EQUIVALENCE, BOUNDARY | 12 | PASS |
| [test_first_invalid_question_is_reported_by_index](#test_first_invalid_question_is_reported_by_index) | STATEMENT, BRANCH | 1 | PASS |
| [test_loader_does_not_modify_its_input_file](#test_loader_does_not_modify_its_input_file) | EQUIVALENCE | 1 | PASS |
| [test_loaded_questions_are_independent_copies_of_the_options](#test_loaded_questions_are_independent_copies_of_the_options) | EQUIVALENCE | 1 | PASS |

## test_valid_file_is_loaded_unchanged

**A valid five-question file loads exactly as written.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, MCDC

Test situation:

A temporary JSON file holds five well-formed questions.

Why this test exists and what it covers:

- Runs the whole success path through every validation step.
- MC/DC: all conditions of every compound validation decision are False, i.e. the 'all valid' vector that anchors every independence pair.

Expected result:

The returned list equals the file content.

## test_string_paths_and_path_objects_are_both_accepted

**The loader accepts str and pathlib.Path arguments.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

The same file is loaded once via str and once via Path.

Why this test exists and what it covers:

- Equivalence class: any path-like argument; callers pass either type.

Expected result:

Both calls return identical lists.

## test_option_order_in_the_file_is_normalised_to_a_through_d

**Options listed in a different order come back as A, B, C, D.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

The file stores option keys in the order D, B, C, A.

Why this test exists and what it covers:

- Display code iterates labels in order, so the loader must not leak the file's key order. Label-to-text mapping must stay intact.

Expected result:

Keys are ordered A-D and every label still maps to its text.

## test_unknown_extra_fields_are_dropped

**Fields outside the schema are not passed through.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

A question carries an extra 'topic' and 'note' field.

Why this test exists and what it covers:

- The shared bank adds a 'topic' field for Stage Four; Stage Three must accept such files and return only its four documented fields.

Expected result:

Loading succeeds and the extra keys are absent.

## test_shared_question_bank_is_valid_for_stage_three

**The repository's real quiz_questions.json passes Stage Three.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, EQUIVALENCE

Test situation:

The shared bank used by the game is loaded from disk.

Why this test exists and what it covers:

- Regression guard for edits of the shared bank (Stages Two and Four use it too).

Expected result:

At least five questions load and all have unique prompts.

## test_missing_file_is_reported_with_its_path

**A missing file raises a clear error.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

The path points to a file that does not exist.

Why this test exists and what it covers:

- Takes the OSError exception branch of the file-reading block.

Expected result:

QuestionDataError 'Unable to read question file' naming the path.

## test_directory_instead_of_file_is_an_unreadable_file

**A directory path is reported as an unreadable file.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE, BRANCH

Test situation:

The path exists but is a directory.

Why this test exists and what it covers:

- A second operating-system failure class that must map to the same QuestionDataError rather than leak IsADirectoryError.

Expected result:

QuestionDataError 'Unable to read question file'.

## test_invalid_utf8_is_reported

**A file that is not valid UTF-8 is rejected.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

The file starts with the bytes 0xFF 0xFE.

Why this test exists and what it covers:

- Takes the UnicodeError exception branch.

Expected result:

QuestionDataError 'not valid UTF-8'.

## test_invalid_json_syntax_is_reported_with_position

**Malformed JSON reports line and column.**

- Result: **PASS** (4 passed, 0 failed, 0 errors, 0 skipped of 4)
- Coverage type: BRANCH, EQUIVALENCE, BOUNDARY

Test situation:

Truncated JSON, an empty file, plain text, and JSON with a byte-order mark.

Why this test exists and what it covers:

- Takes the JSONDecodeError branch. The empty file is the lower boundary of file content.

Expected result:

QuestionDataError 'Invalid JSON ... line N, column M'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| truncated | PASS | 4.0 ms |
| empty-file | PASS | 2.4 ms |
| plain-text | PASS | 1.8 ms |
| byte-order-mark | PASS | 2.2 ms |

</details>

## test_root_must_be_an_object

**The JSON root must be an object.**

- Result: **PASS** (5 passed, 0 failed, 0 errors, 0 skipped of 5)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The root value is an array, string, number, null, or boolean.

Why this test exists and what it covers:

- True branch of the 'root is not a dict' check.

Expected result:

QuestionDataError 'root must be a JSON object'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| list | PASS | 3.8 ms |
| str | PASS | 2.6 ms |
| int | PASS | 1.7 ms |
| null | PASS | 3.9 ms |
| bool | PASS | 4.2 ms |

</details>

## test_questions_must_be_an_array

**The 'questions' member must be an array.**

- Result: **PASS** (5 passed, 0 failed, 0 errors, 0 skipped of 5)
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
| no-key | PASS | 6.0 ms |
| null | PASS | 3.8 ms |
| string | PASS | 3.8 ms |
| object | PASS | 6.3 ms |
| wrong-key | PASS | 5.9 ms |

</details>

## test_minimum_question_count_boundary

**At least five questions are required (4 fails, 5 passes).**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Files with 0, 1, 4, 5, 6, and 146 questions.

Why this test exists and what it covers:

- Boundary values around the limit 5: just below (4), on (5), just above (6), plus the empty and large cases.

Expected result:

Fewer than five raise 'at least 5 questions'; five or more load.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0-False | PASS | 7.2 ms |
| 1-False | PASS | 3.2 ms |
| 4-False | PASS | 6.6 ms |
| 5-True | PASS | 6.9 ms |
| 6-True | PASS | 7.8 ms |
| 146-True | PASS | 20.6 ms |

</details>

## test_non_object_question_is_rejected_not_skipped

**A question that is not an object stops loading.**

- Result: **PASS** (10 passed, 0 failed, 0 errors, 0 skipped of 10)
- Coverage type: BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

The first or last array item is a string, number, null, list, or boolean while the others are valid.

Why this test exists and what it covers:

- Boundary: first and last index of the list. The brief forbids silently skipping malformed questions.

Expected result:

QuestionDataError naming questions[index] and 'JSON object'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| first-malformed | PASS | 6.6 ms |
| first-5 | PASS | 2.5 ms |
| first-None | PASS | 2.3 ms |
| first-bad3 | PASS | 4.7 ms |
| first-True | PASS | 6.8 ms |
| last-malformed | PASS | 14.5 ms |
| last-5 | PASS | 7.3 ms |
| last-None | PASS | 4.6 ms |
| last-bad3 | PASS | 13.0 ms |
| last-True | PASS | 4.1 ms |

</details>

## test_each_missing_required_field_is_named

**Missing required fields are rejected and listed by name.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
- Coverage type: BRANCH, EQUIVALENCE, BOUNDARY

Test situation:

One, two, or all four required fields are absent.

Why this test exists and what it covers:

- Boundary: one missing field and all fields missing.

Expected result:

Error names questions[2] and every missing field.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| question | PASS | 5.0 ms |
| options | PASS | 3.6 ms |
| correct_answer | PASS | 3.0 ms |
| difficulty | PASS | 4.5 ms |
| question+options | PASS | 4.2 ms |
| question+options+correct_answer+difficulty | PASS | 5.3 ms |

</details>

## test_question_text_must_be_a_non_empty_string

**Question text must be a string with visible characters.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
- Coverage type: MCDC, BRANCH, EQUIVALENCE, BOUNDARY

Test situation:

The text is null, a number, a list, empty, or only whitespace.

Why this test exists and what it covers:

- Decision: 'not isinstance(text, str) or not text.strip()'.
- MC/DC: type-* cases make condition 1 True (condition 2 short-circuits); content-* cases keep condition 1 False and make condition 2 True; the valid-file test supplies the all-False vector. Each flips the outcome.
- Boundary: the empty string and the whitespace-only string.

Expected result:

QuestionDataError 'question must be a non-empty string'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 5.2 ms |
| type-int | PASS | 3.6 ms |
| type-list | PASS | 3.4 ms |
| content-empty | PASS | 3.1 ms |
| content-spaces | PASS | 3.1 ms |
| content-whitespace | PASS | 6.5 ms |

</details>

## test_options_must_be_exactly_the_labels_a_to_d

**Options must be an object with exactly the labels A, B, C, D.**

- Result: **PASS** (8 passed, 0 failed, 0 errors, 0 skipped of 8)
- Coverage type: MCDC, BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

Options are null/list/string, empty, three, five, wrongly named, or lowercase labels.

Why this test exists and what it covers:

- Decision: 'not isinstance(options, dict) or set(options) != labels'.
- MC/DC: type-* flips condition 1; labels-* keep it False and flip condition 2; the valid file is the all-False vector.
- Boundary: three labels (one too few) and five (one too many).

Expected result:

QuestionDataError 'options must contain exactly the labels'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 4.0 ms |
| type-list | PASS | 2.9 ms |
| type-string | PASS | 3.6 ms |
| labels-empty | PASS | 5.1 ms |
| labels-three | PASS | 3.4 ms |
| labels-five | PASS | 2.5 ms |
| labels-wrong | PASS | 5.7 ms |
| labels-lowercase | PASS | 2.7 ms |

</details>

## test_each_option_text_must_be_a_non_empty_string

**Every option text must be a non-empty string.**

- Result: **PASS** (10 passed, 0 failed, 0 errors, 0 skipped of 10)
- Coverage type: MCDC, BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

The text of the first or last option is null, a number, a list, empty, or a single space.

Why this test exists and what it covers:

- Decision inside the any(...) generator: 'not isinstance(text, str) or not text.strip()'; type-* flip condition 1, content-* flip condition 2.
- Boundary: first and last label, so the loop's first and last iteration.

Expected result:

QuestionDataError 'options values must be non-empty strings'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| first-label-type-null | PASS | 20.5 ms |
| first-label-type-int | PASS | 3.0 ms |
| first-label-type-list | PASS | 4.0 ms |
| first-label-content-empty | PASS | 2.5 ms |
| first-label-content-space | PASS | 2.6 ms |
| last-label-type-null | PASS | 2.9 ms |
| last-label-type-int | PASS | 4.2 ms |
| last-label-type-list | PASS | 2.4 ms |
| last-label-content-empty | PASS | 3.8 ms |
| last-label-content-space | PASS | 2.9 ms |

</details>

## test_correct_answer_must_be_one_of_a_to_d

**correct_answer must be exactly one of the labels A-D.**

- Result: **PASS** (9 passed, 0 failed, 0 errors, 0 skipped of 9)
- Coverage type: MCDC, BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

The value is null/number/list, empty, lowercase, just outside the range ('@' below A, 'E' above D), two letters, or padded.

Why this test exists and what it covers:

- Decision: 'not isinstance(value, str) or value not in labels'.
- MC/DC: type-* flip condition 1; label-* flip condition 2.
- Boundary: the characters adjacent to the valid range.

Expected result:

QuestionDataError 'correct_answer must be one of A, B, C, or D'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 3.5 ms |
| type-int | PASS | 2.2 ms |
| type-list | PASS | 2.7 ms |
| label-empty | PASS | 2.0 ms |
| label-lowercase | PASS | 2.9 ms |
| label-after-d | PASS | 2.7 ms |
| label-before-a | PASS | 1.9 ms |
| label-two-letters | PASS | 2.6 ms |
| label-padded | PASS | 2.1 ms |

</details>

## test_difficulty_must_be_easy_medium_or_hard

**difficulty must be exactly easy, medium, or hard.**

- Result: **PASS** (7 passed, 0 failed, 0 errors, 0 skipped of 7)
- Coverage type: MCDC, BRANCH, EQUIVALENCE

Test situation:

The value is null/number/list, empty, unknown, uppercase, or padded.

Why this test exists and what it covers:

- Decision: 'not isinstance(value, str) or value not in supported'.
- MC/DC: type-* flip condition 1; value-* flip condition 2.

Expected result:

QuestionDataError 'difficulty must be easy, medium, or hard'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | PASS | 3.8 ms |
| type-int | PASS | 4.0 ms |
| type-list | PASS | 3.3 ms |
| value-empty | PASS | 3.1 ms |
| value-unknown | PASS | 4.5 ms |
| value-uppercase | PASS | 3.5 ms |
| value-padded | PASS | 2.3 ms |

</details>

## test_every_supported_difficulty_and_label_is_accepted

**All 12 valid difficulty/label combinations load.**

- Result: **PASS** (12 passed, 0 failed, 0 errors, 0 skipped of 12)
- Coverage type: EQUIVALENCE, BOUNDARY

Test situation:

One question for each difficulty with each correct label.

Why this test exists and what it covers:

- Boundaries of the allowed sets: first and last label, all three levels.

Expected result:

The question is returned with the same difficulty and label.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| A-easy | PASS | 2.4 ms |
| A-medium | PASS | 3.9 ms |
| A-hard | PASS | 3.7 ms |
| B-easy | PASS | 2.3 ms |
| B-medium | PASS | 2.4 ms |
| B-hard | PASS | 3.7 ms |
| C-easy | PASS | 2.3 ms |
| C-medium | PASS | 3.2 ms |
| C-hard | PASS | 2.7 ms |
| D-easy | PASS | 3.2 ms |
| D-medium | PASS | 3.2 ms |
| D-hard | PASS | 3.4 ms |

</details>

## test_first_invalid_question_is_reported_by_index

**Errors name the offending question index.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

Questions 1 and 3 are invalid; question 1 comes first.

Why this test exists and what it covers:

- Validation stops at the first failure, with a precise location, so the author can fix the file one problem at a time.

Expected result:

Error mentions questions[1] and not questions[3].

## test_loader_does_not_modify_its_input_file

**Loading never rewrites the question file.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

A file is loaded and its bytes compared afterwards.

Why this test exists and what it covers:

- Tests rely on temporary files; the loader must be read-only.

Expected result:

File content is byte-identical after loading.

## test_loaded_questions_are_independent_copies_of_the_options

**Mutating a loaded question does not affect a second load.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

The returned options dict is changed, then the file is loaded again.

Why this test exists and what it covers:

- Guards against caching of shared mutable state between loads.

Expected result:

The second load returns the original option text.
