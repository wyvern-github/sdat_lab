# Stage Four

Stage Four is a PyQt6 quiz based on the shared
[`../quiz_questions.json`](../quiz_questions.json) bank. It shows a
topic-balanced set of 24 questions (four per topic), records response times,
adapts weights between rounds, and presents cumulative statistics after every
round.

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

The setup pins PyQt6 6.7.1 and PyQt6-Charts 6.7.0, which support the project's
Python 3.9 environment. The test script uses Qt's offscreen platform, so GUI
tests do not require a visible desktop. The launch script loads the question
bank relative to the script and can be run from any working directory.

## Game flow and scoring

Each round contains 24 questions: four from every topic, including at least one
easy, medium, and hard question per topic. "Play again" repeats the same
session, keeping progress at 0–24 for every round. Difficulty scores are 1, 2,
and 3 points for easy, medium, and hard questions. In later rounds, a question
gains one point after a miss or a response taking at least ten seconds.

After question 24, the app opens statistics immediately. The always-visible
progress bar is full, and the statistics aggregate all completed rounds. The
dashboard uses a pie chart for overall accuracy, a grouped bar chart for topic
results, and a cumulative weighted-points chart. "Play again" starts the
next round; it does not appear until the current round's statistics are shown.

Clicking an answer submits it immediately and shows correctness feedback (or
the correct answer). Unselected answers stay grey with white text; only the
hovered answer gets a subtle lighter-grey background. After submission, only
the selected answer changes to dark green for correct or dark red for
incorrect, with white text. Its radio indicator remains visible. Feedback has
reserved space and does not move the question or answers. Click "Next question"
to continue; no separate submit action is needed.
Long questions fit a centered, fixed-height area above the choices without
moving the answer controls. The default window is 1000x760, with the statistics
controls kept visible at the minimum window size.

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

These tests isolate session selection, timing, adaptive scoring, and
cumulative aggregation from Qt.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_session_selects_four_unique_questions_per_topic_and_all_difficulties` | Checks a 24-question session with a deterministic sampler. | Each topic contributes four unique questions, including easy/medium/hard. | Topic balance, uniqueness, or difficulty coverage is broken. |
| `test_session_selector_rejects_a_bad_sampler` | Ensures an injected sampler cannot silently return an unusable selection. | Invalid sampler output raises a clear error. | The engine creates a short or malformed session. |
| `test_round_preparation_requires_fixed_24_question_session` | Rejects an undersized active round before it can conflict with fixed progress. | Only a 24-question round can start. | Round length and progress can diverge. |
| `test_engine_repeats_session_with_adaptive_scoring` | Runs a round with one miss and controlled response times, then starts another. | The same 24 questions are available, cumulative round results are retained, and the previous response affects the next weight. | Round length changes or adaptive state/statistics are lost. |
| `test_invalid_answer_types_are_incorrect_and_never_crash` | Covers null, numeric, list, map, malformed, and non-choice answers. | Invalid values are recorded as wrong without crashing. | The engine assumes every answer is a string or accepts invalid input. |
| `test_duplicate_or_out_of_order_submissions_are_rejected` | Prevents submitting one question twice or answering a later question first. | Out-of-order submissions raise a clear error. | Question/result alignment can become corrupt. |
| `test_engine_rejects_invalid_elapsed_times` | Covers negative, NaN, and infinite response times. | Invalid timing data is rejected. | Non-finite values can poison averages or scores. |
| `test_final_statistics_match_topic_answers_and_round_scores` | Checks aggregate accuracy, topic totals, and weighted points. | Final statistics match recorded answers and the completed round. | Summary/chart data can disagree with game results. |
| `test_slow_correct_or_fast_incorrect_answer_increases_next_weight` | Covers both adaptive-weight triggers. | A miss or correct response of at least ten seconds adds one point. | The threshold or miss rule is missing. |
| `test_round_result_includes_incorrect_times_and_rejects_invalid_values` | Ensures incorrect responses count in average time and invalid time is rejected. | Timing and weighted result totals use all answers. | Incorrect-answer timing is omitted or invalid timing accepted. |
| `test_statistics_reject_empty_game` | Defines the no-completed-round boundary. | Final aggregation requires at least one round. | Empty results produce invalid summary data. |

## GUI tests

These tests use Qt's offscreen platform and `PyQt6.QtTest.QTest` to exercise
user-visible behavior without real delays or screenshot-specific assertions.

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_answer_click_submits_immediately_and_shows_correction` | Checks that hover alone gives a subtle grey highlight, only the submitted answer gets the correct green/wrong red state, the radio selection is visible, and feedback does not move the question or choices. It also checks correction feedback and one-click advance. | Other options retain the grey/white default, the chosen result is clear, and the answer area stays fixed. | Unselected options change color, result colors/readability or radio selection fail, layout shifts, or correction/advance flow breaks. |
| `test_long_question_resizes_above_answers_without_moving_them` | Uses an overlong prompt to verify adaptive font sizing inside the question area. | The full prompt fits while the answer controls stay in place. | Long text is clipped or pushes the choices out of position. |
| `test_gui_completes_two_rounds_and_renders_final_statistics` | Completes two fixed-length rounds, checks immediate statistics, the full progress bar, delayed Round 2 label, cumulative chart data, and controls at minimum window size. | The UI transitions, cumulative charts, and bottom controls remain usable. | Progress, round navigation, statistics, or control visibility is inconsistent. |
| `test_startup_error_is_reported_without_starting_the_quiz` | Covers an unavailable question file at startup. | A visible critical message is issued and the app returns an error status. | Startup hides the error or proceeds without questions. |

The suite currently reports 37 cases. For general test-writing guidance, see
the [Testing Guide](../TESTING_GUIDE.md).
