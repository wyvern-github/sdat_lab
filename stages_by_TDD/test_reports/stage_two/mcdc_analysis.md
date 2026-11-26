# Stage Two - MC/DC analysis

Run: 2026-11-27 00:01:20 CET (revision 5fc7aac (working tree has uncommitted changes))

Every `and` / `or` expression of the stage source files is instrumented while the tests run. For each condition the report lists an independence pair: two evaluations in which only that condition (among the evaluated ones) differs and the decision outcome flips (masking MC/DC; short-circuited conditions are marked `-`).

**MC/DC coverage: 100.0% (12/12 conditions)**

## stage_two/question_loader.py:72

`not isinstance(question_text, str) or not question_text.strip()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(question_text, str)` | FF -> False; T- -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_question_text_must_be_a_non_empty_string[type-int] | yes |
| C2 | `not question_text.strip()` | FF -> False; FT -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_question_text_must_be_a_non_empty_string[content-empty] | yes |

## stage_two/question_loader.py:78

`not isinstance(options, dict) or set(options) != set(OPTION_LABELS)`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(options, dict)` | FF -> False; T- -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_options_must_be_exactly_the_labels_a_to_d[type-list] | yes |
| C2 | `set(options) != set(OPTION_LABELS)` | FF -> False; FT -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_options_must_be_exactly_the_labels_a_to_d[labels-empty] | yes |

## stage_two/question_loader.py:83

`not isinstance(options[label], str) or not options[label].strip()`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(options[label], str)` | FF -> False; T- -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_each_option_text_must_be_a_non_empty_string[first-label-type-int] | yes |
| C2 | `not options[label].strip()` | FF -> False; FT -> True | test_correct_answer_must_be_one_of_a_to_d[label-after-d]; test_each_option_text_must_be_a_non_empty_string[first-label-content-empty] | yes |

## stage_two/question_loader.py:91

`not isinstance(correct_answer, str) or correct_answer not in OPTION_LABELS`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(correct_answer, str)` | FF -> False; T- -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_correct_answer_must_be_one_of_a_to_d[type-int] | yes |
| C2 | `correct_answer not in OPTION_LABELS` | FF -> False; FT -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_correct_answer_must_be_one_of_a_to_d[label-after-d] | yes |

## stage_two/question_loader.py:98

`not isinstance(difficulty, str) or difficulty not in SUPPORTED_DIFFICULTIES`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(difficulty, str)` | FF -> False; T- -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_difficulty_must_be_easy_medium_or_hard[type-int] | yes |
| C2 | `difficulty not in SUPPORTED_DIFFICULTIES` | FF -> False; FT -> True | test_difficulty_must_be_easy_medium_or_hard[type-int]; test_difficulty_must_be_easy_medium_or_hard[value-empty] | yes |

## stage_two/quiz.py:34

`not isinstance(difficulty, str) or difficulty not in WEIGHTS_BY_DIFFICULTY`

Outcomes observed: True, False

| # | Condition | Independence pair (vector -> outcome) | Tests | Covered |
| ---: | --- | --- | --- | --- |
| C1 | `not isinstance(difficulty, str)` | FF -> False; T- -> True | test_correct_answer_feedback_and_wrong_answer_reveal; test_unsupported_difficulty_raises_value_error[type-int] | yes |
| C2 | `difficulty not in WEIGHTS_BY_DIFFICULTY` | FF -> False; FT -> True | test_correct_answer_feedback_and_wrong_answer_reveal; test_score_propagates_an_invalid_difficulty | yes |
