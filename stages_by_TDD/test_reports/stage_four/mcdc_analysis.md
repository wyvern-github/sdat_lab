# Stage Four - MC/DC analysis

Run: 2026-11-27 00:01:06 CET (revision 59f854c (working tree has uncommitted changes))

Every `and` / `or` expression of the stage source files is instrumented while the tests run. For each condition the report lists an independence pair: two evaluations in which only that condition (among the evaluated ones) differs and the decision outcome flips (masking MC/DC; short-circuited conditions are marked `-`).

**MC/DC coverage: 100.0% (26/26 conditions)**

## stage_four/question_loader.py:95

`not isinstance(question_text, str) or not question_text.strip()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(question_text, str)` | FF -> False; T- -> True | test_actions_before_the_game_started_raise_clear_errors; test_question_text_must_be_a_non_empty_string[type-int] | yes |
| C2 | `not question_text.strip()` | FF -> False; FT -> True | test_actions_before_the_game_started_raise_clear_errors; test_question_text_must_be_a_non_empty_string[content-empty] | yes |

## stage_four/question_loader.py:105

`not isinstance(options, dict) or set(options) != set(OPTION_LABELS)`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(options, dict)` | FF -> False; T- -> True | test_actions_before_the_game_started_raise_clear_errors; test_options_must_be_exactly_the_labels_a_to_d[type-list] | yes |
| C2 | `set(options) != set(OPTION_LABELS)` | FF -> False; FT -> True | test_actions_before_the_game_started_raise_clear_errors; test_options_must_be_exactly_the_labels_a_to_d[labels-empty] | yes |

## stage_four/question_loader.py:112

`not isinstance(option, str) or not option.strip()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(option, str)` | FF -> False; T- -> True | test_actions_before_the_game_started_raise_clear_errors; test_each_option_text_must_be_a_non_empty_string[first-label-type-int] | yes |
| C2 | `not option.strip()` | FF -> False; FT -> True | test_actions_before_the_game_started_raise_clear_errors; test_each_option_text_must_be_a_non_empty_string[first-label-content-empty] | yes |

## stage_four/question_loader.py:123

`not isinstance(correct_answer, str) or correct_answer not in OPTION_LABELS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(correct_answer, str)` | FF -> False; T- -> True | test_actions_before_the_game_started_raise_clear_errors; test_correct_answer_must_be_one_of_a_to_d[type-int] | yes |
| C2 | `correct_answer not in OPTION_LABELS` | FF -> False; FT -> True | test_actions_before_the_game_started_raise_clear_errors; test_correct_answer_must_be_one_of_a_to_d[label-after-d] | yes |

## stage_four/question_loader.py:130

`not isinstance(difficulty, str) or difficulty not in SUPPORTED_DIFFICULTIES`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(difficulty, str)` | FF -> False; T- -> True | test_actions_before_the_game_started_raise_clear_errors; test_difficulty_must_be_easy_medium_or_hard[type-int] | yes |
| C2 | `difficulty not in SUPPORTED_DIFFICULTIES` | FF -> False; FT -> True | test_actions_before_the_game_started_raise_clear_errors; test_difficulty_must_be_easy_medium_or_hard[value-empty] | yes |

## stage_four/question_loader.py:138

`not isinstance(topic, str) or topic not in SUPPORTED_TOPICS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(topic, str)` | FF -> False; T- -> True | test_actions_before_the_game_started_raise_clear_errors; test_topic_must_be_one_of_the_six_supported_topics[type-int] | yes |
| C2 | `topic not in SUPPORTED_TOPICS` | FF -> False; FT -> True | test_actions_before_the_game_started_raise_clear_errors; test_topic_must_be_one_of_the_six_supported_topics[value-capitalised] | yes |

## stage_four/quiz_engine.py:188

`not isinstance(difficulty, str) or difficulty not in WEIGHTS_BY_DIFFICULTY`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(difficulty, str)` | FF -> False; T- -> True | test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-correct-exactly-10s]; test_unsupported_difficulty_raises_value_error[type-dict] | yes |
| C2 | `difficulty not in WEIGHTS_BY_DIFFICULTY` | FF -> False; FT -> True | test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-correct-exactly-10s]; test_unsupported_difficulty_raises_value_error[value-capital] | yes |

## stage_four/quiz_engine.py:218

`question['difficulty'] == difficulty and question['question'].casefold() not in selected_texts`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `question['difficulty'] == difficulty` | F- -> False; TT -> True | test_a_misbehaving_sampler_is_rejected[empty-result]; test_a_misbehaving_sampler_is_rejected[empty-result] | yes |
| C2 | `question['question'].casefold() not in selected_texts` | TF -> False; TT -> True | test_prompt_already_chosen_for_another_topic_is_skipped; test_a_misbehaving_sampler_is_rejected[empty-result] | yes |

## stage_four/quiz_engine.py:251

`len(selected) != 1 or selected[0] not in candidates`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `len(selected) != 1` | FF -> False; T- -> True | test_a_topic_below_four_questions_is_rejected[0]; test_a_misbehaving_sampler_is_rejected[empty-result] | yes |
| C2 | `selected[0] not in candidates` | FF -> False; FT -> True | test_a_topic_below_four_questions_is_rejected[0]; test_a_misbehaving_sampler_is_rejected[foreign-question] | yes |

## stage_four/quiz_engine.py:287

`previous_record is None or previous_record.question.question_id != question.question_id`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `previous_record is None` | FF -> False; T- -> True | test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-correct-exactly-10s]; test_weight_ignores_missing_or_foreign_previous_records | yes |
| C2 | `previous_record.question.question_id != question.question_id` | FF -> False; FT -> True | test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-correct-exactly-10s]; test_weight_ignores_missing_or_foreign_previous_records | yes |

## stage_four/quiz_engine.py:292

`not previous_record.correct or previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not previous_record.correct` | FF -> False; T- -> True | test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-correct-instant]; test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-missed-and-slow-still-plus-one] | yes |
| C2 | `previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS` | FF -> False; FT -> True | test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-correct-instant]; test_adaptive_weight_adds_one_point_for_a_miss_or_a_slow_answer[easy-1-correct-exactly-10s] | yes |

## stage_four/quiz_engine.py:326

`isinstance(value, (int, float)) and (not isinstance(value, bool)) and isfinite(value) and (value >= 0)`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `isinstance(value, (int, float))` | F--- -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c1-list]; test_best_streak_continues_across_a_round_boundary | yes |
| C2 | `not isinstance(value, bool)` | TF-- -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c2-bool-false]; test_best_streak_continues_across_a_round_boundary | yes |
| C3 | `isfinite(value)` | TTF- -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c3-inf]; test_best_streak_continues_across_a_round_boundary | yes |
| C4 | `value >= 0` | TTTF -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c4-just-below-zero]; test_best_streak_continues_across_a_round_boundary | yes |
