# Stage Three

Stage Three loads the shared question bank from
[`../quiz_questions.json`](../quiz_questions.json). It runs shuffled rounds,
records response times, adapts question weights, and retires fast, correctly
answered questions without allowing the pool to drop below five.

From the repository root, initialize the environment, run tests, or start the
quiz with:

```bash
bash stage_three/setup_venv.sh
bash stage_three/run_tests.sh
bash stage_three/run_quiz.sh
```

The round engine and tests control the clock and shuffle dependency so timing
and order behavior can be verified without real delays or nondeterministic
assertions.
