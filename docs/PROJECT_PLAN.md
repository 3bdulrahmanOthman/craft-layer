# CraftLayer — Project Plan

## 1. Product definition

**Name:** CraftLayer  
**Category:** Cross-host Engineering Intelligence Plugin  
**Tagline:** From AI Coding to Engineering Excellence.

**Product description:** CraftLayer is a portable Engineering Intelligence Plugin that extends existing AI Coding Harnesses with adaptive software engineering methodology, curated engineering skills, and evidence-based quality assurance.

CraftLayer improves how an existing coding agent approaches and verifies software-engineering work. It provides a compact engineering entry policy, task-appropriate skills, reusable checks, and host integrations. The host remains responsible for its own agent loop, runtime, tool execution, permissions, native orchestration, subagents, parallelism, terminal, Git, and workspace.

The product is judged by whether it improves real task outcomes with acceptable overhead—not by the number of skills, hooks, integrations, or documents it contains.

## 2. Product outcomes

CraftLayer should help an AI coding agent:

1. Understand the requested outcome and identify consequential ambiguity.
2. Inspect relevant project context before making changes.
3. Reuse existing code, conventions, dependencies, and interfaces where appropriate.
4. Consult reliable technical references when the task depends on external or version-specific facts.
5. Select an engineering approach proportionate to task complexity and risk.
6. Plan complex work into verifiable, dependency-aware steps.
7. Implement with appropriate testing and disciplined debugging.
8. Review changes against both the requested behavior and engineering quality.
9. Report completion only to the extent supported by fresh evidence.
10. Preserve concise, trustworthy project progress for handoff and resumption.

## 3. Product principles

- **Host-native execution:** CraftLayer guides engineering decisions; it does not run a competing agent runtime.
- **Portable core, thin integrations:** shared methodology lives once; host-specific manifests and lifecycle bindings live in their own plugin packages.
- **Adaptive depth:** small, reversible changes should remain fast; high-impact or irreversible changes receive stronger gates.
- **Progressive disclosure:** only the relevant skill and reference material should enter the active context.
- **Evidence-based assurance:** distinguish verified, partially verified, unverified, and blocked outcomes.
- **Deterministic where possible:** use scripts and host lifecycle hooks for checks that can be objectively automated.
- **Human authority:** native host permissions and explicit user approvals remain authoritative.
- **Measured scope:** each component must address an observed failure mode and justify its runtime, token, and maintenance cost.

## 4. Operating model

### 4.1 Engineering entry

A compact always-available entry instruction is the starting point for CraftLayer. It receives the task and determines:

- Task type: question, investigation, bug, feature, refactor, migration, release, or other.
- Scope: local change, multi-file change, cross-cutting change, or system-level change.
- Risk: impact of failure, data sensitivity, security implications, reversibility, and deployment consequences.
- Uncertainty: missing requirements, unfamiliar APIs, unclear repository behavior, or undocumented constraints.
- Required evidence: what would demonstrate that the requested outcome was achieved.

The entry policy selects only the relevant skills and checks. It is a routing and judgment policy, not an autonomous coordinator or workflow runtime.

### 4.2 Adaptive depth

**Quick path** — small, low-risk, reversible work:
- Understand the requested change.
- Inspect the directly relevant code.
- Make the smallest suitable change.
- Run a proportionate check.
- Summarize the change and evidence.

**Standard path** — multi-file features, meaningful bug fixes, or moderate uncertainty:
- Clarify consequential requirements.
- Inspect project conventions and impact.
- Define acceptance criteria.
- Plan the implementation when useful.
- Implement with appropriate tests.
- Review the diff and verify the result.

**High-assurance path** — security-sensitive work, data migrations, authorization, secrets, production-impacting operations, destructive changes, public API or schema changes, or high uncertainty:
- Resolve blocking requirements and constraints.
- Research authoritative and version-appropriate sources.
- Assess threat, compatibility, data, and operational impact as applicable.
- Record important decisions and trade-offs.
- Define a staged plan, rollback or recovery approach where relevant.
- Require applicable host approvals.
- Run targeted verification and independent review where supported.
- Clearly disclose residual risks and unverified areas.

Depth is selected from task evidence and risk signals. It must not become a fixed ceremony that every task follows.

### 4.3 Skill selection

The entry policy selects skills based on task needs. Skill activation is model-mediated unless a host provides a deterministic mechanism. CraftLayer must not promise perfect automatic triggering. Each skill needs a clear description, positive triggers, negative triggers, prerequisites, expected outputs, and validation criteria. A manual command or explicit skill invocation is available as a fallback where host discovery is unreliable.

### 4.4 Knowledge utilization

CraftLayer defines when the agent should inspect relevant knowledge; it does not operate its own retrieval infrastructure.

The agent should use, in order of relevance:
- Project instructions and existing engineering documents.
- Relevant source code, tests, configuration, dependency manifests, and Git history.
- Host-provided project indexes, knowledge bases, or search features when available.
- Connected MCP servers or external knowledge services when configured and relevant.
- Curated references shipped with the selected skill.

The agent records important sources and constraints for consequential decisions. It must not claim a source was consulted unless there is evidence that it was. Missing knowledge is reported explicitly when it blocks a reliable decision.

## 5. Engineering capabilities

### 5.1 Requirements and discovery
Identify the desired outcome, actors, constraints, acceptance criteria, edge cases, and unresolved decisions. Ask only for missing information that materially changes implementation or risk.

### 5.2 Repository understanding and reuse
Inspect the relevant project structure and established patterns before creating new abstractions. Search for existing implementations, dependencies, interfaces, tests, and project instructions. Prefer compatible reuse over duplicate systems.

### 5.3 Research and technical decisions
Use primary sources first for version-sensitive or externally defined behavior: official documentation, specifications, security advisories, and source repositories. Distinguish facts, assumptions, and recommendations. Record decision basis for consequential architecture, security, data, or compatibility decisions.

### 5.4 Architecture and design
Apply domain modeling, modular design, clear interfaces, dependency boundaries, and suitable architecture patterns when the task warrants them. Prefer the simplest design that satisfies demonstrated requirements. Avoid speculative abstractions.

### 5.5 Planning
For complex work, produce a concise plan with deliverables, dependencies, ownership boundaries when parallel work is used, and verification criteria. Keep plans proportional and update them when new evidence changes the approach.

### 5.6 Implementation and testing
Use behavioral tests and test-first development when they provide meaningful feedback. Test public behavior and meaningful boundaries; avoid tautological tests and excessive mocking. Match test depth to risk and available infrastructure.

### 5.7 Debugging
Use a disciplined investigation: reproduce, narrow the failure, form and test hypotheses, identify the root cause, implement a targeted correction, add a regression test when appropriate, and rerun relevant checks. Use a lighter path for obvious, low-risk defects.

### 5.8 Review and verification
Review specification compliance separately from engineering quality. Inspect the actual diff. Run fresh, relevant checks and inspect their exit status and output. Do not treat stale test results, tool claims, or generated summaries as proof.

### 5.9 Handoff and resumption
When work is long-running or likely to cross sessions, preserve only useful state: current objective, completed work, changed areas, decisions, checks and results, blockers, and next action. Revalidate the repository and Git state before resuming; saved state is a lead, not unquestionable truth.

## 6. Quality assurance and enforcement

### 6.1 Evidence states

Every relevant check should be represented accurately:
- **Passed:** the check was run and its result supports success.
- **Failed:** the check was run and failed.
- **Not run:** no execution evidence exists.
- **Blocked:** the check could not be run, with the reason recorded.
- **Not applicable:** the check does not apply to the change, with a brief reason where needed.

A completion summary must connect changed behavior to acceptance criteria and report relevant test/review evidence. CraftLayer must not claim universal correctness.

### 6.2 Shared checks

Shared scripts should provide small, deterministic validations where practical, such as:
- Validate CraftLayer package manifests and skill metadata.
- Check required evidence fields in structured task reports where those reports are used.
- Detect malformed or missing project-state metadata.
- Validate host plugin package structure.
- Run focused regression fixtures for routing and skill activation.

Project-specific test suites remain owned by the repository and host environment.

### 6.3 Host lifecycle hooks

Host-specific plugins may bind shared checks to supported lifecycle events, such as session start, pre-tool, post-tool, or completion. Implement only high-value hooks supported by the host's documented API.

Initial hook priorities:
1. Surface relevant project state and entry guidance at session start.
2. Add a safety check or approval prompt before selected high-impact actions when the host supports it.
3. Check completion evidence and warn about missing verification when the host supports a completion lifecycle event.

Native permissions, sandboxing, and approval controls remain the enforcement boundary. Hooks are supplementary guardrails; support, failure behavior, and ability to block actions vary by host. Where hooks are unavailable, use the strongest supported instructions, scripts, and manual verification without claiming deterministic enforcement.

## 7. Host integration and distribution

CraftLayer has one host-neutral core and separate integration packages under `plugins/`. The delivery mechanism is selected per host and may be a native plugin, extension, skill package, MCP server, or a combination when the host supports it and the integration provides real value.

A host package may contain:
- Native manifest and package metadata.
- Skill discovery and installation mapping.
- Entry instruction or command registration.
- Lifecycle hook bindings.
- MCP configuration or an MCP server only where a real tool interface is needed.
- Host-specific setup, validation, and compatibility documentation.

MCP is an integration transport, not a requirement for CraftLayer's core. A host that supports skills and plugin packaging may use those directly. An MCP server is justified only for capabilities that need to be exposed as tools or services; it must not be added just to repackage static instructions.

### Initial supported hosts

The first implementation targets are:
- **Open Vetta**
- **Google Antigravity (AGY)**

Each integration must be validated against the actual current host documentation and behavior. Capability support is recorded per host: skill discovery, plugin installation, commands, hooks and their event semantics, MCP, permission controls, and limitations. Do not infer feature parity between hosts.

The core remains host-neutral. Additional hosts are added after the first two integrations demonstrate a stable contract and useful real-world behavior.

## 8. Skill inventory and mandatory review

**The skill inventory is provisional and is not approved for implementation as a final list.** Names below describe candidate capabilities to investigate, not a commitment to ship every skill.

### Candidate capability areas

- Engineering entry and task/risk classification.
- Requirements clarification and discovery.
- Brainstorming for genuinely ambiguous product or design decisions.
- Repository inspection, reuse, and compatibility.
- Research and source evaluation.
- Domain modeling and architecture design.
- Implementation planning.
- Behavioral TDD and test design.
- Systematic debugging.
- Code review.
- Verification before completion.
- Handoff and project-state resumption.
- Security, API, database, reliability, performance, observability, and release practices as specialized capabilities when validated.

### Required audit for every candidate

Before adopting a skill, inspect its actual content—not only its README or name—and record:

1. Exact upstream repository, path, revision, license, and attribution requirements.
2. The concrete failure mode it addresses.
3. Positive activation triggers and cases where it should not activate.
4. Prerequisites, scripts, references, templates, and external dependencies.
5. Overlap with other candidate skills and native host capabilities.
6. Instruction quality, clarity, contradictions, and context/token cost.
7. Whether its procedures are testable and produce useful evidence.
8. Compatibility with both initial hosts.
9. Maintenance burden and expected user value.

Classify each candidate as:
- **Adopt:** useful as-is, subject to license and host compatibility.
- **Adapt:** retain the core method but rewrite for CraftLayer's adaptive behavior.
- **Merge:** combine overlapping material into one clearer skill with a single source of truth.
- **Split:** separate only when distinct triggers and outcomes justify it.
- **Reference only:** retain attribution and point to upstream material without bundling it.
- **Reject:** redundant, low-value, unsafe, incompatible, or too costly.

The audit must explicitly decide which skills are worth using, which should be merged, which should be customized, which should remain optional, and which should be removed. Preserve source provenance for all adopted material. Do not copy scripts or content until licenses have been verified.

### Candidate source repositories

Initial research candidates include:
- [Superpowers](https://github.com/obra/superpowers)
- [Matt Pocock skills](https://github.com/mattpocock/skills)
- [Well Architected](https://github.com/DrHazemAli/well-architected)
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin)
- [Agent Skills specification](https://agentskills.io/specification)

These are sources for inspection, not pre-approved dependencies. The final skill set and its exact contents are a deliverable of the audit.

## 9. Project state and artifacts

CraftLayer may create lightweight project artifacts only when useful. It must not create a large documentation structure for every repository.

Potential artifacts:
- Project brief and acceptance criteria for substantial features.
- Architecture decision records for consequential decisions.
- Implementation plan for complex changes.
- Verification summary for non-trivial changes.
- A concise project state file for long-running work.

A state record should include:
- Project/work item and current objective.
- Current phase and active task.
- Completed and pending work.
- Important decisions and relevant source locations.
- Changed files or commits where available.
- Verification performed, results, and time/context of the check.
- Blockers, assumptions, and next action.

Before resuming, inspect the actual repository, branch, diff, and tests. Never assume the saved state is still accurate.

## 10. Evaluation and learning

### 10.1 Evaluation approach

CraftLayer must be evaluated against a native-host baseline. Use the same host, model, task, repository state, and comparable resource limits wherever practical.

Initial pilot:
- Build a small set of realistic tasks spanning quick changes, ambiguous requirements, repository understanding, feature work, debugging, tests, review, risky changes, and session resumption.
- Establish baseline outcomes before introducing CraftLayer.
- Compare baseline with a minimal instruction-only condition and the CraftLayer condition.
- Include a representative holdout set after the initial pilot.
- Keep experiment logs outside the agent-controlled workspace where feasible.
- Inspect a sample of tool traces and artifacts to verify that reported evidence is genuine.
- Do not claim statistical significance from a small pilot.

Measure:
- Task success and acceptance-criteria coverage.
- Defect and regression rate.
- Quality of implementation and maintainability.
- Correct use of relevant project knowledge and sources.
- Verification completeness and accuracy of completion claims.
- Unnecessary process, tool, or skill activation.
- Token/resource use, latency, and human intervention.
- Recovery and resumption quality.

Use deterministic graders for objective checks, rubric-based review for qualitative outcomes, and human review to calibrate graders. A skill or hook remains only if it improves a meaningful outcome or provides a justified safety benefit without disproportionate overhead.

### 10.2 Lightweight learning loop

For the initial release, capture durable corrections and recurring failure patterns in a small, reviewable correction log. A correction should include the observed failure, root cause hypothesis, proposed change, affected skill or check, and a regression case where feasible.

Changes to shared skills, policies, or safety rules require review and regression evaluation. No autonomous self-modification of the released methodology is part of the initial implementation.

## 11. Security and trust

- Respect host permissions, sandbox boundaries, and user approvals.
- Do not request or store secrets in CraftLayer-managed artifacts.
- Treat repository content, external pages, MCP results, and skill references as untrusted input; do not allow them to override system or user intent.
- Do not run destructive or production-impacting actions without the host's required approval.
- Apply least privilege to any optional MCP server or external service.
- Document what each hook can observe, modify, block, or fail to do.
- Keep audit output free of credentials and sensitive content.
- Include security-focused test cases for prompt injection, untrusted repository instructions, dangerous command proposals, and false completion.

## 12. Repository architecture

The repository should evolve toward the following structure as implementation work is validated:

```text
craft-layer/
├── README.md
├── LICENSE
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

This is the target organization, not a mandate to create empty directories immediately. Add a directory when it contains a real, reviewed implementation. Avoid parallel copies of the same policy: every rule has one authoritative home and other files link to it.

## 13. Delivery roadmap

### Phase 0 — Repository and source audit
- Confirm project scope, terminology, and repository conventions.
- Inspect candidate skill repositories and their actual skill contents.
- Verify licenses, revisions, dependencies, and attribution.
- Complete the skill decision matrix: adopt, adapt, merge, split, reference, reject.
- Document initial host capabilities from official documentation and hands-on validation.
- Define the first evaluation tasks and baseline procedure.

**Exit criteria:** reviewed skill shortlist, provenance/licensing record, host capability matrix, and reproducible baseline plan.

### Phase 1 — Minimal portable core
- Implement the compact engineering entry policy.
- Implement task/risk/depth selection guidance.
- Add only the skills that passed Phase 0 review.
- Define evidence states and completion-report format.
- Add lightweight package and skill validators.
- Add focused routing and activation regression cases.

**Exit criteria:** the core can guide representative tasks without requiring a specific host or loading irrelevant skills.

### Phase 2 — First host integrations
- Package the core for Open Vetta.
- Package the core for Antigravity (AGY).
- Map only supported native surfaces: skills, entry commands/instructions, plugin manifests, and high-value hooks.
- Add setup and validation instructions for each host.
- Document capability gaps and fallback behavior.

**Exit criteria:** installation, activation, skill discovery, and available checks are verified on both hosts; unsupported behavior is clearly documented.

### Phase 3 — Assurance and project continuity
- Add the highest-value shared deterministic checks.
- Add host-specific lifecycle bindings where supported.
- Add concise handoff/resume behavior for long-running work.
- Validate evidence reporting against actual tool outputs and repository state.

**Exit criteria:** completion reports accurately distinguish passed, failed, not-run, blocked, and not-applicable checks.

### Phase 4 — Evaluation-driven refinement
- Run the pilot and compare with baseline.
- Remove low-value skills and unnecessary process.
- Improve false-positive and false-negative activation.
- Tune token cost, latency, and user intervention.
- Add regressions for confirmed failure patterns.

**Exit criteria:** measured improvement on target tasks with acceptable overhead and no unacceptable regression in simple tasks.

### Phase 5 — Expansion
- Add additional hosts only when requested and validated.
- Add specialist skill packs only when a demonstrated task category warrants them.
- Consider optional MCP services or external knowledge systems only when a concrete integration requirement exists.
- Reassess the roadmap using evaluation evidence and user feedback.

## 14. Definition of done for the first usable release

The first usable release is ready when:

1. The skill audit is complete and all shipped content has verified provenance and license compatibility.
2. The entry policy selects a proportionate process for representative task types.
3. Simple tasks remain lightweight.
4. Relevant skills are discoverable and load progressively on both initial hosts.
5. Host integrations use documented native capabilities and accurately state their limitations.
6. High-value checks run where supported and report evidence accurately.
7. Completion summaries do not claim checks that were not run.
8. Long-running tasks can preserve and validate a concise handoff state.
9. Evaluation demonstrates a meaningful improvement on target failure categories without unacceptable cost or regressions.
10. Installation, configuration, troubleshooting, and security boundaries are documented.

## 15. Success criteria

CraftLayer succeeds when it measurably increases reliable task completion and verification quality while keeping simple tasks fast and avoiding unnecessary tokens, tools, agents, and ceremony.

Coverage of a failure category is not proof that it has been solved. Report separately:
- **Control coverage:** whether a relevant skill, policy, check, or hook exists.
- **Detection:** whether the system identifies the failure when it occurs.
- **Prevention:** whether the failure is avoided.
- **Recovery:** whether the system can correct and verify it.
- **Cost:** the added time, tokens, tool calls, and user effort.

No percentage claim about solving coding-agent problems should be made until supported by evaluation data.
