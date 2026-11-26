# Test group: test_question_loader

Source: `stage_two/tests/test_question_loader.py`  
Run: 2026-11-26 23:56:47 CET (revision 16783ef (working tree has uncommitted changes))

Question loader: reading and strictly validating the JSON question file.

Unit under test: ``question_loader.load_questions``. Every validation rule has its own decision, so the tests give each condition of each compound decision a pair of cases that flips only that condition (MC/DC), cover both outcomes of every branch, and test the boundary of the five-question minimum. Temporary files are used; the real bank is only read, never changed.

**Status: FAIL** - 20 of 99 executions passed across 23 test cases. Not successful: test_option_order_in_the_file_is_normalised_to_a_through_d, test_unknown_extra_fields_are_dropped, test_missing_file_is_reported_with_its_path, test_directory_instead_of_file_is_an_unreadable_file, test_invalid_utf8_is_reported, test_invalid_json_syntax_is_reported_with_position, test_root_must_be_an_object, test_questions_must_be_an_array, test_minimum_question_count_boundary, test_non_object_question_is_rejected_not_skipped, test_each_missing_required_field_is_named, test_question_text_must_be_a_non_empty_string, test_options_must_be_exactly_the_labels_a_to_d, test_each_option_text_must_be_a_non_empty_string, test_correct_answer_must_be_one_of_a_to_d, test_difficulty_must_be_easy_medium_or_hard, test_first_invalid_question_is_reported_by_index.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 20 | 79 | 0 | 0 | 99 |

`####................` 20/99 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_valid_file_is_loaded_unchanged](#test_valid_file_is_loaded_unchanged) | STATEMENT, BRANCH, MCDC | 1 | PASS |
| [test_string_paths_and_path_objects_are_both_accepted](#test_string_paths_and_path_objects_are_both_accepted) | EQUIVALENCE | 1 | PASS |
| [test_option_order_in_the_file_is_normalised_to_a_through_d](#test_option_order_in_the_file_is_normalised_to_a_through_d) | EQUIVALENCE | 1 | FAIL |
| [test_unknown_extra_fields_are_dropped](#test_unknown_extra_fields_are_dropped) | EQUIVALENCE | 1 | FAIL |
| [test_shared_question_bank_is_valid_for_stage_two](#test_shared_question_bank_is_valid_for_stage_two) | INTEGRATION, EQUIVALENCE | 1 | PASS |
| [test_missing_file_is_reported_with_its_path](#test_missing_file_is_reported_with_its_path) | BRANCH, STATEMENT | 1 | FAIL |
| [test_directory_instead_of_file_is_an_unreadable_file](#test_directory_instead_of_file_is_an_unreadable_file) | EQUIVALENCE, BRANCH | 1 | FAIL |
| [test_invalid_utf8_is_reported](#test_invalid_utf8_is_reported) | BRANCH, STATEMENT | 1 | FAIL |
| [test_invalid_json_syntax_is_reported_with_position](#test_invalid_json_syntax_is_reported_with_position) | BRANCH, EQUIVALENCE, BOUNDARY | 4 | FAIL |
| [test_root_must_be_an_object](#test_root_must_be_an_object) | BRANCH, EQUIVALENCE | 5 | FAIL |
| [test_questions_must_be_an_array](#test_questions_must_be_an_array) | BRANCH, EQUIVALENCE | 5 | FAIL |
| [test_minimum_question_count_boundary](#test_minimum_question_count_boundary) | BOUNDARY, BRANCH | 6 | FAIL |
| [test_non_object_question_is_rejected_not_skipped](#test_non_object_question_is_rejected_not_skipped) | BRANCH, BOUNDARY, EQUIVALENCE | 10 | FAIL |
| [test_each_missing_required_field_is_named](#test_each_missing_required_field_is_named) | BRANCH, EQUIVALENCE, BOUNDARY | 6 | FAIL |
| [test_question_text_must_be_a_non_empty_string](#test_question_text_must_be_a_non_empty_string) | MCDC, BRANCH, EQUIVALENCE, BOUNDARY | 6 | FAIL |
| [test_options_must_be_exactly_the_labels_a_to_d](#test_options_must_be_exactly_the_labels_a_to_d) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 8 | FAIL |
| [test_each_option_text_must_be_a_non_empty_string](#test_each_option_text_must_be_a_non_empty_string) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 10 | FAIL |
| [test_correct_answer_must_be_one_of_a_to_d](#test_correct_answer_must_be_one_of_a_to_d) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 9 | FAIL |
| [test_difficulty_must_be_easy_medium_or_hard](#test_difficulty_must_be_easy_medium_or_hard) | MCDC, BRANCH, EQUIVALENCE | 7 | FAIL |
| [test_every_supported_difficulty_and_label_is_accepted](#test_every_supported_difficulty_and_label_is_accepted) | EQUIVALENCE, BOUNDARY | 12 | PASS |
| [test_first_invalid_question_is_reported_by_index](#test_first_invalid_question_is_reported_by_index) | STATEMENT, BRANCH | 1 | FAIL |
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

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

The file stores option keys in the order D, B, C, A.

Why this test exists and what it covers:

- Display code iterates labels in order, so the loader must not leak the file's key order. Label-to-text mapping must stay intact.

Expected result:

Keys are ordered A-D and every label still maps to its text.

Failure ``:

```text
tests/test_question_loader.py:99: in test_option_order_in_the_file_is_normalised_to_a_through_d
    assert list(loaded[0]["options"]) == ["A", "B", "C", "D"]
E   AssertionError: assert ['D', 'B', 'C', 'A'] == ['A', 'B', 'C', 'D']
E     
E     At index 0 diff: 'D' != 'A'
E     
E     Full diff:
E       [
E     -     'A',
E     ?      ^...
E     
E     ...Full output truncated (9 lines hidden), use '-vv' to show
```

## test_unknown_extra_fields_are_dropped

**Fields outside the schema are not passed through.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

A question carries an extra 'topic' and 'note' field.

Why this test exists and what it covers:

- The shared bank adds a 'topic' field for Stage Four; Stage Two must accept such files and return only its four documented fields.

Expected result:

Loading succeeds and the extra keys are absent.

Failure ``:

```text
tests/test_question_loader.py:119: in test_unknown_extra_fields_are_dropped
    assert set(loaded[0]) == {"question", "options", "correct_answer", "difficulty"}
E   AssertionError: assert {'correct_ans...ion', 'topic'} == {'correct_ans...', 'question'}
E     
E     Extra items in the left set:
E     'topic'
E     'note'
E     
E     Full diff:
E       {...
E     
E     ...Full output truncated (7 lines hidden), use '-vv' to show
```

## test_shared_question_bank_is_valid_for_stage_two

**The repository's real quiz_questions.json passes Stage Two.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, EQUIVALENCE

Test situation:

The shared bank used by the game is loaded from disk.

Why this test exists and what it covers:

- Regression guard for edits of the shared bank (Stage Three and Four use it too).

Expected result:

At least five questions load and all have unique prompts.

## test_missing_file_is_reported_with_its_path

**A missing file raises a clear error.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

The path points to a file that does not exist.

Why this test exists and what it covers:

- Takes the OSError exception branch of the file-reading block.

Expected result:

QuestionDataError 'Unable to read question file' naming the path.

Failure ``:

```text
tests/test_question_loader.py:151: in test_missing_file_is_reported_with_its_path
    load_questions(tmp_path / "missing.json")
question_loader.py:28: in load_questions
    with Path(path).open(encoding="utf-8") as question_file:
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/pathlib.py:1242: in open
    return io.open(self, mode, buffering, encoding, errors, newline,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/pathlib.py:1110: in _opener
    return self._accessor.open(self, flags, mode)
E   FileNotFoundError: [Errno 2] No such file or directory: '/private/var/folders/r4/72xcngxj1vv4r__4hlpq_v7c0000gn/T/pytest-of-sipkab/pytest-79/test_missing_file_is_reported_0/missing.json'
```

## test_directory_instead_of_file_is_an_unreadable_file

**A directory path is reported as an unreadable file.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE, BRANCH

Test situation:

The path exists but is a directory.

Why this test exists and what it covers:

- A second operating-system failure class that must map to the same QuestionDataError rather than leak IsADirectoryError.

Expected result:

QuestionDataError 'Unable to read question file'.

Failure ``:

```text
tests/test_question_loader.py:165: in test_directory_instead_of_file_is_an_unreadable_file
    load_questions(tmp_path)
question_loader.py:28: in load_questions
    with Path(path).open(encoding="utf-8") as question_file:
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/pathlib.py:1242: in open
    return io.open(self, mode, buffering, encoding, errors, newline,
E   IsADirectoryError: [Errno 21] Is a directory: '/private/var/folders/r4/72xcngxj1vv4r__4hlpq_v7c0000gn/T/pytest-of-sipkab/pytest-79/test_directory_instead_of_file0'
```

## test_invalid_utf8_is_reported

**A file that is not valid UTF-8 is rejected.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

The file starts with the bytes 0xFF 0xFE.

Why this test exists and what it covers:

- Takes the UnicodeError exception branch.

Expected result:

QuestionDataError 'not valid UTF-8'.

Failure ``:

```text
tests/test_question_loader.py:181: in test_invalid_utf8_is_reported
    load_questions(path)
question_loader.py:29: in load_questions
    data = json.load(question_file)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:293: in load
    return loads(fp.read(),
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/codecs.py:322: in decode
    (result, consumed) = self._buffer_decode(data, self.errors, final)
E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
```

## test_invalid_json_syntax_is_reported_with_position

**Malformed JSON reports line and column.**

- Result: **FAIL** (0 passed, 4 failed, 0 errors, 0 skipped of 4)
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
| truncated | FAIL | 2.1 ms |
| empty-file | FAIL | 1.7 ms |
| plain-text | FAIL | 1.9 ms |
| byte-order-mark | FAIL | 1.7 ms |

</details>

Failure `truncated`:

```text
    load_questions(path)
question_loader.py:29: in load_questions
    data = json.load(question_file)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:293: in load
    return loads(fp.read(),
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/decoder.py:355: in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
E   json.decoder.JSONDecodeError: Expecting value: line 1 column 16 (char 15)
```

Failure `empty-file`:

```text
    load_questions(path)
question_loader.py:29: in load_questions
    data = json.load(question_file)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:293: in load
    return loads(fp.read(),
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/decoder.py:355: in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
E   json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

Failure `plain-text`:

```text
    load_questions(path)
question_loader.py:29: in load_questions
    data = json.load(question_file)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:293: in load
    return loads(fp.read(),
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/decoder.py:355: in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
E   json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

Failure `byte-order-mark`:

```text
tests/test_question_loader.py:204: in test_invalid_json_syntax_is_reported_with_position
    load_questions(path)
question_loader.py:29: in load_questions
    data = json.load(question_file)
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:293: in load
    return loads(fp.read(),
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/json/__init__.py:335: in loads
    raise JSONDecodeError("Unexpected UTF-8 BOM (decode using utf-8-sig)",
E   json.decoder.JSONDecodeError: Unexpected UTF-8 BOM (decode using utf-8-sig): line 1 column 1 (char 0)
```

## test_root_must_be_an_object

**The JSON root must be an object.**

- Result: **FAIL** (0 passed, 5 failed, 0 errors, 0 skipped of 5)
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
| list | FAIL | 2.0 ms |
| str | FAIL | 2.0 ms |
| int | FAIL | 2.0 ms |
| null | FAIL | 1.9 ms |
| bool | FAIL | 1.7 ms |

</details>

Failure `list`:

```text
tests/test_question_loader.py:217: in test_root_must_be_an_object
    expect_error(tmp_path, root, "root must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
question_loader.py:30: in load_questions
    return data["questions"]
E   TypeError: list indices must be integers or slices, not str
```

Failure `str`:

```text
tests/test_question_loader.py:217: in test_root_must_be_an_object
    expect_error(tmp_path, root, "root must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
question_loader.py:30: in load_questions
    return data["questions"]
E   TypeError: string indices must be integers
```

Failure `int`:

```text
tests/test_question_loader.py:217: in test_root_must_be_an_object
    expect_error(tmp_path, root, "root must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
question_loader.py:30: in load_questions
    return data["questions"]
E   TypeError: 'int' object is not subscriptable
```

Failure `null`:

```text
tests/test_question_loader.py:217: in test_root_must_be_an_object
    expect_error(tmp_path, root, "root must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
question_loader.py:30: in load_questions
    return data["questions"]
E   TypeError: 'NoneType' object is not subscriptable
```

Failure `bool`:

```text
tests/test_question_loader.py:217: in test_root_must_be_an_object
    expect_error(tmp_path, root, "root must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
question_loader.py:30: in load_questions
    return data["questions"]
E   TypeError: 'bool' object is not subscriptable
```

## test_questions_must_be_an_array

**The 'questions' member must be an array.**

- Result: **FAIL** (0 passed, 5 failed, 0 errors, 0 skipped of 5)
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
| no-key | FAIL | 2.0 ms |
| null | FAIL | 2.1 ms |
| string | FAIL | 1.9 ms |
| object | FAIL | 2.0 ms |
| wrong-key | FAIL | 2.0 ms |

</details>

Failure `no-key`:

```text
tests/test_question_loader.py:234: in test_questions_must_be_an_array
    expect_error(tmp_path, data, "must be a JSON array")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
question_loader.py:30: in load_questions
    return data["questions"]
E   KeyError: 'questions'
```

Failure `null`:

```text
tests/test_question_loader.py:234: in test_questions_must_be_an_array
    expect_error(tmp_path, data, "must be a JSON array")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `string`:

```text
tests/test_question_loader.py:234: in test_questions_must_be_an_array
    expect_error(tmp_path, data, "must be a JSON array")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `object`:

```text
tests/test_question_loader.py:234: in test_questions_must_be_an_array
    expect_error(tmp_path, data, "must be a JSON array")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `wrong-key`:

```text
tests/test_question_loader.py:234: in test_questions_must_be_an_array
    expect_error(tmp_path, data, "must be a JSON array")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
question_loader.py:30: in load_questions
    return data["questions"]
E   KeyError: 'questions'
```

## test_minimum_question_count_boundary

**At least five questions are required (4 fails, 5 passes).**

- Result: **FAIL** (3 passed, 3 failed, 0 errors, 0 skipped of 6)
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
| 0-False | FAIL | 2.2 ms |
| 1-False | FAIL | 1.9 ms |
| 4-False | FAIL | 2.0 ms |
| 5-True | PASS | 2.0 ms |
| 6-True | PASS | 2.0 ms |
| 146-True | PASS | 3.2 ms |

</details>

Failure `0-False`:

```text
tests/test_question_loader.py:257: in test_minimum_question_count_boundary
    load_questions(path)
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `1-False`:

```text
tests/test_question_loader.py:257: in test_minimum_question_count_boundary
    load_questions(path)
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `4-False`:

```text
tests/test_question_loader.py:257: in test_minimum_question_count_boundary
    load_questions(path)
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_non_object_question_is_rejected_not_skipped

**A question that is not an object stops loading.**

- Result: **FAIL** (0 passed, 10 failed, 0 errors, 0 skipped of 10)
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
| first-malformed | FAIL | 2.4 ms |
| first-5 | FAIL | 1.9 ms |
| first-None | FAIL | 2.0 ms |
| first-bad3 | FAIL | 1.9 ms |
| first-True | FAIL | 2.0 ms |
| last-malformed | FAIL | 2.1 ms |
| last-5 | FAIL | 2.0 ms |
| last-None | FAIL | 1.9 ms |
| last-bad3 | FAIL | 2.0 ms |
| last-True | FAIL | 1.9 ms |

</details>

Failure `first-malformed`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-5`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-None`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-bad3`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-True`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-malformed`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-5`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-None`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-bad3`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-True`:

```text
tests/test_question_loader.py:279: in test_non_object_question_is_rejected_not_skipped
    expect_error(tmp_path, data, rf"questions\[{position}\] must be a JSON object")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_each_missing_required_field_is_named

**Missing required fields are rejected and listed by name.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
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
| question | FAIL | 1.8 ms |
| options | FAIL | 2.3 ms |
| correct_answer | FAIL | 1.9 ms |
| difficulty | FAIL | 2.1 ms |
| question+options | FAIL | 2.1 ms |
| question+options+correct_answer+difficulty | FAIL | 1.9 ms |

</details>

Failure `question`:

```text
tests/test_question_loader.py:302: in test_each_missing_required_field_is_named
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `options`:

```text
tests/test_question_loader.py:302: in test_each_missing_required_field_is_named
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `correct_answer`:

```text
tests/test_question_loader.py:302: in test_each_missing_required_field_is_named
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `difficulty`:

```text
tests/test_question_loader.py:302: in test_each_missing_required_field_is_named
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `question+options`:

```text
tests/test_question_loader.py:302: in test_each_missing_required_field_is_named
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `question+options+correct_answer+difficulty`:

```text
tests/test_question_loader.py:302: in test_each_missing_required_field_is_named
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_question_text_must_be_a_non_empty_string

**Question text must be a string with visible characters.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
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
| type-null | FAIL | 2.3 ms |
| type-int | FAIL | 2.1 ms |
| type-list | FAIL | 2.0 ms |
| content-empty | FAIL | 2.0 ms |
| content-spaces | FAIL | 1.9 ms |
| content-whitespace | FAIL | 1.9 ms |

</details>

Failure `type-null`:

```text
tests/test_question_loader.py:335: in test_question_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[1\]\.question must be a non-empty string")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-int`:

```text
tests/test_question_loader.py:335: in test_question_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[1\]\.question must be a non-empty string")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-list`:

```text
tests/test_question_loader.py:335: in test_question_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[1\]\.question must be a non-empty string")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `content-empty`:

```text
tests/test_question_loader.py:335: in test_question_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[1\]\.question must be a non-empty string")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `content-spaces`:

```text
tests/test_question_loader.py:335: in test_question_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[1\]\.question must be a non-empty string")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `content-whitespace`:

```text
tests/test_question_loader.py:335: in test_question_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[1\]\.question must be a non-empty string")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_options_must_be_exactly_the_labels_a_to_d

**Options must be an object with exactly the labels A, B, C, D.**

- Result: **FAIL** (0 passed, 8 failed, 0 errors, 0 skipped of 8)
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
| type-null | FAIL | 2.2 ms |
| type-list | FAIL | 1.9 ms |
| type-string | FAIL | 2.0 ms |
| labels-empty | FAIL | 1.9 ms |
| labels-three | FAIL | 1.9 ms |
| labels-five | FAIL | 2.0 ms |
| labels-wrong | FAIL | 2.0 ms |
| labels-lowercase | FAIL | 2.0 ms |

</details>

Failure `type-null`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-list`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-string`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `labels-empty`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `labels-three`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `labels-five`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `labels-wrong`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `labels-lowercase`:

```text
tests/test_question_loader.py:367: in test_options_must_be_exactly_the_labels_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.options must contain exactly the labels")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_each_option_text_must_be_a_non_empty_string

**Every option text must be a non-empty string.**

- Result: **FAIL** (0 passed, 10 failed, 0 errors, 0 skipped of 10)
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
| first-label-type-null | FAIL | 2.5 ms |
| first-label-type-int | FAIL | 2.3 ms |
| first-label-type-list | FAIL | 2.3 ms |
| first-label-content-empty | FAIL | 2.2 ms |
| first-label-content-space | FAIL | 2.3 ms |
| last-label-type-null | FAIL | 2.2 ms |
| last-label-type-int | FAIL | 2.0 ms |
| last-label-type-list | FAIL | 2.3 ms |
| last-label-content-empty | FAIL | 2.1 ms |
| last-label-content-space | FAIL | 2.0 ms |

</details>

Failure `first-label-type-null`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-label-type-int`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-label-type-list`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-label-content-empty`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `first-label-content-space`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-label-type-null`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-label-type-int`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-label-type-list`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-label-content-empty`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `last-label-content-space`:

```text
tests/test_question_loader.py:396: in test_each_option_text_must_be_a_non_empty_string
    expect_error(tmp_path, data, r"questions\[3\]\.options values must be non-empty strings")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_correct_answer_must_be_one_of_a_to_d

**correct_answer must be exactly one of the labels A-D.**

- Result: **FAIL** (0 passed, 9 failed, 0 errors, 0 skipped of 9)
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
| type-null | FAIL | 2.1 ms |
| type-int | FAIL | 1.9 ms |
| type-list | FAIL | 2.0 ms |
| label-empty | FAIL | 1.9 ms |
| label-lowercase | FAIL | 2.1 ms |
| label-after-d | FAIL | 2.1 ms |
| label-before-a | FAIL | 2.2 ms |
| label-two-letters | FAIL | 2.2 ms |
| label-padded | FAIL | 2.4 ms |

</details>

Failure `type-null`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-int`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-list`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `label-empty`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `label-lowercase`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `label-after-d`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `label-before-a`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `label-two-letters`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `label-padded`:

```text
tests/test_question_loader.py:428: in test_correct_answer_must_be_one_of_a_to_d
    expect_error(tmp_path, data, r"questions\[0\]\.correct_answer must be one of")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

## test_difficulty_must_be_easy_medium_or_hard

**difficulty must be exactly easy, medium, or hard.**

- Result: **FAIL** (0 passed, 7 failed, 0 errors, 0 skipped of 7)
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
| type-null | FAIL | 2.6 ms |
| type-int | FAIL | 2.8 ms |
| type-list | FAIL | 2.5 ms |
| value-empty | FAIL | 2.4 ms |
| value-unknown | FAIL | 2.1 ms |
| value-uppercase | FAIL | 2.2 ms |
| value-padded | FAIL | 2.0 ms |

</details>

Failure `type-null`:

```text
tests/test_question_loader.py:457: in test_difficulty_must_be_easy_medium_or_hard
    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-int`:

```text
tests/test_question_loader.py:457: in test_difficulty_must_be_easy_medium_or_hard
    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `type-list`:

```text
tests/test_question_loader.py:457: in test_difficulty_must_be_easy_medium_or_hard
    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `value-empty`:

```text
tests/test_question_loader.py:457: in test_difficulty_must_be_easy_medium_or_hard
    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `value-unknown`:

```text
tests/test_question_loader.py:457: in test_difficulty_must_be_easy_medium_or_hard
    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `value-uppercase`:

```text
tests/test_question_loader.py:457: in test_difficulty_must_be_easy_medium_or_hard
    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

Failure `value-padded`:

```text
tests/test_question_loader.py:457: in test_difficulty_must_be_easy_medium_or_hard
    expect_error(tmp_path, data, r"questions\[4\]\.difficulty must be easy, medium, or hard")
tests/test_question_loader.py:47: in expect_error
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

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
| A-easy | PASS | 1.9 ms |
| A-medium | PASS | 2.2 ms |
| A-hard | PASS | 2.0 ms |
| B-easy | PASS | 1.9 ms |
| B-medium | PASS | 1.9 ms |
| B-hard | PASS | 2.2 ms |
| C-easy | PASS | 1.9 ms |
| C-medium | PASS | 1.9 ms |
| C-hard | PASS | 2.1 ms |
| D-easy | PASS | 2.0 ms |
| D-medium | PASS | 1.9 ms |
| D-hard | PASS | 2.6 ms |

</details>

## test_first_invalid_question_is_reported_by_index

**Errors name the offending question index.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

Questions 1 and 3 are invalid; question 1 comes first.

Why this test exists and what it covers:

- Validation stops at the first failure, with a precise location, so the author can fix the file one problem at a time.

Expected result:

Error mentions questions[1] and not questions[3].

Failure ``:

```text
tests/test_question_loader.py:495: in test_first_invalid_question_is_reported_by_index
    load_questions(write_json(tmp_path, data))
E   Failed: DID NOT RAISE <class 'question_loader.QuestionDataError'>
```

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
