# Test group: test_quiz_flow

Source: `stage_two/tests/test_quiz_flow.py`  
Run: 2026-11-26 23:55:27 CET (revision 4dcbd9a (working tree has uncommitted changes))

Game flow: presenting file-backed questions, feedback, and the entry point.

Unit under test: ``quiz.play_quiz`` and ``quiz.main`` working together with ``question_loader``. Input and output are injected; question files live in temporary directories.

**Status: FAIL** - 0 of 15 executions passed across 11 test cases. Not successful: test_file_backed_game_shows_each_question_once_and_the_weighted_result, test_result_boundaries_zero_and_full_score, test_each_question_is_asked_exactly_once_even_for_invalid_input, test_correct_answer_feedback_and_wrong_answer_reveal, test_empty_question_list_is_rejected_by_scoring, test_default_input_and_output_use_the_console, test_defaults_are_independent, test_main_plays_the_default_question_file_from_any_directory, test_main_reports_a_bad_question_file_without_starting, test_main_cancels_cleanly_on_eof_or_interrupt, test_module_runs_as_a_script.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 15 | 0 | 0 | 15 |

`....................` 0/15 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_file_backed_game_shows_each_question_once_and_the_weighted_result](#test_file_backed_game_shows_each_question_once_and_the_weighted_result) | STATEMENT, BRANCH, INTEGRATION | 1 | FAIL |
| [test_result_boundaries_zero_and_full_score](#test_result_boundaries_zero_and_full_score) | BOUNDARY, EQUIVALENCE | 3 | FAIL |
| [test_each_question_is_asked_exactly_once_even_for_invalid_input](#test_each_question_is_asked_exactly_once_even_for_invalid_input) | BRANCH, INTEGRATION | 1 | FAIL |
| [test_correct_answer_feedback_and_wrong_answer_reveal](#test_correct_answer_feedback_and_wrong_answer_reveal) | BRANCH | 1 | FAIL |
| [test_empty_question_list_is_rejected_by_scoring](#test_empty_question_list_is_rejected_by_scoring) | BOUNDARY, BRANCH | 1 | FAIL |
| [test_default_input_and_output_use_the_console](#test_default_input_and_output_use_the_console) | BRANCH, STATEMENT | 1 | FAIL |
| [test_defaults_are_independent](#test_defaults_are_independent) | BRANCH, MCDC | 2 | FAIL |
| [test_main_plays_the_default_question_file_from_any_directory](#test_main_plays_the_default_question_file_from_any_directory) | STATEMENT, INTEGRATION | 1 | FAIL |
| [test_main_reports_a_bad_question_file_without_starting](#test_main_reports_a_bad_question_file_without_starting) | BRANCH, STATEMENT | 1 | FAIL |
| [test_main_cancels_cleanly_on_eof_or_interrupt](#test_main_cancels_cleanly_on_eof_or_interrupt) | BRANCH, EQUIVALENCE | 2 | FAIL |
| [test_module_runs_as_a_script](#test_module_runs_as_a_script) | STATEMENT, INTEGRATION | 1 | FAIL |

## test_file_backed_game_shows_each_question_once_and_the_weighted_result

**A game loaded from a JSON file is played and scored end to end.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, INTEGRATION

Test situation:

Five questions are written to a temporary JSON file, loaded, and answered ' a ', 'X', 'C', 'D', 'A' (one wrong, one padded lowercase).

Why this test exists and what it covers:

- Covers loader + game together, both feedback branches, and the final two summary lines.
- Each question is presented exactly once with all four options.

Expected result:

Result (4 correct, 5 questions, 7 of 9 points, 78%); the summary lines match the brief's wording and the wrong answer reveals B.

Failure ``:

```text
tests/test_quiz_flow.py:53: in test_file_backed_game_shows_each_question_once_and_the_weighted_result
    result = play_quiz(load_questions(path), lambda _p: next(answers), output.append)
question_loader.py:28: in load_questions
    raise NotImplementedError("load_questions is not implemented yet.")
E   NotImplementedError: load_questions is not implemented yet.
```

## test_result_boundaries_zero_and_full_score

**Lowest and highest possible results are reported correctly.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

All answers right, all wrong, and all of invalid types.

Why this test exists and what it covers:

- Boundaries of the percentage (0 and 100) and of earned points (0 and the maximum); invalid input is simply wrong, not re-asked.

Expected result:

The matching QuizResult.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| perfect | FAIL | 0.8 ms |
| nothing-correct | FAIL | 0.9 ms |
| invalid-inputs | FAIL | 0.9 ms |

</details>

Failure `perfect`:

```text
tests/test_quiz_flow.py:85: in test_result_boundaries_zero_and_full_score
    assert play_quiz(make_questions(), lambda _p: next(iterator), lambda _t: None) == expected
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

Failure `nothing-correct`:

```text
tests/test_quiz_flow.py:85: in test_result_boundaries_zero_and_full_score
    assert play_quiz(make_questions(), lambda _p: next(iterator), lambda _t: None) == expected
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

Failure `invalid-inputs`:

```text
tests/test_quiz_flow.py:85: in test_result_boundaries_zero_and_full_score
    assert play_quiz(make_questions(), lambda _p: next(iterator), lambda _t: None) == expected
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

## test_each_question_is_asked_exactly_once_even_for_invalid_input

**An invalid selection is wrong and is not asked again.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, INTEGRATION

Test situation:

Every answer is invalid (empty text).

Why this test exists and what it covers:

- The brief: an empty or other invalid selection is incorrect and the question is not repeated.

Expected result:

The input function is called exactly five times.

Failure ``:

```text
tests/test_quiz_flow.py:100: in test_each_question_is_asked_exactly_once_even_for_invalid_input
    play_quiz(make_questions(), input_fn, lambda _t: None)
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

## test_correct_answer_feedback_and_wrong_answer_reveal

**Feedback says 'Correct!' or reveals the right option.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH

Test situation:

First question right, second wrong.

Why this test exists and what it covers:

- Takes both branches of the per-question feedback decision.

Expected result:

'Correct!' once; 'Not quite. The correct answer is B) ...' once.

Failure ``:

```text
tests/test_quiz_flow.py:117: in test_correct_answer_feedback_and_wrong_answer_reveal
    play_quiz(make_questions()[:2], lambda _p: next(answers), output.append)
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

## test_empty_question_list_is_rejected_by_scoring

**Playing with no questions fails loudly instead of showing 0/0.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

An empty list reaches play_quiz (lower boundary).

Why this test exists and what it covers:

- The loop runs zero times and the scoring step rejects the empty quiz.

Expected result:

ValueError 'at least one question'.

Failure ``:

```text
tests/test_quiz_flow.py:133: in test_empty_question_list_is_rejected_by_scoring
    play_quiz([], lambda _p: "A", lambda _t: None)
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

## test_default_input_and_output_use_the_console

**Without injected functions the game uses input() and print().**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

input() is patched; no input_fn/output_fn are passed.

Why this test exists and what it covers:

- True branches of both 'is None' defaults.

Expected result:

The welcome text is printed and answers are read via input().

Failure ``:

```text
tests/test_quiz_flow.py:147: in test_default_input_and_output_use_the_console
    assert play_quiz(make_questions()[:1]).correct_count == 1
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

## test_defaults_are_independent

**Providing only one injected function keeps the other default.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BRANCH, MCDC

Test situation:

Only input_fn, or only output_fn, is injected.

Why this test exists and what it covers:

- The two 'is None' guards are separate single-condition decisions; each is flipped while the other is held fixed (independence pairs).

Expected result:

The injected one is used; the other uses the console.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| input | FAIL | 1.0 ms |
| output | FAIL | 1.0 ms |

</details>

Failure `input`:

```text
tests/test_quiz_flow.py:168: in test_defaults_are_independent
    play_quiz(make_questions()[:1], **kwargs)
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

Failure `output`:

```text
tests/test_quiz_flow.py:168: in test_defaults_are_independent
    play_quiz(make_questions()[:1], **kwargs)
quiz.py:53: in play_quiz
    raise NotImplementedError("play_quiz is not implemented yet.")
E   NotImplementedError: play_quiz is not implemented yet.
```

## test_main_plays_the_default_question_file_from_any_directory

**main() finds quiz_questions.json regardless of the cwd.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The working directory is a temporary folder; play_quiz is a stub that records the loaded questions.

Why this test exists and what it covers:

- Guards against a cwd-relative default path.

Expected result:

main() returns 0 and at least five questions were passed on.

Failure ``:

```text
/Users/sipkab/Development/OE/Teszteles_lab/sdat_lab/stages_by_TDD/stage_two/tests/test_quiz_flow.py:191: in test_main_plays_the_default_question_file_from_any_directory
    assert quiz.main() == 0
/Users/sipkab/Development/OE/Teszteles_lab/sdat_lab/stages_by_TDD/stage_two/quiz.py:58: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_main_reports_a_bad_question_file_without_starting

**A missing or invalid question file stops startup with exit 1.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

DEFAULT_QUESTION_FILE points to a missing file.

Why this test exists and what it covers:

- Takes the QuestionDataError branch of main().

Expected result:

Exit code 1, message on stderr, no quiz started.

Failure ``:

```text
tests/test_quiz_flow.py:208: in test_main_reports_a_bad_question_file_without_starting
    assert quiz.main() == 1
quiz.py:58: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_main_cancels_cleanly_on_eof_or_interrupt

**Ctrl+D or Ctrl+C ends the game without a traceback.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

play_quiz raises EOFError or KeyboardInterrupt.

Why this test exists and what it covers:

- Takes the except branch for both exception types.

Expected result:

'Quiz cancelled.' is printed and main() returns 1.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| EOFError | FAIL | 1.3 ms |
| KeyboardInterrupt | FAIL | 1.9 ms |

</details>

Failure `EOFError`:

```text
tests/test_quiz_flow.py:225: in test_main_cancels_cleanly_on_eof_or_interrupt
    assert quiz.main() == 1
quiz.py:58: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

Failure `KeyboardInterrupt`:

```text
tests/test_quiz_flow.py:225: in test_main_cancels_cleanly_on_eof_or_interrupt
    assert quiz.main() == 1
quiz.py:58: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_module_runs_as_a_script

**Running quiz.py as a script plays the bank and exits with 0.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The file is executed like 'python quiz.py' with input patched.

Why this test exists and what it covers:

- Executes the __main__ guard and SystemExit(main()).

Expected result:

SystemExit code 0 and the weighted score printed.

Failure ``:

```text
    runpy.run_path(str(Path(quiz.__file__)), run_name="__main__")
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:268: in run_path
    return _run_module_code(code, init_globals, run_name,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:97: in _run_module_code
    _run_code(code, mod_globals, init_globals,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:87: in _run_code
    exec(code, run_globals)
quiz.py:62: in <module>
    raise SystemExit(main())
quiz.py:58: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```
