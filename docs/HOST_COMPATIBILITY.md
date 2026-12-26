# Host Hook Compatibility & Optional MCP

**Purpose:** document how CraftLayer reaches lifecycle events in each target AI coding host. The source review is not a substitute for runtime validation.

**Reviewed:** 2026-12-27. Hook APIs and product surfaces change frequently; every integration issue must pin the exact host version/build and test actual behavior.

## 1. Integration strategy

CraftLayer uses:
1. One host-neutral Engineering Engine containing all methodology, task/risk policy, evidence logic, state management, and learning governance.
2. Thin host-specific Hook bridges that normalize events and translate decisions.
3. Optional MCP endpoints for searching project decisions, lessons, and approved Project Intelligence providers—or for explicit/advisory use on a host without suitable Hooks.

MCP is not the enforcement layer. The host Hook applies a decision through its own lifecycle contract. If the host provides no suitable Hook, MCP calls may be forgotten and must be described as advisory.

A host-specific package must not contain a second copy of the Engineering Intelligence logic.

## 2. What must be audited per host

Do not assign a single binary "Hooks supported" value. Record each capability for every runtime surface (IDE, CLI, desktop, cloud, plugin API):

| Capability | Question |
|---|---|
| Prompt entry | Is there an automatic event before the model processes a user prompt? |
| Session entry/resume | Can CraftLayer load project state before work starts or resumes? |
| Pre-tool interception | Can it inspect selected tool calls before execution? |
| Blocking | Does a valid result actually deny the operation? |
| Post-tool capture | Does it receive successful output, failure output, and changed-file details? |
| Completion gate | Can it request another pass or prevent a turn from ending? |
| Subagent coverage | Do events fire for child agents and delegated tool calls? |
| MCP-tool coverage | Are remote tool calls visible to the same Hooks? |
| Trust/approval | Must the project/user trust each hook definition or plugin? |
| Failure semantics | What happens on timeout, crash, invalid output, missing dependency, or bridge outage? |
| Output/context | Can it inject model-visible context, warning, or structured decision? |
| Runtime parity | Do IDE, CLI, non-interactive, cloud, and remote surfaces behave differently? |

Only mark an event as an enforcement gate after the exact event/tool/surface is tested. Record unsupported and unavailable behavior explicitly.

## 3. Initial source-documented capability matrix

This is a documentation/source audit, not an end-to-end CraftLayer test. "Documented" means the current platform documentation describes the capability; it does not mean our bridge has been implemented or tested.

| Host | Documented Hook surface | Blocking / continuation evidence | Important caveat |
|---|---|---|---|
| **Codex** | Lifecycle Hooks include prompt, pre/post tool, permission, session, subagent, compaction, and stop events. Command and MCP-tool handlers are documented. | PreToolUse supports explicit denial; Stop can request a continuation pass. | Non-managed hooks require review/trust against the current definition/hash. PreToolUse errors/timeouts/malformed responses may allow the tool to run. |
| **Claude Code** | Broad session, prompt, pre/post tool, permission, subagent, task, compaction, and stop lifecycle. Command, HTTP, MCP-tool, prompt, and agent handlers have event-specific support. | PreToolUse can deny; Stop can request a continuation. | Current docs require Claude Code v2.1.295+ for `onFailure: "block"` on most command/HTTP/MCP-tool hooks; MCP-tool hooks require v2.1.328+. Windows without Git Bash has a documented shell-hook failure exception. Stop-family events and callback hooks have separate semantics. |
| **Cursor** | Current docs describe separate Agents Window and Terminal UI hook systems, plus Cloud Agent support. Agents Window uses camelCase events; Terminal UI uses PascalCase. Events include session, prompt, tool, subagent, file, MCP, and stop lifecycles on documented surfaces. | Agents Window permission hooks can block. Terminal UI supports blocking PreToolUse/UserPromptSubmit. | These surfaces use different config paths, event names, blocking sets, and failure handling. Agents Window permission-hook malformed responses are fail-closed, but crash/timeout is fail-open; Terminal UI requires `failClosed: true` for fail-closed behavior. Project hook trust also differs by surface. The current cursor.com docs redirect to the Agents Window docs; pin actual product/build and surface before implementation. |
| **Qoder** | Current CLI docs list SessionStart, UserPromptSubmit, QueryEnd, SessionEnd, PreToolUse, PostToolUse/Failure, PermissionRequest/Denied, Stop/StopFailure, subagent, task, worktree, compaction, and model-switch events. IDE/JetBrains is a separate surface. | PreToolUse can deny through a structured hook response; Stop can request continuation. Other nonzero command exits are documented as script errors that usually let operations continue. | Default command timeout is 600 seconds, but current docs do not clearly specify whether timeout blocks or allows each event; test this rather than inferring. On Windows the default command shell is Bash unless PowerShell is selected. Pin CLI and IDE builds separately. |
| **Antigravity (AGY)** | Hooks include SessionStart, PreToolUse, PostToolUse, PreInvocation, PostInvocation, and Stop. Tool matchers are supported for pre/post tool events. | Valid JSON decisions can deny a tool or keep/stop the loop. | User/workspace hook execution failures, non-zero exit, timeout, or invalid output fail open. Organization-required PreToolUse hooks are documented as fail-closed. |
| **Open Vetta** | Plugin API source documents lifecycle hooks including prompt, tool, permission, compaction, subagent, stop, and session events. | `required: true` on supported PreToolUse handlers can fail closed in the documented API version. | Source-audited against a pinned repository snapshot; this is not runtime validation. Default hooks are fail-open on failures/timeouts, with API/version- and desktop-specific timeout behavior. Plugin API is not a substitute for the host's permission sandbox. |

## 3.1 First host for the Phase 0 smoke test

**Provisional selection: Codex CLI on Windows.** This is only the first three-task instrumentation target, not a claim that Codex is the final preferred host or that every Codex path is covered.

Reasons:
- OpenAI's current plan documentation lists Codex CLI among the clients that can sign in with a ChatGPT account and states that Codex is included on Free, with plan-dependent usage limits. This is a plausible no-new-subscription path, not a guarantee that the available allowance supports a 30-task baseline.
- The local Hook API documents SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, SubagentStart/SubagentStop, and Stop.
- PreToolUse has a documented deny response for supported local tools. Stop can request continuation using the event-specific output contract.
- Codex documents Windows-specific command overrides through `commandWindows` in hooks.json.
- The environment used for this project is Windows, so the first test can exercise the actual local platform.

The exact model is intentionally **not frozen**. Record the host-reported `model` slug for every run. Before the 30-task baseline, verify that the model/version and usage budget can remain consistent. Check current allowance in Codex `/status` or ChatGPT Settings → Usage; usage is task/model dependent.

The CraftLayer probe and reproducible setup are:
- [Hook audit and first-host selection](phase-0/HOOK_AUDIT_AND_FIRST_HOST.md)
- [Codex Hook smoke-test protocol](phase-0/CODEX_HOOK_SMOKE_TEST.md)
- [Privacy-minimizing probe script](../scripts/phase0/codex_hook_probe.py)

Source review is not runtime validation. The first smoke test must verify trusted hook registration, observed lifecycle events, actual pre-execution denial, timeout/crash/malformed-output behavior, and uncovered tool paths. Ordinary local command-hook failures are not assumed to fail closed.

## 4. Source references

- [Codex Hooks](https://developers.openai.com/codex/hooks) — lifecycle, trust, handler types, tool blocking, Stop continuation, and failure semantics.
- [Claude Code Hooks reference](https://code.claude.com/docs/en/hooks) — event lifecycle, permission decisions, handlers, timeouts, and `onFailure`.
- [Cursor Agents Window Hooks](https://cursor.com/docs/hooks) and [Terminal UI Hooks](https://docs.grok.com/build/features/hooks) — separate configuration, event names, blocking, trust, and failure semantics. The Agents Window URL currently redirects to docs.grok.com; pin the exact product build and documentation revision during runtime tests. Cloud Agent support is documented on the Agents Window hook page.
- [Qoder CLI Hooks](https://docs.qoder.com/cli/hooks) and [Qoder IDE Hooks](https://docs.qoder.com/extensions/hooks) — current lifecycle list, command/model/agent handler types, denial formats, exit-code semantics, timeout configuration, and Windows shell behavior. Timeout failure semantics remain an explicit runtime test.
- [Antigravity Hooks](https://antigravity.google/docs/hooks/) — event list, handler contract, policy decisions, and fail-open/fail-closed distinctions.
- [Open Vetta source snapshot](https://github.com/openvetta/open-vetta/tree/726b4c645ea71fcb0053c6b3b6ecde0006640dd2) — plugin API, hook registration, permission requirements, required PreToolUse, timeout and failure behavior. Pin a new revision before implementation.

## 5. Shared Hook integration contract

Each adapter converts native event data to a normalized event:

- `schema_version`
- `event_id`, `event_name`, `timestamp`
- `host`, `host_version`, `hook_api_version`, `runtime_surface`
- `session_id`, `turn_id`, `agent_id` (when available)
- `workspace_id`, `workspace_root`, `cwd`
- `tool_name`, `tool_input`, `tool_output`, `tool_error` (when available)
- `deadline_ms`, `supported_decisions`, `hook_trust_state`

The shared Engine returns a typed result: `allow`, `deny`, `ask`, `inject_context`, `continue`, `record_only`, or `unsupported`.

The bridge translates only the result forms supported by the exact host event. If the host cannot block, the result becomes advisory and is logged as such.

## 6. Event mapping to implement first

| Shared purpose | Candidate native events | Implementation notes |
|---|---|---|
| Load project state | SessionStart / workspaceOpen / equivalent | Revalidate the stored project identity and state freshness. |
| Assess new work | UserPromptSubmit / PreInvocation / equivalent | Use deterministic task signals plus the Engine policy; inject only a concise entry. |
| Protect sensitive operations | PreToolUse / beforeShellExecution / equivalent | Scope to high-impact tools and deterministic rules; preserve native approvals. |
| Capture execution evidence | PostToolUse / afterShellExecution / afterFileEdit | Capture output only when available; distinguish actual tool output from agent claims. |
| Recover from failed tools | PostToolUseFailure / equivalent | Feed relevant failure data back to debugging guidance. |
| Check completion | Stop / equivalent | Check evidence requirements; use a one-retry guard; report incomplete if the host cannot continue. |

Do not call an LLM or scan the whole repository synchronously on every event. Keep hooks selective, fast, bounded, idempotent, and observable.

## 7. Optional MCP use

MCP may expose:
- Search over durable engineering lessons and project-specific decisions.
- Project Intelligence queries through Cognee if approved.
- ADR/reference retrieval and project-context lookup.
- Explicit guidance for clients without suitable lifecycle Hooks.

An MCP-only client remains advisory: the model chooses whether to call the server. MCP does not monitor arbitrary file edits or shell calls and cannot block them without a host Hook invoking MCP synchronously and applying its result. The Hook remains the enforcement mechanism.

Do not make MCP mandatory merely to call the local Engine. Implement it only when search/retrieval or external MCP-client access has demonstrated value.

## 8. Runtime validation checklist

For every target host and every runtime surface we claim to support:

1. Pin host version/build, operating system, runtime surface, and Hook API version.
2. Install the thin bridge and verify it is trusted/enabled.
3. Confirm each configured event actually fires and records a unique trace.
4. Test simple task entry, a multi-file edit, a failing command, and a completion event.
5. Prove a harmless test denial is actually blocked before tool execution.
6. Intentionally crash, timeout, and return malformed output; record whether the action proceeds.
7. Test tool matchers, MCP tools, subagents, background actions, and non-interactive execution where relevant.
8. Verify stop/continue does not produce an infinite retry loop.
9. Test project/workspace isolation and untrusted project behavior.
10. Record overhead, duplicate calls, latency, missed events, and exact limitations.

A host is not "supported with enforcement" until its relevant blocking paths pass this test. A documented Hook or MCP configuration alone is insufficient.
