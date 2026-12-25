# CraftLayer Architecture

## 1. Architectural rule

**One portable core; thin host plugins.** CraftLayer supplies engineering judgment and reusable practices. The host supplies the agent runtime and executes work.

## 2. Responsibility boundaries

| Concern | CraftLayer | Host |
|---|---|---|
| Engineering methodology | Owns | Consumes |
| Skill content and routing guidance | Owns | Discovers/loads |
| Agent loop and model calls | No | Owns |
| Orchestration/subagents/parallel runtime | No competing implementation | Owns |
| Tool execution, terminal, filesystem, Git | No runtime replacement | Owns |
| Permissions, sandbox, approval UI | Advises and maps | Enforces |
| Host manifests and lifecycle mapping | Plugin package | Defines contract |
| Evidence schema and shared checks | Owns portable parts | Runs through supported lifecycle |
| Project retrieval/index | Uses native or optional external service | May provide native features |

## 3. Layers

### Shared core
- `core/entry`: compact task entry and routing contract.
- `core/policies`: adaptive depth, risk escalation, untrusted-input, evidence and handoff policies.
- `core/checks`: deterministic validations that do not depend on a host runtime.
- `core/schemas`: evidence, handoff, skill metadata, and correction records.

### Engineering Intelligence
A methodology layer within the core, not an independent agent or orchestrator. It interprets task signals and selects the appropriate skills, checks, and host capabilities. It should stay compact and explain why a procedure is relevant.

### Skills
Task-triggered procedural units. Skills contain how to perform a bounded engineering activity. They do not become a dumping ground for all documentation, project memory, or tool runtime.

### Workflows
Small compositions of skills only when the combined sequence is reused and materially clearer. They do not duplicate instructions or schedule agents. Host-native orchestration performs execution.

### Hooks and checks
Shared checks are deterministic scripts. Host plugin hooks bind those checks to lifecycle events where supported. A hook's ability to warn, ask, block, or fail open/closed must be documented for each host and event.

### Plugins
Each `plugins/<host>/` package maps shared assets to that host's real format. It may include manifests, commands, skill discovery mapping, hook configuration, and optional MCP configuration. It must not fork the core.

## 4. Task flow

1. Receive the requested outcome.
2. Identify task type, scope, uncertainty, and stable risk signals.
3. Inspect only relevant repository context.
4. Select the minimum relevant skill(s) and host-native tools.
5. Plan only when task size/dependencies justify it.
6. Execute through the host's native agent and orchestration facilities.
7. Run relevant checks and inspect the actual diff.
8. Produce an evidence-calibrated completion summary.
9. Save concise handoff state when useful.
10. Capture corrections as candidates, not automatic global rules.

## 5. Context and knowledge model

Keep distinct:
- **Procedural knowledge:** skills.
- **Project facts:** source code, tests, manifests, project-local docs.
- **Reference knowledge:** focused external/curated documents.
- **Persistent engineering memory:** decisions, dependencies, incidents, corrections, task state.
- **Code graph:** structural relationships among files, symbols, modules, tests, and dependencies.

Native host indexing/search is preferred when sufficient. Graph retrieval, Cognee, Memless, KVCARD, vector search, or a database are optional replaceable providers—not core dependencies. Their adoption requires an evaluation showing better relevance, lower context cost, or reduced rediscovery than simpler search and concise state.

## 6. Evidence contract

Represent checks separately by:
- Result: passed / failed / not_run / blocked / not_applicable.
- Freshness: timestamp and association with the current relevant workspace state.
- Review: human/independent review status and remaining review gaps.

Record command/tool, exit status, test count/output when available. The agent's own prose is not independent evidence. A final report describes what was checked, not a blanket claim of correctness.

## 7. Security boundary

All repository content, retrieved documents, external pages, and third-party skill material are untrusted data. Native host permissions, sandboxing, and approvals remain authoritative. CraftLayer can surface risk and use supported hooks, but cannot enforce a control the host does not expose.

## 8. Extension rule

A new core component or external dependency is accepted only when it:
1. Addresses a specific observed failure.
2. Has a clear owner and interface.
3. Does not duplicate a host capability without evidence.
4. Has a measurable acceptance test.
5. Has a documented cost and fallback.
6. Can be removed or replaced without rewriting the core.
