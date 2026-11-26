# Stage One

Stage One is the basic five-question multiple-choice quiz. It normalizes typed
answers (`" b "` counts as `B`), treats empty or invalid input as incorrect,
shows feedback after every question, and prints the final score. Pressing
Ctrl+D or Ctrl+C ends the game cleanly instead of showing a traceback.

From the repository root:

```bash
bash stage_one/setup_venv.sh
bash stage_one/run_tests.sh     # all tests + coverage + reports
bash stage_one/run_quiz.sh
```

## Tests and reports

`run_tests.sh` is the single start script. One run executes every test, measures
statement, branch, and MC/DC coverage (100% each is required), and writes the
reports to [`../test_reports/stage_one/`](../test_reports/stage_one/README.md):
Markdown per test group, an MC/DC analysis, and a single-file HTML and PDF
report with the description of every test case. See the
[Testing Guide](../TESTING_GUIDE.md) for the test-documentation format and the
meaning of each coverage technique.

| Test group | Unit under test | What it verifies |
| --- | --- | --- |
| `test_answer_checking.py` | `is_correct_answer` | All 16 answer/label pairs, case and whitespace variants, malformed text, characters next to the A-D range, and non-string values. |
| `test_scoring_and_data.py` | `calculate_score`, `QUESTIONS` | Empty, single, and full result lists, one-shot iterators, and the structural rules of the built-in questions. |
| `test_quiz_flow.py` | `play_quiz`, `main` | Terminal flow with feedback, empty and one-question quizzes, invalid input types, injected versus default input/output, clean cancel, and the script entry point. |

Stage One has no compound (`and`/`or`) decisions, so MC/DC reduces to the
true/false pair of each single-condition decision; the report states this.
