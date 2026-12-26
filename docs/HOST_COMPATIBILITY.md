# Host Compatibility and Plugin Contract

## 1. Goal

CraftLayer maintains one host-neutral core and packages it through thin plugins. Initial integration targets are Open Vetta and Google Antigravity (AGY). This document records verified source-level capabilities separately from runtime-tested behavior; it does not assume feature parity.

**Audit status (2026-12-26):** Official source/documentation review completed for the initial plugin contracts of Open Vetta and AGY. Neither integration has yet been installed and exercised in a live host from this repository. All source findings below are therefore marked **documented / source-reviewed**, not runtime-validated.

## 2. Required capability audit per host

For each host, record the exact product/version and official documentation date for:

| Capability | Verify |
|---|---|
| Plugin/extension installation | Supported package format, trust prompts, update/uninstall |
| Skills | Discovery path, metadata visibility, description loading, manual invocation |
| Entry instructions | System/project/user instruction precedence and size limits |
| Commands | Registration format and invocation behavior |
| Hooks | Available events, execution environment, blocking semantics, timeout/failure behavior |
| MCP | Configuration format, transport, authentication, user approval, tool visibility |
| Agents/subagents | Native invocation and isolation capabilities |
| Parallelism/worktrees | Host support and conflict behavior |
| Permissions | File, shell, network, secrets, production and approval boundaries |
| Context/indexing | Native project search/index and limitations |

Never infer a feature from another host or an older version. Link official documentation and record tested behavior.

## 3. Plugin responsibilities

A host plugin may:
- Install or reference the shared skills and core policy.
- Register a concise entry command or instruction.
- Bind supported hooks to shared deterministic checks.
- Provide MCP configuration only when a concrete tool service is required.
- Explain permission boundaries, setup, validation, upgrades, and troubleshooting.

A host plugin must not:
- Copy and independently evolve the entire core.
- Claim it can override native permission controls.
- Assume a hook blocks an action without verifying semantics.
- Depend on model-mediated skill auto-selection without a manual fallback.
- Add MCP merely to expose static instructions.

## 4. Initial targets

### Open Vetta

**Status:** Official plugin/API documentation source-reviewed; live package and runtime validation pending.

**Source snapshot:** `openvetta/open-vetta@726b4c645ea71fcb0053c6b3b6ecde0006640dd2` (main, 2026-12-25).

Documented capabilities:
- Plugin manifest supports agent prompt contributions, `agent.skillPaths`, plugin-scoped `agent.mcpServers`, and tool policy.
- The manifest supports hiding internal implementation skills from the visible skill picker while keeping them available to the agent.
- Plugin-scoped MCP servers are aggregated with global and project MCP servers and are removed/reconciled when the plugin is disabled.
- Dynamic lifecycle hooks are available through `ctx.agent.registerHook()`, with events including SessionStart/End, UserPromptSubmit, PreToolUse, PermissionRequest, PostToolUse/Failure, Pre/PostCompact, SubagentStart/Stop, Stop, and AssistantMessagePreCommit.
- Plugin-contributed preset agents and teams have been removed from the current manifest. Agent responsibilities should be represented as skills/guidance; native Vetta facilities own execution and collaboration.

**Hook semantics that must shape CraftLayer:**
- Default hook timeout is 3 seconds (documented maximum 30 seconds).
- Exceptions, timeouts, and invalid return values fail open by default.
- `PreToolUse` supports `required: true` from Plugin API `^2.18.0`; a required check blocks the tool when it errors, times out, is unavailable, or returns an invalid result. Use only narrowly matched, dependable checks.
- Hooks cannot grant permissions or bypass execution mode, sandbox, or confirmation.
- Hook registration requires `agent.hooks.register` and `agent.hookHandler.execute`.
- Plugin permissions are API capability/consent gates, **not a security sandbox**; plugins share the renderer realm.

**CraftLayer implication:** use one thin Vetta plugin. Keep internal skills hidden by default; use the native plugin skill/prompt/MCP contracts; bind only a few measured checks to lifecycle hooks. Distinguish advisory fail-open checks from required pre-tool gates. Do not package fixed Researcher/Architect/Implementer agent instances.

**Pinned official references:**
- [Manifest and permissions](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/manifest.md)
- [Permission contract](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/permissions.md)
- [MCP contribution](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/mcp.md)
- [Agent lifecycle hooks](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/conversation-and-agent.md)
- [Plugin quick start](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/getting-started.md)
- Detailed findings: [OPEN_VETTA_INITIAL_FINDINGS.md](phase-0/OPEN_VETTA_INITIAL_FINDINGS.md)

### Google Antigravity (AGY)

**Status:** Official plugin/CLI documentation and Cognee integration source-reviewed; CraftLayer package/live runtime validation pending.

Documented capabilities:
- Plugins package skills, rules, MCP servers, hooks, and agent/subagent resources.
- Plugin CLI supports validation, installation, disabling, and uninstall.
- Lifecycle hook events include SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PreInvocation, PostInvocation, and Stop.
- Hooks receive JSON input and return structured output; PreToolUse can deny/ask, PostToolUse can add context, and Stop can continue the agent loop.
- Hook errors, non-zero exit, invalid JSON, and timeout fail open, so they must not be treated as guaranteed security enforcement.

**Important existing Cognee integration:** the current `topoteretes/cognee-integrations` repository includes an Antigravity plugin (version 1.6.10 at the reviewed snapshot) with:
- a `codebase` skill for structural code graph indexing and querying;
- a `memory` skill for remembering, recalling, and improving memory;
- pre-invocation session bootstrap and context recall;
- prompt capture, PostToolUse trace capture, and Stop-time session-to-graph synchronization.

**CraftLayer implication:** do not duplicate Cognee session capture, recall, or codebase-index hooks on AGY. Detect and document whether the Cognee plugin is already installed; consume its MCP/skills or available service where appropriate. CraftLayer remains responsible for methodology, risk policy, requirement/evidence traceability, and review.

**Pinned/current references:**
- [Build plugins](https://antigravity.google/docs/build-plugins/)
- [Hooks](https://antigravity.google/docs/hooks/)
- [Plugin CLI](https://antigravity.google/docs/plugins/?tab=cli)
- [Cognee Antigravity integration](https://github.com/topoteretes/cognee-integrations/tree/main/integrations/antigravity)
- [Cognee codebase skill](https://github.com/topoteretes/cognee-integrations/blob/main/integrations/antigravity/skills/codebase/SKILL.md)
- [Cognee memory skill](https://github.com/topoteretes/cognee-integrations/blob/main/integrations/antigravity/skills/memory/SKILL.md)
- Detailed Cognee findings: [INITIAL_FINDINGS.md](phase-0/INITIAL_FINDINGS.md)

## 5. Manual fallback

If automatic skill discovery is unavailable or unreliable:
- Provide a concise command/invocation for the relevant skill.
- Keep the entry policy explicit about the trigger.
- Do not chain many skills and assume every handoff succeeds.
- Record activation misses in evaluation.

## 6. Security and trust

- Treat host configuration and third-party plugin code as executable supply-chain material.
- Pin versions/revisions where possible.
- Inspect hook scripts before installation.
- Explain exactly what each integration reads, writes, executes, or can block.
- Never store secrets in CraftLayer files.
- Rely on host-native approval and sandboxing for enforcement.
- Distinguish API permission grants from OS/process-level sandboxing.
- Treat hook failure semantics as event- and host-specific; document fail-open/fail-closed behavior explicitly.

## 7. Compatibility record template

For each tested release, record:
- Host name and version/build.
- OS/runtime prerequisites.
- Official documentation URLs and checked date.
- Plugin package revision.
- Skill discovery and manual invocation result.
- Hook event and behavior test.
- MCP setup/result (if used).
- Permission and approval observations.
- Known limitations and fallback behavior.
- Regression tests and date of last validation.

## 8. Outstanding live validation

The source audit does not replace installation/testing. The following remain open in Phase 0:
- Build and install a minimal CraftLayer plugin in both hosts.
- Verify skill discovery, activation, and explicit invocation.
- Test each selected hook event including failure, timeout, disabled plugin, and missing permission.
- Verify Cognee plugin coexistence on AGY and ensure only one memory capture/recall path runs.
- Prove an Open Vetta Cognee MCP path, and decide whether automatic session capture needs a dedicated hook adapter.
- Measure startup/turn latency, context/token overhead, and no-subscription setup constraints.
