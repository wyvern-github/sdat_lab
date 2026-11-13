# Stage Four

Stage Four is a PyQt6 quiz based on the shared
[`../quiz_questions.json`](../quiz_questions.json) bank. It shows a
topic-balanced set of 24 questions (four per topic), records response times,
adapts weights between rounds, and presents final answer and weighted-score
statistics with charts.

The six bank topics are testing, versioning and release, Git and GitHub, C
programming, software architecture, and programming fundamentals. The last
topic preserves the existing Python/general-programming questions rather than
misclassifying them as architecture or removing them from the shared bank.

## Setup, tests, and launch

From the repository root:

```bash
bash stage_four/setup_venv.sh
bash stage_four/run_tests.sh
bash stage_four/run_quiz.sh
```

The setup pins PyQt6 6.7.1, which supports the project's Python 3.9 environment.
The test script uses Qt's offscreen platform, so GUI tests do not require a
visible desktop. The launch script loads the question bank relative to the
script and can be run from any working directory.

## Game flow and scoring

Each session contains four questions from every topic and includes at least one
easy, medium, and hard question per topic. A round shuffles the currently
available session questions. Difficulty scores are 1, 2, and 3 points for
easy, medium, and hard questions. In later rounds, a question gains one point
after a miss or a response taking at least ten seconds. Correct answers that
are strictly faster than the round average can be retired; the active pool
never falls below five questions.

After each round, choose to continue or finish. Final results include correct
and incorrect counts by topic and earned versus maximum weighted points by
round, both as text and as labeled charts.

The pure-Python engine is in `quiz_engine.py`; it does not depend on Qt.
`question_loader.py` validates the full bank, including required topics,
difficulty coverage, unique question text, and answer-label balance.

## Question-loader tests

These tests were created to protect the expanded bank's schema and prevent an
incomplete or imbalanced bank from launching.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_shared_bank_meets_stage_four_topic_and_answer_targets` | Audits the real shared bank's total size, topic coverage/minimums, and answer-label distribution. | The checked-in bank meets the Stage Four targets. | A topic is missing/underfilled or answer labels are imbalanced. |
| `test_missing_file_and_invalid_json_raise_clear_errors` | Covers missing files and malformed JSON syntax. | Both failures become clear `QuestionDataError`s. | Startup cannot explain why the bank failed to load. |
| `test_invalid_root_or_questions_field_is_rejected` | Checks invalid root objects and non-array `questions` values. | Invalid top-level data is rejected. | A malformed file can enter validation as if valid. |
| `test_bank_below_minimum_total_is_rejected` | Protects the 140-question floor. | A bank one below the minimum fails explicitly. | The application launches with an undersized bank. |
| `test_unsupported_question_fields_are_rejected` | Checks invalid topic, difficulty, and correct-answer values. | Unsupported values are rejected by field. | Invalid records can break selection or scoring. |
| `test_missing_topic_is_rejected` | Ensures every Stage Four question is categorized. | A question without a topic is rejected. | An uncategorized question enters the session selector. |
| `test_duplicate_question_text_and_duplicate_options_are_rejected` | Prevents repeated prompts and answer choices that do not distinguish four choices. | Duplicate text/options are rejected. | The same prompt can recur or an item has ambiguous options. |
| `test_topic_minimum_and_per_topic_difficulty_coverage_are_enforced` | Checks the 20-question topic minimum and five-per-difficulty minimum within each topic. | Every topic has sufficient coverage at all difficulties. | The session cannot reliably select a balanced round. |
| `test_correct_answer_labels_must_be_balanced` | Protects the bank from answer-label bias. | A-D counts differ by at most one. | Players can exploit an unintended label pattern. |

## Quiz-engine tests

These tests isolate session selection, timing, adaptive scoring, retirement,
and final aggregation from Qt.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_session_selects_four_unique_questions_per_topic_and_all_difficulties` | Checks a 24-question session with a deterministic sampler. | Each topic contributes four unique questions, including easy/medium/hard. | Topic balance, uniqueness, or difficulty coverage is broken. |
| `test_session_selector_rejects_a_bad_sampler` | Ensures an injected sampler cannot silently return an unusable selection. | Invalid sampler output raises a clear error. | The engine creates a short or malformed session. |
| `test_engine_records_answers_timing_scoring_and_retirement` | Runs a round with one miss and controlled response times, then continues. | Results, average time, retirement, and the next-round weight are consistent. | Round data or adaptive state is lost or misapplied. |
| `test_invalid_answer_types_are_incorrect_and_never_crash` | Covers null, numeric, list, map, malformed, and non-choice answers. | Invalid values are recorded as wrong without crashing. | The engine assumes every answer is a string or accepts invalid input. |
| `test_duplicate_or_out_of_order_submissions_are_rejected` | Prevents submitting one question twice or answering a later question first. | Out-of-order submissions raise a clear error. | Question/result alignment can become corrupt. |
| `test_engine_rejects_invalid_elapsed_times` | Covers negative, NaN, and infinite response times. | Invalid timing data is rejected. | Non-finite values can poison averages or scores. |
| `test_final_statistics_match_topic_answers_and_round_scores` | Checks aggregate accuracy, topic totals, and weighted points. | Final statistics match recorded answers and the completed round. | Summary/chart data can disagree with game results. |
| `test_round_pool_retirement_preserves_five_question_minimum` | Exercises retirement at the lower pool boundary. | The next pool retains five questions. | Adaptive retirement can make a later round unplayable. |
| `test_retirement_requires_correct_response_strictly_faster_than_average` | Checks a response exactly at the average as well as a faster response. | Only a correct answer strictly below average is eligible. | Boundary or correctness rules are wrong. |
| `test_slow_correct_or_fast_incorrect_answer_increases_next_weight` | Covers both adaptive-weight triggers. | A miss or correct response of at least ten seconds adds one point. | The threshold or miss rule is missing. |
| `test_round_result_includes_incorrect_times_and_rejects_invalid_values` | Ensures incorrect responses count in average time and invalid time is rejected. | Timing and weighted result totals use all answers. | Incorrect-answer timing is omitted or invalid timing accepted. |
| `test_statistics_reject_empty_game` | Defines the no-completed-round boundary. | Final aggregation requires at least one round. | Empty results produce invalid summary data. |

## GUI tests

These tests use Qt's offscreen platform and `PyQt6.QtTest.QTest` to exercise
user-visible behavior without real delays or screenshot-specific assertions.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_gui_requires_an_answer_and_prevents_duplicate_submission` | Checks the no-selection message and the disabled submit state after answering. | The UI requires a choice and cannot submit the same question twice. | A player can skip accidentally or double-submit. |
| `test_gui_completes_two_rounds_and_renders_final_statistics` | Exercises a complete two-round session, retirement, finish action, summary labels, and chart rendering. | Round navigation and final text/chart data are available and consistent. | The GUI flow, stats data, labels, or painting fails. |
| `test_startup_error_is_reported_without_starting_the_quiz` | Covers an unavailable question file at startup. | A visible critical message is issued and the app returns an error status. | Startup hides the error or proceeds without questions. |

The suite currently reports 37 cases. For general test-writing guidance, see
the [Testing Guide](../TESTING_GUIDE.md).
