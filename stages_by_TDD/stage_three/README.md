# Stage Three

Stage Three loads the shared question bank from
[`../quiz_questions.json`](../quiz_questions.json). It runs shuffled rounds,
records response times, adapts question weights, and retires fast, correctly
answered questions without allowing the pool to drop below five. After each
replay confirmation the game reports how many questions were retired and how
many remain. Whole percentages round halves up (12.5% is shown as 13%).

From the repository root:

```bash
bash stage_three/setup_venv.sh
bash stage_three/run_tests.sh   # all tests + coverage + reports
bash stage_three/run_quiz.sh
```

The round engine and tests control the clock and shuffle dependency so timing
and order behavior can be verified without real delays or nondeterministic
assertions.

## Tests and reports

`run_tests.sh` is the single start script. One run executes every test, measures
statement, branch, and MC/DC coverage (100% each is required), and writes the
reports to [`../test_reports/stage_three/`](../test_reports/stage_three/README.md):
Markdown per test group, an MC/DC analysis, and a single-file HTML and PDF
report with the description of every test case. See the
[Testing Guide](../TESTING_GUIDE.md) for the test-documentation format.

| Test group | Unit under test | What it verifies |
| --- | --- | --- |
| `test_question_loader.py` | `load_questions` | Same strict schema as Stage Two (the loader is duplicated per stage): file, JSON, shape, five-question boundary, and every field rule with MC/DC pairs. |
| `test_round_engine.py` | `round_engine` | Pool creation and the five-question minimum, shuffled copies, adaptive weights around the 10-second boundary, round results, strictly-faster-than-average eligibility, and retirement in pool order that never leaves fewer than five questions. |
| `test_quiz_flow.py` | `play_round`, `play_game`, `main` | Order, timing with a fake clock, replay prompts (valid and invalid answers), pool updates over several rounds, the defensive pool guard, default versus injected services, and the entry points. |
