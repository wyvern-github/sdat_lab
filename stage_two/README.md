# Stage Two

Stage Two loads and validates the shared question bank at
[`../quiz_questions.json`](../quiz_questions.json). It asks each question once
and reports the correct-answer count and the difficulty-weighted score
(`easy` 1, `medium` 2, `hard` 3). The percentage is rounded to the nearest
whole number with halves rounding up (12.5% is shown as 13%); Python's
`round()` would give 12 because it rounds halves to even.

Note that the shared bank holds 146 questions, so a full game asks all of them.

From the repository root:

```bash
bash stage_two/setup_venv.sh
bash stage_two/run_tests.sh     # all tests + coverage + reports
bash stage_two/run_quiz.sh
```

## Tests and reports

`run_tests.sh` is the single start script. One run executes every test, measures
statement, branch, and MC/DC coverage (100% each is required), and writes the
reports to [`../test_reports/stage_two/`](../test_reports/stage_two/README.md):
Markdown per test group, an MC/DC analysis, and a single-file HTML and PDF
report with the description of every test case. See the
[Testing Guide](../TESTING_GUIDE.md) for the test-documentation format.

| Test group | Unit under test | What it verifies |
| --- | --- | --- |
| `test_question_loader.py` | `load_questions` | Valid files, unreadable/non-UTF-8/malformed files, root and array shape, the five-question boundary (4 fails, 5 passes), and every field rule with MC/DC pairs for each compound validation decision. |
| `test_quiz_rules.py` | `is_correct_answer`, `difficulty_weight`, `calculate_score`, `calculate_percentage` | Answer normalization, weights, weighted scores, mismatched or empty input, and the percentage rounding boundaries (including exact halves). |
| `test_quiz_flow.py` | `play_quiz`, `main` | File-backed game end to end, 0% and 100% results, invalid input, default versus injected input/output, error exit, clean cancel, and the script entry point. |
