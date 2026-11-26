# Test group: test_quiz_flow

Source: `stage_three/tests/test_quiz_flow.py`  
Run: 2026-11-26 23:55:08 CET (revision 5230e82 (working tree has uncommitted changes))

Game flow: rounds, timing, replay prompt, pool updates, and entry point.

Unit under test: ``quiz.play_round``, ``quiz.play_game``, ``quiz.main`` and ``quiz.is_correct_answer``. The clock, the shuffle function, input, and output are all injected, so no test sleeps, depends on random order, or needs a terminal.

**Status: FAIL** - 0 of 90 executions passed across 28 test cases. Not successful: test_answer_checking_matches_only_the_correct_label, test_answer_checking_normalises_case_and_whitespace, test_invalid_answers_are_incorrect, test_round_presents_every_question_once_in_the_shuffled_order, test_timer_runs_from_display_to_submission, test_elapsed_time_is_recorded_for_every_kind_of_answer, test_round_summary_lines_show_counts_weighted_score_and_average_time, test_later_round_weights_come_from_the_previous_round_only, test_previous_round_without_a_matching_question_keeps_base_weights, test_round_label_uses_the_given_round_number, test_round_uses_real_clock_random_shuffle_and_console_by_default, test_round_defaults_are_independent, test_declining_replay_finishes_after_one_round, test_affirmative_replies_start_another_round, test_negative_replies_end_the_game, test_invalid_replay_answers_are_asked_again, test_fast_correct_questions_are_retired_but_five_always_remain, test_retired_questions_never_return_in_later_rounds, test_five_question_pool_is_never_reduced, test_weights_depend_only_on_the_immediately_previous_round, test_game_needs_at_least_five_questions, test_pool_falling_below_five_is_a_hard_error, test_game_uses_console_and_real_services_by_default, test_game_defaults_are_independent, test_main_plays_the_shared_question_file_from_any_directory, test_main_reports_question_file_errors, test_main_cancels_cleanly_on_eof_or_interrupt, test_module_runs_as_a_script.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 90 | 0 | 0 | 90 |

`....................` 0/90 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_answer_checking_matches_only_the_correct_label](#test_answer_checking_matches_only_the_correct_label) | STATEMENT, BRANCH, EQUIVALENCE, MCDC | 16 | FAIL |
| [test_answer_checking_normalises_case_and_whitespace](#test_answer_checking_normalises_case_and_whitespace) | EQUIVALENCE, BOUNDARY | 5 | FAIL |
| [test_invalid_answers_are_incorrect](#test_invalid_answers_are_incorrect) | BRANCH, BOUNDARY, EQUIVALENCE | 16 | FAIL |
| [test_round_presents_every_question_once_in_the_shuffled_order](#test_round_presents_every_question_once_in_the_shuffled_order) | STATEMENT, BRANCH, INTEGRATION | 1 | FAIL |
| [test_timer_runs_from_display_to_submission](#test_timer_runs_from_display_to_submission) | INTEGRATION, BRANCH | 1 | FAIL |
| [test_elapsed_time_is_recorded_for_every_kind_of_answer](#test_elapsed_time_is_recorded_for_every_kind_of_answer) | EQUIVALENCE, BOUNDARY | 5 | FAIL |
| [test_round_summary_lines_show_counts_weighted_score_and_average_time](#test_round_summary_lines_show_counts_weighted_score_and_average_time) | STATEMENT, INTEGRATION | 1 | FAIL |
| [test_later_round_weights_come_from_the_previous_round_only](#test_later_round_weights_come_from_the_previous_round_only) | MCDC, BOUNDARY, INTEGRATION | 1 | FAIL |
| [test_previous_round_without_a_matching_question_keeps_base_weights](#test_previous_round_without_a_matching_question_keeps_base_weights) | BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_round_label_uses_the_given_round_number](#test_round_label_uses_the_given_round_number) | STATEMENT | 1 | FAIL |
| [test_round_uses_real_clock_random_shuffle_and_console_by_default](#test_round_uses_real_clock_random_shuffle_and_console_by_default) | BRANCH, STATEMENT | 1 | FAIL |
| [test_round_defaults_are_independent](#test_round_defaults_are_independent) | BRANCH, MCDC | 2 | FAIL |
| [test_declining_replay_finishes_after_one_round](#test_declining_replay_finishes_after_one_round) | STATEMENT, BRANCH | 1 | FAIL |
| [test_affirmative_replies_start_another_round](#test_affirmative_replies_start_another_round) | EQUIVALENCE, BRANCH | 6 | FAIL |
| [test_negative_replies_end_the_game](#test_negative_replies_end_the_game) | EQUIVALENCE, BRANCH | 6 | FAIL |
| [test_invalid_replay_answers_are_asked_again](#test_invalid_replay_answers_are_asked_again) | BRANCH, EQUIVALENCE | 12 | FAIL |
| [test_fast_correct_questions_are_retired_but_five_always_remain](#test_fast_correct_questions_are_retired_but_five_always_remain) | BOUNDARY, INTEGRATION | 1 | FAIL |
| [test_retired_questions_never_return_in_later_rounds](#test_retired_questions_never_return_in_later_rounds) | INTEGRATION, EQUIVALENCE | 1 | FAIL |
| [test_five_question_pool_is_never_reduced](#test_five_question_pool_is_never_reduced) | BOUNDARY, BRANCH | 1 | FAIL |
| [test_weights_depend_only_on_the_immediately_previous_round](#test_weights_depend_only_on_the_immediately_previous_round) | BOUNDARY, INTEGRATION | 1 | FAIL |
| [test_game_needs_at_least_five_questions](#test_game_needs_at_least_five_questions) | BOUNDARY, BRANCH | 1 | FAIL |
| [test_pool_falling_below_five_is_a_hard_error](#test_pool_falling_below_five_is_a_hard_error) | BRANCH, BOUNDARY | 1 | FAIL |
| [test_game_uses_console_and_real_services_by_default](#test_game_uses_console_and_real_services_by_default) | BRANCH, STATEMENT | 1 | FAIL |
| [test_game_defaults_are_independent](#test_game_defaults_are_independent) | BRANCH, MCDC | 2 | FAIL |
| [test_main_plays_the_shared_question_file_from_any_directory](#test_main_plays_the_shared_question_file_from_any_directory) | STATEMENT, INTEGRATION | 1 | FAIL |
| [test_main_reports_question_file_errors](#test_main_reports_question_file_errors) | BRANCH, STATEMENT | 1 | FAIL |
| [test_main_cancels_cleanly_on_eof_or_interrupt](#test_main_cancels_cleanly_on_eof_or_interrupt) | BRANCH, EQUIVALENCE | 2 | FAIL |
| [test_module_runs_as_a_script](#test_module_runs_as_a_script) | STATEMENT, INTEGRATION | 1 | FAIL |

## test_answer_checking_matches_only_the_correct_label

**All 16 label/correct-label pairs are judged correctly.**

- Result: **FAIL** (0 passed, 16 failed, 0 errors, 0 skipped of 16)
- Coverage type: STATEMENT, BRANCH, EQUIVALENCE, MCDC

Test situation:

Every label typed against every correct label.

Why this test exists and what it covers:

- Single-condition decision: the equal / different cases are its independence pair.

Expected result:

Correct exactly when the labels are identical.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| A-A | FAIL | 0.8 ms |
| A-B | FAIL | 0.7 ms |
| A-C | FAIL | 0.7 ms |
| A-D | FAIL | 0.7 ms |
| B-A | FAIL | 0.9 ms |
| B-B | FAIL | 0.8 ms |
| B-C | FAIL | 0.9 ms |
| B-D | FAIL | 0.7 ms |
| C-A | FAIL | 0.9 ms |
| C-B | FAIL | 0.8 ms |
| C-C | FAIL | 0.8 ms |
| C-D | FAIL | 0.8 ms |
| D-A | FAIL | 0.8 ms |
| D-B | FAIL | 0.9 ms |
| D-C | FAIL | 0.8 ms |
| D-D | FAIL | 0.8 ms |

</details>

Failure `A-A`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-B`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-C`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `A-D`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-A`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-B`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-C`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `B-D`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-A`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-B`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-C`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `C-D`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-A`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-B`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-C`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `D-D`:

```text
tests/test_quiz_flow.py:91: in test_answer_checking_matches_only_the_correct_label
    assert is_correct_answer(answer, correct_answer) is (answer == correct_answer)
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_answer_checking_normalises_case_and_whitespace

**Lowercase and padded labels are accepted.**

- Result: **FAIL** (0 passed, 5 failed, 0 errors, 0 skipped of 5)
- Coverage type: EQUIVALENCE, BOUNDARY

Test situation:

'b', ' b ', tab/newline padded, one-sided padded.

Why this test exists and what it covers:

- Boundary: no, one-sided, and two-sided padding.

Expected result:

Judged correct for correct label B.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| ' b ' | FAIL | 0.8 ms |
| 'b' | FAIL | 0.7 ms |
| '\\tB\\n' | FAIL | 0.7 ms |
| '  B' | FAIL | 0.7 ms |
| 'B   ' | FAIL | 0.8 ms |

</details>

Failure `' b '`:

```text
tests/test_quiz_flow.py:104: in test_answer_checking_normalises_case_and_whitespace
    assert is_correct_answer(answer, "B") is True
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'b'`:

```text
tests/test_quiz_flow.py:104: in test_answer_checking_normalises_case_and_whitespace
    assert is_correct_answer(answer, "B") is True
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'\\tB\\n'`:

```text
tests/test_quiz_flow.py:104: in test_answer_checking_normalises_case_and_whitespace
    assert is_correct_answer(answer, "B") is True
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'  B'`:

```text
tests/test_quiz_flow.py:104: in test_answer_checking_normalises_case_and_whitespace
    assert is_correct_answer(answer, "B") is True
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `'B   '`:

```text
tests/test_quiz_flow.py:104: in test_answer_checking_normalises_case_and_whitespace
    assert is_correct_answer(answer, "B") is True
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_invalid_answers_are_incorrect

**Empty, out-of-range, and non-string answers are wrong.**

- Result: **FAIL** (0 passed, 16 failed, 0 errors, 0 skipped of 16)
- Coverage type: BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

Text next to the A-D range and values of other types.

Why this test exists and what it covers:

- True branch of the isinstance guard; boundary characters '@', 'E', '`', 'e' just outside the label range.

Expected result:

False, with no exception.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| str:'' | FAIL | 0.7 ms |
| str:' ' | FAIL | 0.8 ms |
| str:'X' | FAIL | 1.0 ms |
| str:'AB' | FAIL | 0.7 ms |
| str:'@' | FAIL | 0.7 ms |
| str:'E' | FAIL | 0.7 ms |
| str:'`' | FAIL | 0.7 ms |
| str:'e' | FAIL | 0.7 ms |
| NoneType | FAIL | 0.7 ms |
| int | FAIL | 0.7 ms |
| float | FAIL | 0.7 ms |
| bool | FAIL | 0.8 ms |
| list | FAIL | 0.7 ms |
| dict | FAIL | 0.7 ms |
| bytes | FAIL | 0.8 ms |
| object | FAIL | 0.8 ms |

</details>

Failure `str:''`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:' '`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'X'`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'AB'`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'@'`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'E'`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'`'`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `str:'e'`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `NoneType`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `int`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `float`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `bool`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `list`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `dict`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `bytes`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

Failure `object`:

```text
tests/test_quiz_flow.py:122: in test_invalid_answers_are_incorrect
    assert is_correct_answer(answer, "B") is False
quiz.py:30: in is_correct_answer
    raise NotImplementedError("is_correct_answer is not implemented yet.")
E   NotImplementedError: is_correct_answer is not implemented yet.
```

## test_round_presents_every_question_once_in_the_shuffled_order

**A round asks each pool question once, in shuffled order.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, INTEGRATION

Test situation:

Five questions and a shuffle function that reverses the order.

Why this test exists and what it covers:

- Shows the round uses the injected shuffle and that all four options are displayed for every question.

Expected result:

Questions 4, 3, 2, 1, 0 are shown once each, in that order.

Failure ``:

```text
tests/test_quiz_flow.py:138: in test_round_presents_every_question_once_in_the_shuffled_order
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_timer_runs_from_display_to_submission

**Time is measured from showing the question until the answer.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, BRANCH

Test situation:

Output, clock, and input calls are written to one event log.

Why this test exists and what it covers:

- Per the brief the timer starts when the question and choices are displayed and ends when the player submits: choices printed, then clock (start), then input, then clock (end).

Expected result:

For every question the event order is D) line, clock, input, clock.

Failure ``:

```text
tests/test_quiz_flow.py:161: in test_timer_runs_from_display_to_submission
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_elapsed_time_is_recorded_for_every_kind_of_answer

**Correct, wrong, empty, and invalid answers are all timed.**

- Result: **FAIL** (0 passed, 5 failed, 0 errors, 0 skipped of 5)
- Coverage type: EQUIVALENCE, BOUNDARY

Test situation:

A five-question round where the first answer is of each kind.

Why this test exists and what it covers:

- The brief requires timing incorrect and invalid selections as well.
- Boundary: an answer taking 0 s is recorded as exactly 0.0.

Expected result:

Elapsed times 0.0, 2.5, 2.5, 2.5, 2.5 and the right correctness.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| correct | FAIL | 0.7 ms |
| wrong | FAIL | 0.7 ms |
| empty | FAIL | 0.7 ms |
| none | FAIL | 0.7 ms |
| int | FAIL | 0.8 ms |

</details>

Failure `correct`:

```text
tests/test_quiz_flow.py:190: in test_elapsed_time_is_recorded_for_every_kind_of_answer
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `wrong`:

```text
tests/test_quiz_flow.py:190: in test_elapsed_time_is_recorded_for_every_kind_of_answer
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `empty`:

```text
tests/test_quiz_flow.py:190: in test_elapsed_time_is_recorded_for_every_kind_of_answer
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `none`:

```text
tests/test_quiz_flow.py:190: in test_elapsed_time_is_recorded_for_every_kind_of_answer
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `int`:

```text
tests/test_quiz_flow.py:190: in test_elapsed_time_is_recorded_for_every_kind_of_answer
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_summary_lines_show_counts_weighted_score_and_average_time

**The round ends with the correct count, weighted score, and time.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Five easy/medium/hard questions; 3 right, 2 wrong, times 1-5 s.

Why this test exists and what it covers:

- Round header, per-question feedback, and the three summary lines.

Expected result:

'Round 1', 'You answered 3 out of 5 questions correctly.', 'Weighted score: 4 out of 9 (44%).', 'Average response time: 3.00 seconds.'

Failure ``:

```text
tests/test_quiz_flow.py:211: in test_round_summary_lines_show_counts_weighted_score_and_average_time
    pool = create_question_pool(questions)
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_later_round_weights_come_from_the_previous_round_only

**Weights in round 2 depend on how round 1 went.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BOUNDARY, INTEGRATION

Test situation:

Round 1: question 0 missed, question 1 right but exactly 10 s, question 2 right at 9.99 s, others right and fast. Round 2 is all right.

Why this test exists and what it covers:

- Missed -> +1, 10.0 s -> +1, 9.99 s -> +0 (the slow-answer boundary), through the real round loop and the previous-round lookup.

Expected result:

Round-2 weights are 2, 2, 1, 1, 1 for five easy questions.

Failure ``:

```text
tests/test_quiz_flow.py:238: in test_later_round_weights_come_from_the_previous_round_only
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_previous_round_without_a_matching_question_keeps_base_weights

**A question absent from the previous round gets its base weight.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The previous round only contains questions 0 and 1 (both missed); the current round asks questions 0-4.

Why this test exists and what it covers:

- The previous-record lookup returns None for ids 2-4.

Expected result:

Weights 2, 2, 1, 1, 1.

Failure ``:

```text
tests/test_quiz_flow.py:260: in test_previous_round_without_a_matching_question_keeps_base_weights
    pool = create_question_pool(make_questions(5))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_label_uses_the_given_round_number

**The round header shows the supplied round number.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT

Test situation:

A round played with round_number=3.

Why this test exists and what it covers:

- Display-only parameter; protects the header text.

Expected result:

'Round 3' header is printed.

Failure ``:

```text
tests/test_quiz_flow.py:281: in test_round_label_uses_the_given_round_number
    play_round(create_question_pool(make_questions(5)), None, lambda _p: "A", output.append,
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_uses_real_clock_random_shuffle_and_console_by_default

**Default clock, shuffle, input, and output are the real ones.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

No injected functions; input() is patched to answer 'a'.

Why this test exists and what it covers:

- True branches of both 'is None' defaults and the default argument values time.monotonic and random.shuffle.

Expected result:

The round completes with five records of non-negative time and every question appears exactly once (order is not asserted).

Failure ``:

```text
tests/test_quiz_flow.py:300: in test_round_uses_real_clock_random_shuffle_and_console_by_default
    result = play_round(create_question_pool(make_questions(5)))
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_defaults_are_independent

**Injecting only input or only output keeps the other default.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BRANCH, MCDC

Test situation:

Either input_fn or output_fn is given, not both.

Why this test exists and what it covers:

- Two separate single-condition decisions each flipped while the other is fixed (independence pairs).

Expected result:

The injected function is used, the other falls back to console.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| input | FAIL | 1.4 ms |
| output | FAIL | 1.5 ms |

</details>

Failure `input`:

```text
tests/test_quiz_flow.py:322: in test_round_defaults_are_independent
    play_round(create_question_pool(make_questions(5)), None, clock=FakeClock([1] * 5),
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

Failure `output`:

```text
tests/test_quiz_flow.py:322: in test_round_defaults_are_independent
    play_round(create_question_pool(make_questions(5)), None, clock=FakeClock([1] * 5),
round_engine.py:52: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_declining_replay_finishes_after_one_round

**Answering 'n' after the first round ends the game.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

Five questions, one round, replay answer 'n'.

Why this test exists and what it covers:

- Takes the 'player declines' branch; the replay prompt is asked once.

Expected result:

One RoundResult is returned and the welcome text appears once.

Failure ``:

```text
tests/test_quiz_flow.py:347: in test_declining_replay_finishes_after_one_round
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_affirmative_replies_start_another_round

**y/yes in any case or spacing starts a new round.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
- Coverage type: EQUIVALENCE, BRANCH

Test situation:

The player answers the replay prompt affirmatively, then quits.

Why this test exists and what it covers:

- Equivalence class of affirmative inputs (case and whitespace variants).

Expected result:

Two rounds are played.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 'y' | FAIL | 0.7 ms |
| 'Y' | FAIL | 0.8 ms |
| 'yes' | FAIL | 0.8 ms |
| 'YES' | FAIL | 0.7 ms |
| ' Yes ' | FAIL | 0.7 ms |
| '\\ty\\n' | FAIL | 0.7 ms |

</details>

Failure `'y'`:

```text
tests/test_quiz_flow.py:366: in test_affirmative_replies_start_another_round
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 10), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'Y'`:

```text
tests/test_quiz_flow.py:366: in test_affirmative_replies_start_another_round
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 10), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'yes'`:

```text
tests/test_quiz_flow.py:366: in test_affirmative_replies_start_another_round
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 10), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'YES'`:

```text
tests/test_quiz_flow.py:366: in test_affirmative_replies_start_another_round
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 10), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `' Yes '`:

```text
tests/test_quiz_flow.py:366: in test_affirmative_replies_start_another_round
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 10), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'\\ty\\n'`:

```text
tests/test_quiz_flow.py:366: in test_affirmative_replies_start_another_round
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 10), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_negative_replies_end_the_game

**n/no in any case or spacing ends the game.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
- Coverage type: EQUIVALENCE, BRANCH

Test situation:

The player answers the replay prompt negatively.

Why this test exists and what it covers:

- Equivalence class of negative inputs (case and whitespace variants).

Expected result:

Exactly one round is played.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 'n' | FAIL | 0.7 ms |
| 'N' | FAIL | 0.7 ms |
| 'no' | FAIL | 0.9 ms |
| 'NO' | FAIL | 0.7 ms |
| ' No ' | FAIL | 1.1 ms |
| '\\tn\\n' | FAIL | 1.0 ms |

</details>

Failure `'n'`:

```text
tests/test_quiz_flow.py:383: in test_negative_replies_end_the_game
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'N'`:

```text
tests/test_quiz_flow.py:383: in test_negative_replies_end_the_game
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'no'`:

```text
tests/test_quiz_flow.py:383: in test_negative_replies_end_the_game
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'NO'`:

```text
tests/test_quiz_flow.py:383: in test_negative_replies_end_the_game
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `' No '`:

```text
tests/test_quiz_flow.py:383: in test_negative_replies_end_the_game
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `'\\tn\\n'`:

```text
tests/test_quiz_flow.py:383: in test_negative_replies_end_the_game
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_invalid_replay_answers_are_asked_again

**An unclear replay answer is rejected and the prompt repeats.**

- Result: **FAIL** (0 passed, 12 failed, 0 errors, 0 skipped of 12)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The first replay answer is empty, partial, ambiguous, or of a non-string type; the second is 'n'.

Why this test exists and what it covers:

- Covers the fall-through of both accept lists and the non-string branch.
- The prompt (unlike a question) is asked again until it is understood.

Expected result:

'Please answer yes or no.' is shown once; the prompt is asked twice; one round is returned.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| str:'' | FAIL | 0.7 ms |
| str:' ' | FAIL | 0.7 ms |
| str:'maybe' | FAIL | 0.8 ms |
| str:'yy' | FAIL | 0.7 ms |
| str:'ye' | FAIL | 0.7 ms |
| str:'nn' | FAIL | 0.7 ms |
| str:'y n' | FAIL | 0.7 ms |
| str:'1' | FAIL | 0.9 ms |
| NoneType | FAIL | 0.7 ms |
| int | FAIL | 0.7 ms |
| list | FAIL | 0.7 ms |
| bytes | FAIL | 0.7 ms |

</details>

Failure `str:''`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `str:' '`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `str:'maybe'`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `str:'yy'`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `str:'ye'`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `str:'nn'`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `str:'y n'`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `str:'1'`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `NoneType`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `int`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `list`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `bytes`:

```text
tests/test_quiz_flow.py:408: in test_invalid_replay_answers_are_asked_again
    results = play_game(make_questions(5), script, output.append, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_fast_correct_questions_are_retired_but_five_always_remain

**Retirement shrinks the pool to exactly five, never below.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION

Test situation:

Eight questions; all answered correctly, four fast (1 s) and four slow (9 s), so four questions are eligible but only three may leave.

Why this test exists and what it covers:

- Boundary of the five-question minimum within a real two-round game.
- Retired questions are the earliest eligible ones in pool order (ids 0-2).

Expected result:

Round 2 has exactly five questions (ids 3-7) and the retirement message reports 3 retired and 5 remaining.

Failure ``:

```text
tests/test_quiz_flow.py:431: in test_fast_correct_questions_are_retired_but_five_always_remain
    results = play_game(make_questions(8), script, output.append, clock, no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_retired_questions_never_return_in_later_rounds

**A retired question stays out in all following rounds.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, EQUIVALENCE

Test situation:

Six questions; question 0 is fast and eligible in round 1; two more rounds follow.

Why this test exists and what it covers:

- Pool state is carried across rounds (6 -> 5 -> 5).

Expected result:

Round sizes 6, 5, 5 and question 0 absent from rounds 2 and 3.

Failure ``:

```text
tests/test_quiz_flow.py:451: in test_retired_questions_never_return_in_later_rounds
    results = play_game(make_questions(6), script, lambda _t: None, clock, no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_five_question_pool_is_never_reduced

**With exactly five questions nothing can be retired.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Five questions, mixed fast/slow correct answers, two rounds.

Why this test exists and what it covers:

- Boundary: pool size equals the minimum.

Expected result:

Both rounds contain five questions and 0 are retired.

Failure ``:

```text
tests/test_quiz_flow.py:469: in test_five_question_pool_is_never_reduced
    results = play_game(make_questions(5), script, output.append,
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_weights_depend_only_on_the_immediately_previous_round

**A penalty lasts one round; round 3 reverts if round 2 was good.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION

Test situation:

Question 0 is missed in round 1, answered fast and right in round 2, and asked again in round 3.

Why this test exists and what it covers:

- Verifies 'determine the weight from the immediately previous round': round 2 weight 2, round 3 weight back to 1.

Expected result:

Question 0 weights over the rounds are 1, 2, 1.

Failure ``:

```text
tests/test_quiz_flow.py:489: in test_weights_depend_only_on_the_immediately_previous_round
    results = play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 15), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_game_needs_at_least_five_questions

**The game refuses to start with fewer than five questions.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Four questions (one below the boundary).

Why this test exists and what it covers:

- The pool factory enforces the minimum before any prompt is shown.

Expected result:

ValueError 'at least 5 questions' and no input requested.

Failure ``:

```text
tests/test_quiz_flow.py:510: in test_game_needs_at_least_five_questions
    play_game(make_questions(4), input_fn, lambda _t: None)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_pool_falling_below_five_is_a_hard_error

**A defective pool update is caught before the next round.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, BOUNDARY

Test situation:

update_question_pool is replaced by a faulty stub returning four questions.

Why this test exists and what it covers:

- Defensive guard in play_game; unreachable with the real engine, so the engine function is patched to prove the guard works.

Expected result:

RuntimeError 'five-question minimum' instead of a short round.

Failure ``:

```text
tests/test_quiz_flow.py:530: in test_pool_falling_below_five_is_a_hard_error
    play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
During handling of the above exception, another exception occurred:
tests/test_quiz_flow.py:530: in test_pool_falling_below_five_is_a_hard_error
    play_game(make_questions(5), script, lambda _t: None, FakeClock([1] * 5), no_shuffle)
E   AssertionError: Regex pattern did not match.
E    Regex: 'five-question minimum'
E    Input: 'play_game is not implemented yet.'
```

## test_game_uses_console_and_real_services_by_default

**Without injected functions the game runs on the real console.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

input() is patched to answer 'a' to questions and 'n' to replay.

Why this test exists and what it covers:

- True branches of the defaults in play_game.

Expected result:

One round, welcome text printed on stdout.

Failure ``:

```text
tests/test_quiz_flow.py:544: in test_game_uses_console_and_real_services_by_default
    results = play_game(make_questions(5))
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_game_defaults_are_independent

**Injecting one of input/output keeps the other default.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BRANCH, MCDC

Test situation:

Only input_fn or only output_fn is given to play_game.

Why this test exists and what it covers:

- Two single-condition decisions, each flipped while the other is fixed.

Expected result:

The injected function is used, the other uses the console.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| input | FAIL | 1.3 ms |
| output | FAIL | 1.3 ms |

</details>

Failure `input`:

```text
tests/test_quiz_flow.py:566: in test_game_defaults_are_independent
    play_game(make_questions(5), clock=FakeClock([1] * 5), shuffle_fn=no_shuffle, **kwargs)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

Failure `output`:

```text
tests/test_quiz_flow.py:566: in test_game_defaults_are_independent
    play_game(make_questions(5), clock=FakeClock([1] * 5), shuffle_fn=no_shuffle, **kwargs)
quiz.py:61: in play_game
    raise NotImplementedError("play_game is not implemented yet.")
E   NotImplementedError: play_game is not implemented yet.
```

## test_main_plays_the_shared_question_file_from_any_directory

**main() loads quiz_questions.json independent of the cwd.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The working directory is a temporary folder; play_game is a stub.

Why this test exists and what it covers:

- Guards against a cwd-relative default file path.

Expected result:

Exit code 0 and at least five questions are passed on.

Failure ``:

```text
/Users/sipkab/Development/OE/Teszteles_lab/sdat_lab/stages_by_TDD/stage_three/tests/test_quiz_flow.py:591: in test_main_plays_the_shared_question_file_from_any_directory
    assert quiz.main() == 0
/Users/sipkab/Development/OE/Teszteles_lab/sdat_lab/stages_by_TDD/stage_three/quiz.py:66: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_main_reports_question_file_errors

**A bad question file stops startup with exit code 1.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

DEFAULT_QUESTION_FILE points to a missing file.

Why this test exists and what it covers:

- Takes the QuestionDataError branch of main().

Expected result:

Exit 1, error on stderr, no game started.

Failure ``:

```text
tests/test_quiz_flow.py:608: in test_main_reports_question_file_errors
    assert quiz.main() == 1
quiz.py:66: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_main_cancels_cleanly_on_eof_or_interrupt

**Ctrl+D / Ctrl+C ends the game without a traceback.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

play_game raises EOFError or KeyboardInterrupt.

Why this test exists and what it covers:

- Takes the except branch for both exception types.

Expected result:

'Quiz cancelled.' and exit code 1.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| EOFError | FAIL | 1.3 ms |
| KeyboardInterrupt | FAIL | 1.5 ms |

</details>

Failure `EOFError`:

```text
tests/test_quiz_flow.py:625: in test_main_cancels_cleanly_on_eof_or_interrupt
    assert quiz.main() == 1
quiz.py:66: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

Failure `KeyboardInterrupt`:

```text
tests/test_quiz_flow.py:625: in test_main_cancels_cleanly_on_eof_or_interrupt
    assert quiz.main() == 1
quiz.py:66: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_module_runs_as_a_script

**Running quiz.py as a script plays and exits with code 0.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The file is run like 'python quiz.py'; input is patched.

Why this test exists and what it covers:

- Executes the __main__ guard and SystemExit(main()).

Expected result:

SystemExit code 0 and a weighted score printed.

Failure ``:

```text
    runpy.run_path(str(Path(quiz.__file__)), run_name="__main__")
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:268: in run_path
    return _run_module_code(code, init_globals, run_name,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:97: in _run_module_code
    _run_code(code, mod_globals, init_globals,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:87: in _run_code
    exec(code, run_globals)
quiz.py:70: in <module>
    raise SystemExit(main())
quiz.py:66: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```
