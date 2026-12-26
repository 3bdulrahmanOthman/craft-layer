# CraftLayer — Product Blueprint

**Status:** Product direction approved for planning; implementation and source-skill inventory remain subject to validation.  
**Category:** Portable Engineering Intelligence layer for AI coding harnesses.  
**Product promise:** Help an existing coding agent work with the discipline of a software engineer—without replacing the host's agent runtime.

> You define the outcome. CraftLayer guides the engineering process. Evidence makes completion inspectable.

## 1. Product vision

CraftLayer is a host-neutral Engineering Intelligence layer delivered first as a standalone MCP server. It improves how an existing AI coding agent understands work, selects engineering practices, uses project context, verifies outcomes, and preserves useful state. Native plugins/extensions are a later distribution layer for deeper host-specific activation, lifecycle hooks, skills, and installation—not a prerequisite for the first product.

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


### 4.1 Unified core with MCP-first delivery

There is one shared, host-neutral CraftLayer core. The first delivery surface is a standalone MCP server that exposes the core's engineering capabilities to any compatible MCP host through a small, stable tool/resource/prompt interface.

The MCP server is the first product interface, not the owner of the engineering logic. It delegates to the same portable core services that may later be packaged by native plugins. Start with local STDIO because it runs near the active workspace and avoids requiring hosted infrastructure or a paid subscription. Add Streamable HTTP only when remote/shared use, authentication, and multi-user isolation are justified.

The MCP server may expose:
- A compact server instruction describing when CraftLayer tools are relevant and their limits.
- A small set of model-invokable tools for task assessment, retrieving a relevant engineering procedure, project-context lookup, evidence/state capture, and correction capture.
- Resources for reviewed skills, schemas, project state, and concise reference material.
- Explicit prompts for users who want a named entry point or workflow.

The tool surface must stay small and well-named. Avoid exposing every internal helper as a separate MCP tool; excessive tools increase discovery and selection overhead.

MCP does not guarantee that every user request invokes CraftLayer. The host controls model/tool integration and the model chooses whether to call exposed tools. Server instructions and tool descriptions guide that choice but are not a hard entry gate. MCP also does not provide a universal session lifecycle hook, permission override, or native skill installer. The first release must state these boundaries honestly.

Host plugins/extensions are a later thin layer. They may install native Skills, add a reliable entry command, wire lifecycle Hooks, register plugin-bundled MCP configuration, and streamline setup. They must reuse the same core and MCP contracts rather than implement engineering policy again.

The core never depends on a single host. Host capability profiles and install recipes live in documentation and, later, under a plugin package only when a real native capability adds value.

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


## 11. MCP-first product interface

MCP is the first distribution mechanism for CraftLayer. The product ships as a server that can be registered in compatible coding hosts without requiring a host-native plugin.

### MCP responsibilities

The server exposes the portable CraftLayer capabilities through a deliberately small interface:
- **Task assessment:** classify intent, scope, uncertainty, stable risk signals, and the recommended engineering depth.
- **Guidance retrieval:** provide only the relevant reviewed skill/procedure and its expected outputs.
- **Project intelligence access:** query the configured project-context provider (Cognee if approved), returning provenance and freshness.
- **Evidence and state capture:** record structured evidence, handoff state, and correction candidates without falsely treating agent-written claims as independent verification.
- **Resources/prompts:** make approved skill text, schemas, and explicit entry workflows discoverable when the host supports those MCP primitives.

The tool surface must stay small and well-named. Avoid exposing every internal helper as a separate MCP tool; excessive tools increase discovery and selection overhead.

### Transport and workspace boundary

- **Initial transport:** local STDIO server, configured per host. It runs on the developer's machine and may access only an explicitly configured/allowlisted workspace.
- **Later transport:** Streamable HTTP only after authentication, tenant isolation, user consent, data retention, and remote workspace access are designed and tested.
- Do not rely on MCP Roots for workspace discovery. The current MCP specification deprecates Roots; pass an explicit workspace identifier/path through trusted configuration or tool arguments.
- Do not allow arbitrary filesystem paths from model-supplied arguments. Resolve configured workspace roots, enforce containment, and reject traversal/symlink escapes.
- A remote server cannot see an unpushed local working tree unless the host or a local bridge provides it. Freshness must be explicit.

### MCP limitations and fallbacks

MCP standardizes context and tool exchange, not the host's agent loop or automatic workflow decisions. Therefore:
- The model may not call CraftLayer for every task.
- Tool/resource/prompt behavior and server-instruction consumption differ by client.
- MCP cannot intercept ordinary shell/file operations unless the host calls a relevant CraftLayer tool or a later native Hook invokes it.
- MCP cannot override host permissions or guarantee approvals.
- Session lifecycle capture requires native hooks or explicit tool calls; the server must not assume it observes every prompt or tool result.
- Skills can be served as resources or guidance through MCP, but this is not identical to installing a native Agent Skill with automatic discovery.
- A client may not support every MCP primitive or extension; test actual behavior per host.

Use server instructions and clear tool descriptions as helpful defaults. Provide explicit MCP prompts/tools as fallback. Add thin native plugins later where automatic entry, Skills, lifecycle Hooks, installer UX, or host-specific permission mapping materially improves reliability.

### Cognee and external Project Intelligence

Cognee is the leading optional Project Intelligence provider under evaluation. If approved, CraftLayer should use a narrow provider adapter to query Cognee's code graph, semantic/document retrieval, and persistent memory rather than implement a parallel graph/vector/session-memory stack.

The CraftLayer MCP server may communicate with Cognee through its supported API/SDK or MCP interface. Choose one well-defined path after testing; do not proxy MCP-to-MCP by default if a direct, maintainable provider interface is available. On AGY, account for the existing Cognee plugin and avoid duplicate memory capture/recall. Cognee remains optional and CraftLayer must still work with native repository search when unavailable.

MCP servers and external services must document permissions, local/remote data flow, secrets handling, project/user isolation, failure behavior, and deletion/retention. MCP is not a security sandbox.


## 12. Cross-host strategy

### First: compatible MCP clients

The first usable product targets coding hosts that can connect to an MCP server. The compatibility audit covers:
- OpenAI Codex (CLI/IDE/Desktop MCP client surfaces).
- Claude Code.
- Cursor.
- Qoder CLI/IDE.
- Google Antigravity (AGY).
- Open Vetta.

The first release does not promise identical behavior across these hosts. For each one, record: local STDIO configuration, remote HTTP support if relevant, whether server instructions are consumed, tools/resources/prompts visibility, approval model, tool lazy loading, project-scoped config, and how to invoke an explicit CraftLayer prompt/tool.

Choose one no-subscription host/model for the baseline because an evaluation needs a controlled environment. That is a test choice, not permanent product exclusivity.

### Later: native plugin/extension packages

After the MCP server and core methodology have been validated, evaluate a thin native package for each host where it adds measurable value:
- Native skill packaging and progressive disclosure.
- Always-available entry instructions or slash commands.
- Session/tool/completion lifecycle hooks.
- Plugin-managed MCP installation and upgrades.
- Host permission/approval and capability mapping.
- Better onboarding and fewer manual configuration steps.

A plugin is an optional integration shell around the same core and MCP contract. It must not contain a second Engineering Intelligence implementation or duplicate Cognee memory hooks. Start with hosts that have the strongest product value and best native lifecycle support; add Codex, Claude Code, Cursor, Qoder, AGY, Open Vetta, and others based on demand and compatibility tests.

### Responsibility boundary

The host owns agent loop, model calls, native orchestration, subagents, shell/filesystem/Git execution, approvals, sandbox, and permission enforcement. CraftLayer provides methodology, tools/resources, guidance, evidence contracts, and project-intelligence access. Native plugin hooks can improve activation later but do not create a competing runtime.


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
├── mcp-server/             # First delivery surface; local STDIO initially
├── skills/                 # Reviewed, host-neutral procedures
├── scripts/                # Setup, checks, and evaluation utilities
├── evals/                  # Cases, fixtures, rubrics, and baselines
├── tests/                  # Automated core/server tests
├── hooks/                  # Optional later lifecycle bindings
└── plugins/                # Optional later native host packages
```

Directories are created only when they contain real implementation. Keep one authoritative home for each policy. Native host packages are added later only when justified by an observed MCP limitation.


## 14. MVP scope

The first usable release focuses on:
- One compact host-neutral Engineering Entry policy.
- A small, audited set of task-triggered procedures.
- Clear triggers, exclusions, and explicit MCP invocation fallback.
- Quick, Standard, and High-Assurance depth with stable risk escalation.
- One small MCP server exposing task assessment and relevant guidance.
- Local STDIO transport with explicit workspace-root binding and least-privilege access.
- Optional Project Intelligence provider interface (Cognee only if Phase 0 approves it).
- Requirement traceability and evidence records with honest provenance/freshness.
- Lightweight handoff and correction capture through explicit MCP calls.
- Portable validators callable through MCP where they provide measurable value.
- Baseline and holdout evaluation for representative tasks.

Native host plugins, lifecycle hooks, remote hosted service, proprietary runtime, custom vector database/GraphRAG, mandatory Cognee, Memless, KVCARD, autonomous learning engine, and large observability platform are not prerequisites for this first MCP release. Project Intelligence providers remain optional until Phase 0 evidence supports adoption.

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


## 16. Delivery roadmap

### Phase 0 — Source Audit & Baseline
- Inspect actual upstream skill files and dependencies.
- Evaluate Cognee as the leading Project Intelligence provider.
- Audit MCP compatibility across Codex, Claude Code, Cursor, Qoder, AGY, and Open Vetta.
- Choose one accessible no-subscription host/model for the pilot.
- Define the task set, graders, trace logging, and baseline.
- Publish the MVP decision and remaining risks.

### Phase 1 — Portable MCP Core
- Finalize the compact Engineering Entry policy, adaptive depth, and stable risk escalation rules.
- Freeze the audited first-release skill set.
- Implement a small MCP server exposing task assessment, guidance retrieval, project context, evidence/state, and correction capture.
- Define resources/prompts and server instructions where supported.
- Implement workspace allowlisting, provenance/freshness metadata, and privacy-conscious state storage.
- Define evidence contracts and portable validators without pretending MCP can observe all host actions.
- Validate local STDIO operation and document explicit/manual invocation.

### Phase 2 — Project Intelligence Provider & Host Compatibility
- Complete the Cognee adoption decision.
- If approved, add one optional Cognee provider adapter and test code graph, semantic retrieval, session memory, freshness, privacy, and isolation.
- Validate MCP setup and capability behavior across the six target hosts.
- Do not build native host plugins in this phase.

### Phase 3 — Evaluation & Refinement
- Compare Native Host, minimal guidance, pinned Superpowers, and CraftLayer MCP.
- Re-run conditions in an interleaved order, use independent holdout, and preserve task fixtures.
- Remove tools/skills that do not improve success or cost.
- Report uncertainty and avoid broad superiority claims from small samples.

### Phase 4 — First MCP Release
- Package the MCP server for local installation and, only if justified, remote deployment.
- Complete versioning, setup, security, privacy, troubleshooting, and compatibility docs.
- Publish the skill catalog and evaluation report with honest limitations.
- Validate install/upgrade/uninstall and a clean-user workflow.

### Phase 5 — Native Plugins & Extensions (post-MCP)
- Add thin native plugin/extension packages for hosts where Hooks, native Skills, commands, or managed MCP installation provide measurable value.
- Reuse the same core and server contract.
- Avoid duplicated policies and duplicated Cognee hooks.
- Expand host-by-host after compatibility testing and user demand.


## 17. Definition of done

The first usable release is ready when:
1. Every shipped procedure has been inspected, licensed, attributed, and evaluated for overlap.
2. Simple tasks stay lightweight and high-risk tasks escalate on explicit risk signals.
3. The MCP server connects reliably to the baseline host and has documented compatibility findings for other target clients.
4. Relevant procedures can be retrieved and explicitly invoked through MCP; native Skill packaging is not required for the first release.
5. Checks report real execution evidence with clear provenance and freshness.
6. Completion reports distinguish what was tested, what was not, and what remains for review.
7. Handoff state is concise, project-scoped, and revalidated before use.
8. Workspace access, security boundaries, and host permission limitations are explicit.
9. Evaluation shows meaningful improvement on target failures without unacceptable overhead or regressions.
10. Installation, update, troubleshooting, transport, workspace scoping, and contribution guidance are documented.
11. No native plugin is required for the first MCP release; any later plugin has a measured host-specific reason.

## 18. Product success statement

CraftLayer succeeds when it measurably improves reliable engineering outcomes and the trustworthiness of completion reports, while preserving speed on simple tasks and avoiding unnecessary tokens, agents, tools, infrastructure, and ceremony.
