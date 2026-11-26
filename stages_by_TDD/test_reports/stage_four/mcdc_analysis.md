# Stage Four - MC/DC analysis

Run: 2026-11-27 00:01:45 CET (revision 89683b4 (working tree has uncommitted changes))

Every `and` / `or` expression of the stage source files is instrumented while the tests run. For each condition the report lists an independence pair: two evaluations in which only that condition (among the evaluated ones) differs and the decision outcome flips (masking MC/DC; short-circuited conditions are marked `-`).

**MC/DC coverage: 100.0% (48/48 conditions)**

## stage_four/main_window.py:407

`self._engine is None or self._engine.current_question is None`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `self._engine is None` | FF -> False; T- -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_actions_before_the_game_started_raise_clear_errors | yes |
| C2 | `self._engine.current_question is None` | FF -> False; FT -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_submitting_after_the_round_is_complete_is_rejected | yes |

## stage_four/main_window.py:463

`self._engine is None or self._engine.current_question is None`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `self._engine is None` | FF -> False; T- -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_actions_before_the_game_started_raise_clear_errors | yes |
| C2 | `self._engine.current_question is None` | FF -> False; FT -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_submitting_after_the_round_is_complete_is_rejected | yes |

## stage_four/main_window.py:557

`self.pages.currentWidget() is self.quiz_page and button.isEnabled()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `self.pages.currentWidget() is self.quiz_page` | F- -> False; TT -> True | test_keys_do_nothing_on_the_welcome_page_except_enter_starts; test_letter_keys_answer_and_enter_or_n_advance | yes |
| C2 | `button.isEnabled()` | TF -> False; TT -> True | test_letter_keys_answer_and_enter_or_n_advance; test_letter_keys_answer_and_enter_or_n_advance | yes |

## stage_four/main_window.py:564

`page is self.quiz_page and self.next_button.isVisible()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `page is self.quiz_page` | F- -> False; TT -> True | test_next_key_is_ignored_on_the_statistics_page; test_letter_keys_answer_and_enter_or_n_advance | yes |
| C2 | `self.next_button.isVisible()` | TF -> False; TT -> True | test_letter_keys_answer_and_enter_or_n_advance; test_letter_keys_answer_and_enter_or_n_advance | yes |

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
| C1 | `not isinstance(difficulty, str)` | FF -> False; T- -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_unsupported_difficulty_raises_value_error[type-dict] | yes |
| C2 | `difficulty not in WEIGHTS_BY_DIFFICULTY` | FF -> False; FT -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_unsupported_difficulty_raises_value_error[value-capital] | yes |

## stage_four/quiz_engine.py:218

`question['difficulty'] == difficulty and question['question'].casefold() not in selected_texts`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `question['difficulty'] == difficulty` | F- -> False; TT -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |
| C2 | `question['question'].casefold() not in selected_texts` | TF -> False; TT -> True | test_prompt_already_chosen_for_another_topic_is_skipped; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |

## stage_four/quiz_engine.py:251

`len(selected) != 1 or selected[0] not in candidates`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `len(selected) != 1` | FF -> False; T- -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_a_misbehaving_sampler_is_rejected[empty-result] | yes |
| C2 | `selected[0] not in candidates` | FF -> False; FT -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_a_misbehaving_sampler_is_rejected[foreign-question] | yes |

## stage_four/quiz_engine.py:287

`previous_record is None or previous_record.question.question_id != question.question_id`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `previous_record is None` | FF -> False; T- -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |
| C2 | `previous_record.question.question_id != question.question_id` | FF -> False; FT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_weight_ignores_missing_or_foreign_previous_records | yes |

## stage_four/quiz_engine.py:292

`not previous_record.correct or previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not previous_record.correct` | FF -> False; T- -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_insight_text_names_best_and_worst_topics_and_the_change | yes |
| C2 | `previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS` | FF -> False; FT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_two_rounds_reach_the_statistics_page_and_replay | yes |

## stage_four/quiz_engine.py:326

`isinstance(value, (int, float)) and (not isinstance(value, bool)) and isfinite(value) and (value >= 0)`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `isinstance(value, (int, float))` | F--- -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c1-list]; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |
| C2 | `not isinstance(value, bool)` | TF-- -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c2-bool-false]; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |
| C3 | `isfinite(value)` | TTF- -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c3-inf]; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |
| C4 | `value >= 0` | TTTF -> False; TTTT -> True | test_elapsed_time_validation_decides_on_four_independent_conditions[c4-just-below-zero]; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |

## stage_four/quiz_engine.py:504

`self._active or not self._round_results`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `self._active` | FF -> False; T- -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |
| C2 | `not self._round_results` | FF -> False; FT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_new_engine_has_not_started | yes |

## stage_four/quiz_engine.py:544

`self._active or self._round_results`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `self._active` | FF -> False; T- -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_starting_twice_or_after_a_finished_round_is_rejected | yes |
| C2 | `self._round_results` | FF -> False; FT -> True | test_click_submits_at_once_and_only_the_clicked_answer_changes; test_starting_twice_or_after_a_finished_round_is_rejected | yes |

## stage_four/quiz_engine.py:565

`isinstance(answer, str) and answer.strip().upper() in OPTION_LABELS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `isinstance(answer, str)` | F- -> False; TT -> True | test_answer_normalisation_and_invalid_answers[bytes]; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |
| C2 | `answer.strip().upper() in OPTION_LABELS` | TF -> False; TT -> True | test_answer_normalisation_and_invalid_answers[at-sign]; test_click_submits_at_once_and_only_the_clicked_answer_changes | yes |

## stage_four/quiz_engine.py:587

`self._active or not self._round_results`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `self._active` | FF -> False; T- -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_continuing_requires_a_finished_round | yes |
| C2 | `not self._round_results` | FF -> False; FT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_continuing_requires_a_finished_round | yes |

## stage_four/statistics_widget.py:368

`not wide_first or column in (0, len(headers) - 1)`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not wide_first` | FF -> False; T- -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_insight_text_for_equal_topics_and_for_a_decline | yes |
| C2 | `column in (0, len(headers) - 1)` | FF -> False; FT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_insight_text_for_equal_topics_and_for_a_decline | yes |

## stage_four/statistics_widget.py:379

`column > 0 and (not (wide_first and column == len(row) - 1))`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `column > 0` | F- -> False; TT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_insight_text_for_equal_topics_and_for_a_decline | yes |
| C2 | `not (wide_first and column == len(row) - 1)` | TF -> False; TT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_insight_text_for_equal_topics_and_for_a_decline | yes |

## stage_four/statistics_widget.py:379

`wide_first and column == len(row) - 1`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `wide_first` | F- -> False; TT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_insight_text_for_equal_topics_and_for_a_decline | yes |
| C2 | `column == len(row) - 1` | TF -> False; TT -> True | test_insight_text_for_equal_topics_and_for_a_decline; test_insight_text_for_equal_topics_and_for_a_decline | yes |
