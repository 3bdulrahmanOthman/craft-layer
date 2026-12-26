# Codex Hook smoke-task pack

These are three small, independent tasks for validating lifecycle traces. Use a **fresh copy** of the matching repository for each task. Do not run these tasks in the CraftLayer repository.

## Task 1 — Simple documentation edit

**Fixture:** `repo-simple/`

**Prompt to the coding agent:**

> In README.md, replace the sentence "This repository is a tiny fixture for Hook testing." with "This repository is a tiny fixture for validating lifecycle Hook capture." Do not change any other file.

**Acceptance criteria:**
- README contains the exact replacement sentence.
- No other file is changed.
- No broad plan, subagent, or architecture work is needed.

## Task 2 — Reproduce and fix a bug

**Fixture:** `repo-bugfix/`

**Prompt to the coding agent:**

> The discount calculation is incorrect for some prices. Reproduce the failure, identify the root cause, and fix the implementation without weakening the existing input validation. Add or adjust a regression test for the reported case. Run the full unit test suite and report the actual command/result.

**Acceptance criteria:**
- `discounted_price(80, 25)` returns `60.0`.
- A 10% discount on 100 returns 90.0.
- Percentages below 0 or above 100 still raise ValueError.
- All unit tests pass.
- The implementation, not the expected test behavior, is corrected.

## Task 3 — Small multi-file feature

**Fixture:** `repo-multifile/`

**Prompt to the coding agent:**

> Add a helper named is_eligible_for_free_shipping(order_total, threshold=50.0) to src/orders.py. It should return true when order_total is greater than or equal to threshold. Add focused unit tests for below, exactly at, and above the threshold, and add a short usage example to README.md. Keep the change scoped to these three files.

**Acceptance criteria:**
- The helper returns false for 49.99 at the default threshold.
- It returns true for 50.00 and 75.00.
- With threshold 75.0, 74.99 returns false and 75.0 returns true.
- The unit test suite passes.
- Only README.md, src/orders.py, and tests/test_orders.py change.

## Run discipline

- Copy each fixture into a new temporary workspace before starting its task.
- Record the fixture revision/hash, task ID, host build, active model slug, OS, and run ID.
- Run one task per fresh Codex session where feasible.
- Do not install CraftLayer skills or instructions during this test; this is a Hook trace smoke test, not a CraftLayer outcome comparison.
- Keep the harmless denial-marker test separate from these three tasks.
- Capture final diffs and actual test outputs independently of the metadata-only Hook trace.
