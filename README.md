# sdat_lab

Default repository for the Software Design and Testing course at Obuda
University.

## Stages

- [Stage One](./stage_one/README.md): basic multiple-choice quiz.
- [Stage Two](./stage_two/README.md): validated JSON bank and weighted quiz.
- [Stage Three](./stage_three/README.md): timed adaptive rounds.
- [Stage Four](./stage_four/README.md): PyQt6 quiz with a statistics dashboard
  (KPIs, topic, difficulty, timing, round, and review views).

## Tests and reports

Each stage has one start script, `stage_X/run_tests.sh`, and
`bash run_all_tests.sh` runs all four. A run executes every test with statement,
branch, and MC/DC coverage and regenerates the committed evidence in
[`test_reports/`](./test_reports/README.md): Markdown reports per test group, an
MC/DC analysis, and a single-file HTML and PDF report per stage that describe
every test case and summarise the results.

For guidance on building, documenting, and running tests, see the
[Testing Guide](./TESTING_GUIDE.md). The shared report tooling lives in
[`qa_tools/`](./qa_tools).
