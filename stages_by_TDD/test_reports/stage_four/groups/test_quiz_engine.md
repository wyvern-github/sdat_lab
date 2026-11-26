# Test group: test_quiz_engine

Source: `stage_four/tests/test_quiz_engine.py`  
Run: 2026-11-27 00:00:53 CET (revision 84787a6 (working tree has uncommitted changes))

Quiz engine: session selection, rounds, adaptive weights, and statistics.

Unit under test: ``quiz_engine`` (pure Python, no Qt). The tests cover the 24-question session selector (4 per topic, all difficulties), the sampler safety checks, strict timing validation, adaptive weights with the 10-second boundary, the round life cycle of ``QuizEngine``, and every number of the cumulative statistics used by the charts. All compound decisions get MC/DC pairs and all limits are tested below, on, and above the limit. Sampling, shuffling, and time are injected, so nothing is random or slow.

**Status: FAIL** - 0 of 148 executions passed across 53 test cases. Not successful: test_percent_of_rounds_halves_up_and_tolerates_empty_groups, test_session_has_four_unique_questions_per_topic_with_every_difficulty, test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining, test_random_sampling_keeps_the_session_rules, test_selected_questions_are_shuffled_once_by_the_injected_function, test_prompt_already_chosen_for_another_topic_is_skipped, test_a_topic_with_exactly_four_questions_is_enough, test_a_topic_below_four_questions_is_rejected, test_a_topic_without_one_difficulty_is_rejected, test_a_misbehaving_sampler_is_rejected, test_selector_checks_its_own_result_size, test_question_pool_assigns_stable_sequential_ids, test_round_needs_exactly_24_questions, test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order, test_base_weights_follow_the_brief, test_unsupported_difficulty_raises_value_error, test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer, test_weight_ignores_missing_or_foreign_previous_records, test_round_result_aggregates_every_answer, test_round_percentage_rounds_halves_up, test_round_result_rejects_an_empty_round, test_round_result_rejects_invalid_elapsed_times, test_round_result_rejects_non_positive_weights, test_elapsed_time_validation_decides_on_four_independent_conditions, test_new_engine_has_not_started, test_start_round_activates_the_first_question, test_starting_twice_or_after_a_finished_round_is_rejected, test_submitting_before_start_or_after_the_round_is_rejected, test_answers_must_follow_the_question_order, test_engine_rejects_invalid_elapsed_times_without_recording, test_answer_normalisation_and_invalid_answers, test_round_completes_after_the_last_answer, test_continuing_requires_a_finished_round, test_replay_repeats_the_same_24_questions_and_adapts_weights, test_weights_reset_when_the_previous_round_was_good, test_live_points_follow_the_answers_of_the_active_round, test_final_statistics_need_a_completed_round_and_no_active_round, test_engine_with_default_random_functions_builds_a_valid_session, test_shuffle_function_is_used_for_selection_and_every_round, test_statistics_summarise_a_hand_made_round, test_statistics_list_latest_round_answers_in_order, test_missed_questions_are_collected_with_correct_answers, test_slowest_questions_are_limited_to_five_and_sorted, test_statistics_over_several_rounds_aggregate_attempts_per_question, test_best_streak_continues_across_a_round_boundary, test_perfect_game_has_no_review_items_and_full_streak, test_all_wrong_game_is_reported_as_zero_percent, test_accuracy_change_compares_the_first_and_the_last_round, test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties, test_statistics_reject_an_empty_game, test_group_statistics_properties, test_round_statistics_percent_properties, test_real_bank_session_runs_end_to_end.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 148 | 0 | 0 | 148 |

`....................` 0/148 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_percent_of_rounds_halves_up_and_tolerates_empty_groups](#test_percent_of_rounds_halves_up_and_tolerates_empty_groups) | BOUNDARY, BRANCH, EQUIVALENCE | 13 | FAIL |
| [test_session_has_four_unique_questions_per_topic_with_every_difficulty](#test_session_has_four_unique_questions_per_topic_with_every_difficulty) | STATEMENT, BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining](#test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining) | STATEMENT, EQUIVALENCE | 1 | FAIL |
| [test_random_sampling_keeps_the_session_rules](#test_random_sampling_keeps_the_session_rules) | EQUIVALENCE, INTEGRATION | 5 | FAIL |
| [test_selected_questions_are_shuffled_once_by_the_injected_function](#test_selected_questions_are_shuffled_once_by_the_injected_function) | STATEMENT, BRANCH | 1 | FAIL |
| [test_prompt_already_chosen_for_another_topic_is_skipped](#test_prompt_already_chosen_for_another_topic_is_skipped) | MCDC, BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_a_topic_with_exactly_four_questions_is_enough](#test_a_topic_with_exactly_four_questions_is_enough) | BOUNDARY | 1 | FAIL |
| [test_a_topic_below_four_questions_is_rejected](#test_a_topic_below_four_questions_is_rejected) | BOUNDARY, BRANCH | 2 | FAIL |
| [test_a_topic_without_one_difficulty_is_rejected](#test_a_topic_without_one_difficulty_is_rejected) | BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_a_misbehaving_sampler_is_rejected](#test_a_misbehaving_sampler_is_rejected) | MCDC, BRANCH | 3 | FAIL |
| [test_selector_checks_its_own_result_size](#test_selector_checks_its_own_result_size) | BRANCH | 1 | FAIL |
| [test_question_pool_assigns_stable_sequential_ids](#test_question_pool_assigns_stable_sequential_ids) | STATEMENT, BOUNDARY | 1 | FAIL |
| [test_round_needs_exactly_24_questions](#test_round_needs_exactly_24_questions) | BOUNDARY, BRANCH | 4 | FAIL |
| [test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order](#test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order) | STATEMENT | 1 | FAIL |
| [test_base_weights_follow_the_brief](#test_base_weights_follow_the_brief) | STATEMENT, EQUIVALENCE, MCDC | 3 | FAIL |
| [test_unsupported_difficulty_raises_value_error](#test_unsupported_difficulty_raises_value_error) | MCDC, BRANCH, EQUIVALENCE | 7 | FAIL |
| [test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer](#test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer) | MCDC, BOUNDARY, BRANCH | 24 | FAIL |
| [test_weight_ignores_missing_or_foreign_previous_records](#test_weight_ignores_missing_or_foreign_previous_records) | MCDC, BRANCH | 1 | FAIL |
| [test_round_result_aggregates_every_answer](#test_round_result_aggregates_every_answer) | STATEMENT, BRANCH | 1 | FAIL |
| [test_round_percentage_rounds_halves_up](#test_round_percentage_rounds_halves_up) | BOUNDARY | 4 | FAIL |
| [test_round_result_rejects_an_empty_round](#test_round_result_rejects_an_empty_round) | BOUNDARY, BRANCH | 1 | FAIL |
| [test_round_result_rejects_invalid_elapsed_times](#test_round_result_rejects_invalid_elapsed_times) | BOUNDARY, BRANCH | 5 | FAIL |
| [test_round_result_rejects_non_positive_weights](#test_round_result_rejects_non_positive_weights) | BOUNDARY, BRANCH | 2 | FAIL |
| [test_elapsed_time_validation_decides_on_four_independent_conditions](#test_elapsed_time_validation_decides_on_four_independent_conditions) | MCDC, BOUNDARY, EQUIVALENCE | 15 | FAIL |
| [test_new_engine_has_not_started](#test_new_engine_has_not_started) | STATEMENT, BRANCH, MCDC | 1 | FAIL |
| [test_start_round_activates_the_first_question](#test_start_round_activates_the_first_question) | STATEMENT, BRANCH, MCDC | 1 | FAIL |
| [test_starting_twice_or_after_a_finished_round_is_rejected](#test_starting_twice_or_after_a_finished_round_is_rejected) | MCDC, BRANCH | 1 | FAIL |
| [test_submitting_before_start_or_after_the_round_is_rejected](#test_submitting_before_start_or_after_the_round_is_rejected) | BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_answers_must_follow_the_question_order](#test_answers_must_follow_the_question_order) | BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_engine_rejects_invalid_elapsed_times_without_recording](#test_engine_rejects_invalid_elapsed_times_without_recording) | BRANCH, EQUIVALENCE | 6 | FAIL |
| [test_answer_normalisation_and_invalid_answers](#test_answer_normalisation_and_invalid_answers) | MCDC, BRANCH, BOUNDARY, EQUIVALENCE | 13 | FAIL |
| [test_round_completes_after_the_last_answer](#test_round_completes_after_the_last_answer) | STATEMENT, BRANCH, MCDC | 1 | FAIL |
| [test_continuing_requires_a_finished_round](#test_continuing_requires_a_finished_round) | MCDC, BRANCH | 1 | FAIL |
| [test_replay_repeats_the_same_24_questions_and_adapts_weights](#test_replay_repeats_the_same_24_questions_and_adapts_weights) | BOUNDARY, INTEGRATION, MCDC | 1 | FAIL |
| [test_weights_reset_when_the_previous_round_was_good](#test_weights_reset_when_the_previous_round_was_good) | INTEGRATION, BOUNDARY | 1 | FAIL |
| [test_live_points_follow_the_answers_of_the_active_round](#test_live_points_follow_the_answers_of_the_active_round) | STATEMENT, EQUIVALENCE | 1 | FAIL |
| [test_final_statistics_need_a_completed_round_and_no_active_round](#test_final_statistics_need_a_completed_round_and_no_active_round) | BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_engine_with_default_random_functions_builds_a_valid_session](#test_engine_with_default_random_functions_builds_a_valid_session) | STATEMENT, INTEGRATION | 1 | FAIL |
| [test_shuffle_function_is_used_for_selection_and_every_round](#test_shuffle_function_is_used_for_selection_and_every_round) | STATEMENT | 1 | FAIL |
| [test_statistics_summarise_a_hand_made_round](#test_statistics_summarise_a_hand_made_round) | STATEMENT, BRANCH, EQUIVALENCE | 1 | FAIL |
| [test_statistics_list_latest_round_answers_in_order](#test_statistics_list_latest_round_answers_in_order) | STATEMENT, EQUIVALENCE | 1 | FAIL |
| [test_missed_questions_are_collected_with_correct_answers](#test_missed_questions_are_collected_with_correct_answers) | STATEMENT, EQUIVALENCE | 1 | FAIL |
| [test_slowest_questions_are_limited_to_five_and_sorted](#test_slowest_questions_are_limited_to_five_and_sorted) | BOUNDARY, EQUIVALENCE | 1 | FAIL |
| [test_statistics_over_several_rounds_aggregate_attempts_per_question](#test_statistics_over_several_rounds_aggregate_attempts_per_question) | INTEGRATION, EQUIVALENCE | 1 | FAIL |
| [test_best_streak_continues_across_a_round_boundary](#test_best_streak_continues_across_a_round_boundary) | BOUNDARY, EQUIVALENCE | 1 | FAIL |
| [test_perfect_game_has_no_review_items_and_full_streak](#test_perfect_game_has_no_review_items_and_full_streak) | BOUNDARY, INTEGRATION | 1 | FAIL |
| [test_all_wrong_game_is_reported_as_zero_percent](#test_all_wrong_game_is_reported_as_zero_percent) | BOUNDARY, INTEGRATION | 1 | FAIL |
| [test_accuracy_change_compares_the_first_and_the_last_round](#test_accuracy_change_compares_the_first_and_the_last_round) | BOUNDARY, BRANCH, EQUIVALENCE | 3 | FAIL |
| [test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties](#test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties) | EQUIVALENCE, BOUNDARY | 1 | FAIL |
| [test_statistics_reject_an_empty_game](#test_statistics_reject_an_empty_game) | BOUNDARY, BRANCH | 1 | FAIL |
| [test_group_statistics_properties](#test_group_statistics_properties) | BOUNDARY, EQUIVALENCE | 2 | FAIL |
| [test_round_statistics_percent_properties](#test_round_statistics_percent_properties) | BOUNDARY, EQUIVALENCE | 1 | FAIL |
| [test_real_bank_session_runs_end_to_end](#test_real_bank_session_runs_end_to_end) | INTEGRATION, EQUIVALENCE | 1 | FAIL |

## test_percent_of_rounds_halves_up_and_tolerates_empty_groups

**Whole-percent helper rounds half up and never divides by zero.**

- Result: **FAIL** (0 passed, 13 failed, 0 errors, 0 skipped of 13)
- Coverage type: BOUNDARY, BRANCH, EQUIVALENCE

Test situation:

Zero, full, the brief's 7 of 10, thirds, exact .5 fractions, values just below .5, and empty or negative denominators.

Why this test exists and what it covers:

- Boundary: 0%, 100%, the rounding midpoint (12.5 -> 13, banker's rounding would give 12), and whole = 0 / -4 (an empty group shows 0%).
- Both branches of 'whole <= 0'.

Expected result:

The documented whole percentage.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| zero | FAIL | 0.9 ms |
| full | FAIL | 0.8 ms |
| brief-example | FAIL | 1.0 ms |
| third-rounds-down | FAIL | 0.8 ms |
| two-thirds-rounds-up | FAIL | 0.9 ms |
| 12.5-rounds-up | FAIL | 0.8 ms |
| 37.5-rounds-up | FAIL | 0.9 ms |
| 62.5-rounds-up | FAIL | 0.8 ms |
| 0.5-rounds-up | FAIL | 0.8 ms |
| 99.5-rounds-up | FAIL | 0.8 ms |
| 0.497-rounds-down | FAIL | 0.8 ms |
| whole-zero-gives-zero | FAIL | 1.0 ms |
| whole-negative-gives-zero | FAIL | 0.9 ms |

</details>

Failure `zero`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `full`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `brief-example`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `third-rounds-down`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `two-thirds-rounds-up`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `12.5-rounds-up`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `37.5-rounds-up`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `62.5-rounds-up`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `0.5-rounds-up`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `99.5-rounds-up`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `0.497-rounds-down`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `whole-zero-gives-zero`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

Failure `whole-negative-gives-zero`:

```text
tests/test_quiz_engine.py:133: in test_percent_of_rounds_halves_up_and_tolerates_empty_groups
    assert percent_of(part, whole) == expected
quiz_engine.py:43: in percent_of
    raise NotImplementedError("percent_of is not implemented yet.")
E   NotImplementedError: percent_of is not implemented yet.
```

## test_session_has_four_unique_questions_per_topic_with_every_difficulty

**A session is 24 unique questions, 4 per topic, all difficulties.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, EQUIVALENCE

Test situation:

A bank with 6 questions per topic and the first-item sampler.

Why this test exists and what it covers:

- Runs the whole selector: one question per difficulty plus one extra for each of the six topics.

Expected result:

24 unique prompts, four per topic, and each topic holds easy, medium, and hard questions.

Failure ``:

```text
tests/test_quiz_engine.py:150: in test_session_has_four_unique_questions_per_topic_with_every_difficulty
    selected = select_session_questions(make_bank(), first, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining

**The selection order is deterministic with an injected sampler.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

The sampler always returns the first candidate.

Why this test exists and what it covers:

- Documents the algorithm: easy, medium, hard candidates first, then the first remaining question of that topic.

Expected result:

For 'testing' the picks are easy 0, medium 0, hard 0, easy 1.

Failure ``:

```text
tests/test_quiz_engine.py:170: in test_first_item_sampler_picks_one_per_difficulty_then_the_next_remaining
    selected = select_session_questions(make_bank(), first, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_random_sampling_keeps_the_session_rules

**Real random sampling still yields a valid balanced session.**

- Result: **FAIL** (0 passed, 5 failed, 0 errors, 0 skipped of 5)
- Coverage type: EQUIVALENCE, INTEGRATION

Test situation:

The real shared bank sampled with seeded random generators.

Why this test exists and what it covers:

- Guards the topic/difficulty rules for arbitrary random draws, not just the first-item draw.

Expected result:

24 unique questions, 4 per topic, all levels per topic.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0 | FAIL | 7.0 ms |
| 1 | FAIL | 7.1 ms |
| 7 | FAIL | 7.0 ms |
| 42 | FAIL | 7.5 ms |
| 2024 | FAIL | 7.7 ms |

</details>

Failure `0`:

```text
tests/test_quiz_engine.py:190: in test_random_sampling_keeps_the_session_rules
    selected = select_session_questions(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

Failure `1`:

```text
tests/test_quiz_engine.py:190: in test_random_sampling_keeps_the_session_rules
    selected = select_session_questions(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

Failure `7`:

```text
tests/test_quiz_engine.py:190: in test_random_sampling_keeps_the_session_rules
    selected = select_session_questions(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

Failure `42`:

```text
tests/test_quiz_engine.py:190: in test_random_sampling_keeps_the_session_rules
    selected = select_session_questions(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

Failure `2024`:

```text
tests/test_quiz_engine.py:190: in test_random_sampling_keeps_the_session_rules
    selected = select_session_questions(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_selected_questions_are_shuffled_once_by_the_injected_function

**The session is shuffled exactly once, via the injected function.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

A recording shuffle function that also reverses the list.

Why this test exists and what it covers:

- Proves the engine does not depend on global randomness.

Expected result:

One call with a list of 24 questions; the returned tuple has the reversed order.

Failure ``:

```text
tests/test_quiz_engine.py:214: in test_selected_questions_are_shuffled_once_by_the_injected_function
    selected = select_session_questions(make_bank(), first, reverse)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_prompt_already_chosen_for_another_topic_is_skipped

**A prompt repeated across topics is never selected twice.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH, EQUIVALENCE

Test situation:

'versioning_release' easy 0 has the same text as the already selected 'testing' easy 0, differing only in letter case.

Why this test exists and what it covers:

- Decision in the candidate filter: 'difficulty == d and text not in selected'. The duplicate has condition 1 True and condition 2 False (outcome False: filtered out); a normal question has both True.

Expected result:

The duplicate is not selected and all 24 prompts stay unique.

Failure ``:

```text
tests/test_quiz_engine.py:236: in test_prompt_already_chosen_for_another_topic_is_skipped
    selected = select_session_questions(bank, first, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_a_topic_with_exactly_four_questions_is_enough

**Four questions per topic is the minimum (boundary).**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY

Test situation:

Every topic has exactly easy, medium, hard, and one more easy.

Why this test exists and what it covers:

- Boundary of 'len(topic_questions) < 4': exactly 4 passes.

Expected result:

The session selects all 24 questions of the bank.

Failure ``:

```text
tests/test_quiz_engine.py:257: in test_a_topic_with_exactly_four_questions_is_enough
    assert len(select_session_questions(bank, first, no_shuffle)) == 24
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_a_topic_below_four_questions_is_rejected

**Fewer than four questions in a topic is an error.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, BRANCH

Test situation:

'git_github' has 0 or 3 questions (one below the boundary).

Why this test exists and what it covers:

- True branch of 'len(topic_questions) < 4'.

Expected result:

ValueError "Topic 'git_github' needs at least 4 questions".

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0 | FAIL | 1.1 ms |
| 3 | FAIL | 0.9 ms |

</details>

Failure `0`:

```text
tests/test_quiz_engine.py:274: in test_a_topic_below_four_questions_is_rejected
    select_session_questions(bank, first, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

Failure `3`:

```text
tests/test_quiz_engine.py:274: in test_a_topic_below_four_questions_is_rejected
    select_session_questions(bank, first, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_a_topic_without_one_difficulty_is_rejected

**Every topic needs easy, medium, and hard candidates.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

'testing' has four questions but none is hard.

Why this test exists and what it covers:

- True branch of 'not candidates' for the hard level.

Expected result:

ValueError "Topic 'testing' has no hard question".

Failure ``:

```text
tests/test_quiz_engine.py:290: in test_a_topic_without_one_difficulty_is_rejected
    select_session_questions(bank, first, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_a_misbehaving_sampler_is_rejected

**A sampler must return exactly one of the offered candidates.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
- Coverage type: MCDC, BRANCH

Test situation:

The sampler returns nothing, two questions, or a question that was never offered.

Why this test exists and what it covers:

- Decision 'len(selected) != 1 or selected[0] not in candidates'. empty/two-results make condition 1 True (short-circuit); the foreign question keeps it False and makes condition 2 True; the first-item sampler used elsewhere is the all-False vector.

Expected result:

ValueError mentioning 'sampler'; no partial session is built.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| empty-result | FAIL | 0.9 ms |
| two-results | FAIL | 0.9 ms |
| foreign-question | FAIL | 0.8 ms |

</details>

Failure `empty-result`:

```text
tests/test_quiz_engine.py:315: in test_a_misbehaving_sampler_is_rejected
    select_session_questions(make_bank(), sampler, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

Failure `two-results`:

```text
tests/test_quiz_engine.py:315: in test_a_misbehaving_sampler_is_rejected
    select_session_questions(make_bank(), sampler, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

Failure `foreign-question`:

```text
tests/test_quiz_engine.py:315: in test_a_misbehaving_sampler_is_rejected
    select_session_questions(make_bank(), sampler, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_selector_checks_its_own_result_size

**The selector verifies it produced the required question count.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH

Test situation:

The required count constant is patched to 25 while the selector can only build 24.

Why this test exists and what it covers:

- Defensive guard that is unreachable with the real constants; patching the constant proves the guard raises instead of returning a short list.

Expected result:

ValueError 'required question count'.

Failure ``:

```text
tests/test_quiz_engine.py:332: in test_selector_checks_its_own_result_size
    select_session_questions(make_bank(), first, no_shuffle)
quiz_engine.py:193: in select_session_questions
    raise NotImplementedError("select_session_questions is not implemented yet.")
E   NotImplementedError: select_session_questions is not implemented yet.
```

## test_question_pool_assigns_stable_sequential_ids

**Selected questions get ids 0..n-1 in order.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BOUNDARY

Test situation:

Three questions and an empty selection.

Why this test exists and what it covers:

- Boundary: the empty pool is valid for this factory (the 24-question rule is enforced by prepare_round).

Expected result:

Ids 0, 1, 2 with the original data; an empty tuple for [].

Failure ``:

```text
tests/test_quiz_engine.py:350: in test_question_pool_assigns_stable_sequential_ids
    pool = create_question_pool(questions)
quiz_engine.py:207: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_round_needs_exactly_24_questions

**A round is exactly 24 questions (23 and 25 are rejected).**

- Result: **FAIL** (0 passed, 4 failed, 0 errors, 0 skipped of 4)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Pools of 0, 23, 24, and 25 items.

Why this test exists and what it covers:

- Boundary around SESSION_QUESTION_COUNT in both directions; keeps the fixed progress bar (0-24) and the round length in step.

Expected result:

Only 24 prepares; others raise 'exactly 24 questions'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0-False | FAIL | 1.0 ms |
| 23-False | FAIL | 1.0 ms |
| 24-True | FAIL | 0.9 ms |
| 25-False | FAIL | 0.9 ms |

</details>

Failure `0-False`:

```text
tests/test_quiz_engine.py:375: in test_round_needs_exactly_24_questions
    prepare_round(pool, no_shuffle)
quiz_engine.py:215: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

Failure `23-False`:

```text
tests/test_quiz_engine.py:375: in test_round_needs_exactly_24_questions
    prepare_round(pool, no_shuffle)
quiz_engine.py:215: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

Failure `24-True`:

```text
tests/test_quiz_engine.py:372: in test_round_needs_exactly_24_questions
    assert len(prepare_round(pool, no_shuffle)) == 24
quiz_engine.py:215: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

Failure `25-False`:

```text
tests/test_quiz_engine.py:375: in test_round_needs_exactly_24_questions
    prepare_round(pool, no_shuffle)
quiz_engine.py:215: in prepare_round
    raise NotImplementedError("prepare_round is not implemented yet.")
E   NotImplementedError: prepare_round is not implemented yet.
```

## test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order

**Each round is a shuffled copy of the unchanged pool.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT

Test situation:

The shuffle function reverses the list in place.

Why this test exists and what it covers:

- The pool must keep its order so later rounds repeat the same questions.

Expected result:

The round is the reversed pool; the pool is unchanged.

Failure ``:

```text
tests/test_quiz_engine.py:387: in test_round_preparation_shuffles_a_copy_and_keeps_the_pool_order
    pool = create_question_pool(make_bank()[:24])
quiz_engine.py:207: in create_question_pool
    raise NotImplementedError("create_question_pool is not implemented yet.")
E   NotImplementedError: create_question_pool is not implemented yet.
```

## test_base_weights_follow_the_brief

**Base weights are easy 1, medium 2, hard 3.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
- Coverage type: STATEMENT, EQUIVALENCE, MCDC

Test situation:

Each supported difficulty.

Why this test exists and what it covers:

- Valid values are the all-False vector of the decision 'not isinstance(d, str) or d not in WEIGHTS'.

Expected result:

1, 2, 3.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| easy-1 | FAIL | 0.8 ms |
| medium-2 | FAIL | 0.8 ms |
| hard-3 | FAIL | 0.8 ms |

</details>

Failure `easy-1`:

```text
tests/test_quiz_engine.py:409: in test_base_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `medium-2`:

```text
tests/test_quiz_engine.py:409: in test_base_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `hard-3`:

```text
tests/test_quiz_engine.py:409: in test_base_weights_follow_the_brief
    assert difficulty_weight(difficulty) == weight
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

## test_unsupported_difficulty_raises_value_error

**Unknown or wrongly typed difficulty raises ValueError.**

- Result: **FAIL** (0 passed, 7 failed, 0 errors, 0 skipped of 7)
- Coverage type: MCDC, BRANCH, EQUIVALENCE

Test situation:

Null, number, unhashable containers, unknown names.

Why this test exists and what it covers:

- type-* flip condition 1 (short-circuit); value-* flip condition 2. Unhashable values prove the type check precedes the dictionary lookup.

Expected result:

ValueError 'Unsupported difficulty'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| type-null | FAIL | 0.9 ms |
| type-int | FAIL | 0.8 ms |
| type-list | FAIL | 0.8 ms |
| type-dict | FAIL | 0.7 ms |
| value-unknown | FAIL | 0.8 ms |
| value-capital | FAIL | 0.8 ms |
| value-empty | FAIL | 1.2 ms |

</details>

Failure `type-null`:

```text
tests/test_quiz_engine.py:428: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-int`:

```text
tests/test_quiz_engine.py:428: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-list`:

```text
tests/test_quiz_engine.py:428: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `type-dict`:

```text
tests/test_quiz_engine.py:428: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-unknown`:

```text
tests/test_quiz_engine.py:428: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-capital`:

```text
tests/test_quiz_engine.py:428: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

Failure `value-empty`:

```text
tests/test_quiz_engine.py:428: in test_unsupported_difficulty_raises_value_error
    difficulty_weight(difficulty)
quiz_engine.py:184: in difficulty_weight
    raise NotImplementedError("difficulty_weight is not implemented yet.")
E   NotImplementedError: difficulty_weight is not implemented yet.
```

## test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer

**A previous miss or a 10 s+ answer adds exactly one point.**

- Result: **FAIL** (0 passed, 24 failed, 0 errors, 0 skipped of 24)
- Coverage type: MCDC, BOUNDARY, BRANCH

Test situation:

Every difficulty with correct/missed answers around the 10-second boundary.

Why this test exists and what it covers:

- Decision 'not previous.correct or previous.elapsed >= 10': a miss makes condition 1 True; correct answers let condition 2 decide, so the correct-fast / correct-slow pair isolates condition 2 and the missed / correct-fast pair isolates condition 1.
- Boundary: 9.999 s versus exactly 10.0 s; a missed slow answer is +1, not +2.

Expected result:

base weight + increase.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| easy-1-correct-instant | FAIL | 1.1 ms |
| easy-1-correct-just-below-10s | FAIL | 1.0 ms |
| easy-1-correct-exactly-10s | FAIL | 1.1 ms |
| easy-1-correct-just-above-10s | FAIL | 1.1 ms |
| easy-1-missed-instant | FAIL | 1.7 ms |
| easy-1-missed-just-below-10s | FAIL | 1.7 ms |
| easy-1-missed-and-slow-still-plus-one | FAIL | 1.1 ms |
| easy-1-missed-very-slow | FAIL | 1.0 ms |
| medium-2-correct-instant | FAIL | 1.0 ms |
| medium-2-correct-just-below-10s | FAIL | 1.0 ms |
| medium-2-correct-exactly-10s | FAIL | 1.0 ms |
| medium-2-correct-just-above-10s | FAIL | 1.1 ms |
| medium-2-missed-instant | FAIL | 1.4 ms |
| medium-2-missed-just-below-10s | FAIL | 1.1 ms |
| medium-2-missed-and-slow-still-plus-one | FAIL | 1.0 ms |
| medium-2-missed-very-slow | FAIL | 1.0 ms |
| hard-3-correct-instant | FAIL | 1.2 ms |
| hard-3-correct-just-below-10s | FAIL | 1.1 ms |
| hard-3-correct-exactly-10s | FAIL | 1.0 ms |
| hard-3-correct-just-above-10s | FAIL | 1.1 ms |
| hard-3-missed-instant | FAIL | 1.1 ms |
| hard-3-missed-just-below-10s | FAIL | 1.0 ms |
| hard-3-missed-and-slow-still-plus-one | FAIL | 1.1 ms |
| hard-3-missed-very-slow | FAIL | 1.0 ms |

</details>

Failure `easy-1-correct-instant`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-just-below-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-exactly-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-correct-just-above-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-instant`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-just-below-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-and-slow-still-plus-one`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `easy-1-missed-very-slow`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-instant`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-just-below-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-exactly-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-correct-just-above-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-instant`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-just-below-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-and-slow-still-plus-one`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `medium-2-missed-very-slow`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-instant`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-just-below-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-exactly-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-correct-just-above-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-instant`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-just-below-10s`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-and-slow-still-plus-one`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

Failure `hard-3-missed-very-slow`:

```text
tests/test_quiz_engine.py:462: in test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer
    assert weight_for_question(item, make_record(item, correct, elapsed, base)) == base + increase
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

## test_weight_ignores_missing_or_foreign_previous_records

**Only a record of the same question changes its weight.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

No previous record, and a missed record of another question.

Why this test exists and what it covers:

- Decision 'previous is None or previous.id != question.id': None gives (T,-); another id gives (F,T); the same id gives (F,F) in the adaptive tests above - together the independence pairs of both conditions.

Expected result:

The base weight (2 for a medium question) in both cases.

Failure ``:

```text
tests/test_quiz_engine.py:479: in test_weight_ignores_missing_or_foreign_previous_records
    assert weight_for_question(item) == 2
quiz_engine.py:223: in weight_for_question
    raise NotImplementedError("weight_for_question is not implemented yet.")
E   NotImplementedError: weight_for_question is not implemented yet.
```

## test_round_result_aggregates_every_answer

**A round result sums times, counts, and points of all answers.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH

Test situation:

Three answers: 1 s correct w1, 3 s wrong w2, 8 s correct w3.

Why this test exists and what it covers:

- The average includes the incorrect answer.

Expected result:

average 4.0 s, 2 correct, 4 of 6 points, 67 percent.

Failure ``:

```text
tests/test_quiz_engine.py:494: in test_round_result_aggregates_every_answer
    result = calculate_round_result(
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_round_percentage_rounds_halves_up

**A round's weighted percentage rounds half up.**

- Result: **FAIL** (0 passed, 4 failed, 0 errors, 0 skipped of 4)
- Coverage type: BOUNDARY

Test situation:

Eight weight-1 answers giving 12.5, 37.5, 100, and 0 percent.

Why this test exists and what it covers:

- Python's round() would give 12 for 12.5; the brief wants the nearest whole number, so halves go up.

Expected result:

13, 38, 100, 0.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 12.5-up | FAIL | 0.9 ms |
| 37.5-up | FAIL | 0.9 ms |
| full | FAIL | 0.8 ms |
| zero | FAIL | 0.8 ms |

</details>

Failure `12.5-up`:

```text
tests/test_quiz_engine.py:521: in test_round_percentage_rounds_halves_up
    assert calculate_round_result(records).percentage == expected
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `37.5-up`:

```text
tests/test_quiz_engine.py:521: in test_round_percentage_rounds_halves_up
    assert calculate_round_result(records).percentage == expected
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `full`:

```text
tests/test_quiz_engine.py:521: in test_round_percentage_rounds_halves_up
    assert calculate_round_result(records).percentage == expected
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `zero`:

```text
tests/test_quiz_engine.py:521: in test_round_percentage_rounds_halves_up
    assert calculate_round_result(records).percentage == expected
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_round_result_rejects_an_empty_round

**A round needs at least one answer.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

No records (lower boundary).

Why this test exists and what it covers:

- True branch of 'not records'.

Expected result:

ValueError 'at least one answer'.

Failure ``:

```text
tests/test_quiz_engine.py:534: in test_round_result_rejects_an_empty_round
    calculate_round_result(())
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_round_result_rejects_invalid_elapsed_times

**Negative or non-finite response times poison no average.**

- Result: **FAIL** (0 passed, 5 failed, 0 errors, 0 skipped of 5)
- Coverage type: BOUNDARY, BRANCH

Test situation:

-0.001 (just below 0), -1, NaN, +/- infinity.

Why this test exists and what it covers:

- True branch of the elapsed-time validation in calculate_round_result.

Expected result:

ValueError 'finite and non-negative'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| -0.001 | FAIL | 0.9 ms |
| -1.0 | FAIL | 0.8 ms |
| nan | FAIL | 0.8 ms |
| inf | FAIL | 0.8 ms |
| -inf | FAIL | 0.9 ms |

</details>

Failure `-0.001`:

```text
tests/test_quiz_engine.py:548: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((make_record(make_item(0), True, elapsed, 1),))
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `-1.0`:

```text
tests/test_quiz_engine.py:548: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((make_record(make_item(0), True, elapsed, 1),))
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `nan`:

```text
tests/test_quiz_engine.py:548: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((make_record(make_item(0), True, elapsed, 1),))
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `inf`:

```text
tests/test_quiz_engine.py:548: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((make_record(make_item(0), True, elapsed, 1),))
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `-inf`:

```text
tests/test_quiz_engine.py:548: in test_round_result_rejects_invalid_elapsed_times
    calculate_round_result((make_record(make_item(0), True, elapsed, 1),))
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_round_result_rejects_non_positive_weights

**Question weights must be positive.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, BRANCH

Test situation:

Weight 0 (boundary) and -1.

Why this test exists and what it covers:

- True branch of 'weight <= 0'; 1 is the first accepted value.

Expected result:

ValueError 'weight must be positive'.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| 0 | FAIL | 1.1 ms |
| -1 | FAIL | 0.8 ms |

</details>

Failure `0`:

```text
tests/test_quiz_engine.py:562: in test_round_result_rejects_non_positive_weights
    calculate_round_result((make_record(make_item(0), True, 1.0, weight),))
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

Failure `-1`:

```text
tests/test_quiz_engine.py:562: in test_round_result_rejects_non_positive_weights
    calculate_round_result((make_record(make_item(0), True, 1.0, weight),))
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_elapsed_time_validation_decides_on_four_independent_conditions

**Only finite, non-negative, non-bool numbers are valid times.**

- Result: **FAIL** (0 passed, 15 failed, 0 errors, 0 skipped of 15)
- Coverage type: MCDC, BOUNDARY, EQUIVALENCE

Test situation:

Valid numbers (0, -0.0, floats, a huge value) and one group of invalid values for each of the four conditions.

Why this test exists and what it covers:

- Decision: 'is number and not bool and finite and >= 0'. c1-* (not a number) flip condition 1, c2-* (bool is an int subclass) flip condition 2, c3-* flip condition 3, c4-* flip condition 4; every valid value is the all-True vector of the independence pairs.
- Boundary: 0 and -0.0 are valid, -0.001 is not.

Expected result:

True only for the valid group.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| int-zero | FAIL | 0.8 ms |
| float-zero | FAIL | 0.9 ms |
| negative-zero | FAIL | 0.8 ms |
| float | FAIL | 0.9 ms |
| huge-finite | FAIL | 0.8 ms |
| c1-string | FAIL | 0.8 ms |
| c1-null | FAIL | 0.8 ms |
| c1-list | FAIL | 0.8 ms |
| c2-bool-true | FAIL | 1.0 ms |
| c2-bool-false | FAIL | 0.8 ms |
| c3-nan | FAIL | 0.8 ms |
| c3-inf | FAIL | 0.8 ms |
| c3-minus-inf | FAIL | 0.8 ms |
| c4-just-below-zero | FAIL | 0.8 ms |
| c4-negative-int | FAIL | 0.8 ms |

</details>

Failure `int-zero`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `float-zero`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `negative-zero`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `float`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `huge-finite`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c1-string`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c1-null`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c1-list`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c2-bool-true`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c2-bool-false`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c3-nan`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c3-inf`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c3-minus-inf`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c4-just-below-zero`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

Failure `c4-negative-int`:

```text
tests/test_quiz_engine.py:599: in test_elapsed_time_validation_decides_on_four_independent_conditions
    assert _is_valid_elapsed_time(value) is valid
quiz_engine.py:232: in _is_valid_elapsed_time
    raise NotImplementedError("_is_valid_elapsed_time is not implemented yet.")
E   NotImplementedError: _is_valid_elapsed_time is not implemented yet.
```

## test_new_engine_has_not_started

**A fresh engine has a pool but no active round.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, MCDC

Test situation:

The engine is created and nothing else is called.

Why this test exists and what it covers:

- round_result decision 'active or no results': inactive and empty gives (F,T) -> None, the pair partner of the completed-round case.
- current_question decision 'not active' gives None.

Expected result:

Round 1 pending, 24-question pool, no current question or result, no weight, no records, zero points.

Failure ``:

```text
tests/test_quiz_engine.py:617: in test_new_engine_has_not_started
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_start_round_activates_the_first_question

**Starting exposes the 24 shuffled questions and the first one.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, MCDC

Test situation:

start_round() is called on a fresh engine.

Why this test exists and what it covers:

- start decision 'active or results': fresh engine gives (F,F), the passing vector; the two failure vectors are tested separately.

Expected result:

24 questions, current question is the first, weight is the base weight, round_result is still None (active round).

Failure ``:

```text
tests/test_quiz_engine.py:642: in test_start_round_activates_the_first_question
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_starting_twice_or_after_a_finished_round_is_rejected

**start_round() is only valid once.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

A second start while active, and a start after a completed round.

Why this test exists and what it covers:

- Decision 'self._active or self._round_results': active -> (T,-); completed -> (F,T); fresh -> (F,F) passes (see the start test).

Expected result:

RuntimeError 'already started' both times.

Failure ``:

```text
tests/test_quiz_engine.py:663: in test_starting_twice_or_after_a_finished_round_is_rejected
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_submitting_before_start_or_after_the_round_is_rejected

**Answers need an active round with an unanswered question.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

Submit before start and after the 24th answer.

Why this test exists and what it covers:

- True branch of 'question is None' for both inactive situations.

Expected result:

RuntimeError 'no unanswered question'.

Failure ``:

```text
tests/test_quiz_engine.py:682: in test_submitting_before_start_or_after_the_round_is_rejected
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_answers_must_follow_the_question_order

**Duplicate or out-of-order answers are rejected.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

The first question is answered, then it is answered again, and a later question is answered out of turn.

Why this test exists and what it covers:

- Protects question/result alignment; state must not change on failure.

Expected result:

ValueError 'current question'; answered_count stays 1.

Failure ``:

```text
tests/test_quiz_engine.py:702: in test_answers_must_follow_the_question_order
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_engine_rejects_invalid_elapsed_times_without_recording

**Invalid response times never become answers.**

- Result: **FAIL** (0 passed, 6 failed, 0 errors, 0 skipped of 6)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

Negative, NaN, infinite, boolean, string, and null times.

Why this test exists and what it covers:

- True branch of the elapsed-time check in submit_answer.

Expected result:

ValueError 'Elapsed'; no answer is recorded.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| -1.0 | FAIL | 0.8 ms |
| nan | FAIL | 0.9 ms |
| inf | FAIL | 0.9 ms |
| True | FAIL | 0.8 ms |
| 2 | FAIL | 0.8 ms |
| None | FAIL | 0.9 ms |

</details>

Failure `-1.0`:

```text
tests/test_quiz_engine.py:722: in test_engine_rejects_invalid_elapsed_times_without_recording
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `nan`:

```text
tests/test_quiz_engine.py:722: in test_engine_rejects_invalid_elapsed_times_without_recording
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `inf`:

```text
tests/test_quiz_engine.py:722: in test_engine_rejects_invalid_elapsed_times_without_recording
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `True`:

```text
tests/test_quiz_engine.py:722: in test_engine_rejects_invalid_elapsed_times_without_recording
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `2`:

```text
tests/test_quiz_engine.py:722: in test_engine_rejects_invalid_elapsed_times_without_recording
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `None`:

```text
tests/test_quiz_engine.py:722: in test_engine_rejects_invalid_elapsed_times_without_recording
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_answer_normalisation_and_invalid_answers

**Answers are normalised; anything else counts as wrong.**

- Result: **FAIL** (0 passed, 13 failed, 0 errors, 0 skipped of 13)
- Coverage type: MCDC, BRANCH, BOUNDARY, EQUIVALENCE

Test situation:

Lower-case and padded labels, labels next to the A-D range, and values of the wrong type.

Why this test exists and what it covers:

- Decision 'isinstance(answer, str) and normalised in A-D': non-strings give (F,-); strings outside the labels give (T,F); valid labels give (T,T) - the independence pairs of both conditions.
- Boundary: '@' and 'E' sit just outside the label range.

Expected result:

selected_answer is the upper-case label or None; correct only when it equals the question's correct label.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| lowercase | FAIL | 0.9 ms |
| padded | FAIL | 0.9 ms |
| tab-newline | FAIL | 0.8 ms |
| uppercase | FAIL | 0.9 ms |
| empty | FAIL | 0.9 ms |
| e | FAIL | 0.9 ms |
| at-sign | FAIL | 1.2 ms |
| two-letters | FAIL | 0.9 ms |
| null | FAIL | 0.9 ms |
| int | FAIL | 0.9 ms |
| list | FAIL | 0.9 ms |
| dict | FAIL | 1.1 ms |
| bytes | FAIL | 0.9 ms |

</details>

Failure `lowercase`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `padded`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `tab-newline`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `uppercase`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `empty`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `e`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `at-sign`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `two-letters`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `null`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `int`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `list`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `dict`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `bytes`:

```text
tests/test_quiz_engine.py:762: in test_answer_normalisation_and_invalid_answers
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_round_completes_after_the_last_answer

**The 24th answer finishes the round and stores its result.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, MCDC

Test situation:

All 24 questions answered correctly at 2.0 s each.

Why this test exists and what it covers:

- round_result decision 'active or no results': completed round gives (F,F) -> returns the result; mid-round gives (T,-) -> None.

Expected result:

round_result has 24 correct answers; no current question; the round count is 1 and round_number advances to 2.

Failure ``:

```text
tests/test_quiz_engine.py:782: in test_round_completes_after_the_last_answer
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_continuing_requires_a_finished_round

**continue_round() is only valid after a completed round.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: MCDC, BRANCH

Test situation:

Continue before starting and in the middle of a round.

Why this test exists and what it covers:

- Decision 'active or no results': mid-round gives (T,-), unstarted gives (F,T), a completed round gives (F,F) and continues (next tests).

Expected result:

RuntimeError 'completed round is required'.

Failure ``:

```text
tests/test_quiz_engine.py:809: in test_continuing_requires_a_finished_round
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_replay_repeats_the_same_24_questions_and_adapts_weights

**Round 2 repeats the questions; a miss or slow answer adds a point.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION, MCDC

Test situation:

Round 1: question 0 wrong, question 1 correct in exactly 10 s, question 2 correct in 9.9 s, all others correct in 2 s. Round 2 follows.

Why this test exists and what it covers:

- The previous-round lookup supplies the adaptive weight through current_weight and the recorded weight.
- Boundary: 10.0 s (+1) versus 9.9 s (+0).

Expected result:

Same 24 ids in round 2; weights are base+1, base+1, base, base... and round 2 is round_number 2 with its own empty progress.

Failure ``:

```text
tests/test_quiz_engine.py:831: in test_replay_repeats_the_same_24_questions_and_adapts_weights
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_weights_reset_when_the_previous_round_was_good

**An extra point lasts one round only.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, BOUNDARY

Test situation:

Question 0 is missed in round 1, answered well in round 2, and asked again in round 3.

Why this test exists and what it covers:

- The 'previous round' is always the immediately preceding one.

Expected result:

Weights of question 0 over the rounds: base, base+1, base.

Failure ``:

```text
tests/test_quiz_engine.py:860: in test_weights_reset_when_the_previous_round_was_good
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_live_points_follow_the_answers_of_the_active_round

**round_points and current_records track the active round.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

Two answers (one right, one wrong) in a fresh round.

Why this test exists and what it covers:

- The UI shows 'points so far' from earned and attempted weights.

Expected result:

earned = weight of the right answer, attempted = both weights, and current_records holds both records in order.

Failure ``:

```text
tests/test_quiz_engine.py:885: in test_live_points_follow_the_answers_of_the_active_round
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_final_statistics_need_a_completed_round_and_no_active_round

**Statistics exist only between rounds.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BRANCH, EQUIVALENCE

Test situation:

Requested before any round, in the middle of a round, and after a completed round.

Why this test exists and what it covers:

- Active round -> RuntimeError; no completed round -> ValueError from the aggregation; completed -> statistics.

Expected result:

Matching errors, then a GameStatistics with 24 answers.

Failure ``:

```text
tests/test_quiz_engine.py:908: in test_final_statistics_need_a_completed_round_and_no_active_round
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_engine_with_default_random_functions_builds_a_valid_session

**Without injected functions the engine uses random.sample/shuffle.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, INTEGRATION

Test situation:

The real bank with the default (global) random functions.

Why this test exists and what it covers:

- Covers the default arguments of the constructor; only structural properties are asserted because the order is random.

Expected result:

24 unique questions, four per topic.

Failure ``:

```text
tests/test_quiz_engine.py:930: in test_engine_with_default_random_functions_builds_a_valid_session
    engine = QuizEngine(load_questions(QUESTION_FILE))
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_shuffle_function_is_used_for_selection_and_every_round

**Every round reshuffles through the injected function.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT

Test situation:

A counting shuffle function and two rounds.

Why this test exists and what it covers:

- One call for the session selection plus one per round start.

Expected result:

Three calls after two rounds have been started.

Failure ``:

```text
tests/test_quiz_engine.py:947: in test_shuffle_function_is_used_for_selection_and_every_round
    engine = QuizEngine(make_bank(), first, lambda items: calls.append(len(items)))
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_statistics_summarise_a_hand_made_round

**Every aggregate of a known round is computed correctly.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, BRANCH, EQUIVALENCE

Test situation:

Six answers (4 correct) over three topics and all difficulties with times 1, 12, 3, 5, 10, 2 s and weights 1, 3, 1, 2, 3, 1.

Why this test exists and what it covers:

- Totals, mean (5.5 s) and median (4.0 s: mean of the two middle values), fastest/slowest, weighted points (6 of 11 = 55%), best streak (T F T F T T gives 2), per-topic and per-difficulty counts and mean times.

Expected result:

The documented numbers.

Failure ``:

```text
tests/test_quiz_engine.py:987: in test_statistics_summarise_a_hand_made_round
    stats = build_game_statistics([scenario_round()])
tests/test_quiz_engine.py:972: in scenario_round
    return calculate_round_result(records)
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_statistics_list_latest_round_answers_in_order

**The latest round is listed answer by answer for the timeline.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

The six-answer scenario.

Why this test exists and what it covers:

- Numbers start at 1; each entry keeps topic, level, result, time, weight.

Expected result:

Six summaries numbered 1-6 matching the records.

Failure ``:

```text
tests/test_quiz_engine.py:1019: in test_statistics_list_latest_round_answers_in_order
    stats = build_game_statistics([scenario_round()])
tests/test_quiz_engine.py:972: in scenario_round
    return calculate_round_result(records)
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_missed_questions_are_collected_with_correct_answers

**Missed questions come with their correct answer for review.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT, EQUIVALENCE

Test situation:

Two questions were answered wrongly in the scenario round.

Why this test exists and what it covers:

- The review list shows the question, topic, level, miss counts, and the correct label with its text.

Expected result:

Two entries, one miss out of one attempt each, sorted by prompt.

Failure ``:

```text
tests/test_quiz_engine.py:1038: in test_missed_questions_are_collected_with_correct_answers
    stats = build_game_statistics([scenario_round()])
tests/test_quiz_engine.py:972: in scenario_round
    return calculate_round_result(records)
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_slowest_questions_are_limited_to_five_and_sorted

**The slowest-question list holds the five slowest questions.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

Six answered questions; the quickest one (1 s) must be left out.

Why this test exists and what it covers:

- Boundary of the top-five limit: six candidates, five shown.

Expected result:

12, 10, 5, 3, 2 seconds in that order.

Failure ``:

```text
tests/test_quiz_engine.py:1055: in test_slowest_questions_are_limited_to_five_and_sorted
    stats = build_game_statistics([scenario_round()])
tests/test_quiz_engine.py:972: in scenario_round
    return calculate_round_result(records)
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_statistics_over_several_rounds_aggregate_attempts_per_question

**Several rounds are merged per question and per game.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, EQUIVALENCE

Test situation:

The same question set played twice. Question 0 is missed in both rounds, question 1 only in round 1; times differ per round.

Why this test exists and what it covers:

- Attempts and misses are counted per question across rounds; averages use all attempts; round scores stay separate and ordered.

Expected result:

Question 0: 2 of 2 missed; question 1: 1 of 2 missed; the missed list is ordered by miss count then prompt; two RoundStatistics entries.

Failure ``:

```text
tests/test_quiz_engine.py:1074: in test_statistics_over_several_rounds_aggregate_attempts_per_question
    first_round = calculate_round_result(tuple(
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_best_streak_continues_across_a_round_boundary

**The best streak counts correct answers in a row over rounds.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

Round 1 ends with two correct answers and round 2 starts with three; a miss sits before and after.

Why this test exists and what it covers:

- Streak boundaries: an all-wrong game gives 0; the whole-game streak is the longest run in answering order.

Expected result:

Best streak 5; an all-wrong game has streak 0.

Failure ``:

```text
tests/test_quiz_engine.py:1110: in test_best_streak_continues_across_a_round_boundary
    round_one = calculate_round_result(tuple(
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_perfect_game_has_no_review_items_and_full_streak

**A perfect round has no missed questions.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION

Test situation:

The engine plays one round with every answer correct.

Why this test exists and what it covers:

- Upper boundary of every metric: 100 percent, streak 24, nothing missed.

Expected result:

percentage 100, best streak 24, missed list empty, five slowest questions listed, accuracy change None.

Failure ``:

```text
tests/test_quiz_engine.py:1132: in test_perfect_game_has_no_review_items_and_full_streak
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_all_wrong_game_is_reported_as_zero_percent

**A round without a single correct answer is handled.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, INTEGRATION

Test situation:

The engine plays one round with every answer wrong.

Why this test exists and what it covers:

- Lower boundary of every metric: 0 percent, streak 0, all 24 questions in the review list.

Expected result:

percentages 0, 24 missed questions, topic accuracies all 0.

Failure ``:

```text
tests/test_quiz_engine.py:1154: in test_all_wrong_game_is_reported_as_zero_percent
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_accuracy_change_compares_the_first_and_the_last_round

**Accuracy change = last round minus first round, in points.**

- Result: **FAIL** (0 passed, 3 failed, 0 errors, 0 skipped of 3)
- Coverage type: BOUNDARY, BRANCH, EQUIVALENCE

Test situation:

Round 1 and round 2 with 6, 0, or 3 wrong answers.

Why this test exists and what it covers:

- Improvement, decline, and zero change; a single round has no change (see the perfect-game test).

Expected result:

+25, -25, or 0 percentage points.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| improvement | FAIL | 1.1 ms |
| decline | FAIL | 0.9 ms |
| unchanged | FAIL | 0.9 ms |

</details>

Failure `improvement`:

```text
tests/test_quiz_engine.py:1183: in test_accuracy_change_compares_the_first_and_the_last_round
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `decline`:

```text
tests/test_quiz_engine.py:1183: in test_accuracy_change_compares_the_first_and_the_last_round
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

Failure `unchanged`:

```text
tests/test_quiz_engine.py:1183: in test_accuracy_change_compares_the_first_and_the_last_round
    engine = new_engine()
tests/test_quiz_engine.py:78: in new_engine
    return QuizEngine(bank if bank is not None else make_bank(), first, no_shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```

## test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties

**Best and worst topic are picked by accuracy; ties use list order.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: EQUIVALENCE, BOUNDARY

Test situation:

The scenario round: c_programming 100%, testing and git_github 50%, the others 0% (no answers).

Why this test exists and what it covers:

- Ties resolve to the first topic in SUPPORTED_TOPICS order, which keeps the result deterministic.

Expected result:

Strongest c_programming; weakest versioning_release (first 0%).

Failure ``:

```text
tests/test_quiz_engine.py:1203: in test_strongest_and_weakest_topics_prefer_the_first_topic_on_ties
    stats = build_game_statistics([scenario_round()])
tests/test_quiz_engine.py:972: in scenario_round
    return calculate_round_result(records)
quiz_engine.py:228: in calculate_round_result
    raise NotImplementedError("calculate_round_result is not implemented yet.")
E   NotImplementedError: calculate_round_result is not implemented yet.
```

## test_statistics_reject_an_empty_game

**Statistics need at least one completed round.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, BRANCH

Test situation:

No rounds at all (lower boundary).

Why this test exists and what it covers:

- True branch of 'not rounds'.

Expected result:

ValueError 'at least one completed round'.

Failure ``:

```text
tests/test_quiz_engine.py:1219: in test_statistics_reject_an_empty_game
    build_game_statistics([])
quiz_engine.py:241: in build_game_statistics
    raise NotImplementedError("build_game_statistics is not implemented yet.")
E   NotImplementedError: build_game_statistics is not implemented yet.
```

## test_group_statistics_properties

**Group statistics expose totals and a safe accuracy.**

- Result: **FAIL** (0 passed, 2 failed, 0 errors, 0 skipped of 2)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

A group with 3 correct and 1 incorrect answers, and an empty group.

Why this test exists and what it covers:

- Empty groups show 0 percent instead of dividing by zero.

Expected result:

total 4 and 75 percent; total 0 and 0 percent.

<details><summary>Executions</summary>

| Parameters | Result | Time |
| --- | --- | ---: |
| topic | FAIL | 0.7 ms |
| difficulty | FAIL | 0.7 ms |

</details>

Failure `topic`:

```text
tests/test_quiz_engine.py:1238: in test_group_statistics_properties
    assert (group.total, group.accuracy_percent) == (4, 75)
quiz_engine.py:68: in total
    raise NotImplementedError("TopicStatistics.total is not implemented yet.")
E   NotImplementedError: TopicStatistics.total is not implemented yet.
```

Failure `difficulty`:

```text
tests/test_quiz_engine.py:1238: in test_group_statistics_properties
    assert (group.total, group.accuracy_percent) == (4, 75)
quiz_engine.py:84: in total
    raise NotImplementedError("DifficultyStatistics.total is not implemented yet.")
E   NotImplementedError: DifficultyStatistics.total is not implemented yet.
```

## test_round_statistics_percent_properties

**Round statistics expose accuracy and weighted percentages.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: BOUNDARY, EQUIVALENCE

Test situation:

13 of 24 correct with 20 of 40 points, and an empty round.

Why this test exists and what it covers:

- 13/24 = 54.17% rounds to 54; 20/40 is 50%; empty values show 0%.

Expected result:

54 and 50 percent; 0 and 0 for the empty round.

Failure ``:

```text
tests/test_quiz_engine.py:1254: in test_round_statistics_percent_properties
    assert (round_stats.accuracy_percent, round_stats.weighted_percent) == (54, 50)
quiz_engine.py:102: in accuracy_percent
    raise NotImplementedError("RoundStatistics.accuracy_percent is not implemented yet.")
E   NotImplementedError: RoundStatistics.accuracy_percent is not implemented yet.
```

## test_real_bank_session_runs_end_to_end

**A full game on the real bank produces consistent statistics.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: INTEGRATION, EQUIVALENCE

Test situation:

The shared bank, seeded random selection, two complete rounds with controlled times and one wrong answer in round 1.

Why this test exists and what it covers:

- Cross-checks aggregate numbers against the engine's own records.

Expected result:

48 answers, per-topic totals of 8, matching correct counts and two round scores.

Failure ``:

```text
tests/test_quiz_engine.py:1270: in test_real_bank_session_runs_end_to_end
    engine = QuizEngine(load_questions(QUESTION_FILE), rng.sample, rng.shuffle)
quiz_engine.py:277: in __init__
    raise NotImplementedError("QuizEngine.__init__ is not implemented yet.")
E   NotImplementedError: QuizEngine.__init__ is not implemented yet.
```
