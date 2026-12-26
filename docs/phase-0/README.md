# CraftLayer Issue Roadmap

This index links the delivery plan to the GitHub issue tracker. The issues are ordered by phase and dependency; a later phase should not start before its decision gates are satisfied.

## Project coordination
- [#1 — CraftLayer delivery epic](../../issues/1)

## Phase 0 — Source Audit & Baseline
- [#2 — Establish evidence register and plan traceability](../../issues/2)
- [#3 — Audit engineering skill sources](../../issues/3)
- [#4 — Evaluate Cognee as Project Intelligence foundation](../../issues/4)
- [#5 — Audit MCP compatibility across all target hosts](../../issues/5)
- [#6 — Select repeatable no-subscription host/model setup](../../issues/6)
- [#7 — Define the 20–30 task pilot and grading protocol](../../issues/7)
- [#8 — Validate external trace logging on three tasks](../../issues/8)
- [#9 — Run the 30-task native-host baseline](../../issues/9)
- [#10 — Validate problem/evidence value with five developers](../../issues/10)
- [#11 — Synthesize findings and approve MVP boundary](../../issues/11)

**Dependency order:**
1. #2 creates the evidence register and reconciles documentation.
2. #3, #4, #5, #6, and #7 can progress as research workstreams.
3. #8 depends on a host/model and a task/trace schema from #6 and #7.
4. #9 depends on #6, #7, and #8.
5. #10 can run alongside the research/experiment work.
6. #11 is the Phase 0 gate and depends on the findings above.

### Phase 0 artifacts
- [Initial source audit findings](INITIAL_FINDINGS.md) — preliminary Cognee and skill-source findings; explicitly not the final Phase 0 report.
- [Open Vetta capability findings](OPEN_VETTA_INITIAL_FINDINGS.md) — plugin, skills, MCP, lifecycle hooks, permissions, and limitations.

## Phase 1 — Portable Engineering Core & MCP Server
- [#12 — Engineering Entry and adaptive decision policy](../../issues/12)
- [#13 — Package reviewed first-release skills](../../issues/13)
- [#14 — Requirement traceability and evidence-based completion](../../issues/14)
- [#15 — Shared checks and lifecycle hook contracts](../../issues/15)
- [#16 — Handoff, resume, and correction capture](../../issues/16)
- [#24 — Implement the CraftLayer MCP server](../../issues/24)

These issues are gated by the Phase 0 decision in #11. They can be implemented in dependency-aware slices after their owning contracts are agreed.

## Phase 2 — MCP Compatibility & Project Intelligence
- [#17 — Open Vetta plugin](../../issues/17)
- [#18 — Antigravity (AGY) plugin](../../issues/18)
- [#19 — Optional Cognee provider integration](../../issues/19)
- [#25 — Validate MCP on Codex, Claude Code, Cursor, and Qoder](../../issues/25)

Host packages reuse the shared core. #19 is conditional: it proceeds only if #4 recommends adoption and #5 confirms the host path. In AGY, account for the already-existing Cognee plugin and do not duplicate memory hooks or servers.

## Phase 3 — Evaluation & Refinement
- [#20 — Compare Native Host, minimal guidance, Superpowers, and CraftLayer](../../issues/20)
- [#21 — Holdout, regression, and efficiency optimization](../../issues/21)

#21 depends on #20. Report the pilot as exploratory and do not make superiority claims without appropriate evidence.

## Phase 4 — First MCP Release
- [#22 — Prepare the first CraftLayer MCP release](../../issues/22)

## Phase 5 — Native Plugins & Expansion (post-MCP)
- [#23 — Evaluate native plugins/extensions for additional hosts](../../issues/23)

#23 depends on a validated MCP release. Add native integrations and specialist skills only where demand and evaluation justify them.

## Issue types
The repository connection used to create these issues exposes labels but not GitHub's native issue-type field or issue-type management. To keep type visible and consistent, each issue has:
- A title prefix such as `[P0 · RESEARCH]`, `[P1 · CORE]`, `[P2 · INTEGRATION]`, `[P3 · EVALUATION]`, or `[P4 · RELEASE]`.
- A `## Type` section inside the issue body.
- Existing repository labels (`enhancement` and/or `documentation`) for filtering.

This is an explicit representation of type, not a claim that GitHub native issue types were set.
