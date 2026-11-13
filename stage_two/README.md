# Stage Two

Stage Two loads and validates the shared question bank at
[`../quiz_questions.json`](../quiz_questions.json). It asks each question once
and reports the correct-answer count and difficulty-weighted score.

From the repository root:

```bash
bash stage_two/setup_venv.sh
bash stage_two/run_tests.sh
bash stage_two/run_quiz.sh
```

## Question-loader tests

These tests were created to ensure that invalid or incomplete JSON cannot
silently become a partially playable quiz.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_loads_valid_questions_from_json` | Establishes the valid file/schema contract using a temporary, valid five-question bank. | Valid questions are returned intact. | Valid input is rejected or altered. |
| `test_missing_file_raises_clear_error` | Covers the common wrong-path or missing-file startup failure. | A `QuestionDataError` identifies the read failure. | The failure is unclear or leaks an unrelated exception. |
| `test_invalid_json_raises_clear_error` | Protects startup against syntactically malformed JSON. | A parse-specific error is reported. | Malformed data is accepted or the parse failure is obscured. |
| `test_invalid_root_or_too_few_questions_is_rejected` | Checks non-object roots, absent/invalid `questions`, and empty banks. | Invalid roots and an undersized bank are rejected. | Invalid top-level data can proceed into the quiz. |
| `test_missing_question_field_is_rejected` | Checks each required question field: question, options, correct answer, and difficulty. | The loader identifies the question with missing data. | A question with an incomplete schema is accepted. |
| `test_question_text_must_be_nonempty_string` | Covers blank, whitespace-only, null, and numeric question text. | Only non-empty strings are accepted. | Invalid text can cause display or validation errors later. |
| `test_options_must_have_exactly_labels_a_through_d` | Checks absent options, missing labels, and unexpected labels. | Exactly A-D are required. | The quiz can display an incomplete or inconsistent answer set. |
| `test_option_text_must_be_nonempty_string` | Prevents blank answer choices and non-string option values. | Every choice has usable text. | A player can receive a blank or invalid option. |
| `test_correct_answer_must_be_an_a_to_d_label` | Covers invalid, lowercase, empty, and null answer keys. | The correct answer is exactly one supported label. | Scoring can reference a missing or invalid choice. |
| `test_difficulty_must_be_supported` | Checks unsupported and non-string difficulty values before scoring. | Difficulty is one of easy, medium, or hard. | Weight calculation may fail or use an unintended value. |
| `test_non_object_question_is_rejected_without_skipping` | Ensures malformed entries are not silently skipped among valid entries. | The loader reports the exact malformed array position. | A partial bank can hide data corruption. |

## Quiz and scoring tests

These tests protect the answer checker, weighting rules, weighted totals, and
the end-to-end file-backed terminal behavior.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_answer_checking_matches_only_the_correct_label` | Checks all 16 A-D answer/correct-label combinations. | Only an exact label match is correct. | A choice is misclassified. |
| `test_answer_checking_normalizes_case_and_whitespace` | Covers lowercase, surrounding spaces, and line/tab whitespace. | Harmless formatting is normalized. | Valid user input is rejected. |
| `test_invalid_answers_are_incorrect_without_crashing` | Covers malformed strings, null, numeric, and collection values. | Invalid input returns incorrect without crashing. | Input validation raises or accepts invalid data. |
| `test_difficulty_weight` | Verifies the easy/medium/hard point mapping. | Weights remain 1/2/3. | Scores use incorrect difficulty weights. |
| `test_unknown_difficulty_raises_clear_error` | Ensures unsupported values fail explicitly rather than receiving a fallback weight. | A clear `ValueError` is raised. | Invalid difficulty is silently scored. |
| `test_calculate_score_includes_correct_count_earned_and_maximum_points` | Checks the combined count, earned points, and possible points result. | All three values reflect the questions and answers. | One part of the weighted score is wrong. |
| `test_calculate_score_handles_all_incorrect_answers` | Covers the zero-earned-points boundary. | Earned points are zero while maximum points remain available. | Incorrect responses affect possible points incorrectly. |
| `test_calculate_score_handles_all_correct_answers` | Covers the full-credit boundary. | Earned and maximum points match. | Correct answers do not receive their full value. |
| `test_calculate_score_rejects_mismatched_question_and_answer_counts` | Prevents silently truncating unmatched input sequences. | Unequal counts raise a clear `ValueError`. | Some questions or answers are ignored. |
| `test_calculate_score_rejects_empty_quiz` | Defines scoring behavior when there are no questions. | Empty scoring is rejected explicitly. | A meaningless percentage/score is produced. |
| `test_percentage_is_rounded_to_nearest_whole_number` | Checks exact, zero, full, and fractional percentages. | Percentages use nearest-whole-number rounding. | Rounding or boundary percentages are incorrect. |
| `test_percentage_rejects_zero_maximum` | Prevents division by zero for an impossible maximum. | A clear error is raised. | The calculation crashes or returns a fake percentage. |
| `test_file_backed_game_presents_each_question_once_and_shows_weighted_result` | Runs the game against a temporary JSON file with controlled answers. | Every question appears once, feedback is correct, and weighted totals match. | The file-backed flow skips/repeats questions or reports inconsistent results. |
| `test_main_loads_default_question_file_from_any_working_directory` | Protects script-relative loading when launched outside the stage directory. | The shared bank loads independently of the caller's working directory. | Startup depends on the shell's current directory. |
| `test_main_reports_question_file_errors_without_starting_quiz` | Ensures startup errors are visible and gameplay does not continue with missing data. | The error is reported and the quiz is not started. | The application hides the failure or starts without questions. |

The suite currently reports 82 cases. For the general test-design workflow and
result interpretation, see the [Testing Guide](../TESTING_GUIDE.md).
