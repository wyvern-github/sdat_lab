# Test group: test_quiz_flow

Source: `stage_one/tests/test_quiz_flow.py`  
Run: 2026-11-26 23:55:48 CET (revision 7f3a47f (working tree has uncommitted changes))

Quiz flow: terminal interaction, feedback, and the program entry point.

Unit under test: ``quiz.play_quiz`` and ``quiz.main``. Input and output are injected or patched, so no test needs a person or a real terminal.

**Status: FAIL** - 15 of 22 executions passed across 10 test cases. Not successful: test_default_input_and_output_use_the_console, test_each_default_is_independent_of_the_other, test_main_returns_zero_after_a_completed_quiz, test_main_cancels_cleanly_when_input_ends_or_is_interrupted, test_module_runs_as_a_script.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 7 | 0 | 0 | 22 |

`##############......` 15/22 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_full_quiz_shows_choices_feedback_and_final_score](#test_full_quiz_shows_choices_feedback_and_final_score) | STATEMENT, BRANCH, INTEGRATION | 1 | PASS |
| [test_wrong_answer_reveals_the_correct_choice_for_every_label](#test_wrong_answer_reveals_the_correct_choice_for_every_label) | BRANCH, EQUIVALENCE | 4 | PASS |
| [test_empty_quiz_reports_zero_out_of_zero](#test_empty_quiz_reports_zero_out_of_zero) | BOUNDARY, BRANCH | 1 | PASS |
| [test_single_question_quiz_is_the_smallest_non_empty_boundary](#test_single_question_quiz_is_the_smallest_non_empty_boundary) | BOUNDARY | 1 | PASS |
| [test_non_string_input_scores_wrong_and_is_asked_only_once](#test_non_string_input_scores_wrong_and_is_asked_only_once) | BRANCH, EQUIVALENCE, INTEGRATION | 8 | PASS |
| [test_default_input_and_output_use_the_console](#test_default_input_and_output_use_the_console) | BRANCH, STATEMENT | 1 | FAIL |
| [test_each_default_is_independent_of_the_other](#test_each_default_is_independent_of_the_other) | BRANCH, MCDC | 2 | FAIL |
| [test_main_returns_zero_after_a_completed_quiz](#test_main_returns_zero_after_a_completed_quiz) | STATEMENT, BRANCH | 1 | FAIL |
| [test_main_cancels_cleanly_when_input_ends_or_is_interrupted](#test_main_cancels_cleanly_when_input_ends_or_is_interrupted) | BRANCH, EQUIVALENCE | 2 | FAIL |
| [test_module_runs_as_a_script](#test_module_runs_as_a_script) | STATEMENT, INTEGRATION | 1 | FAIL |

## test_full_quiz_shows_choices_feedback_and_final_score

**A complete quiz shows each question once with feedback.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, INTEGRATION

Test situation:

Five built-in questions are answered with a padded lowercase right answer, a wrong letter, an empty answer, and two more answers.

Why this test exists and what it covers:

- Runs every statement of play_quiz including the correct and incorrect feedback branches and the final summary.
- Checks the prompt is asked once per question and the four choices are printed for every question.

Expected result:

Score (3, 5); correct answers are praised, wrong answers reveal the right choice, and the summary reads 'You scored 3 out of 5.'.

## test_wrong_answer_reveals_the_correct_choice_for_every_label

**Feedback names the right label and text for each possible key.**

- Result: **PASS** (4 passed, 0 failed, 0 errors, 0 skipped of 4)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

A one-question quiz whose correct label is A, B, C, or D is answered wrongly.

Why this test exists and what it covers:

- Takes the false branch of the correctness check and formats the correct label and its choice text.

Expected result:

Output contains 'Not quite. The correct answer is X) text.'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| A | PASS | 0.7 ms |
| B | PASS | 0.6 ms |
| C | PASS | 0.9 ms |
| D | PASS | 0.7 ms |

</details>

## test_empty_quiz_reports_zero_out_of_zero

**A quiz without questions finishes immediately.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

play_quiz receives an empty question list (lower boundary).

Why this test exists and what it covers:

- Takes the zero-iteration path of the question loop; the input function must never be called.

Expected result:

Result (0, 0), summary 'You scored 0 out of 0.', no prompt.

## test_single_question_quiz_is_the_smallest_non_empty_boundary

**One question is asked once and scored 1 out of 1.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY

Test situation:

A single correct question (first boundary above empty).

Why this test exists and what it covers:

- Confirms numbering starts at 1 and the loop runs exactly once.

Expected result:

Result (1, 1) and 'Question 1:' printed exactly once.

## test_non_string_input_scores_wrong_and_is_asked_only_once

**Invalid input types do not crash or repeat the question.**

- Result: **PASS** (8 passed, 0 failed, 0 errors, 0 skipped of 8)
- Coverage type: BRANCH, EQUIVALENCE, INTEGRATION

Test situation:

The injected input function returns a non-string value.

Why this test exists and what it covers:

- Exercises the answer-checking guard through the real quiz flow.
- The brief says an invalid selection is incorrect and not re-asked.

Expected result:

Result (0, 1) and the input function is called exactly once.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| none | PASS | 0.8 ms |
| int | PASS | 0.7 ms |
| float | PASS | 1.5 ms |
| bool | PASS | 1.1 ms |
| list | PASS | 0.8 ms |
| dict | PASS | 0.7 ms |
| bytes | PASS | 0.7 ms |
| object | PASS | 0.8 ms |

</details>

## test_default_input_and_output_use_the_console

**Without injected functions the quiz uses input() and print().**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

Neither input_fn nor output_fn is given; input() is patched.

Why this test exists and what it covers:

- Takes the 'input_fn is None' and 'output_fn is None' true branches (the injected-function tests take the false branches).

Expected result:

The quiz prints to stdout and reads answers from input().

Failure ``:

```text
tests/test_quiz_flow.py:148: in test_default_input_and_output_use_the_console
    assert play_quiz(QUESTIONS[:1]) == (0, 1)
quiz.py:88: in play_quiz
    output_fn("Welcome to the quiz!")
E   TypeError: 'NoneType' object is not callable
```

## test_each_default_is_independent_of_the_other

**Injecting one function does not disable the other default.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BRANCH, MCDC

Test situation:

Only the input function, or only the output function, is given.

Why this test exists and what it covers:

- The two 'is None' guards are independent single-condition decisions; varying one while the other is fixed shows each guard decides alone (independence pairs for both decisions).

Expected result:

The injected function is used and the other falls back to the console implementation.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| default-input-only | FAIL | 1.0 ms |
| default-output-only | FAIL | 1.0 ms |

</details>

Failure `default-input-only`:

```text
tests/test_quiz_flow.py:179: in test_each_default_is_independent_of_the_other
    assert play_quiz(QUESTIONS[:1], **kwargs) == (0, 1)
quiz.py:96: in play_quiz
    answer = input_fn("Your answer: ")
E   TypeError: 'NoneType' object is not callable
```

Failure `default-output-only`:

```text
tests/test_quiz_flow.py:179: in test_each_default_is_independent_of_the_other
    assert play_quiz(QUESTIONS[:1], **kwargs) == (0, 1)
quiz.py:88: in play_quiz
    output_fn("Welcome to the quiz!")
E   TypeError: 'NoneType' object is not callable
```

## test_main_returns_zero_after_a_completed_quiz

**main() reports success when the quiz completes.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

play_quiz is replaced by a stub that returns normally.

Why this test exists and what it covers:

- Takes the no-exception path of the try block.

Expected result:

main() returns 0 and the quiz was started once.

Failure ``:

```text
tests/test_quiz_flow.py:199: in test_main_returns_zero_after_a_completed_quiz
    assert quiz.main() == 0
quiz.py:114: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_main_cancels_cleanly_when_input_ends_or_is_interrupted

**Closed stdin or Ctrl+C ends the game without a traceback.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The player presses Ctrl+D (EOFError) or Ctrl+C (KeyboardInterrupt) while a question is waiting.

Why this test exists and what it covers:

- Takes the except branch for both supported exception types.

Expected result:

main() prints 'Quiz cancelled.' and returns 1.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| EOFError | FAIL | 1.3 ms |
| KeyboardInterrupt | FAIL | 1.3 ms |

</details>

Failure `EOFError`:

```text
tests/test_quiz_flow.py:216: in test_main_cancels_cleanly_when_input_ends_or_is_interrupted
    assert quiz.main() == 1
quiz.py:114: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

Failure `KeyboardInterrupt`:

```text
tests/test_quiz_flow.py:216: in test_main_cancels_cleanly_when_input_ends_or_is_interrupted
    assert quiz.main() == 1
quiz.py:114: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_module_runs_as_a_script

**Running quiz.py as a script starts the game and exits with 0.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The file is executed like 'python quiz.py' with input patched.

Why this test exists and what it covers:

- Executes the __main__ guard and the SystemExit(main()) statement.

Expected result:

SystemExit with code 0 and the final score printed.

Failure ``:

```text
    runpy.run_path(str(script), run_name="__main__")
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:268: in run_path
    return _run_module_code(code, init_globals, run_name,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:97: in _run_module_code
    _run_code(code, mod_globals, init_globals,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:87: in _run_code
    exec(code, run_globals)
quiz.py:118: in <module>
    raise SystemExit(main())
quiz.py:114: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```
