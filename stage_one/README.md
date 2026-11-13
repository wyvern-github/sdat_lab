# Stage One

Stage One is the basic multiple-choice quiz. Its tests focus on answer
normalization and invalid input, scoring, and the player-visible question and
feedback flow.

From the repository root:

```bash
bash stage_one/setup_venv.sh
bash stage_one/run_tests.sh
bash stage_one/run_quiz.sh
```

## Test explanations

| Test | Why it was created and what it evaluates | A pass means | A failure suggests |
| --- | --- | --- | --- |
| `test_all_answer_choices_are_checked_against_each_correct_answer` | Protects the A-D matching rule from swapped or hard-coded answer labels by checking every answer/correct-label pair. | Only the exact matching label is accepted. | The answer comparison accepts a wrong choice or rejects a correct one. |
| `test_valid_answers_ignore_case_and_surrounding_whitespace` | Covers normal user variations such as lowercase input and whitespace around a valid choice. | Case and surrounding whitespace are normalized consistently. | Valid formatted input is incorrectly marked wrong. |
| `test_malformed_string_answers_are_incorrect` | Prevents empty, multi-character, punctuation, and non-choice strings from being accidentally accepted for any correct label. | Every malformed string is treated as incorrect. | A malformed value can pass answer checking. |
| `test_non_string_answers_are_incorrect_without_crashing_quiz` | Was added to prevent `None`, numbers, collections, bytes, and arbitrary objects from causing string-method crashes in the quiz flow. | Invalid types score as wrong and the question is asked only once. | Input validation crashes, or the quiz retries/asks unexpectedly. |
| `test_calculate_score_returns_correct_and_total_counts` | Checks the basic number-correct and total-count contract. | Both counts match the supplied answers. | Scoring counts or totals are wrong. |
| `test_calculate_score_handles_no_questions` | Defines the empty-input boundary explicitly. | An empty quiz returns zero correct out of zero. | Empty input crashes or yields misleading counts. |
| `test_play_quiz_shows_choices_gives_feedback_and_asks_once_per_question` | Exercises the full terminal interaction with controlled answers, including correct and invalid choices. | Choices, correctness feedback, one prompt per question, and the final score are displayed. | A question is omitted/repeated, feedback is wrong, or the final score is inconsistent. |

Parameterized cases are separate test executions. The current suite reports
63 cases even though this file has seven test functions. See the
[repository testing guide](../TESTING_GUIDE.md) for test-writing principles.
