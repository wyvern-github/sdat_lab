# Stage Two

Stage Two loads and validates the shared question bank at
[`../quiz_questions.json`](../quiz_questions.json). It asks each question once
and reports the correct-answer count and difficulty-weighted score.

From the repository root, initialize the environment, run tests, or start the
quiz with:

```bash
bash stage_two/setup_venv.sh
bash stage_two/run_tests.sh
bash stage_two/run_quiz.sh
```

The loader rejects unreadable or malformed files, fewer than five questions,
missing or blank fields, options other than exactly A-D, invalid correct
labels, and unsupported difficulty values.
