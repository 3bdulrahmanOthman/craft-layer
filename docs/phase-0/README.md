# CraftLayer Issue Roadmap

This index links the delivery plan to the GitHub issue tracker. The issues are ordered by phase and dependency; later phases should not start before their decision gates are satisfied.

## Project coordination
- [#1 — CraftLayer delivery epic](../../issues/1)

## Phase 0 — Source Audit & Baseline
- [#2 — Establish evidence register and plan traceability](../../issues/2)
- [#3 — Audit engineering skill sources](../../issues/3)
- [#4 — Evaluate Cognee as Project Intelligence foundation](../../issues/4)
- [#5 — Audit lifecycle Hook capabilities across all target hosts](../../issues/5)
- [#6 — Select repeatable no-subscription host/model setup](../../issues/6)
- [#7 — Define the 20–30 task pilot and grading protocol](../../issues/7)
- [#8 — Validate external trace logging on three tasks](../../issues/8)
- [#9 — Run the 30-task native-host baseline](../../issues/9)
- [#10 — Validate problem/evidence value with five developers](../../issues/10)
- [#11 — Synthesize findings and approve the Hook-first MVP boundary](../../issues/11)

**Dependency order:**
1. #2 creates the evidence register and reconciles documentation.
2. #3, #4, #5, #6, and #7 can progress as research workstreams.
3. #8 depends on a host/model and a task/trace schema from #6 and #7.
4. #9 depends on #6, #7, and #8.
5. #10 can run alongside the research/experiment work.
6. #11 is the Phase 0 gate and depends on the findings above.

### Phase 0 artifacts
- [Initial source audit findings](INITIAL_FINDINGS.md) — preliminary Cognee and skill-source findings; not the final Phase 0 report.
- [Open Vetta capability findings](OPEN_VETTA_INITIAL_FINDINGS.md) — plugin, Skills, MCP, lifecycle Hooks, permissions, and limitations.
- [Baseline evaluation protocol](BASELINE_EVALUATION_PROTOCOL.md) — task profiles, trace schema, grading, and pilot limitations.
- [Hook audit and first-host selection](HOOK_AUDIT_AND_FIRST_HOST.md) — source-documented host comparison and provisional Codex CLI on Windows smoke-test choice.
- [Codex Hook smoke-test protocol](CODEX_HOOK_SMOKE_TEST.md) — setup, three smoke tasks, harmless denial test, and failure cases.
- [Privacy-minimizing Hook probe](../../scripts/phase0/codex_hook_probe.py) — temporary metadata-only recorder; not the CraftLayer Engine.
- [Three reproducible Hook smoke tasks](../../evals/phase0/codex-hook-smoke/tasks/TASKS.md) — simple edit, intentional bug fix, and multi-file feature.

## Phase 1 — Shared Engineering Engine
- [#12 — Engineering Entry and adaptive decision policy](../../issues/12)
- [#13 — Package reviewed first-release procedures](../../issues/13)
- [#14 — Implement requirement traceability and evidence records](../../issues/14)
- [#15 — Define shared Hook contracts and portable validators](../../issues/15)
- [#16 — Implement project state, handoff, resume, and correction capture](../../issues/16)
- [#24 — Build the shared CraftLayer Engine and local invocation interface](../../issues/24)

All logic stays in one host-neutral Engine. No host-specific policy forks.

## Phase 2 — Initial Host Hook Bridges
- [#25 — Integrate and validate Hooks across Codex, Claude Code, Cursor, and Qoder](../../issues/25)
- [#17 — Integrate and validate the Open Vetta Hook bridge](../../issues/17)
- [#18 — Integrate and validate the Antigravity (AGY) Hook bridge](../../issues/18)

Start with the Phase 0 baseline host, then the next best-supported host. Extend the same event/decision contract; record IDE/CLI/cloud differences, actual blocking behavior, trust requirements, and fail-open/fail-closed semantics.

## Phase 3 — Project Intelligence & Optional MCP
- [#19 — Evaluate and integrate Cognee behind the Project Intelligence provider interface](../../issues/19)
- [#26 — Add an optional MCP knowledge/search interface](../../issues/26)

MCP exposes project decisions, engineering lessons, ADRs, and approved Project Intelligence queries, or provides advisory access to a host without useful Hooks. It is not the enforcement mechanism. Cognee remains conditional on the evidence from #4.

## Phase 4 — Evaluation & Refinement
- [#20 — Compare Native Host, minimal guidance, Superpowers, and CraftLayer with Hooks](../../issues/20)
- [#21 — Run holdout, regression, and efficiency optimization](../../issues/21)

#21 depends on #20. Report the pilot as exploratory and do not make superiority claims without appropriate evidence.

## Phase 5 — First Release & Expansion
- [#22 — Prepare the first CraftLayer release](../../issues/22)
- [#23 — Evaluate further thin host plugin/extension packaging](../../issues/23)

Expand only with validated host capability profiles and user demand. Additional integrations remain thin wrappers around the same Engine.

## Issue types
The repository connection used to create these issues exposes labels but not GitHub's native issue-type field or issue-type management. To keep type visible and consistent, each issue has:
- A title prefix such as [P0 · RESEARCH], [P1 · CORE], [P2 · INTEGRATION], [P3 · EVALUATION], or [P5 · EXPANSION].
- A `## Type` section inside the issue body.
- Existing repository labels for filtering.

This is an explicit representation of type, not a claim that GitHub native issue types were set.
