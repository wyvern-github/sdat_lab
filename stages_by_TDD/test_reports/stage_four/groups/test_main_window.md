# Test group: test_main_window

Source: `stage_four/tests/test_main_window.py`  
Run: 2026-11-27 00:01:16 CET (revision a414cd1 (working tree has uncommitted changes))

Main window: end-to-end quiz interaction on Qt's offscreen platform.

Unit under test: ``main_window.MainWindow`` (with the pure engine and the statistics dashboard behind it) and the ``main`` entry point. Real mouse and keyboard events are sent with ``QTest``; time is a fake clock and the question selection is deterministic. The tests assert visible state (texts, colours, visibility, geometry) instead of screenshots, so they are stable on any machine.

**Status: FAIL** - 0 of 30 executions passed across 28 test cases. Not successful: test_welcome_page_explains_topics_scoring_and_shortcuts, test_start_button_opens_the_first_question, test_question_text_is_centred_and_choices_are_wide_enough, test_click_submits_at_once_and_only_the_clicked_answer_changes, test_correct_answer_feedback_shows_points_and_time, test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus, test_slow_answer_note_starts_exactly_at_ten_seconds, test_timer_label_counts_up_and_turns_amber_at_ten_seconds, test_retry_bonus_chip_appears_in_the_next_round, test_letter_keys_answer_and_enter_or_n_advance, test_keys_do_nothing_on_the_welcome_page_except_enter_starts, test_next_key_is_ignored_on_the_statistics_page, test_long_question_shrinks_its_font_without_moving_the_choices, test_extremely_long_question_falls_back_to_the_smallest_font, test_short_question_keeps_the_base_font_and_empty_text_is_ignored, test_resizing_refits_the_question_only_when_there_is_text, test_two_rounds_reach_the_statistics_page_and_replay, test_statistics_controls_stay_visible_at_the_minimum_window_size, test_insight_text_names_best_and_worst_topics_and_the_change, test_insight_text_for_equal_topics_and_for_a_decline, test_this_round_score_is_shown_on_the_statistics_page, test_quit_button_closes_the_window_and_stops_the_timer, test_actions_before_the_game_started_raise_clear_errors, test_submitting_after_the_round_is_complete_is_rejected, test_default_sampling_shuffling_and_clock_are_the_real_ones, test_startup_error_is_reported_without_starting_the_quiz, test_main_shows_the_window_and_returns_the_event_loop_result, test_main_module_runs_as_a_script.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | 26 | 0 | 30 |

`....................` 0/30 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_welcome_page_explains_topics_scoring_and_shortcuts](#test_welcome_page_explains_topics_scoring_and_shortcuts) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_start_button_opens_the_first_question](#test_start_button_opens_the_first_question) | STATEMENT, INTEGRATION | 1 | ERROR |
| [test_question_text_is_centred_and_choices_are_wide_enough](#test_question_text_is_centred_and_choices_are_wide_enough) | EQUIVALENCE | 1 | ERROR |
| [test_click_submits_at_once_and_only_the_clicked_answer_changes](#test_click_submits_at_once_and_only_the_clicked_answer_changes) | INTEGRATION, BRANCH | 1 | ERROR |
| [test_correct_answer_feedback_shows_points_and_time](#test_correct_answer_feedback_shows_points_and_time) | BRANCH, EQUIVALENCE | 1 | ERROR |
| [test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus](#test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus) | BRANCH, EQUIVALENCE | 1 | ERROR |
| [test_slow_answer_note_starts_exactly_at_ten_seconds](#test_slow_answer_note_starts_exactly_at_ten_seconds) | BOUNDARY, BRANCH | 3 | ERROR |
| [test_timer_label_counts_up_and_turns_amber_at_ten_seconds](#test_timer_label_counts_up_and_turns_amber_at_ten_seconds) | BOUNDARY, BRANCH | 1 | ERROR |
| [test_retry_bonus_chip_appears_in_the_next_round](#test_retry_bonus_chip_appears_in_the_next_round) | INTEGRATION, BRANCH | 1 | ERROR |
| [test_letter_keys_answer_and_enter_or_n_advance](#test_letter_keys_answer_and_enter_or_n_advance) | MCDC, BRANCH, INTEGRATION | 1 | ERROR |
| [test_keys_do_nothing_on_the_welcome_page_except_enter_starts](#test_keys_do_nothing_on_the_welcome_page_except_enter_starts) | MCDC, BRANCH | 1 | ERROR |
| [test_next_key_is_ignored_on_the_statistics_page](#test_next_key_is_ignored_on_the_statistics_page) | MCDC, BRANCH | 1 | ERROR |
| [test_long_question_shrinks_its_font_without_moving_the_choices](#test_long_question_shrinks_its_font_without_moving_the_choices) | BRANCH, BOUNDARY | 1 | ERROR |
| [test_extremely_long_question_falls_back_to_the_smallest_font](#test_extremely_long_question_falls_back_to_the_smallest_font) | BOUNDARY, BRANCH | 1 | ERROR |
| [test_short_question_keeps_the_base_font_and_empty_text_is_ignored](#test_short_question_keeps_the_base_font_and_empty_text_is_ignored) | BOUNDARY, BRANCH | 1 | ERROR |
| [test_resizing_refits_the_question_only_when_there_is_text](#test_resizing_refits_the_question_only_when_there_is_text) | BRANCH | 1 | ERROR |
| [test_two_rounds_reach_the_statistics_page_and_replay](#test_two_rounds_reach_the_statistics_page_and_replay) | INTEGRATION, BRANCH | 1 | ERROR |
| [test_statistics_controls_stay_visible_at_the_minimum_window_size](#test_statistics_controls_stay_visible_at_the_minimum_window_size) | BOUNDARY, INTEGRATION | 1 | ERROR |
| [test_insight_text_names_best_and_worst_topics_and_the_change](#test_insight_text_names_best_and_worst_topics_and_the_change) | BRANCH, MCDC | 1 | ERROR |
| [test_insight_text_for_equal_topics_and_for_a_decline](#test_insight_text_for_equal_topics_and_for_a_decline) | BRANCH, BOUNDARY | 1 | ERROR |
| [test_this_round_score_is_shown_on_the_statistics_page](#test_this_round_score_is_shown_on_the_statistics_page) | STATEMENT, EQUIVALENCE | 1 | ERROR |
| [test_quit_button_closes_the_window_and_stops_the_timer](#test_quit_button_closes_the_window_and_stops_the_timer) | STATEMENT, BRANCH | 1 | ERROR |
| [test_actions_before_the_game_started_raise_clear_errors](#test_actions_before_the_game_started_raise_clear_errors) | BRANCH, MCDC | 1 | ERROR |
| [test_submitting_after_the_round_is_complete_is_rejected](#test_submitting_after_the_round_is_complete_is_rejected) | MCDC, BRANCH | 1 | ERROR |
| [test_default_sampling_shuffling_and_clock_are_the_real_ones](#test_default_sampling_shuffling_and_clock_are_the_real_ones) | BRANCH, MCDC | 1 | FAIL |
| [test_startup_error_is_reported_without_starting_the_quiz](#test_startup_error_is_reported_without_starting_the_quiz) | BRANCH, STATEMENT | 1 | FAIL |
| [test_main_shows_the_window_and_returns_the_event_loop_result](#test_main_shows_the_window_and_returns_the_event_loop_result) | STATEMENT, INTEGRATION | 1 | FAIL |
| [test_main_module_runs_as_a_script](#test_main_module_runs_as_a_script) | STATEMENT, INTEGRATION | 1 | FAIL |

## test_welcome_page_explains_topics_scoring_and_shortcuts

**The start page lists the topics, the scoring rules, and the keys.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The window has just been created and shown.

Why this test exists and what it covers:

- The progress header stays hidden until a game starts; six topic cards are listed; the rules mention the 1/2/3 weights and the 10-second slow-answer rule; keyboard help is visible.

Expected result:

Welcome page current, header hidden, six cards, matching text.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_start_button_opens_the_first_question

**Clicking Start shows question 1 of round 1 with its details.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The Start button is clicked with the mouse.

Why this test exists and what it covers:

- The header shows the round and a 0-24 progress bar; chips show topic, difficulty, and points; the timer and the live score start at zero; four choices are enabled and unchecked; Next is hidden.

Expected result:

All of the above, with the chips matching the first question.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_question_text_is_centred_and_choices_are_wide_enough

**Question text is centred and every choice is a large click target.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE

Test situation:

The first question of the quiz is displayed.

Why this test exists and what it covers:

- Choices are at least 56 px tall and 700 px wide; the question is horizontally centred.

Expected result:

The size and alignment hold.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_click_submits_at_once_and_only_the_clicked_answer_changes

**One click submits; only the clicked answer turns red or green.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, BRANCH

Test situation:

A wrong answer is clicked, then Next, then a right answer.

Why this test exists and what it covers:

- Hovering gives only a subtle grey highlight on the hovered option.
- After a click the selected option is dark red/green with white text and a visible radio indicator, all others stay grey and disabled; the question area, choices, and feedback box keep their position and size.
- Feedback names the correct answer; Next appears; a second click on the same question is impossible because the choices are disabled.

Expected result:

The documented styles, positions, texts, and one answered question after the first click.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_correct_answer_feedback_shows_points_and_time

**A correct answer says how many points and how fast.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The right option is clicked 3.0 s after the question appeared.

Why this test exists and what it covers:

- Takes the 'correct' branch of the feedback text and the 'not slow' branch of the note; the live score label follows.

Expected result:

'Correct! +N points.' on line one, 'Answered in 3.0 s.' on line two without a slow-answer note; score label shows the earned points.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_wrong_answer_feedback_reveals_the_answer_and_the_retry_bonus

**A wrong answer shows the right option and the next-round bonus.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

A wrong option is clicked after 4.5 s.

Why this test exists and what it covers:

- Takes the 'incorrect' branch of the feedback; the player learns that the question is worth one more point next round.

Expected result:

'Incorrect. The correct answer is X) text.' plus 'Answered in 4.5 s. Missed: worth one more point next round.'; score 0 of the weight.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_slow_answer_note_starts_exactly_at_ten_seconds

**A correct answer of 10 s or more warns about the extra point.**

- Result: **ERROR** (0 passed, 0 failed, 3 errors, 0 skipped of 3)
- Coverage type: BOUNDARY, BRANCH

Test situation:

The right answer is given after 9.9, 10.0, and 10.1 seconds.

Why this test exists and what it covers:

- Boundary of the 'elapsed >= 10' decision shown in the feedback; the timer colour uses the same threshold (see the timer test).

Expected result:

The slow note appears for 10.0 s and 10.1 s, not for 9.9 s.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 9.9s | ERROR | 8.8 ms |
| 10.0s | ERROR | 7.6 ms |
| 10.1s | ERROR | 7.7 ms |

</details>

Failure `9.9s`:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

Failure `10.0s`:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

Failure `10.1s`:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_timer_label_counts_up_and_turns_amber_at_ten_seconds

**The live timer shows seconds and warns from 10 s.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

The fake clock reads 0, 9.9, 10.0, and an earlier time.

Why this test exists and what it covers:

- Boundary of the slow threshold for the colour; a clock that moves backwards is clamped to 0.0 instead of showing a negative time.
- The Qt timer runs while a question is open and stops after the answer.

Expected result:

'9.9 s' normal style, '10.0 s' amber style, '0.0 s' for a backwards clock; the timer is active before and inactive after answering.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_retry_bonus_chip_appears_in_the_next_round

**A missed question shows its retry bonus in round 2.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, BRANCH

Test situation:

Round 1: first question wrong, all others right. Round 2 starts.

Why this test exists and what it covers:

- The points chip shows '(+1 retry bonus)' only when the adaptive weight exceeds the base weight (both branches of the chip text).

Expected result:

Round 2 question 1 reads 'N pts (+1 retry bonus)'; question 2 shows the plain weight.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_letter_keys_answer_and_enter_or_n_advance

**A-D answer the question; Enter or N goes to the next one.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH, INTEGRATION

Test situation:

Keys are pressed on the quiz page: B, then another letter, then Return, then N before answering.

Why this test exists and what it covers:

- _shortcut_answer: 'page is quiz and option enabled': (T,T) answers, (T,F) is ignored for a disabled (already answered) option.
- _shortcut_next: 'page is quiz and Next visible': (T,T) advances, (T,F) does nothing while Next is hidden.

Expected result:

B submits and the second letter is ignored; Return advances; N before answering does nothing; a later N advances.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_keys_do_nothing_on_the_welcome_page_except_enter_starts

**Letters are ignored before the quiz; Enter starts it.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

A and N are pressed on the welcome page, then Return.

Why this test exists and what it covers:

- _shortcut_answer: page is not the quiz page -> (F,-): no engine access and no error. _shortcut_next on the welcome page starts the game.

Expected result:

The welcome page stays for A; Return opens the first question.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_next_key_is_ignored_on_the_statistics_page

**Enter does not skip the statistics page.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

A round is finished (statistics shown); Return and N are pressed.

Why this test exists and what it covers:

- _shortcut_next: page is neither welcome nor quiz -> (F,-) of the second decision; no accidental restart.

Expected result:

The statistics page stays and no new round starts.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_long_question_shrinks_its_font_without_moving_the_choices

**A long question fits its area and leaves the choices in place.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH, BOUNDARY

Test situation:

The question text is replaced by about 800 characters.

Why this test exists and what it covers:

- Takes the 'font size found' branch of the fitting loop at a size below the base size; the area is fixed-height so nothing below may move.

Expected result:

Font smaller than 18 pt, label taller but inside the question area, option A at the same y position.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_extremely_long_question_falls_back_to_the_smallest_font

**Text too long for any size still uses the 10 pt minimum.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

About 9000 characters, which cannot fit even at 10 pt.

Why this test exists and what it covers:

- Takes the fallback after the loop (no size fitted), keeping the layout stable instead of failing.

Expected result:

Font size exactly 10 pt and the question area height unchanged.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_short_question_keeps_the_base_font_and_empty_text_is_ignored

**Short text keeps 18 pt; fitting an empty label does nothing.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

A one-word question, then an empty label.

Why this test exists and what it covers:

- Largest size fits at once (first loop iteration) and the empty-text guard returns before touching the font.

Expected result:

18 pt for 'Hi?'; font unchanged for the empty label.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_resizing_refits_the_question_only_when_there_is_text

**Resizing re-runs the text fitting only for a displayed question.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH

Test situation:

The window is resized on the welcome page (no question text) and later during a question.

Why this test exists and what it covers:

- Both outcomes of the 'label has text' decision in resizeEvent.

Expected result:

No error on the welcome page; with a question shown, the fit handler is scheduled and the font stays within the allowed sizes.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_two_rounds_reach_the_statistics_page_and_replay

**Two full rounds show cumulative statistics after each round.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, BRANCH

Test situation:

Round 1 is all correct with times 1-24 s; round 2 has a wrong answer at position 3 and 2 s per answer.

Why this test exists and what it covers:

- The statistics page opens immediately after question 24 with a full progress bar; Play again repeats the same 24 questions in round 2.
- After round 2 the summary, KPI cards, chart data, and the replaced statistics widget aggregate both rounds; the statistics are rebuilt (the old widget is deleted).

Expected result:

Titles 'Statistics after Round 1/2', 24 then 47 correct in the summaries, round-2 progress restarts at 0, two round scores.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_statistics_controls_stay_visible_at_the_minimum_window_size

**Play again and Quit remain visible in a 900x700 window.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION

Test situation:

The statistics page is shown and the window is resized to its minimum size; the charts live in scrollable tabs.

Why this test exists and what it covers:

- Boundary: the smallest allowed window size; content may scroll but the bottom controls must stay inside the page.

Expected result:

Both buttons visible with their bottom edge inside the page; the dashboard keeps its minimum height.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_insight_text_names_best_and_worst_topics_and_the_change

**The insight line names the strongest/weakest topic and the trend.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH, MCDC

Test situation:

Round 1 misses the first 5 answers; round 2 is perfect.

Why this test exists and what it covers:

- Different accuracies take the strongest/weakest branch; after two rounds the accuracy change is appended, a single round omits it.

Expected result:

Round 1 text has 'Strongest topic' and 'Weakest topic' without a change; round 2 ends with 'Accuracy change since round 1: +21 points.' (19 of 24 = 79 percent improves to 100 percent).

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_insight_text_for_equal_topics_and_for_a_decline

**Equal topic accuracy and a negative trend are worded correctly.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH, BOUNDARY

Test situation:

Round 1 perfect (all topics 100%); round 2 misses 6 answers.

Why this test exists and what it covers:

- Strongest equals weakest: one 'Every topic is at N% accuracy' sentence replaces the two topic sentences; the change is signed with a minus.

Expected result:

Round 1: 'Every topic is at 100% accuracy.'; round 2 ends with a negative change.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_this_round_score_is_shown_on_the_statistics_page

**The header shows the score of the round just finished.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

A perfect first round.

Why this test exists and what it covers:

- The statistics are cumulative, so the header clarifies the latest round with points and percentage.

Expected result:

'This round: X of X points (100%)'.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_quit_button_closes_the_window_and_stops_the_timer

**Quit closes the window; closing stops the timer.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

The statistics page is shown and Quit is clicked; separately a window with a running question timer is closed.

Why this test exists and what it covers:

- closeEvent stops the QTimer so no tick fires into a closed window.

Expected result:

The window is hidden after Quit; the timer is inactive.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_actions_before_the_game_started_raise_clear_errors

**Engine-dependent actions refuse to run before Start.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: BRANCH, MCDC

Test situation:

submit, advance, next round, show statistics, and show question are called on a window whose game never started.

Why this test exists and what it covers:

- Decision 'engine is None or engine has no current question': the None engine gives (T,-) for submit_answer and _show_question; the other three methods check 'engine is None' directly.

Expected result:

RuntimeError with a message naming the missing state.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_submitting_after_the_round_is_complete_is_rejected

**No answer can be submitted when the round has ended.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

After the 24th answer the engine has no current question.

Why this test exists and what it covers:

- Same decision as above with an existing engine: (F,T) - the engine exists but its current_question is None; (F,F) is the normal submit.

Expected result:

RuntimeError 'no current question to submit'.

Failure ``:

```text
tests/test_main_window.py:61: in window
    win = MainWindow(load_questions(QUESTION_FILE), sample_fn=first, shuffle_fn=no_shuffle, clock=clock)
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_default_sampling_shuffling_and_clock_are_the_real_ones

**Without injected services the window uses random and monotonic.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, MCDC

Test situation:

MainWindow is created with only the questions and then started.

Why this test exists and what it covers:

- 'sample_fn is None' and 'shuffle_fn is None' true branches (the injected fixture takes the false branches), which are two independent single-condition decisions.

Expected result:

The stored functions are random.sample, random.shuffle, and time.monotonic; a started game has 24 unique questions.

Failure ``:

```text
tests/test_main_window.py:746: in test_default_sampling_shuffling_and_clock_are_the_real_ones
    window = MainWindow(load_questions(QUESTION_FILE))
main_window.py:122: in __init__
    raise NotImplementedError("MainWindow.__init__ is not implemented yet.")
E   NotImplementedError: MainWindow.__init__ is not implemented yet.
```

## test_startup_error_is_reported_without_starting_the_quiz

**An unreadable question file shows an error and exits with 1.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, STATEMENT

Test situation:

DEFAULT_QUESTION_FILE points to a missing file; the Qt message box and the application are replaced by fakes.

Why this test exists and what it covers:

- Takes the QuestionDataError branch of main(): stderr message, a critical message box, return code 1, and no window.

Expected result:

Exit code 1, one message box with the read error, text on stderr.

Failure ``:

```text
tests/test_main_window.py:799: in test_startup_error_is_reported_without_starting_the_quiz
    assert app_entrypoint.main() == 1
main.py:19: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_main_shows_the_window_and_returns_the_event_loop_result

**A valid bank opens the window and returns the Qt exit code.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The shared bank is loaded; QApplication and MainWindow are fakes whose exec() returns 7.

Why this test exists and what it covers:

- Covers the success path of main() without opening a real window.

Expected result:

main() returns 7, the window got the loaded questions and was shown exactly once.

Failure ``:

```text
tests/test_main_window.py:820: in test_main_shows_the_window_and_returns_the_event_loop_result
    assert app_entrypoint.main() == 7
main.py:19: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```

## test_main_module_runs_as_a_script

**Running main.py as a script exits with the application's code.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The file is executed like 'python main.py' with fake Qt classes patched into PyQt6.QtWidgets and a fake MainWindow.

Why this test exists and what it covers:

- Executes the __main__ guard and SystemExit(main()).

Expected result:

SystemExit with the fake event-loop code 7.

Failure ``:

```text
    runpy.run_path(str(Path(app_entrypoint.__file__)), run_name="__main__")
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:268: in run_path
    return _run_module_code(code, init_globals, run_name,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:97: in _run_module_code
    _run_code(code, mod_globals, init_globals,
/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/runpy.py:87: in _run_code
    exec(code, run_globals)
main.py:23: in <module>
    raise SystemExit(main())
main.py:19: in main
    raise NotImplementedError("main is not implemented yet.")
E   NotImplementedError: main is not implemented yet.
```
