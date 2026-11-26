# Test group: test_tmp_demo

Source: `stage_one/tests/test_tmp_demo.py`  
Run: 2026-11-26 12:46:20 CET (revision de23c6a (working tree has uncommitted changes))

Temporary demo group with failing, erroring, and skipped tests.

**Status: FAIL** - 0 of 3 executions passed across 3 test cases. Not successful: test_fails, test_errors.

| Passed | Failed | Errors | Skipped | Executions |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 1 | 1 | 3 |

`....................` 0/3 passed

| Test case | Coverage | Executions | Status |
| --- | --- | ---: | --- |
| [test_fails](#test_fails) | STATEMENT | 1 | FAIL |
| [test_errors](#test_errors) | STATEMENT | 1 | ERROR |
| [test_skipped](#test_skipped) | STATEMENT | 1 | SKIP |

## test_fails

**Demo failure.**

- Result: **FAIL** (0 passed, 1 failed, 0 errors, 0 skipped of 1)
- Coverage type: STATEMENT

Test situation:

Always fails.

Why this test exists and what it covers:

- Demonstrates how a failure is reported.

Expected result:

Never passes.

Failure ``:

```text
tests/test_tmp_demo.py:17: in test_fails
    assert 1 == 2
E   assert 1 == 2
```

## test_errors

**Demo error.**

- Result: **ERROR** (0 passed, 0 failed, 1 errors, 0 skipped of 1)
- Coverage type: STATEMENT

Test situation:

Fixture raises.

Why this test exists and what it covers:

- Demonstrates how a setup error is reported.

Expected result:

Never runs.

Failure ``:

```text
tests/test_tmp_demo.py:6: in broken
    raise RuntimeError("fixture exploded")
E   RuntimeError: fixture exploded
```

## test_skipped

**Demo skip.**

- Result: **SKIP** (0 passed, 0 failed, 0 errors, 1 skipped of 1)
- Coverage type: STATEMENT

Test situation:

Skipped.

Why this test exists and what it covers:

- Demonstrates how a skipped test is reported.

Expected result:

Not run.
