# Project Guidance and Testing Plan

## Purpose

Prepare reusable repository guidance and a test approach before implementing
Stages 2 and 3. This is a planning document; it does not create the Copilot
skill or instruction files.

## Copilot skill and instruction files

1. Add `.github/copilot-instructions.md` with repository context, the three
   stage boundaries, Python 3.9 compatibility, the TDD requirement, and the
   commands for setting up and running each stage.
2. Add `.github/instructions/python.instructions.md` scoped to Python files.
   Record naming/style expectations, test isolation, dependency constraints,
   and the requirement to inject or control clocks and randomness in tests.
3. Add `.github/skills/quiz-stage-tdd/SKILL.md` describing the stage-aware
   red-green-refactor workflow: identify one requirement, write a focused
   failing test, implement the smallest behavior, refactor, and rerun the
   stage's tests.
4. Keep guidance concise and non-duplicative. Link to `QUIZ_PROJECT.md` as the
   source of functional requirements; do not copy the full specification.
5. Validate each file's frontmatter and scope against the Copilot conventions
   supported by the repository's target environment. Ensure the skill is
   discoverable and its instructions do not conflict with the project brief.

### Guidance acceptance criteria

- The skill and instruction files state that tests precede implementation.
- Python 3.9 and stage-specific virtual environments are reflected accurately.
- Requirements remain traceable to `QUIZ_PROJECT.md`.
- No implementation or test behavior is changed merely by adding guidance.

## Module test-development plan

Use the existing per-stage `pytest` setup and test runner. Keep tests in the
matching `stage_two/tests` or `stage_three/tests` directory. Tests should call
logic directly where practical and use temporary files, injected dependencies,
and captured input/output instead of relying on the current working directory,
real user input, sleeps, or nondeterministic ordering.

### Stage 2 module coverage

- **Question loader:** valid JSON; unreadable and malformed files; invalid
  root shape; fewer than five questions; missing/blank fields; option labels
  other than exactly A-D; invalid correct-answer labels; unsupported
  difficulty. Assert clear errors and that malformed entries are not skipped
  or silently defaulted.
- **Quiz/scoring logic:** answer normalization and rejection; each difficulty
  weight; incorrect answers earning zero; earned and maximum scores; rounded
  percentage; empty/edge score inputs where permitted by the specification.
- **Game integration:** load a temporary question file, present all choices
  once, accept injected answers, and verify correct count and final weighted
  result.

### Stage 3 module coverage

- **Round preparation:** each available question appears once; order can be
  tested deterministically by controlling the shuffle dependency.
- **Timing and result records:** control the clock; record elapsed seconds and
  correctness for valid, invalid, correct, and incorrect answers without
  sleeping.
- **Round analysis and pool management:** average includes every answered
  question; only correct answers strictly faster than average are eligible;
  enforce the five-question minimum at both the exact-five and fewer-than-five
  boundaries.
- **Adaptive weights:** use only the immediately previous round; increase by
  exactly one for a miss or a response of at least 10 seconds, not twice when
  both conditions apply; otherwise use the base difficulty weight.
- **Replay and scoring:** verify accept/decline flows, updated pool and
  weights, per-round correct count, earned score, and maximum score.

## Test execution and completion sequence

1. Confirm stage setup and test scripts run on the available Python version.
2. For every milestone in `QUIZ_PROJECT.md`, add the focused test first and
   observe the expected failure.
3. Implement only enough behavior to pass that test, then refactor with the
   stage suite passing.
4. Run the full stage test command after each milestone and before committing.
5. Keep fixtures local to tests and avoid coupling Stage 2 tests to Stage 3
   behavior.
