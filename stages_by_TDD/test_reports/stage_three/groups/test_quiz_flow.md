# Test group: test_quiz_flow

Source: `stage_three/tests/test_quiz_flow.py`  
Run: 2026-11-27 00:00:19 CET (revision aa7ca48 (working tree has uncommitted changes))

Game flow: rounds, timing, replay prompt, pool updates, and entry point.

Unit under test: ``quiz.play_round``, ``quiz.play_game``, ``quiz.main`` and ``quiz.is_correct_answer``. The clock, the shuffle function, input, and output are all injected, so no test sleeps, depends on random order, or needs a terminal.

**Status: PASS** - 90 of 90 executions passed across 28 test cases. All test cases in this group were successful.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 90 | 0 | 0 | 0 | 90 |

`####################` 90/90 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_answer_checking_matches_only_the_correct_label](#test_answer_checking_matches_only_the_correct_label) | STATEMENT, BRANCH, EQUIVALENCE, MCDC | 16 | PASS |
| [test_answer_checking_normalises_case_and_whitespace](#test_answer_checking_normalises_case_and_whitespace) | EQUIVALENCE, BOUNDARY | 5 | PASS |
| [test_invalid_answers_are_incorrect](#test_invalid_answers_are_incorrect) | BRANCH, BOUNDARY, EQUIVALENCE | 16 | PASS |
| [test_round_presents_every_question_once_in_the_shuffled_order](#test_round_presents_every_question_once_in_the_shuffled_order) | STATEMENT, BRANCH, INTEGRATION | 1 | PASS |
| [test_timer_runs_from_display_to_submission](#test_timer_runs_from_display_to_submission) | INTEGRATION, BRANCH | 1 | PASS |
| [test_elapsed_time_is_recorded_for_every_kind_of_answer](#test_elapsed_time_is_recorded_for_every_kind_of_answer) | EQUIVALENCE, BOUNDARY | 5 | PASS |
| [test_round_summary_lines_show_counts_weighted_score_and_average_time](#test_round_summary_lines_show_counts_weighted_score_and_average_time) | STATEMENT, INTEGRATION | 1 | PASS |
| [test_later_round_weights_come_from_the_previous_round_only](#test_later_round_weights_come_from_the_previous_round_only) | MCDC, BOUNDARY, INTEGRATION | 1 | PASS |
| [test_previous_round_without_a_matching_question_keeps_base_weights](#test_previous_round_without_a_matching_question_keeps_base_weights) | BRANCH, EQUIVALENCE | 1 | PASS |
| [test_round_label_uses_the_given_round_number](#test_round_label_uses_the_given_round_number) | STATEMENT | 1 | PASS |
| [test_round_uses_real_clock_random_shuffle_and_console_by_default](#test_round_uses_real_clock_random_shuffle_and_console_by_default) | BRANCH, STATEMENT | 1 | PASS |
| [test_round_defaults_are_independent](#test_round_defaults_are_independent) | BRANCH, MCDC | 2 | PASS |
| [test_declining_replay_finishes_after_one_round](#test_declining_replay_finishes_after_one_round) | STATEMENT, BRANCH | 1 | PASS |
| [test_affirmative_replies_start_another_round](#test_affirmative_replies_start_another_round) | EQUIVALENCE, BRANCH | 6 | PASS |
| [test_negative_replies_end_the_game](#test_negative_replies_end_the_game) | EQUIVALENCE, BRANCH | 6 | PASS |
| [test_invalid_replay_answers_are_asked_again](#test_invalid_replay_answers_are_asked_again) | BRANCH, EQUIVALENCE | 12 | PASS |
| [test_fast_correct_questions_are_retired_but_five_always_remain](#test_fast_correct_questions_are_retired_but_five_always_remain) | BOUNDARY, INTEGRATION | 1 | PASS |
| [test_retired_questions_never_return_in_later_rounds](#test_retired_questions_never_return_in_later_rounds) | INTEGRATION, EQUIVALENCE | 1 | PASS |
| [test_five_question_pool_is_never_reduced](#test_five_question_pool_is_never_reduced) | BOUNDARY, BRANCH | 1 | PASS |
| [test_weights_depend_only_on_the_immediately_previous_round](#test_weights_depend_only_on_the_immediately_previous_round) | BOUNDARY, INTEGRATION | 1 | PASS |
| [test_game_needs_at_least_five_questions](#test_game_needs_at_least_five_questions) | BOUNDARY, BRANCH | 1 | PASS |
| [test_pool_falling_below_five_is_a_hard_error](#test_pool_falling_below_five_is_a_hard_error) | BRANCH, BOUNDARY | 1 | PASS |
| [test_game_uses_console_and_real_services_by_default](#test_game_uses_console_and_real_services_by_default) | BRANCH, STATEMENT | 1 | PASS |
| [test_game_defaults_are_independent](#test_game_defaults_are_independent) | BRANCH, MCDC | 2 | PASS |
| [test_main_plays_the_shared_question_file_from_any_directory](#test_main_plays_the_shared_question_file_from_any_directory) | STATEMENT, INTEGRATION | 1 | PASS |
| [test_main_reports_question_file_errors](#test_main_reports_question_file_errors) | BRANCH, STATEMENT | 1 | PASS |
| [test_main_cancels_cleanly_on_eof_or_interrupt](#test_main_cancels_cleanly_on_eof_or_interrupt) | BRANCH, EQUIVALENCE | 2 | PASS |
| [test_module_runs_as_a_script](#test_module_runs_as_a_script) | STATEMENT, INTEGRATION | 1 | PASS |

## test_answer_checking_matches_only_the_correct_label

**All 16 label/correct-label pairs are judged correctly.**

- Result: **PASS** (16 passed, 0 failed, 0 errors, 0 skipped of 16)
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
| A-A | PASS | 1.2 ms |
| A-B | PASS | 0.7 ms |
| A-C | PASS | 0.8 ms |
| A-D | PASS | 1.8 ms |
| B-A | PASS | 1.8 ms |
| B-B | PASS | 0.8 ms |
| B-C | PASS | 1.1 ms |
| B-D | PASS | 1.2 ms |
| C-A | PASS | 1.2 ms |
| C-B | PASS | 0.9 ms |
| C-C | PASS | 1.3 ms |
| C-D | PASS | 1.9 ms |
| D-A | PASS | 0.8 ms |
| D-B | PASS | 1.0 ms |
| D-C | PASS | 0.8 ms |
| D-D | PASS | 0.8 ms |

</details>

## test_answer_checking_normalises_case_and_whitespace

**Lowercase and padded labels are accepted.**

- Result: **PASS** (5 passed, 0 failed, 0 errors, 0 skipped of 5)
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
| ' b ' | PASS | 0.9 ms |
| 'b' | PASS | 1.1 ms |
| '\\tB\\n' | PASS | 2.1 ms |
| '  B' | PASS | 1.5 ms |
| 'B   ' | PASS | 1.1 ms |

</details>

## test_invalid_answers_are_incorrect

**Empty, out-of-range, and non-string answers are wrong.**

- Result: **PASS** (16 passed, 0 failed, 0 errors, 0 skipped of 16)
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
| str:'' | PASS | 1.3 ms |
| str:' ' | PASS | 0.6 ms |
| str:'X' | PASS | 0.6 ms |
| str:'AB' | PASS | 0.6 ms |
| str:'@' | PASS | 0.7 ms |
| str:'E' | PASS | 1.7 ms |
| str:'`' | PASS | 1.1 ms |
| str:'e' | PASS | 1.1 ms |
| NoneType | PASS | 1.2 ms |
| int | PASS | 1.0 ms |
| float | PASS | 0.7 ms |
| bool | PASS | 0.7 ms |
| list | PASS | 0.6 ms |
| dict | PASS | 0.7 ms |
| bytes | PASS | 1.7 ms |
| object | PASS | 1.5 ms |

</details>

## test_round_presents_every_question_once_in_the_shuffled_order

**A round asks each pool question once, in shuffled order.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, INTEGRATION

Test situation:

Five questions and a shuffle function that reverses the order.

Why this test exists and what it covers:

- Shows the round uses the injected shuffle and that all four options are displayed for every question.

Expected result:

Questions 4, 3, 2, 1, 0 are shown once each, in that order.

## test_timer_runs_from_display_to_submission

**Time is measured from showing the question until the answer.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, BRANCH

Test situation:

Output, clock, and input calls are written to one event log.

Why this test exists and what it covers:

- Per the brief the timer starts when the question and choices are displayed and ends when the player submits: choices printed, then clock (start), then input, then clock (end).

Expected result:

For every question the event order is D) line, clock, input, clock.

## test_elapsed_time_is_recorded_for_every_kind_of_answer

**Correct, wrong, empty, and invalid answers are all timed.**

- Result: **PASS** (5 passed, 0 failed, 0 errors, 0 skipped of 5)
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
| correct | PASS | 1.2 ms |
| wrong | PASS | 0.8 ms |
| empty | PASS | 1.1 ms |
| none | PASS | 1.2 ms |
| int | PASS | 1.9 ms |

</details>

## test_round_summary_lines_show_counts_weighted_score_and_average_time

**The round ends with the correct count, weighted score, and time.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

Five easy/medium/hard questions; 3 right, 2 wrong, times 1-5 s.

Why this test exists and what it covers:

- Round header, per-question feedback, and the three summary lines.

Expected result:

'Round 1', 'You answered 3 out of 5 questions correctly.', 'Weighted score: 4 out of 9 (44%).', 'Average response time: 3.00 seconds.'

## test_later_round_weights_come_from_the_previous_round_only

**Weights in round 2 depend on how round 1 went.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BOUNDARY, INTEGRATION

Test situation:

Round 1: question 0 missed, question 1 right but exactly 10 s, question 2 right at 9.99 s, others right and fast. Round 2 is all right.

Why this test exists and what it covers:

- Missed -> +1, 10.0 s -> +1, 9.99 s -> +0 (the slow-answer boundary), through the real round loop and the previous-round lookup.

Expected result:

Round-2 weights are 2, 2, 1, 1, 1 for five easy questions.

## test_previous_round_without_a_matching_question_keeps_base_weights

**A question absent from the previous round gets its base weight.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The previous round only contains questions 0 and 1 (both missed); the current round asks questions 0-4.

Why this test exists and what it covers:

- The previous-record lookup returns None for ids 2-4.

Expected result:

Weights 2, 2, 1, 1, 1.

## test_round_label_uses_the_given_round_number

**The round header shows the supplied round number.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT

Test situation:

A round played with round_number=3.

Why this test exists and what it covers:

- Display-only parameter; protects the header text.

Expected result:

'Round 3' header is printed.

## test_round_uses_real_clock_random_shuffle_and_console_by_default

**Default clock, shuffle, input, and output are the real ones.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

No injected functions; input() is patched to answer 'a'.

Why this test exists and what it covers:

- True branches of both 'is None' defaults and the default argument values time.monotonic and random.shuffle.

Expected result:

The round completes with five records of non-negative time and every question appears exactly once (order is not asserted).

## test_round_defaults_are_independent

**Injecting only input or only output keeps the other default.**

- Result: **PASS** (2 passed, 0 failed, 0 errors, 0 skipped of 2)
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
| input | PASS | 3.1 ms |
| output | PASS | 2.2 ms |

</details>

## test_declining_replay_finishes_after_one_round

**Answering 'n' after the first round ends the game.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

Five questions, one round, replay answer 'n'.

Why this test exists and what it covers:

- Takes the 'player declines' branch; the replay prompt is asked once.

Expected result:

One RoundResult is returned and the welcome text appears once.

## test_affirmative_replies_start_another_round

**y/yes in any case or spacing starts a new round.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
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
| 'y' | PASS | 1.2 ms |
| 'Y' | PASS | 1.2 ms |
| 'yes' | PASS | 1.9 ms |
| 'YES' | PASS | 1.8 ms |
| ' Yes ' | PASS | 2.0 ms |
| '\\ty\\n' | PASS | 1.7 ms |

</details>

## test_negative_replies_end_the_game

**n/no in any case or spacing ends the game.**

- Result: **PASS** (6 passed, 0 failed, 0 errors, 0 skipped of 6)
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
| 'n' | PASS | 1.0 ms |
| 'N' | PASS | 1.5 ms |
| 'no' | PASS | 1.5 ms |
| 'NO' | PASS | 1.1 ms |
| ' No ' | PASS | 2.1 ms |
| '\\tn\\n' | PASS | 1.6 ms |

</details>

## test_invalid_replay_answers_are_asked_again

**An unclear replay answer is rejected and the prompt repeats.**

- Result: **PASS** (12 passed, 0 failed, 0 errors, 0 skipped of 12)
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
| str:'' | PASS | 1.0 ms |
| str:' ' | PASS | 0.8 ms |
| str:'maybe' | PASS | 0.8 ms |
| str:'yy' | PASS | 1.0 ms |
| str:'ye' | PASS | 1.7 ms |
| str:'nn' | PASS | 1.1 ms |
| str:'y n' | PASS | 1.7 ms |
| str:'1' | PASS | 1.6 ms |
| NoneType | PASS | 1.2 ms |
| int | PASS | 0.8 ms |
| list | PASS | 0.9 ms |
| bytes | PASS | 1.7 ms |

</details>

## test_fast_correct_questions_are_retired_but_five_always_remain

**Retirement shrinks the pool to exactly five, never below.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION

Test situation:

Eight questions; all answered correctly, four fast (1 s) and four slow (9 s), so four questions are eligible but only three may leave.

Why this test exists and what it covers:

- Boundary of the five-question minimum within a real two-round game.
- Retired questions are the earliest eligible ones in pool order (ids 0-2).

Expected result:

Round 2 has exactly five questions (ids 3-7) and the retirement message reports 3 retired and 5 remaining.

## test_retired_questions_never_return_in_later_rounds

**A retired question stays out in all following rounds.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, EQUIVALENCE

Test situation:

Six questions; question 0 is fast and eligible in round 1; two more rounds follow.

Why this test exists and what it covers:

- Pool state is carried across rounds (6 -> 5 -> 5).

Expected result:

Round sizes 6, 5, 5 and question 0 absent from rounds 2 and 3.

## test_five_question_pool_is_never_reduced

**With exactly five questions nothing can be retired.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Five questions, mixed fast/slow correct answers, two rounds.

Why this test exists and what it covers:

- Boundary: pool size equals the minimum.

Expected result:

Both rounds contain five questions and 0 are retired.

## test_weights_depend_only_on_the_immediately_previous_round

**A penalty lasts one round; round 3 reverts if round 2 was good.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION

Test situation:

Question 0 is missed in round 1, answered fast and right in round 2, and asked again in round 3.

Why this test exists and what it covers:

- Verifies 'determine the weight from the immediately previous round': round 2 weight 2, round 3 weight back to 1.

Expected result:

Question 0 weights over the rounds are 1, 2, 1.

## test_game_needs_at_least_five_questions

**The game refuses to start with fewer than five questions.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Four questions (one below the boundary).

Why this test exists and what it covers:

- The pool factory enforces the minimum before any prompt is shown.

Expected result:

ValueError 'at least 5 questions' and no input requested.

## test_pool_falling_below_five_is_a_hard_error

**A defective pool update is caught before the next round.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, BOUNDARY

Test situation:

update_question_pool is replaced by a faulty stub returning four questions.

Why this test exists and what it covers:

- Defensive guard in play_game; unreachable with the real engine, so the engine function is patched to prove the guard works.

Expected result:

RuntimeError 'five-question minimum' instead of a short round.

## test_game_uses_console_and_real_services_by_default

**Without injected functions the game runs on the real console.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

input() is patched to answer 'a' to questions and 'n' to replay.

Why this test exists and what it covers:

- True branches of the defaults in play_game.

Expected result:

One round, welcome text printed on stdout.

## test_game_defaults_are_independent

**Injecting one of input/output keeps the other default.**

- Result: **PASS** (2 passed, 0 failed, 0 errors, 0 skipped of 2)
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
| input | PASS | 1.4 ms |
| output | PASS | 2.5 ms |

</details>

## test_main_plays_the_shared_question_file_from_any_directory

**main() loads quiz_questions.json independent of the cwd.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The working directory is a temporary folder; play_game is a stub.

Why this test exists and what it covers:

- Guards against a cwd-relative default file path.

Expected result:

Exit code 0 and at least five questions are passed on.

## test_main_reports_question_file_errors

**A bad question file stops startup with exit code 1.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

DEFAULT_QUESTION_FILE points to a missing file.

Why this test exists and what it covers:

- Takes the QuestionDataError branch of main().

Expected result:

Exit 1, error on stderr, no game started.

## test_main_cancels_cleanly_on_eof_or_interrupt

**Ctrl+D / Ctrl+C ends the game without a traceback.**

- Result: **PASS** (2 passed, 0 failed, 0 errors, 0 skipped of 2)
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
| EOFError | PASS | 9.0 ms |
| KeyboardInterrupt | PASS | 10.4 ms |

</details>

## test_module_runs_as_a_script

**Running quiz.py as a script plays and exits with code 0.**

- Result: **PASS** (1 passed, 0 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The file is run like 'python quiz.py'; input is patched.

Why this test exists and what it covers:

- Executes the __main__ guard and SystemExit(main()).

Expected result:

SystemExit code 0 and a weighted score printed.
