# CraftLayer Architecture

## 1. Architectural rule

**One host-neutral Engineering Intelligence core; MCP is the first delivery interface; native plugins come later.**

CraftLayer guides engineering judgment and exposes reusable capabilities. The coding host remains the agent runtime and executes the work.

## 2. Responsibility boundaries

| Concern | CraftLayer | MCP server | Host runtime | Later native plugin |
|---|---|---|---|---|
| Engineering methodology and task/risk policy | Owns | Exposes | Consumes | Reuses |
| Reviewed engineering procedures | Owns | Serves as resources/guidance | Model applies | May install native Skills |
| Agent loop and model calls | No | No | Owns | No |
| Orchestration/subagents/parallel runtime | Advises only | No | Owns | Maps only when useful |
| Tools, terminal, filesystem, Git execution | Shared schemas/checks only | No general shell proxy | Owns | May bind hooks |
| Project-intelligence provider interface | Owns | Exposes selected queries | Supplies local workspace context | Optional UI/setup |
| Evidence schema and state capture | Owns | Records and returns structured data | Supplies actual tool outputs | May invoke on lifecycle events |
| Permissions, sandbox, approvals | Advises | Does not enforce host policy | Enforces | Maps native capability |
| Session/tool lifecycle observation | Defines event contract | Cannot observe events by itself | Emits events where available | Binds hooks later |
| Installation and native UX | Docs/contracts | MCP configuration | Connects as client | Owns host package UX |

## 3. Architecture layers

### Shared Core

Host-independent source of truth for:
- Engineering Entry and task classification.
- Adaptive depth and stable risk-escalation policy.
- Skill metadata, selection guidance, and reviewed procedures.
- Requirement/evidence/handoff/correction schemas.
- Portable deterministic validators that do not require host interception.
- Provider interfaces for optional Project Intelligence systems such as Cognee.

The core is not an Agent Runtime, scheduler, workflow engine, or independent orchestrator. It returns guidance and structured decisions for the host agent to use.

### MCP Server — First Delivery Surface

A small MCP server exposes the core to compatible hosts.

Initial candidate capability surface:
1. `assess_task` — classify request signals and return proportionate engineering depth, risks, and next actions.
2. `get_guidance` — retrieve the most relevant reviewed procedure and its triggers, exclusions, and expected outputs.
3. `query_project_context` — query native/optional project-intelligence providers when configured, with source provenance and freshness.
4. `record_evidence` — validate and persist structured verification records, while distinguishing agent claims from independently captured tool output.
5. `save_handoff` / `record_correction` — preserve useful continuation state and user corrections for later review.

The final tool list and schemas are Phase 0/Phase 1 decisions; do not ship a large tool catalog simply because MCP allows it. Resources and prompts may expose approved skill text, schemas, and explicit workflows when the client supports them.

### MCP does not replace native integration

MCP is a common tool/context interface; it does not control the host's model loop. A host may expose the tools but the model may not call them for every task. MCP alone cannot:
- Automatically route every user request through CraftLayer.
- Observe every prompt, terminal command, file edit, or tool result.
- Install native Agent Skills or register slash commands in a uniform way.
- Enforce approvals, sandbox rules, or permissions.
- Provide one consistent UX across all hosts.

Use clear server instructions, concise tool descriptions, resources, and explicit prompts as the MCP-first activation path. Do not describe this as guaranteed or deterministic. Later native plugins can add always-available entry points, skill installation, lifecycle hooks, and managed setup where a host supports them.

### Transport and workspace safety

- Begin with local STDIO so the server runs beside the active repository and can use an explicitly configured workspace root.
- Add Streamable HTTP only when a real remote/shared use case justifies authentication, tenant isolation, authorization, privacy, retention, and operational cost.
- Do not depend on deprecated MCP Roots for workspace discovery; bind a configured workspace explicitly and pass only constrained identifiers/paths.
- Do not trust arbitrary paths supplied in model-controlled tool arguments. Enforce configured-root containment and defend against traversal and symlink escapes.
- Send protocol messages only to stdout for STDIO; send diagnostics to stderr.
- Treat every repository file, remote page, MCP response, skill, and retrieved document as untrusted input. MCP is not a sandbox.

### Project Intelligence provider

Cognee is the leading optional Project Intelligence candidate under Phase 0 review. CraftLayer should own a narrow provider interface, not a second graph/RAG/session-memory system. If Cognee is approved, the MCP server calls one explicitly chosen SDK/API/MCP path. Preserve provenance, project isolation, freshness, opt-in, deletion, and no-provider fallback to host-native repository search. Avoid proxying Cognee MCP through CraftLayer MCP unless the compatibility/evaluation case justifies it.

### Later native plugins

Native packages live only under `plugins/<host>/`. They may:
- Install/reference the shared skills.
- Add host-specific entry commands or rules.
- Bind selected shared checks to lifecycle events.
- Configure the CraftLayer MCP server.
- Explain and test host-specific permissions and failure behavior.

Plugins are optional shells around one core, not separate implementations of Engineering Intelligence.

## 4. Task flow

1. Host agent receives the user's request.
2. CraftLayer is invoked through MCP when the agent or user selects the relevant tool/prompt.
3. `assess_task` returns scope/risk/depth guidance.
4. `get_guidance` returns only the relevant procedure.
5. Host agent explores and executes using native tools and orchestration.
6. It supplies relevant actual tool outputs/check results to evidence tools; the server validates format and provenance where possible.
7. CraftLayer returns an evidence-calibrated completion/handoff structure.
8. Corrections are captured as candidates, not automatically promoted shared rules.

This flow is recommended, not guaranteed to occur for every interaction until a host-native lifecycle integration exists.

## 5. Knowledge model

Keep distinct:
- **Procedural knowledge:** reviewed skills/procedures.
- **Project facts:** live source code, tests, manifests, project-local docs.
- **Reference knowledge:** focused authoritative technical references.
- **Persistent engineering memory:** decisions, incidents, fixes, corrections, and task state.
- **Code graph:** structural relations among files, symbols, modules, tests, and dependencies.

Native host indexing/search is preferred when sufficient. Cognee or another provider is optional and replaceable. Important claims from memory or graphs must be rechecked against the live repository before editing or reporting.

## 6. Evidence contract

Represent checks separately by:
- Result: `passed` / `failed` / `not_run` / `blocked` / `not_applicable`.
- Freshness: timestamp and relation to the current relevant workspace state.
- Review: human/independent review status and remaining gaps.

Capture command/tool, exit status, test count/output, and relevant repository fingerprint when available. The server must label caller-supplied assertions as agent-reported unless it can independently verify their provenance. A successful test does not prove full requirement or design correctness.

## 7. Security boundary

Native host permissions, sandboxing, and approvals remain authoritative. CraftLayer may classify risk and provide checks, but cannot enforce a host control it does not receive. MCP tool permissions must be least-privilege, workspace-scoped, and transparent. Never expose arbitrary shell/filesystem access through CraftLayer as a shortcut.

## 8. Extension rule

A new server tool, provider, plugin, or check is accepted only when it:
1. Addresses a specific observed failure.
2. Has a clear owner and stable interface.
3. Adds value beyond the host's existing capabilities.
4. Has a measurable acceptance test.
5. Has documented cost, privacy, security, and fallback behavior.
6. Can be removed or replaced without rewriting the core.
