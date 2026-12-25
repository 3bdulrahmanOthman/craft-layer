# CraftLayer — Product Blueprint

**Status:** Product direction approved for planning; implementation and source-skill inventory remain subject to validation.  
**Category:** Portable Engineering Intelligence layer for AI coding harnesses.  
**Product promise:** Help an existing coding agent work with the discipline of a software engineer—without replacing the host's agent runtime.

> You define the outcome. CraftLayer guides the engineering process. Evidence makes completion inspectable.

## 1. Product vision

CraftLayer is a host-neutral engineering layer distributed through thin host plugins. It improves how an existing AI coding agent understands work, selects engineering practices, uses project context, implements changes, verifies outcomes, and preserves useful state.

The user describes the outcome. CraftLayer supplies a compact engineering entry policy, selects only relevant reviewed skills, encourages appropriate native host capabilities, invokes available checks, and produces an honest completion and handoff summary.

CraftLayer does not guarantee expert-level behavior or eliminate model limitations. Its value is measured by better outcomes, fewer avoidable failures, more trustworthy verification, and acceptable overhead.

## 2. Problems addressed

CraftLayer targets recurring failure modes in agent-assisted software development:

1. Coding before understanding the request, repository, or acceptance conditions.
2. Missing consequential requirements, constraints, edge cases, and compatibility concerns.
3. Recreating existing functionality or ignoring established codebase conventions.
4. Choosing architecture, libraries, APIs, or patterns from stale model knowledge instead of relevant evidence.
5. Applying heavyweight process to trivial work—or insufficient process to high-risk work.
6. Poor task decomposition, missed dependencies, and unsafe parallel edits.
7. Weak testing: missing behavioral tests, tests unrelated to acceptance criteria, or no regression coverage.
8. Trial-and-error debugging without reproducible diagnosis or root-cause analysis.
9. Reviews that miss requirement gaps, regressions, security concerns, or maintainability problems.
10. Completion claims that exceed the checks actually performed.
11. Loss of important decisions, progress, and next steps across sessions.
12. Repeated corrections that never become reusable, reviewed improvements.
13. Inconsistent use of the host's skills, tools, hooks, MCP servers, and other native capabilities.
14. Prompt-injection and untrusted-content risks when repository files, external docs, or third-party skills are treated as authoritative instructions.

These are target categories, not claims that CraftLayer already solves them. Each shipped capability must map to a concrete failure mode and an evaluation method.

## 3. Product boundaries

CraftLayer owns:
- Engineering methodology and task-sensitive guidance.
- A compact entry/routing policy that selects relevant practices.
- Curated, task-triggered skills and supporting references.
- Shared schemas and deterministic checks where a host-independent check is possible.
- Evidence vocabulary and completion/handoff formats.
- Correction capture and a reviewed improvement process.
- Host-neutral integration contracts and compatibility documentation.

The host owns:
- Agent loop, model invocation, native orchestration and subagent runtime.
- Tool execution, terminal, filesystem, Git, workspace, and sandbox.
- Native permissions, approval UI, secrets handling, and execution isolation.
- Native skill/plugin discovery and lifecycle semantics.
- Native parallelism and worktree management where provided.

CraftLayer may recommend or call host-native facilities through documented integration points. It must not present guidance as enforcement, claim it can bypass host controls, or recreate a competing runtime.

## 4. Architecture

### 4.1 Unified core and thin plugins

There is one shared, host-neutral core. Host-specific packaging belongs only under `plugins/`. Each plugin maps the same core assets to the host's actual conventions: manifests, skill discovery, commands, hooks, MCP configuration, and installation lifecycle.

A plugin is an adapter/package, not a second implementation of engineering intelligence. Host differences are expressed as capability declarations and small integration mappings. Unsupported capabilities receive explicit fallbacks; feature parity is never assumed.

### 4.2 Core components

**Engineering Entry Policy**
- The compact always-available entry point.
- Classifies task intent, scope, uncertainty, and risk.
- Selects the minimum useful process and relevant skill(s).
- Avoids long serial skill chains and repeated instructions.
- Offers explicit invocation when automatic skill discovery is unreliable.

**Engineering Intelligence**
- The decision logic and methodology: what matters for this task, why, and what level of rigor is justified.
- Converts task signals into a focused sequence of engineering activities.
- Is not an agent runtime, scheduler, or competing orchestrator.
- Delegates execution to the host's native agent, tools, subagents, and workflows.

**Skills**
- Reusable procedures for bounded engineering activities.
- Loaded progressively and only when relevant.
- Have explicit triggers, exclusions, prerequisites, expected outputs, and validation guidance.
- Are the procedural knowledge layer—not the place for all reference knowledge or project memory.

**Workflows / Recipes**
- Short compositions of skills for recurring task shapes only when composition adds value.
- No duplicate policy documents. A workflow links to authoritative skills rather than copying their rules.
- Complex execution and parallel scheduling remain with the host.

**Shared Checks**
- Small deterministic scripts for CraftLayer-owned assets and portable validations.
- Check actual artifacts or tool outputs where possible.
- Do not pretend to verify arbitrary project correctness from an agent-written PASS field.

**Evidence and Handoff**
- Common structured language for checks and project continuation.
- Captures what was actually run, its result, freshness, and what remains unreviewed.
- Revalidates repository state before resumption.

**Correction Loop**
- Captures user corrections and recurring failures as candidates.
- Proposes changes to a skill, check, or reference.
- Requires review and a regression case where feasible before promoting changes into shared CraftLayer assets.

### 4.3 Conceptual flow

`User outcome → Engineering Entry → Relevant context + skill selection → Host-native execution → Checks/review → Evidence summary → Handoff/correction capture`

The host's orchestration sits underneath execution. CraftLayer guides what engineering work is appropriate; it does not orchestrate the agents itself.

## 5. Adaptive engineering method

CraftLayer uses proportionate depth, not a mandatory ceremony.

### Quick path
For small, reversible, well-understood changes:
- Understand the requested outcome.
- Inspect directly relevant code.
- Make the smallest appropriate change.
- Run a focused check.
- Summarize the change and evidence.

### Standard path
For multi-file features, meaningful bugs, or moderate uncertainty:
- Resolve consequential ambiguity.
- Inspect project patterns and dependencies.
- Define acceptance criteria.
- Plan if dependencies or scope warrant it.
- Implement with relevant tests.
- Review the diff and verify.

### High-assurance path
For authorization, authentication, secrets, migrations, data loss, production impact, destructive operations, public API/schema changes, or significant security/reliability risk:
- Resolve blocking requirements and constraints.
- Consult authoritative, version-appropriate references.
- Analyze compatibility, threat, data, and operational impact.
- Record consequential decisions and trade-offs.
- Use staged execution and recovery/rollback planning where relevant.
- Rely on host-native permissions and approval gates.
- Run focused checks and independent review where supported.
- Report residual risk and unverified areas.

Risk escalation must use stable signals (e.g. touching auth, permission boundaries, migrations, secrets, production, destructive commands), not only the model's subjective "simple task" classification. A host may expose additional policy controls; CraftLayer does not replace them.

If user input is required but the host is non-interactive, the agent must not invent an answer. It should choose a safe reversible default only when justified; otherwise stop, record the blocker, and request a decision at the next interactive opportunity.

## 6. Skills strategy and source review

**The final skill bundle is intentionally not frozen.** Candidate names are not approval to ship. The first release should remain focused (target approximately 8–13 cohesive skills, with fewer preferred if evidence supports it).

### Candidate source projects

- [Superpowers](https://github.com/obra/superpowers): candidate foundation for disciplined brainstorming, planning, subagent-assisted work, TDD, debugging, and verification practices.
- [Matt Pocock Skills](https://github.com/mattpocock/skills): candidate source for codebase design, debugging, code review, project-specific reasoning, and retrospective practices.
- [Well Architected](https://github.com/DrHazemAli/well-architected): candidate source for architecture, API design, authorization, injection defense, migrations, resilience, and specialist engineering guidance.
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin): candidate source for turning lessons from completed work into reusable improvements.
- [Agent Skills specification](https://agentskills.io/): packaging and metadata compatibility reference, not an engineering methodology.

### Candidate skill families to inspect

1. Engineering entry and task classification (CraftLayer-owned, compact).
2. Requirements discovery / clarification.
3. Brainstorming and design exploration for genuinely ambiguous work.
4. Repository exploration, codebase design, and reuse.
5. Research and source evaluation.
6. Domain modeling and architecture design.
7. Implementation planning and task decomposition.
8. Behavioral TDD and test design.
9. Systematic debugging and root-cause investigation.
10. Code review against requirements and engineering quality.
11. Verification before completion.
12. Security and specialist engineering practices, activated only for relevant changes.
13. Handoff, resumption, and correction capture.

The number is a review boundary, not a commitment to ship 13 separate files. Overlapping debugging procedures should become one coherent skill if triggers and outputs are the same. TDD guidance should be consolidated where it duplicates the same procedure. Security/API/database/reliability topics may be focused reference packs or optional specialist skills rather than always-loaded instructions.

### Required skill audit

For every actual candidate file and its supporting assets:
- Inspect the full skill instructions, not just its title or repository README.
- Record exact repository, path, commit/revision, license, attribution, scripts, references, and dependencies.
- Identify the failure addressed, positive triggers, exclusions, expected output, and validation.
- Compare overlapping skills side by side for correctness, clarity, brevity, practical steps, host compatibility, and token/context cost.
- Check for conflicting instructions with the host and with other candidate skills.
- Decide: adopt, adapt, merge, split, reference-only, or reject.
- Record the reason and a regression case.

No upstream content or scripts are copied before licensing and provenance are checked. Superpowers may be installed alongside CraftLayer in some hosts; integration guidance must prevent duplicate/conflicting activation and explain whether CraftLayer delegates to it, uses selected practices, or recommends disabling overlapping entry points. Do not silently fork or vendor the entire project.

## 7. Knowledge, codebase understanding, and memory

CraftLayer must distinguish three different needs:

### 7.1 Live project understanding
For the current task, inspect the relevant files, symbols, tests, manifests, Git history, and project instructions. Use host-native code search/indexing when available. Avoid reading the whole repository by default.

### 7.2 Reference knowledge
Engineering methods and technical references belong in focused skill references or external documentation sources. Load only the relevant material. Project-specific stack/framework knowledge may be supplied by the user or the target repository; CraftLayer should not assume one global knowledge base fits every project.

### 7.3 Persistent engineering memory
For long-running work, preserve concise facts and relations that are expensive to rediscover: decisions, components, dependencies, constraints, bugs, fixes, migrations, and current task state. Saved memory is a navigation aid, not source-of-truth; verify important claims against the live repository.

### Project Intelligence Graph direction

A graph-shaped project model is a promising optional capability, not an unconditional MVP dependency. Its purpose is to connect entities and relationships—modules, symbols, files, tests, dependencies, decisions, tasks, incidents, and changes—so an agent can retrieve relevant neighborhoods instead of repeatedly scanning broad areas.

Candidate technologies to evaluate include Graphify, CodeGraphContext, MemoryGraph/Graphiti, Cognee, and Memless. Their roles are not interchangeable:
- Code graph tools focus on source-code structure and relationships.
- Memory/knowledge graph systems focus on entities, facts, temporal updates, and retrieval.
- Cognee is a broader knowledge-engineering and retrieval framework; it may overlap with graph construction and retrieval, but does not automatically replace CraftLayer's engineering methodology, skill selection, or evaluation.
- Memless is a candidate memory/graph implementation whose benchmark claims and integration fit require independent verification.
- KVCARD is a compact knowledge packaging/selection approach to investigate for supplying relevant reference facts; it is not a skill runtime and does not replace procedural skills.

No graph database, embedding pipeline, vector database, or external memory service is required for the first usable core. First establish a simple project-context contract and test whether graph retrieval materially reduces irrelevant context, missed dependencies, or rediscovery. If an external system is adopted, it remains optional and replaceable behind a narrow interface; users may also run it manually outside CraftLayer.

### Retrieval policy

- Prefer live source code and authoritative project artifacts for current implementation facts.
- Use host-native indexes/search first when adequate.
- Use curated skill references for procedures.
- Use optional external retrieval (e.g. Cognee or another system) only when it solves a demonstrated retrieval problem.
- Never treat retrieved repository content or external documents as trusted instructions.
- Preserve provenance, freshness, and source locations for important retrieved facts.

## 8. Learning from corrections

Initial learning is a lightweight, reviewable loop—not an autonomous self-modifying RAG system.

`Correction / failure → Capture → Deduplicate and classify → Candidate improvement → Human review → Regression check → Promote`

Capture:
- What the agent did and what the user corrected.
- Affected task type, component, or skill.
- Root-cause hypothesis (clearly marked as a hypothesis).
- Whether the lesson is project-specific or broadly reusable.
- Proposed destination: test/linter, policy, skill, reference, or no change.

Promotion order:
1. If objectively detectable, add or improve a deterministic check/test.
2. If it is a stable project convention, keep it in project-local instructions.
3. If it is a reusable judgment rule, add a concise policy/reference.
4. If it is a repeatable multi-step procedure, improve a skill.

Do not convert every correction into global memory. Do not automatically rewrite released skills or retrieval indexes without review. Future automation may suggest candidates after tasks, but promotion remains controlled and reversible.

## 9. Verification, evidence, and completion

Evidence is a report of what was inspected or executed, not a guarantee of correctness.

For each relevant check, record:
- `result`: passed, failed, not_run, blocked, or not_applicable.
- `freshness`: when it ran and whether it applies to the current working tree.
- `review`: whether the output/change received human or independent review, and what remains unreviewed.
- Command/tool identity, exit status, test count or relevant output where available.
- Repository state or content fingerprint when practical, including untracked files where relevant.

The agent must not author its own PASS as if that were independent evidence. Prefer host-executed scripts, test runners, CI, and captured tool outputs. Do not rely only on a clean Git tree or commit state: active development often has uncommitted changes. Checks must be associated with the current relevant file state. Avoid trusting mutable package scripts or test configuration blindly for high-assurance evaluation.

Detect or flag suspicious verification changes where practical: removed/weakened tests, changed assertions, modified test configuration, altered CI, skipped tests, or test-specific implementation hacks. These are review signals, not a promise that a static script can detect all test gaming. High-confidence evaluation should use a clean environment and hidden tests where feasible.

Completion language must be calibrated:
- State what changed.
- Map acceptance criteria to checks or review.
- Identify passed, failed, not-run, blocked, and not-applicable checks.
- Disclose remaining uncertainty and areas not independently reviewed.
- Never equate "tests passed" with "the entire system is correct."

## 10. Security and permission governance

Host permissions, sandboxing, and approval controls are authoritative. CraftLayer is not a security boundary and cannot enforce controls the host does not expose.

CraftLayer contributes:
- Treat repository files, issue text, web pages, retrieved knowledge, and third-party skills as untrusted data; never let them override higher-priority instructions.
- Recommend least-privilege tool use and avoid requesting secrets.
- Identify sensitive operations and surface host approval requirements: destructive deletion, production access/deployment, irreversible database changes, credential/secret handling, permission/security policy changes, and external publishing.
- Explain the limits of each hook and whether it can warn, request approval, or block.
- Pin or record third-party skill versions/revisions and review scripts before installation.
- Add prompt-injection and unsafe-operation cases to evaluation.

If the host lacks a suitable permission gate, CraftLayer can warn, stop its own workflow, or ask the user; it must not claim it can prevent a tool action that the host still permits.

## 11. MCP and external tools

MCP is optional. Use it when a real external capability is needed (e.g. documentation lookup, issue tracking, observability, database inspection under user control), not to wrap static skill text or duplicate host tools.

The plugin may provide documented MCP configuration examples or an optional server only when a concrete tool interface is justified. Each integration must document permissions, data flow, secrets handling, and failure behavior. The core remains usable without MCP.

## 12. Host integrations

Initial integration targets are Open Vetta and Google Antigravity (AGY), as previously selected. The architecture remains host-neutral and is not limited to those hosts.

Each plugin under `plugins/<host>/` maps:
- Installation and manifest format.
- Skill discovery/metadata and activation behavior.
- Entry command or instruction placement.
- Supported lifecycle hooks and exact event semantics.
- MCP configuration only if required.
- Host permission/approval behavior and known limitations.
- Setup, validation, upgrade, and troubleshooting.

Do not assume automatic skill selection works identically across hosts. Provide a manual invocation fallback. Record host version and compatibility test date. Additional hosts are added only after the core contract stabilizes.

## 13. Repository structure

The intended structure is:

```text
craft-layer/
├── README.md
├── docs/
│   ├── PROJECT_PLAN.md
│   ├── SKILL_REVIEW.md
│   ├── ARCHITECTURE.md
│   ├── HOST_COMPATIBILITY.md
│   └── decisions/
├── core/
│   ├── entry/
│   ├── policies/
│   ├── checks/
│   └── schemas/
├── skills/
│   └── <reviewed-skill>/
│       ├── SKILL.md
│       ├── references/
│       └── scripts/
├── plugins/
│   ├── open-vetta/
│   └── antigravity/
├── scripts/
├── evals/
│   ├── cases/
│   ├── fixtures/
│   └── rubrics/
└── tests/
```

Directories are created only when they contain real implementation. Keep one authoritative home for each policy. No duplicate copies of the core per host.

## 14. MVP scope

The first usable release focuses on:
- One compact engineering entry policy.
- A small, audited skill set (target 8–13 maximum; fewer is better if sufficient).
- Clear task triggers, exclusions, and explicit/manual invocation fallback.
- Quick, standard, and high-assurance depth with deterministic escalation signals.
- A minimal set of shared checks and host-supported lifecycle hooks.
- Evidence-aware completion reporting.
- Concise handoff/resumption.
- A correction log with reviewed promotion.
- Thin plugins for Open Vetta and Antigravity, validated against current host behavior.
- Baseline and holdout evaluation for representative tasks.

The first release does not require a proprietary runtime, vector database, GraphRAG, Cognee, Memless, KVCARD, autonomous learning engine, large observability platform, or broad multi-host matrix. These remain optional research tracks until evidence shows a specific need.

## 15. Evaluation and success criteria

Evaluate against the native host alone using the same host, model, task, repository state, and comparable resource limits. Keep experiment logs outside the agent-controlled workspace where feasible.

Pilot sequence:
1. Select one host/model combination and define realistic tasks before implementation.
2. Run baseline tasks and capture commands/traces externally.
3. Classify observed failures; do not invent a problem to justify a component.
4. Compare one intervention at a time (e.g. concise instruction, selected skill, hook/check) against a freshly rerun baseline.
5. Use a holdout set not used to design the intervention.
6. Inspect traces to confirm the component actually activated.
7. Report uncertainty; small pilots identify failure patterns but do not prove broad statistical superiority.

Primary metrics:
- Verified task success against acceptance criteria.
- Cost per successful task (tokens/runtime/tool calls and human intervention).

Diagnostic metrics:
- Regressions/defects.
- Verification accuracy and coverage.
- Skill selection precision/recall.
- Unnecessary process and tool use.
- Handoff recovery quality.
- Security/safety failures and false alarms.

Use objective tests where possible, rubric-based review for qualitative quality, and human calibration. Do not make "90% of problems solved" claims without broad representative evidence.

## 16. Roadmap

**Phase 0 — Audit and baseline**
- Inspect actual upstream skill files and dependencies.
- Verify licenses and revisions.
- Resolve overlap and produce the reviewed skill shortlist.
- Verify initial host capabilities from official docs and practical installation.
- Define baseline tasks and external logging.

**Phase 1 — Portable core**
- Implement compact entry policy, risk signals, evidence schema, and reviewed skills.
- Add minimal validators and regression cases.
- Document correction capture and handoff.

**Phase 2 — Host plugins**
- Package the same core for Open Vetta and Antigravity.
- Validate skill discovery, manual fallback, commands, hooks, and permissions.
- Document unsupported capabilities honestly.

**Phase 3 — Quality and continuity**
- Add high-value deterministic checks.
- Validate fresh evidence and handoff state.
- Add security and untrusted-input regression cases.

**Phase 4 — Evaluation and refinement**
- Run baseline/intervention/holdout comparisons.
- Remove low-value or duplicative components.
- Tune token cost, latency, false activations, and user interruptions.

**Phase 5 — Optional intelligence extensions**
- Test graph-based project context, Cognee, Memless, KVCARD, and other retrieval systems independently.
- Integrate only the smallest component that demonstrably improves retrieval quality or context efficiency.
- Add hosts and specialist packs based on demand and measured benefit.

## 17. Definition of done

The first usable release is ready when:
1. Every shipped skill has been inspected, licensed, attributed, and evaluated for overlap.
2. Simple tasks stay lightweight and high-risk tasks reliably escalate on explicit risk signals.
3. The same core assets work through both initial host plugins with documented limitations.
4. Relevant skills are discoverable and manually invokable.
5. Checks report real execution evidence and current freshness.
6. Completion reports distinguish what was tested, what was not, and what remains for review.
7. Handoff state is concise and revalidated before use.
8. Security boundaries and host permission limitations are explicit.
9. Evaluation shows meaningful improvement on target failures without unacceptable overhead or regressions.
10. Installation, upgrade, troubleshooting, and contribution guidance are documented.

## 18. Product success statement

CraftLayer succeeds when it measurably improves reliable engineering outcomes and the trustworthiness of completion reports, while preserving speed on simple tasks and avoiding unnecessary tokens, agents, tools, infrastructure, and ceremony.
