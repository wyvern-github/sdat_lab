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
