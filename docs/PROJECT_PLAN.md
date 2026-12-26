# CraftLayer — Product Blueprint

**Status:** Product direction approved for planning; implementation and source-skill inventory remain subject to validation.  
**Category:** Portable Engineering Intelligence layer for AI coding harnesses.  
**Product promise:** Help an existing coding agent work with the discipline of a software engineer—without replacing the host's agent runtime.

> You define the outcome. CraftLayer guides the engineering process. Evidence makes completion inspectable.

## 1. Product vision

CraftLayer is a host-neutral Engineering Intelligence engine integrated into existing AI coding harnesses through lightweight host-specific Hooks. The engine owns the methodology, routing, risk policy, evidence contracts, and learning logic; each host bridge only translates lifecycle events and decisions. MCP is an optional secondary interface for searching lessons, project decisions, and external knowledge—or for hosts without suitable Hooks. It is not the enforcement mechanism.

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



### 4.1 One Engineering Engine with lightweight Hook bridges

CraftLayer has one host-neutral Engineering Engine. All engineering decisions and policy logic live in this shared core; no host gets its own version of the methodology.

The first integration mechanism is lifecycle Hooks. A thin bridge for each host:
- Receives the host's event and tool payload.
- Normalizes it into a versioned CraftLayer event envelope.
- Calls the same local CraftLayer Engine/CLI.
- Maps the engine decision back to the host's Hook response contract.
- Reports unsupported or non-blockable behavior honestly.

The bridge contains no independent engineering policy. It is configuration plus a small protocol adapter. Tool-specific matchers should target only the events/tools that matter (for example prompt submission, sensitive shell/write/edit operations, and completion), not blindly run expensive checks before every tool call.

The engine should be callable as a local executable/library. A Hook invokes it for a bounded event; a permanently running Agent Runtime or workflow scheduler is not required. State and evidence are project-scoped and persisted deliberately.

### 4.1.1 Responsibilities of the shared engine

- **Task and risk assessment:** classify the request using model-provided context plus stable deterministic signals.
- **Methodology and skill routing:** select the minimum relevant reviewed procedure and return focused guidance.
- **Engineering process assurance:** maintain stage/requirement state, identify missing required evidence, and return a block/continue/ask/advisory decision according to policy and host capability.
- **Deterministic validation:** run or invoke narrow checks against actual artifacts, repository state, and tool outputs.
- **Project continuity:** persist handoff and correction candidates with freshness and project identity.
- **Learning governance:** extract candidate lessons from completed work, but require review before changing shared Skills or policies.
- **Knowledge provider interface:** retrieve project decisions, code relationships, and lessons from Cognee or another approved provider.

### 4.1.2 Automatic invocation versus semantic reasoning

A prompt/session Hook can invoke CraftLayer automatically and inject compact, relevant guidance. The model does not need to remember to call an MCP tool for that event. The local Engine is not a second LLM: it handles deterministic signals, policy, state, and evidence, while semantic reasoning remains with the host model unless the host explicitly supports a bounded model-backed Hook handler. Where a host cannot inject context, the bridge can still perform supported deterministic pre-tool, post-tool, and completion checks; higher-level engineering methodology becomes less automatic and must be marked accordingly.

### 4.1.3 Hook bridge contract

All host bridges use one normalized event contract, including:
- Event type and event ID.
- Host name, version, runtime surface (IDE/CLI/cloud), and Hook API version.
- Session/turn/subagent identifiers where available.
- Workspace/project identity and working directory.
- Tool name, matcher, and input/output when available.
- Current evidence/state reference.
- Hook deadline/timeout and the host's supported decision modes.

The engine returns a normalized decision such as:
- `allow` — proceed without changing behavior.
- `deny` — block only when this event and host support a real blocking response.
- `ask` — request user approval only when the host exposes that interaction.
- `inject_context` — attach concise, task-relevant guidance if supported.
- `continue_work` — prevent a completion/stop event when the host supports that behavior and a required gate is unmet.
- `record_only` — capture a signal without affecting execution.

The bridge maps the decision to the host's exact schema. Unsupported decisions become explicit advisory records; they must never be silently described as enforced.

### 4.1.4 Enforcement boundary

Hooks are deterministic event callbacks, but their guarantees differ by host, runtime surface, event, trust state, and failure mode. A host may fail open on script errors/timeouts, skip hooks that are not trusted, omit certain tool paths, or lack a blockable event entirely.

CraftLayer therefore maintains a capability profile for every supported host/surface/event:
- Event available?
- Matcher/tool coverage?
- Can it inject context?
- Can it block before execution?
- Can it prevent completion or request approval?
- What happens on timeout, crash, invalid output, or disabled/untrusted Hook?
- Are there excluded tool paths or cloud/CLI/IDE differences?

Only deterministic checks on a blockable event can be treated as a gate. Engineering judgments still require model reasoning and review; a Hook can enforce that required evidence exists, but it cannot guarantee that an architectural decision is wise.

Critical security controls must use the host's actual sandbox, permissions, approvals, and trusted/managed Hook mechanisms. A fail-open user Hook is not a security boundary.

### 4.1.5 Optional MCP interface

MCP is a secondary interface, not the primary workflow controller. Add it only when useful for:
- Searching durable lessons, project decisions, ADRs, and codebase knowledge.
- Querying an external Project Intelligence provider such as Cognee through a stable tool/resource API.
- Providing advisory guidance to a host with no suitable Hook API.
- Exposing a useful capability to other MCP clients/tools.

For hosts without Hooks, MCP can supply instructions and tools, but the model may forget to call them; it cannot intercept arbitrary tool execution or guarantee enforcement. Mark this path as advisory. If a host supports synchronous MCP-tool Hooks with blocking decisions, a bridge may call an MCP tool from the Hook, but the host's own Hook contract remains the enforcement mechanism.

Begin with local access and an explicit project boundary. A remote/shared MCP service requires authentication, user/project isolation, data retention, and privacy controls before implementation.

### 4.1.6 No competing runtime

The host continues to own the model loop, orchestration, subagents, terminal, filesystem, Git, sandbox, and execution. CraftLayer does not schedule agents or run a replacement workflow engine. It supplies the Engineering Intelligence policy and uses host events to observe, guide, and validate the work.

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



## 11. Optional MCP knowledge and capability interface

MCP is an optional secondary interface to the CraftLayer Engine, not the first enforcement layer.

### When MCP is useful
- Search reusable engineering lessons and reviewed corrections.
- Retrieve project decisions, ADRs, and knowledge-graph context.
- Query Cognee or another approved Project Intelligence provider.
- Expose CraftLayer capabilities to an MCP-only host or external engineering tool that has no suitable lifecycle Hooks.
- Offer explicit user-invoked guidance where an automatic Hook is unavailable.

### What MCP cannot guarantee
- It cannot ensure the model calls CraftLayer before every task.
- It cannot observe arbitrary shell, file, or tool activity unless the host passes that event to CraftLayer.
- It cannot replace a host's synchronous pre-tool blocking Hook.
- It cannot override host permissions, approval prompts, or sandboxing.

On an MCP-only host, the experience is advisory: server instructions, tool descriptions, and explicit prompts may improve usage, but the agent may skip them. Do not describe that as an enforced engineering gate.

### Relation to Hooks
The same Engine backs both interfaces. Host Hooks call the Engine directly for lifecycle decisions. MCP exposes selected read/search/record capabilities to the model. Where a host explicitly supports calling an MCP tool synchronously from a blocking Hook, a bridge may use that capability; the Hook remains responsible for mapping the returned decision to the host's block/allow contract.

Do not build a mandatory MCP server just to invoke the local Engine. Do not build a second set of policies for MCP tools.


## 12. Cross-host Hook strategy

### One bridge per host, one engine for all hosts

The initial supported host set is Codex, Claude Code, Cursor, Qoder, Antigravity (AGY), and Open Vetta. Support is built by mapping each platform's Hook events to the shared normalized event contract.

The host bridge is deliberately thin:
- Install/register the necessary Hook declarations.
- Match only the relevant tool/event names.
- Normalize host-specific payloads and identifiers.
- Invoke the same CraftLayer Engine.
- Map engine decisions back to the native result shape.
- Record unsupported behavior, trust requirements, and failure semantics.

All policy, Skill selection, risk evaluation, evidence requirements, state management, and learning logic remain in the Engine. No per-host fork of Engineering Intelligence is allowed.

### Initial lifecycle integration points

Use only the events justified by a specific purpose:
- **SessionStart:** load concise project state and verify freshness.
- **UserPromptSubmit / equivalent:** classify the request and inject a small set of relevant instructions or requirements.
- **PreToolUse:** enforce deterministic preconditions for selected sensitive tools and operations.
- **PostToolUse / PostToolUseFailure:** capture outputs, update evidence, and run narrowly scoped checks after relevant writes/commands.
- **Stop / completion:** check whether required acceptance evidence is present, request another pass where supported, or produce an honest incomplete status.

Do not run a heavyweight LLM workflow or broad repository scan on every Hook. Keep handlers fast, bounded, idempotent, and selective.

### Host capability differences

Host support is not binary. IDE, CLI, cloud, desktop, plugin API versions, and user trust settings can differ. Maintain a matrix at the event/tool/surface level. Examples:
- A host may block a tool at PreToolUse but not observe its hosted Web Search path.
- A Stop Hook may request another pass but must guard against infinite retry.
- A Hook may be installed but skipped until the user trusts its exact current script/hash.
- A timeout or missing bridge may fail open on one host and fail closed on another.
- A host can lack a given event on CLI while supporting it in the IDE.

Do not infer Hook parity from MCP compatibility or from another runtime surface.

### Hosts without usable Hooks

If a host lacks a suitable Hook for a needed capability:
1. Use its native Skills/rules/commands if they provide a better entry point.
2. Use optional MCP tools/resources for advisory knowledge or explicit invocation.
3. Clearly mark any policy that cannot be enforced there.
4. Add independent CI/repository checks if a deterministic invariant must hold outside the Agent loop.

### Later packaging

A host may require a small plugin/extension to install its Hook bridge or expose commands. That package is only the delivery mechanism for the bridge; the single Engine remains shared. Native plugins are not a separate product architecture.

## 13. Repository structure

The structure keeps one shared Core/Engine. Host integrations live in a thin plugins folder; there are no separate engineering engines or policy trees per host.

```text
craft-layer/
├── README.md
├── docs/
│   ├── PROJECT_PLAN.md
│   ├── SKILL_REVIEW.md
│   ├── ARCHITECTURE.md
│   ├── HOST_COMPATIBILITY.md
│   └── decisions/
├── core/                    # The one CraftLayer Engineering Engine
│   ├── entry/
│   ├── policy/
│   ├── skill-routing/
│   ├── assurance/
│   ├── state/
│   ├── providers/
│   └── hooks/               # Shared event/decision contract and runner
├── skills/                  # Reviewed, host-neutral procedures
├── plugins/                 # Thin host-specific Hook registration/payload mapping
├── scripts/                 # Portable checks and setup utilities
├── evals/                   # Cases, fixtures, rubrics, and baselines
└── tests/                   # Core and integration contract tests
```

A plugin contains only host event registration, payload normalization, decision mapping, and installation metadata. It calls the one Core. Add the optional MCP interface only when knowledge/search value is demonstrated; do not create a mandatory MCP package just to invoke the Core.

## 14. MVP scope

The first usable release focuses on:
- One compact host-neutral Engineering Entry policy.
- A small, audited set of task-triggered procedures.
- Clear triggers, exclusions, and Hook-triggered entry where supported.
- Quick, Standard, and High-Assurance depth with stable risk escalation.
- One shared Engine callable from bounded host Hook events.
- Thin Hook bridges for the selected host surfaces; no duplicated engineering policy.
- Optional Project Intelligence provider interface (Cognee only if Phase 0 approves it).
- Requirement traceability and evidence records with honest provenance/freshness.
- Lightweight handoff and correction capture through lifecycle events plus explicit user operations.
- Portable validators invoked by shared Hook handlers where event timing and host semantics allow.
- Baseline and holdout evaluation for representative tasks.

Custom agent runtime, custom vector database/GraphRAG, mandatory Cognee, Memless, KVCARD, autonomous learning engine, and large observability platform are not MVP prerequisites. The Engine and a small set of thin Hook bridges are the core delivery path. Optional MCP knowledge/search remains conditional on a demonstrated retrieval use case. Project Intelligence providers remain optional until Phase 0 evidence supports adoption.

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
- Complete the upstream Skills/Assets audit.
- Evaluate Cognee as the leading Project Intelligence provider.
- Audit Hooks by host, event, tool coverage, runtime surface, trust, blocking, and failure semantics across Codex, Claude Code, Cursor, Qoder, AGY, and Open Vetta.
- Choose one accessible no-subscription host/model for the first baseline and Hook spike.
- Define task corpus, graders, trace logging, and comparison protocol.
- Run the native-host baseline before designing intervention behavior.
- Publish the evidence-backed MVP decision.

### Phase 1 — Shared Engineering Engine
- Implement the host-neutral Engineering Engine as a library/CLI with a stable normalized event and decision contract.
- Implement compact task/risk assessment, adaptive engineering depth, and the audited skill-routing policy.
- Package the reviewed Skills/procedures in host-neutral form.
- Implement requirement/evidence state, deterministic validators, and completion/handoff logic.
- Implement a single local Hook runner that accepts normalized events and calls shared core logic.
- Add project-scoped state, correction capture, idempotency, bounded execution, and safe failure handling.

### Phase 2 — Initial Host Hook Bridges
- Build thin Hook bridges for the selected baseline host and the next highest-value host.
- Map session, prompt, selected pre-tool, relevant post-tool, and completion events where supported.
- Verify real blocking behavior, trust/approval requirements, failure modes, and tool coverage.
- Extend the same bridge contract to the remaining target Hosts after the first integrations work.
- Keep native Skills as a packaging/discovery enhancement, not a second methodology engine.

### Phase 3 — Project Intelligence & Optional MCP
- Complete Cognee adoption decision.
- If approved, connect the shared provider interface to Cognee for code graph, semantic retrieval, lessons, and project decisions.
- Use MCP as an optional knowledge/search interface or for hosts without suitable Hooks.
- Validate project/session isolation, data freshness, provenance, privacy, and cost.
- Keep CraftLayer's risk policy, evidence logic, and learning governance in the shared Engine.

### Phase 4 — Evaluation & Refinement
- Compare Native Host, minimal guidance, pinned Superpowers, and CraftLayer with Hooks enabled.
- Re-run conditions in an interleaved order, use independent holdout, and preserve task fixtures.
- Measure Hook activation, skip/failure rates, gate accuracy, false blocks, task outcomes, and overhead.
- Remove checks/Skills that do not improve results.

### Phase 5 — First Release & Expansion
- Package the Engine and validated Hook bridges with setup/update/troubleshooting docs.
- Add optional MCP knowledge endpoints if the Project Intelligence/search use case justifies them.
- Expand to more hosts only with a verified capability profile and clear user value.
- Publish evaluation results and documented enforcement limitations.

## 17. Definition of done

The first usable release is ready when:
1. Every shipped procedure has been inspected, licensed, attributed, and evaluated for overlap.
2. Simple tasks stay lightweight and high-risk tasks escalate on explicit risk signals.
3. The shared Engine is called automatically by the selected host Hook events and its behavior is validated with external traces.
4. Thin Hook bridges cover the selected prompt, pre-tool, post-tool, and completion events with documented limits; unsupported gates are reported as advisory.
5. Checks report real execution evidence with clear provenance and freshness.
6. Completion reports distinguish what was tested, what was not, and what remains for review.
7. Handoff state is concise, project-scoped, and revalidated before use.
8. Workspace access, security boundaries, and host permission limitations are explicit.
9. Evaluation shows meaningful improvement on target failures without unacceptable overhead or regressions.
10. Installation, update, troubleshooting, transport, workspace scoping, and contribution guidance are documented.
11. No host-specific Engineering Intelligence logic is duplicated; each bridge is a thin event/configuration layer. Optional MCP is shipped only when retrieval use cases justify it.

## 18. Product success statement

CraftLayer succeeds when it measurably improves reliable engineering outcomes and the trustworthiness of completion reports, while preserving speed on simple tasks and avoiding unnecessary tokens, agents, tools, infrastructure, and ceremony.
