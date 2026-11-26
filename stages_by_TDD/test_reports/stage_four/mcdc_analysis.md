# Stage Four - MC/DC analysis

Run: 2026-11-27 00:00:53 CET (revision 84787a6 (working tree has uncommitted changes))

Every `and` / `or` expression of the stage source files is instrumented while the tests run. For each condition the report lists an independence pair: two evaluations in which only that condition (among the evaluated ones) differs and the decision outcome flips (masking MC/DC; short-circuited conditions are marked `-`).

**MC/DC coverage: 100.0% (12/12 conditions)**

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
