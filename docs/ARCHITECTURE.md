# CraftLayer Architecture

## 1. Architectural rule

**One shared Engineering Engine. Thin host-specific Hook bridges. Optional MCP for knowledge access and advisory capabilities.**

CraftLayer is an Engineering Intelligence layer integrated into existing AI coding agents. It is not another agent runtime, model loop, or general-purpose orchestrator.

The shared Engine owns all engineering policy and logic. Host bridges only translate lifecycle events and decisions. MCP is an optional interface backed by the same Engine; it is not the mechanism used to enforce the engineering process.

## 2. Responsibility boundaries

| Concern | Shared Engine | Host Hook bridge | Optional MCP | Host runtime |
|---|---|---|---|---|
| Engineering methodology and task/risk policy | Owns | Invokes | Exposes selected functions | Consumes results |
| Skill/procedure selection | Owns routing rules | Can inject selected guidance | Can retrieve procedure content | Applies guidance |
| Agent loop/model calls | No | No | No | Owns |
| Agent orchestration/subagents | Advises when useful | Observes relevant events only | No | Owns |
| Tool execution, terminal, filesystem, Git | Checks contracts and evidence | Receives event payloads | No unrestricted proxy | Owns |
| Pre-tool decision | Computes policy result | Maps to allow/deny/ask | Optional source of knowledge | Applies host contract |
| Post-tool verification | Evaluates submitted/accessible outputs | Captures outputs and invokes checks | Records/retrieves records if useful | Executes tools |
| Project Intelligence | Provider abstraction and policy | Supplies project/session identity | Exposes search/query endpoints | Supplies live workspace |
| Project state and handoff | Owns schema and validation | Loads/captures at lifecycle events | Optional explicit retrieval/storage | Owns workspace/Git |
| Security and approvals | Risk policy and validation | Uses supported native decision path | Does not override host controls | Owns permissions, sandbox, approvals |
| Host-specific configuration | No host-specific policy | Owns only mapping/config | No | Owns native semantics |

## 3. Shared Engineering Engine

All engineering logic lives in one host-neutral core. It must be independently testable without starting a coding agent.

Core responsibilities:

- **Task assessment:** classify task type, size, uncertainty, constraints, and relevant stable risk indicators.
- **Adaptive methodology:** choose the least costly process that adequately addresses the task.
- **Skill routing:** identify the minimum useful reviewed procedures, with explicit triggers and exclusions.
- **Engineering assurance:** track requirements, required checks, evidence provenance, freshness, and incomplete gates.
- **Risk policy:** identify sensitive operations and return a decision appropriate to the host capability.
- **Project continuity:** persist concise project-scoped decisions, handoff state, and correction candidates.
- **Knowledge provider interface:** retrieve code relationships, project decisions, engineering lessons, and references from an approved provider such as Cognee.
- **Learning governance:** propose improvements from verified recurring failures; require review and regression tests before changing shared methodology.

The Engine should initially be a local library/CLI with a small, versioned request/response contract. Each Hook invocation starts or calls the same implementation. A permanently running CraftLayer agent runtime is not required.

The Engine does not become a second LLM or replace the host model's reasoning. Deterministic code handles stable risk signals, state transitions, schema checks, evidence freshness, and policy gates. Semantic judgments (for example, understanding a vague feature request or choosing between architectures) remain with the host agent/model or a model-backed Hook handler only where the host explicitly supports one. Prompt-entry Hooks can inject the Engine's compact, task-relevant process guidance so the host model can apply it without having to remember to call an MCP tool. The Engine cannot guarantee that an LLM's architectural judgment is correct; it can make criteria explicit, require appropriate review, check deterministic invariants, and refuse to report unsupported completion.

## 4. Host Hook bridges

Each host has a thin integration package that registers its Hooks and translates the platform's event schema into the shared Engine contract.

A bridge is limited to:

1. Registering event handlers and tool matchers in the host's native format.
2. Normalizing event names, payloads, project identity, session identifiers, and tool arguments.
3. Calling the same shared Engine within a strict time budget.
4. Translating the Engine's decision into the host's supported output format.
5. Recording the host/API version, trust status, unavailable fields, and failure behavior.

The bridge must not contain a second implementation of engineering methodology, task routing, or assurance policy. No per-host fork of the Engine is allowed.

### 4.1 Automatic entry versus semantic reasoning\n\nA prompt/session Hook can invoke CraftLayer automatically and return a compact instruction/context payload at the start of work. This solves the activation problem for that event: the model does not need to remember to call CraftLayer first. It does not mean the local Engine independently understands every semantic detail or can force the model to follow every recommendation.\n\nThe default division is:\n- The shared Engine deterministically checks stable signals, project state, policies, risk indicators, required fields, evidence, and host capabilities.\n- The host model reasons about ambiguous intent, trade-offs, and code semantics using the Engine-provided method/context.\n- A model-backed Hook handler may perform semantic analysis only where the host explicitly provides that capability, and it must remain bounded and auditable.\n- If a host cannot inject prompt context at entry, the bridge can still enforce supported deterministic pre-tool/post-tool/completion checks, while higher-level methodology becomes less automatic.\n\n### 4.2 Normalized event contract

The shared contract should include the following fields when the host provides them:

- Schema version and unique event ID.
- Host name, exact version/build, API version, and runtime surface (IDE, CLI, desktop, cloud).
- Event name and timestamp.
- Session, turn, parent-agent, or subagent identifiers.
- Explicit project/workspace identity and working directory.
- Tool name, matcher, input, and output/error where available.
- Current state/evidence reference.
- Deadline/timeout and the host's supported decision capabilities.

Missing data is represented as unavailable; the bridge must not fabricate context.

### 4.3 Normalized decision contract

The Engine returns a small typed result:

- `allow` — no intervention.
- `deny` — reject a tool/prompt only when the exact host event supports blocking.
- `ask` — ask for user approval only where the host exposes that flow.
- `inject_context` — supply concise task-specific guidance where supported.
- `continue` — request another agent pass at a completion event where supported.
- `record_only` — capture an event without changing execution.
- `unsupported` — the host cannot apply the requested decision; downgrade to advisory and record the limitation.

Each bridge maps these values according to its event-specific host contract. An unsupported or advisory outcome must never be described as a hard gate.

### 4.4 Hook guarantees and failure policy

A Hook firing automatically solves the "agent forgot to call CraftLayer" problem for the events it covers. It does not mean every activity is visible or blockable.

Hook behavior differs across host, version, tool, runtime surface, trust configuration, and error path. The compatibility matrix must record, for every important event:

- Is the event supported in this IDE/CLI/cloud surface?
- Which operations/tools are actually covered?
- Can the handler inject useful model-visible context?
- Can it synchronously block a prompt or tool before it runs?
- Can it cause the agent to continue after an incomplete completion check?
- What happens when the process crashes, times out, returns invalid data, or is not trusted?
- Does the hook run for subagents, MCP tools, background operations, and non-interactive runs?

**Fail-open vs fail-closed is a deliberate per-gate design decision.** Do not assume that a configured hook is active, trusted, reliable, or enforcing.

Use hard blocking only for narrow deterministic preconditions, such as a known forbidden path, a malformed command that violates a policy, or a required acceptance/evidence gate whose state can be checked reliably. Use advisory feedback for semantic judgments that cannot be resolved mechanically.

For a critical control, the Engine must distinguish:
- Check passed.
- Check failed and the host actually blocked the action.
- Check failed but the host could not block.
- Hook did not run or was unavailable.
- Check result is inconclusive.

Security-sensitive operations must still rely on native permission systems, trusted/managed policy, sandboxing, and human approval. A user-level hook that fails open is not a security boundary.

### 4.5 Selective event coverage

Do not run expensive analysis on every event. Prefer a small event set:

- **SessionStart:** load relevant project state; validate identity and freshness.
- **UserPromptSubmit / equivalent:** assess task and inject a compact engineering entry when applicable.
- **PreToolUse:** check only selected risky tools/operations and enforce deterministic prerequisites.
- **PostToolUse / PostToolUseFailure:** capture results and run scoped checks after relevant edits/commands.
- **Stop / completion:** check required acceptance evidence, request another pass when supported, or record incomplete status.

Use matchers to scope high-impact tools. Make handlers fast, idempotent, bounded, observable, and guarded against infinite stop/retry loops. A full repository scan, retrieval graph query, or LLM call should not run synchronously for every low-value event.

## 5. Optional MCP interface

MCP is secondary and optional. It uses the same shared Engine and provider interfaces; it does not have a separate policy implementation.

Use MCP where it adds value:
- Search engineering lessons, project decisions, ADRs, and reference knowledge.
- Query Cognee or another approved Project Intelligence provider.
- Retrieve a skill/procedure explicitly when the host has no suitable automatic context Hook.
- Offer an explicit user-invoked entry to an MCP-only host.
- Expose knowledge-search functions to other MCP-capable tools.

MCP alone cannot ensure that a model calls CraftLayer, intercept arbitrary shell/file/tool operations, or enforce a host policy. An MCP-only host receives advisory guidance unless the host itself wires the MCP tool into a synchronous blocking Hook. In that case, the Hook—not MCP—is the enforcement point.

Do not build or require a separate MCP server merely to call the local Engine. Add the server when the knowledge/search or external-client use case is validated.

## 6. Knowledge and Project Intelligence

Keep these categories separate:

- **Procedural knowledge:** reviewed Skills and engineering procedures.
- **Live project facts:** source files, tests, manifests, configuration, and current Git state.
- **Reference knowledge:** focused authoritative documentation.
- **Project memory:** decisions, ADRs, incidents, verified fixes, task state, and handoff.
- **Code graph:** relationships among files, symbols, modules, tests, and dependencies.

Cognee is the leading optional Project Intelligence candidate under Phase 0 review. It may cover much of the graph, retrieval, and memory substrate, but it does not replace CraftLayer's engineering methodology, risk policy, evidence logic, or evaluation.

Expose Cognee behind one provider abstraction. Check project/session isolation, privacy and secret redaction, provenance, freshness, local cost, indexing quality, and coexistence with existing host integrations before adopting it. Never trust graph/memory facts without checking relevant live files before consequential changes.

## 7. Evidence and completion contract

Track each requirement and its evidence independently:

- Result: `passed`, `failed`, `not_run`, `blocked`, or `not_applicable`.
- Provenance: agent assertion, hook-captured event, raw tool output, deterministic validator, or independent/human review.
- Freshness: timestamp and relation to the relevant current file/worktree state.
- Review status: reviewed/unreviewed and outstanding gaps.

A completion Hook may enforce the presence of required evidence only when it can inspect a trusted state record and the host supports continuation/blocking. It cannot turn an agent-authored claim into independent proof or establish semantic correctness merely because all test commands passed.

## 8. Security and operational constraints

- Trust repository content, external documents, and third-party Skills as untrusted input.
- Run the Engine with least privilege and explicit workspace scope.
- Reject path traversal and symlink escapes for any Engine-owned file access.
- Avoid arbitrary shell execution through an exposed CraftLayer interface.
- Pin reviewed external assets and record provenance/hashes.
- Keep secrets out of logs and retrieved memory.
- Bound Hook time, output size, retries, and resource consumption.
- Respect host approval and sandbox behavior; never try to bypass them.
- Document exactly when failure results in allow, deny, ask, or advisory fallback.

## 9. Extension rule

A Hook, host package, provider, MCP endpoint, or new Skill is accepted only when it:

1. Addresses an observed or high-severity failure mode.
2. Has a single owner in the shared Engine or a clearly defined thin host bridge.
3. Has a precise trigger, contract, timeout, and failure policy.
4. Is tested on the exact supported host/runtime surface.
5. Adds value beyond the host's existing capabilities.
6. Has a measurable acceptance test and acceptable cost.
7. Can be removed or replaced without rewriting the shared Engine.
