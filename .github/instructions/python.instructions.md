---
applyTo: "**/*.py"
---

# Python instructions

- Keep Python code compatible with Python 3.9.
- Use clear names, focused functions, and explicit types where they improve
  clarity. Keep pure quiz rules separate from file, terminal, clock, and random
  number operations.
- Add or update a focused test before changing behavior. Keep tests beside
  their stage in that stage's `tests/` directory.
- Use pytest and the existing stage test runner. Use `tmp_path` for file
  fixtures and mocks or injected functions for input/output.
- Inject or control time and shuffling in Stage 3 tests; never use real delays
  or assertions that depend on random order.
- Reject invalid input explicitly. Avoid broad exception handling, silent
  defaults, and tests coupled to the current working directory.
- Avoid introducing runtime dependencies when the standard library is
  sufficient.
