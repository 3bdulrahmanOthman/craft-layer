# Host Compatibility and Plugin Contract

## 1. Goal

CraftLayer maintains one host-neutral core and packages it through thin plugins. Initial integration targets are Open Vetta and Google Antigravity (AGY). This document records what must be verified; it does not assume current feature parity.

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
Status: capability audit required before implementation. Verify the current plugin format, skill discovery and trigger behavior, hooks, MCP, and permission model. Record product build/version and a reproducible installation test.

### Google Antigravity (AGY)
Status: capability audit required before implementation. Verify the current extension/plugin format, skills/agent rules, hooks or equivalent lifecycle facilities, MCP support, and permission model. Record product build/version and a reproducible installation test.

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
