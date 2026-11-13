# Stage Three

Stage Three loads the shared question bank from
[`../quiz_questions.json`](../quiz_questions.json). It runs shuffled rounds,
records response times, adapts question weights, and retires fast, correctly
answered questions without allowing the pool to drop below five.

From the repository root:

```bash
bash stage_three/setup_venv.sh
bash stage_three/run_tests.sh
bash stage_three/run_quiz.sh
```

The round engine and tests control the clock and shuffle dependency so timing
and order behavior can be verified without real delays or nondeterministic
assertions.

## Question-loader tests

These tests were created to make malformed or incomplete shared question data
fail clearly before a round begins.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_loads_valid_json_questions` | Establishes that a valid five-question JSON bank is accepted and returned. | Valid records are preserved. | The loader rejects or changes supported input. |
| `test_missing_file_raises_clear_error` | Covers a missing file or wrong path. | The read problem is reported as `QuestionDataError`. | The error is unclear or leaks an unrelated exception. |
| `test_invalid_json_raises_clear_error` | Protects startup from malformed JSON syntax. | A parse-specific error is raised. | Invalid JSON is accepted or the parse failure is obscured. |
| `test_invalid_root_or_too_few_questions_is_rejected` | Checks wrong root types, invalid `questions`, and an empty bank. | An invalid top-level structure or insufficient bank is rejected. | Invalid input can reach the game flow. |
| `test_fewer_than_five_questions_is_rejected` | Locks down the minimum needed to support adaptive retirement. | A four-question bank fails with a minimum-count error. | A round could begin below the game minimum. |
| `test_missing_required_question_field_is_rejected` | Checks missing question text, options, correct label, and difficulty. | The loader identifies the missing field and record. | An incomplete record is accepted. |
| `test_question_text_must_be_a_nonempty_string` | Covers blank, whitespace-only, null, and numeric question text. | Question prompts are usable strings. | Invalid prompts can fail or display blankly. |
| `test_options_must_have_exactly_a_through_d` | Checks malformed maps, missing labels, and unexpected labels. | Exactly A-D are required. | The answer set cannot be presented consistently. |
| `test_option_values_must_be_nonempty_strings` | Covers blank and non-string answer text. | Each answer option is displayable text. | Empty or invalid options enter gameplay. |
| `test_invalid_correct_answer_is_rejected` | Covers unsupported, lowercase, and null answer labels. | Correct answers use exactly A-D. | Scoring can reference an invalid option. |
| `test_unsupported_difficulty_is_rejected` | Prevents unknown difficulty values from reaching scoring. | Only easy, medium, and hard are accepted. | Weight calculation may fail or use an unintended default. |
| `test_malformed_question_is_not_silently_skipped` | Places a non-object among otherwise valid questions. | The loader rejects the exact bad position. | A corrupt bank can be partially accepted. |

## Round-engine tests

These tests protect the pure round rules independently of terminal I/O.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_round_order_can_be_shuffled_deterministically_and_contains_each_item_once` | Uses a deterministic reverse shuffle to check order, membership, and input immutability. | The round contains each question once and leaves the pool unchanged. | Shuffling drops, duplicates, or mutates pool items. |
| `test_question_pool_requires_at_least_five_questions` | Checks the initial pool minimum. | Four questions are rejected. | An invalidly small quiz can start. |
| `test_round_preparation_rejects_pool_with_fewer_than_five_questions` | Checks the minimum at round preparation as well as pool creation. | A short active pool cannot start a round. | A later round bypasses the minimum. |
| `test_round_result_average_includes_incorrect_answers_and_keeps_each_record` | Ensures response-time averages include every answer and results retain the records. | Accuracy, weighted totals, average time, and record details agree. | Incorrect-answer timing or result data is lost. |
| `test_only_correct_answers_strictly_faster_than_average_are_eligible` | Covers the retirement predicate at and around the average-time boundary. | Only correct answers strictly below the average are eligible. | Wrong or equal/slower answers can be retired. |
| `test_retirement_can_leave_exactly_five_and_uses_pool_order` | Checks that eligible questions are retired in stable pool order. | The pool reaches five without changing the order of survivors. | Retirement order is unstable or too many remain. |
| `test_retirement_keeps_five_when_all_candidates_would_leave_fewer` | Exercises a round with more eligible questions than may be removed. | At least five questions remain. | The active pool can fall below its required minimum. |
| `test_pool_with_five_questions_does_not_retire_any_question` | Defines retirement behavior at the minimum boundary. | A five-question pool stays intact. | The next round becomes too small. |
| `test_retired_question_does_not_return_in_a_later_pool` | Verifies that a retired question remains retired in subsequent rounds. | Later pool updates do not reintroduce it. | Retirement is not persistent. |
| `test_next_round_weight_increases_once_for_a_miss_or_slow_answer` | Covers correct-fast, correct-slow, and incorrect response cases at the ten-second threshold. | Only a miss or response of at least ten seconds adds one point. | The threshold or single-increment rule is wrong. |
| `test_next_round_weight_uses_only_the_immediately_previous_result` | Prevents stale results from affecting a question's later weight. | Only the immediately preceding round determines the increment. | Older misses/slow answers continue to accumulate. |
| `test_round_result_rejects_negative_elapsed_time` | Protects averages and retirement from invalid timing data. | Negative response time raises a clear error. | Invalid timing is silently scored. |

## Quiz-flow tests

These tests use injected input, output, clock, and shuffle functions to verify
the terminal controller without real waiting or random outcomes.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_play_round_shuffles_once_and_records_timing_and_invalid_answers` | Exercises a round with deterministic order, timed responses, and an invalid answer. | Order, correctness, weights, average time, and displayed score agree. | The controller loses timing/answer data or presents incorrect feedback. |
| `test_play_game_replays_with_updated_pool_and_never_returns_retired_questions` | Runs two rounds and tracks both shuffled pools. | Replay uses the updated pool, preserves weights, and omits retired items. | Replay restarts from stale questions or loses adaptive scoring. |
| `test_invalid_replay_answer_is_reprompted` | Covers malformed yes/no input at the replay decision. | The player is reprompted and the game exits only on a valid response. | Invalid replay input accidentally starts or stops the game. |
| `test_main_loads_shared_question_file_from_an_unrelated_working_directory` | Protects default question-file resolution from shell-directory dependence. | The shared bank loads when launched elsewhere. | The app only works from the repository or stage directory. |
| `test_main_reports_shared_question_file_errors_without_starting_game` | Covers startup with a missing bank. | The failure is reported and no round starts. | The app hides the error or starts without validated data. |

The suite currently reports 51 cases. For general test-writing guidance, see
the [Testing Guide](../TESTING_GUIDE.md).
