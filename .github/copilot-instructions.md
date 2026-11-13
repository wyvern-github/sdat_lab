# Repository instructions

## Project requirements

- Treat [`QUIZ_PROJECT.md`](../QUIZ_PROJECT.md) as the functional source of
  truth. Follow its stage-specific requirements and definition of done.
- Keep each stage self-contained in `stage_one/`, `stage_two/`, and
  `stage_three/`. Do not change an earlier stage to implement a later stage's
  behavior.
- If the brief and current implementation disagree, identify the discrepancy
  and preserve the brief's intended behavior rather than silently changing the
  requirements.

## Development workflow

- Use test-driven development: write and run a focused failing test before
  implementing each behavior, then refactor with tests passing.
- Keep game rules independently testable and terminal input/output at the
  interaction boundary.
- Use the existing per-stage test setup and test runner. The current
  environments use pytest; avoid adding runtime dependencies unless a
  requirement calls for them.
- Keep code compatible with Python 3.9, the available environment.
- In tests, use temporary files and controlled input, time, and randomness.
  Avoid real sleeps, interactive input, and dependence on the caller's working
  directory.

## Per-stage commands

Run commands from the repository root; the scripts locate their own stage
directory:

```bash
bash stage_one/setup_venv.sh
bash stage_one/run_tests.sh

bash stage_two/setup_venv.sh
bash stage_two/run_tests.sh

bash stage_three/setup_venv.sh
bash stage_three/run_tests.sh
```

Read `plans/00-guidance-and-testing.md`, `plans/01-stage-two.md`, and
`plans/02-stage-three.md` for the staged implementation and test plans.
