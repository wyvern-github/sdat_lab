# Stage Three - MC/DC analysis

Run: 2026-11-26 23:59:59 CET (revision fdf884e (working tree has uncommitted changes))

Every `and` / `or` expression of the stage source files is instrumented while the tests run. For each condition the report lists an independence pair: two evaluations in which only that condition (among the evaluated ones) differs and the decision outcome flips (masking MC/DC; short-circuited conditions are marked `-`).

**MC/DC coverage: 100.0% (22/22 conditions)**

## stage_three/question_loader.py:72

`not isinstance(question_text, str) or not question_text.strip()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(question_text, str)` | FF -> False; T- -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_question_text_must_be_a_non_empty_string[type-int] | yes |
| C2 | `not question_text.strip()` | FF -> False; FT -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_question_text_must_be_a_non_empty_string[content-empty] | yes |

## stage_three/question_loader.py:78

`not isinstance(options, dict) or set(options) != set(OPTION_LABELS)`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(options, dict)` | FF -> False; T- -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_options_must_be_exactly_the_labels_a_to_d[type-list] | yes |
| C2 | `set(options) != set(OPTION_LABELS)` | FF -> False; FT -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_options_must_be_exactly_the_labels_a_to_d[labels-empty] | yes |

## stage_three/question_loader.py:83

`not isinstance(options[label], str) or not options[label].strip()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(options[label], str)` | FF -> False; T- -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_each_option_text_must_be_a_non_empty_string[first-label-type-int] | yes |
| C2 | `not options[label].strip()` | FF -> False; FT -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_each_option_text_must_be_a_non_empty_string[first-label-content-empty] | yes |

## stage_three/question_loader.py:91

`not isinstance(correct_answer, str) or correct_answer not in OPTION_LABELS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(correct_answer, str)` | FF -> False; T- -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_correct_answer_must_be_one_of_a_to_d[type-int] | yes |
| C2 | `correct_answer not in OPTION_LABELS` | FF -> False; FT -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_correct_answer_must_be_one_of_a_to_d[label-after-d] | yes |

## stage_three/question_loader.py:98

`not isinstance(difficulty, str) or difficulty not in SUPPORTED_DIFFICULTIES`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(difficulty, str)` | FF -> False; T- -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_difficulty_must_be_easy_medium_or_hard[type-int] | yes |
| C2 | `difficulty not in SUPPORTED_DIFFICULTIES` | FF -> False; FT -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_difficulty_must_be_easy_medium_or_hard[value-empty] | yes |

## stage_three/round_engine.py:49

`not isinstance(difficulty, str) or difficulty not in WEIGHTS_BY_DIFFICULTY`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(difficulty, str)` | FF -> False; T- -> True | test_elapsed_time_is_recorded_for_every_kind_of_answer[correct]; test_unsupported_difficulty_is_rejected[type-int] | yes |
| C2 | `difficulty not in WEIGHTS_BY_DIFFICULTY` | FF -> False; FT -> True | test_elapsed_time_is_recorded_for_every_kind_of_answer[correct]; test_unsupported_difficulty_is_rejected[value-capitalised] | yes |

## stage_three/round_engine.py:86

`previous_record is None or previous_record.question.question_id != question.question_id`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `previous_record is None` | FF -> False; T- -> True | test_later_round_weights_come_from_the_previous_round_only; test_elapsed_time_is_recorded_for_every_kind_of_answer[correct] | yes |
| C2 | `previous_record.question.question_id != question.question_id` | FF -> False; FT -> True | test_later_round_weights_come_from_the_previous_round_only; test_record_of_another_question_does_not_change_the_weight | yes |

## stage_three/round_engine.py:91

`not previous_record.correct or previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not previous_record.correct` | FF -> False; T- -> True | test_later_round_weights_come_from_the_previous_round_only; test_later_round_weights_come_from_the_previous_round_only | yes |
| C2 | `previous_record.elapsed_seconds >= SLOW_ANSWER_SECONDS` | FF -> False; FT -> True | test_later_round_weights_come_from_the_previous_round_only; test_later_round_weights_come_from_the_previous_round_only | yes |

## stage_three/round_engine.py:103

`not isfinite(record.elapsed_seconds) or record.elapsed_seconds < 0`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isfinite(record.elapsed_seconds)` | FF -> False; T- -> True | test_elapsed_time_is_recorded_for_every_kind_of_answer[correct]; test_round_result_rejects_invalid_elapsed_times[type-inf] | yes |
| C2 | `record.elapsed_seconds < 0` | FF -> False; FT -> True | test_elapsed_time_is_recorded_for_every_kind_of_answer[correct]; test_round_result_rejects_invalid_elapsed_times[value-just-below-zero] | yes |

## stage_three/round_engine.py:129

`record.correct and record.elapsed_seconds < round_result.average_response_time`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `record.correct` | F- -> False; TT -> True | test_equal_to_average_is_not_faster_than_average[all-wrong]; test_equal_to_average_is_not_faster_than_average[equal-to-average-excluded] | yes |
| C2 | `record.elapsed_seconds < round_result.average_response_time` | TF -> False; TT -> True | test_equal_to_average_is_not_faster_than_average[all-equal-to-average]; test_equal_to_average_is_not_faster_than_average[equal-to-average-excluded] | yes |

## stage_three/round_engine.py:149

`question.question_id in eligible_ids and remaining_count > MINIMUM_QUESTION_COUNT`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `question.question_id in eligible_ids` | F- -> False; TT -> True | test_retirement_follows_pool_order_not_answer_order; test_retirement_follows_pool_order_not_answer_order | yes |
| C2 | `remaining_count > MINIMUM_QUESTION_COUNT` | TF -> False; TT -> True | test_retirement_follows_pool_order_not_answer_order; test_retirement_follows_pool_order_not_answer_order | yes |
