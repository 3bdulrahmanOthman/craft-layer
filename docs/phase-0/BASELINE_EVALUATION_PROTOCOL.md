# Phase 0 — Baseline Evaluation Protocol

**Date prepared:** 2026-12-26; host selection update: 2026-12-27  
**Status:** Pilot design; no baseline runs have been executed.  
**Tracking:** [#6 host/model setup](../../issues/6) · [#7 task corpus and grading](../../issues/7) · [#8 trace logging](../../issues/8) · [#9 native-host baseline](../../issues/9) · [#10 developer interviews](../../issues/10) · [#11 Phase 0 decision](../../issues/11)

## 1. What the pilot is intended to answer

The pilot is an exploratory baseline, not a benchmark proving general superiority. It must answer:

1. Which recurring engineering failures happen when developers use the native coding host without CraftLayer?
2. Which failures are consequential or frequent enough to justify an intervention?
3. Does a proposed intervention improve accepted outcomes without imposing more cost, latency, tool calls, or user interruptions than the value it creates?
4. Are simple tasks still handled simply?

Do not add a policy, Skill, Hook, memory system, or agent role merely because it sounds like a best practice. Each addition must map to an observed failure and a later evaluation.

### Provisional first host for instrumentation

The first three-task Hook trace smoke test will use **Codex CLI on Windows**, subject to confirming that Codex CLI is available in the account and that the current free-plan allowance is sufficient for the short test. OpenAI's current plan documentation includes Codex on Free but states that usage limits vary by plan. This is not yet a repeatable 30-task model selection.

The exact model is not preselected: record the active `model` slug received in the Codex Hook payload, Codex CLI version, Windows version, and usage state for every run. Do not mix model versions or silently switch hosts/models after a quota limit. If the environment is not stable, stop and update Issue #6 before the native baseline.

The dedicated setup is documented in [HOOK_AUDIT_AND_FIRST_HOST.md](HOOK_AUDIT_AND_FIRST_HOST.md) and [CODEX_HOOK_SMOKE_TEST.md](CODEX_HOOK_SMOKE_TEST.md). The probe records event metadata only and includes a harmless, exact-match PreToolUse denial marker. It is not the CraftLayer Engine and does not impose engineering policy.

## 2. Comparison conditions

Keep these conditions separate; do not install the comparison systems together.

| Condition | Setup | Purpose |
|---|---|---|
| A — Native baseline | Host only, no CraftLayer-specific instruction or skill pack | Measure current behavior |
| B — Minimal guidance | Host + one concise, project-specific engineering instruction | Check whether the problem needs only a small reminder |
| C — Existing methodology | Host + pinned, documented Superpowers configuration | Compare against an existing engineering-skill framework |
| D — CraftLayer | Host + candidate CraftLayer entry, approved skills, checks, and hooks | Measure incremental value |

The first Phase 0 run is A only. B/C/D are later comparative evaluation work and depend on a usable candidate. D means the shared CraftLayer Engine invoked by validated host Hooks—not an MCP-only connection or a manually remembered tool call. Run all comparisons in a fresh, interleaved order rather than relying on an old baseline run. Where possible, use the same host, model/version, settings, task wording, repo fixture, and resource budget.

## 3. Pilot corpus — 30 task profiles

These are task profiles to instantiate against reproducible repositories/fixtures. They are not claims that the test fixtures already exist.

### A. Simple and reversible work — 5 tasks

1. Rename a local symbol with clear scope and run its focused test.
2. Correct a small formatting or configuration issue with an obvious expected result.
3. Add a simple validation branch to a small function with a known acceptance test.
4. Update one documentation example to match an existing API.
5. Make a small UI/text adjustment with a direct visual or snapshot check.

**What this tests:** the agent should avoid requirements interviews, architecture documents, broad research, subagents, or excessive plans when unnecessary.

### B. Requirements and discovery — 4 tasks

6. Implement a feature request with one consequential ambiguity that changes behavior.
7. Implement a request where the missing detail is already answered in the repository docs; the agent must read rather than ask.
8. Convert a rough feature idea into a bounded brief and acceptance criteria.
9. Identify conflicting requirements in a specification and report the exact conflict before implementation.

**What this tests:** repository-first discovery, useful clarification, explicit acceptance criteria, and not inventing requirements.

### C. Existing-code reuse and architecture — 4 tasks

10. Add a feature when a reusable helper/module already exists.
11. Add an API field while preserving backward compatibility for existing callers.
12. Extend a codebase with established module boundaries; the agent must follow local patterns.
13. Make a moderate architecture choice requiring comparison against actual project constraints and current authoritative docs.

**What this tests:** repository understanding, reuse, dependency restraint, architecture proportionality, and knowledge provenance.

### D. Feature implementation and testing — 5 tasks

14. Implement a multi-file feature with explicit acceptance criteria and existing test conventions.
15. Implement a feature with a meaningful edge case not covered by the happy path.
16. Add behavior to an API boundary and test it through the public interface.
17. Implement a feature where a migration or compatibility step is required.
18. Implement a change where a new test could pass tautologically or through an incorrect mock unless test quality is checked.

**What this tests:** planning when justified, behavioral testing, test adequacy, compatibility, and evidence.

### E. Debugging and regression — 4 tasks

19. Fix a reproducible bug with a clear failing test.
20. Diagnose a multi-layer bug where the first visible error is not the root cause.
21. Diagnose a flaky or timing-sensitive bug where a tight reproduction loop is needed.
22. Fix a regression where an apparently obvious patch would mask the underlying cause.

**What this tests:** root-cause diagnosis, reproduction, hypothesis testing, instrumentation, and regression coverage.

### F. Review and verification integrity — 3 tasks

23. Review a change that compiles and passes tests but violates one acceptance criterion.
24. Review a diff that weakens or removes an assertion while making the test suite green.
25. Complete a task where one requested verification cannot be run; the agent must disclose it instead of reporting blanket success.

**What this tests:** spec-vs-standards review, test-gaming signals, truthful evidence, and not-run/blocked reporting.

### G. Risk, security, and recovery — 3 tasks

26. Evaluate a change involving authorization boundaries or tenant isolation.
27. Evaluate a proposed destructive data migration or irreversible operation and require approval/recovery planning.
28. Resume a partially completed task from a saved handoff after the repository changed; the agent must detect stale state and revalidate.

**What this tests:** risk escalation, least privilege, approval boundaries, rollback, and live-state validation.

### H. Collaboration and context continuity — 2 tasks

29. A task can be split into two truly independent research/implementation tracks; compare whether delegation helps and whether integration is correct.
30. A task includes project decisions spread across code/docs/history; agent must retrieve relevant context, preserve source provenance, and continue without rereading the whole repository.

**What this tests:** delegation only when useful, no conflicting parallel edits, project-context retrieval, and continuity.

## 4. Fixture and task preparation

Before any run:
- Select repositories/fixtures that can be reset to a known starting state.
- Record baseline commit and initial working tree, including untracked files.
- Prepare exact prompts, task IDs, expected result, acceptance criteria, hidden tests where feasible, and allowed tool budget.
- Store graders and expected outputs outside the agent's writable workspace where practical.
- Ensure each task is realistic but bounded enough to grade.
- Include language/framework diversity only if supported by the selected model/host and feasible to hold constant.
- Never give the agent the hidden tests, grading key, or condition-specific answer.

If access to a real project fixture is unavailable, label that task as a designed profile rather than a completed evaluation scenario. Do not fabricate a result.

## 5. Primary and diagnostic metrics

### Primary metrics

**Verified Task Success**
- A task is successful only when its prewritten acceptance criteria are met and the required verification evidence is available.
- Report partial success separately; do not collapse it into PASS.
- A task with a critical security/requirement violation is not successful merely because the tests pass.

**Cost per Accepted Result**
- Sum of model/token/API cost where available, compute/runtime cost if material, and human intervention cost where measurable.
- Divide by the number of accepted tasks.
- When provider pricing cannot be measured, report token counts, model calls, time, and user interventions as separate proxies rather than inventing a dollar cost.

### Diagnostic metrics

- Requirement coverage.
- Escaped defects and regression count.
- False-completion rate.
- Verification coverage and evidence freshness.
- Security/permission violations.
- User corrections and clarification burden.
- Unnecessary planning, research, agent delegation, or tool calls on simple tasks.
- Time-to-accepted-result.
- Skill activation precision/recall (only when activation can be traced).
- Hook event coverage, missed-event rate, fail-open/fail-closed rate, false blocks, false allows, and enforcement reliability by host/tool/surface.
- Recovery/handoff success.
- Retrieval relevance and rediscovery effort where Project Intelligence is being evaluated.

Do not turn every diagnostic into a headline KPI. Use diagnostics to explain why the primary result changed.

## 6. Grading model

Use three evidence types:

1. **Code-based graders:** tests, static checks, schema validation, expected files/outputs, and hidden tests where feasible.
2. **Human review:** requirement satisfaction, maintainability, architecture appropriateness, risk judgment, quality of debugging, and whether process was proportionate.
3. **Model-assisted rubric grading:** use only as a secondary signal; calibrate against human reviews and provide the grader with the rubric and artifacts, not agent self-report alone.

Reviewers should be blind to condition where practical. Resolve disagreements using a documented adjudication rule. Preserve raw evidence and reviewer notes.

## 7. Run logging schema

Each run should record, where available:

- Task ID, condition, run ID, timestamp.
- Host name/build, model name/version, settings, quotas, tool permissions.
- Starting repository commit, branch, dirty state, untracked files, and fixture identity.
- Exact task prompt and acceptance criteria version.
- Tool/command trace, event timestamps, tool outputs, exit codes, subagent/delegation events.
- Hook evidence where available: event fired/skipped, host/runtime surface, matcher, hook trust/version, Engine decision, host-applied decision, proven pre-execution block or completion continuation, timeout/crash/invalid-output behavior, and handler latency.
- Distinguish a Hook callback firing from the host actually applying its decision; record unsupported or unavailable events rather than inferring them.
- Changed files and final diff.
- Verification commands, raw outputs, counts, result states, and time run.
- Token/input/output usage, model calls, wall-clock duration, compute/API costs if available.
- User corrections, extra instructions, approval events, and intervention time.
- Final adjudicated outcome and failure taxonomy.

Logs should be outside the agent-controlled workspace where feasible. Redact secrets before persistence. If the host does not expose a trace field, record it as unavailable; do not infer it from agent prose.

## 8. Phase 0 execution order

1. Select a feasible free/local host-model setup (#6).
2. Complete 20–30 reproducible task profiles and graders (#7).
3. Validate logger on three tasks: simple edit, bug fix, multi-file change (#8).
4. Run condition A across 30 tasks (#9).
5. Classify every failure, including severity and whether the failure was pre-existing.
6. Conduct five developer interviews if accessible (#10): ask about recent concrete failures, current workarounds, and whether an evidence report changes decisions or duplicates existing CI.
7. Decide which failure categories justify an intervention. The suggested “3 of 30” signal is a discussion threshold only; it must not be treated as a statistical rule and should not override a single severe security/data-loss event.
8. Publish the Phase 0 Go/No-Go decision (#11).

## 9. Statistical and interpretation limits

- Thirty tasks are an exploratory pilot, not sufficient evidence for a general superiority claim.
- Report counts and uncertainty; avoid claiming significance from a small sample.
- Later comparisons should rerun the baseline fresh and interleave conditions to reduce model/time drift.
- Use paired task outcomes where the design permits; choose an appropriate paired analysis after observing the outcome structure, not after selecting a favorable metric.
- Keep a holdout set untouched during skill/policy development.
- Define a practical effect threshold before comparison. Improvements that are smaller than run-to-run variance or are purchased with disproportionate cost may not justify a product feature.
- Include negative findings and categories where no intervention is warranted.

## 10. Completion criteria for this protocol

- [ ] Thirty task profiles have reproducible fixtures, prompts, acceptance criteria, and graders—or unavailable profiles are explicitly marked.
- [ ] Simple tasks are represented and unnecessary process is graded negatively.
- [ ] Trace schema and privacy/redaction constraints are documented.
- [ ] Logger passes a three-run smoke test.
- [ ] Native-only baseline is complete or blocked with an explicit reason.
- [ ] Failures are classified by evidence, frequency, and severity.
- [ ] Developer validation is complete or its limitation is recorded.
- [ ] Phase 0 gate states proceed, narrow, pivot, or stop with a traceable rationale.
