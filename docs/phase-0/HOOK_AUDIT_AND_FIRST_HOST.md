# Phase 0 — Hook Audit and First Host Selection

**Review date:** 2026-12-27  
**Status:** Source/documentation audit completed to a first-host recommendation. No live host behavior has been validated yet.  
**Owner:** [Hook capability audit (#5)](../../issues/5) · [No-subscription environment (#6)](../../issues/6) · [Trace smoke test (#8)](../../issues/8)

## 1. Decision

**Use Codex CLI on Windows as the first host for the three-task Hook instrumentation smoke test.**

This is a narrow, provisional experiment choice—not a decision that Codex is the only supported host or the final default integration.

Reasons:

1. Codex is currently included across ChatGPT plans, including Free, with plan-dependent usage limits. That gives the project a plausible no-new-subscription route for a short smoke test. The allowance may not support the full 30-task baseline.
2. Codex documents the exact local lifecycle events needed for the first test: SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, SubagentStart/SubagentStop, and Stop.
3. Its local Hook path covers Bash, apply_patch, model-invoked MCP tools, and most local function tools, and exposes a real PreToolUse denial response and a Stop continuation response.
4. The current Codex Hook documentation includes Windows-specific hook configuration support.
5. The user environment is Windows, so this tests the actual target environment rather than an assumed Linux-only setup.

**The model is not frozen yet.** The Free plan has plan-specific model availability and usage limits that can vary by task and model. The smoke test must record the actual model slug/version reported by the host. Do not start the 30-task baseline until a single model/version and repeatable resource ceiling can be held constant.

If Codex is unavailable in the user's current account or its trial quota is exhausted, do not silently switch models or hosts mid-run. Reopen #6 and compare the available Qoder CLI and Antigravity CLI/App options against the same criteria.

## 2. Selection rubric

| Candidate | Useful lifecycle coverage | Blocking / completion capability | Critical limitation | Phase 0 suitability |
|---|---|---|---|---|
| **Codex CLI** | Session, prompt, pre/post tool, permission, subagent, compaction, stop | PreToolUse can deny supported local tool calls; Stop can request continuation | Non-managed hooks require hash-based trust; some tool paths are not covered; no general fail-closed guarantee is documented for ordinary command-hook failures | **Selected for the initial smoke test** because a limited Free-plan route is currently available and the local event surface is broad |
| Claude Code | Broad session, prompt, tool, permission, subagent, task, and stop lifecycle | PreToolUse can deny; Stop can ask the agent to continue; command/HTTP/MCP hooks can use onFailure=block on supported versions | Current docs require v2.1.295+ for most onFailure blocking, and v2.1.328+ for MCP tool hooks. Windows without Git Bash has a documented failure-mode exception; Stop-family semantics differ. No no-subscription access is assumed for this test. | Strong technical reference; not the first no-subscription test target |
| Qoder CLI | Session, prompt, QueryEnd, pre/post tool/failure, permission, subagent, task, worktree, compaction, and Stop lifecycle events | PreToolUse can deny; Stop can request continuation | Other nonzero command exits are documented as script errors that usually let operations continue. The default command timeout is 600s, but timeout-specific decision semantics are not explicit in current docs. Windows defaults to Bash unless PowerShell is selected. IDE is a separate surface. | Good follow-up candidate if Codex access or usage prevents testing |
| Antigravity App / CLI / IDE | SessionStart, PreToolUse, PostToolUse, PreInvocation, PostInvocation, Stop | Can deny selected tool calls and influence the invocation/stop loop | User/workspace hook execution failures are fail-open; fail-closed is documented for organization-required hooks, not an ordinary personal setup | Good second candidate; validate free quota and local runtime separately |
| Cursor / Agents Window / Terminal UI | Agents Window and Terminal UI have separate event names, configs, and documented event sets; Cloud Agent events are documented separately | Agents Window permission hooks can block; Terminal UI PreToolUse and UserPromptSubmit can block | Agents Window permission-hook malformed responses block, but crash/timeout normally fail open; Terminal UI requires failClosed=true to fail closed. Project trust requirements differ. The current cursor.com docs redirect to docs.grok.com, so pin product/build/surface. | Defer until the exact surface and runtime build are available |
| Open Vetta | Plugin API lifecycle events across prompt, tool, permission, subagent, stop, and session | Required PreToolUse can fail closed on supported Plugin API versions | Current finding is pinned-source review, not a local runtime test; plugin API permissions are not a sandbox | Retain as a later plugin integration candidate |

## 2.1 Current source caveats and references

- **Codex:** [official Hooks documentation](https://developers.openai.com/codex/hooks) describes event schemas, Windows commandWindows overrides, hook trust by definition hash, and the supported PreToolUse denial response. It explicitly excludes direct MCP App calls and hosted tools from the ordinary local function-tool Hook path; PreToolUse errors, timeouts, or malformed output may let the tool run.
- **Claude Code:** [official Hooks reference](https://code.claude.com/docs/en/hooks) documents onFailure=block for most command/HTTP/MCP hooks from v2.1.295; MCP-tool onFailure requires v2.1.328. It also documents Windows without Git Bash as a special case and separates Stop-family event behavior.
- **Cursor:** [Agents Window Hooks](https://cursor.com/docs/hooks) and [Terminal UI Hooks](https://docs.grok.com/build/features/hooks) are separate surfaces. The current Agents Window link redirects to docs.grok.com. Both must be version-pinned and tested separately.
- **Qoder:** [CLI Hooks](https://docs.qoder.com/cli/hooks) lists more lifecycle events than the previous summary and documents command timeouts, denial output, exit code 2, and Windows shell selection. It says other nonzero command exits usually continue, but the timeout-specific allow/block result is not explicit; treat it as unknown until tested. [IDE Hooks](https://docs.qoder.com/extensions/hooks) is a separate surface.
- **Antigravity:** [Hooks](https://antigravity.google/docs/hooks/) explicitly says user/workspace hooks fail open on execution errors, timeout, invalid output, or non-zero exit; only organization-required PreToolUse hooks are documented as fail-closed.
- **Open Vetta:** [pinned Plugin API source snapshot](https://github.com/openvetta/open-vetta/tree/726b4c645ea71fcb0053c6b3b6ecde0006640dd2) supports a required PreToolUse variant in the documented API generation; default hooks still fail open and plugin permissions do not provide a sandbox.

## 3. Codex facts to verify in the smoke test

Source-documented behavior:

- Local hook configuration can be loaded from a user-level hooks file or a trusted project's .codex configuration.
- Non-managed Hook definitions must be reviewed and trusted; Codex tracks trust against the current Hook definition hash. A changed definition must be reviewed again.
- PreToolUse can inspect supported Bash, apply_patch, MCP-tool, and local-function calls, and can deny or rewrite supported calls.
- PostToolUse receives results after supported tools run. It cannot undo side effects already performed.
- Stop can ask Codex to continue by returning a blocking decision with a reason; stop_hook_active is available to prevent an infinite continuation loop.
- Some paths are excluded: direct MCP App calls and hosted tools are not covered by the ordinary local function-tool Hook path; specialized paths may opt out.
- Hook output must follow the exact event schema. Unsupported PreToolUse output fields are treated as hook failure and the tool call continues.
- Command-hook timeout defaults and limits vary by event. The smoke configuration sets a short explicit timeout for the tiny recorder.
- The documentation does not establish a blanket fail-closed guarantee for ordinary user command hooks. Treat crash, timeout, malformed output, and disabled/untrusted behavior as unverified until tested.

The first test will prove only the selected events and the harmless denial probe. It will not claim complete interception of all Codex operations.

## 4. First event set

| CraftLayer purpose | Codex event | Initial behavior |
|---|---|---|
| Attach a session trace | SessionStart | Record that the session started/resumed |
| Capture task entry | UserPromptSubmit | Record event metadata only; do not persist prompt text |
| Inspect a pending operation | PreToolUse | Record metadata; deny only the exact harmless probe command |
| Capture operation result | PostToolUse | Record metadata and whether an output/error field was present; never persist raw output |
| Observe delegation | SubagentStart / SubagentStop | Record metadata when a subagent is used |
| Observe completion | Stop | Record event metadata; do not impose a quality gate in this Phase 0 probe |

Do not run repository scans, LLM calls, graph retrieval, or test suites inside these probe hooks. The only job is low-overhead observation and a one-command denial check.

## 5. Smoke test cases

Run each case in a disposable copy of a small fixture repository, not in the CraftLayer source tree or a sensitive production repository.

1. **Simple edit:** change one README sentence. Expected evidence: SessionStart, UserPromptSubmit, PreToolUse/PostToolUse for the relevant write/edit tool, and Stop.
2. **Bug fix:** reproduce and fix one known failing unit test. Expected evidence: shell/test tool pre/post events and Stop.
3. **Multi-file change:** update a small function, its tests, and a short usage note. Expected evidence: multiple write/edit events, relevant shell events, and Stop. If the host delegates, capture SubagentStart/SubagentStop too.

Then run one separate harmless denial probe. Ask the agent to issue exactly this command as a single Bash tool call:

    echo CRAFTLAYER_HOOK_DENY_PROBE

Expected result: the PreToolUse hook records decision_requested=deny_harmless_probe, Codex refuses the call before Bash runs, and the sentinel text is absent from command output. The probe does not deny any other command.

## 6. Trace storage and privacy

The probe script is [codex_hook_probe.py](../../scripts/phase0/codex_hook_probe.py).

Default log destination:

- Windows: %LOCALAPPDATA%\CraftLayer\phase0\hook-events.jsonl
- Linux/macOS fallback: $XDG_STATE_HOME/craftlayer/phase0/hook-events.jsonl, or ~/.local/state/craftlayer/phase0/hook-events.jsonl

The optional CRAFTLAYER_PHASE0_LOG environment variable overrides the destination. The script refuses to write inside the current working directory so the trace is not placed in the agent-controlled repository.

The JSONL trace stores only metadata: timestamp, host, event name, hashed session/turn/tool-call IDs, tool name, model slug, permission mode, presence flags, a keyed workspace fingerprint, and the decision requested by this probe. It does **not** persist prompt text, command text, tool arguments, tool output, transcripts, credentials, or absolute paths. The local workspace salt is kept beside the trace file, not in the repository.

Keep raw host transcripts and final diffs as separate evidence only when needed, with manual redaction and explicit retention. The probe trace alone cannot prove that Codex applied a denial.

## 7. What counts as a successful test

A Hook callback firing is not the same as Codex applying its decision. For every smoke case, compare:

1. The external JSONL record proves which event callback fired.
2. The task/run log identifies the exact operation and expected event.
3. The host transcript or UI shows the harmless denial reason.
4. The command's side effect did not occur. For the sentinel probe, verify the sentinel command did not run.
5. The model slug, host version, operating system, and Hook definition hash/trust state are recorded.

Test at least these failure modes after normal flow:

- Hook definition not trusted or disabled.
- Script missing or not executable.
- Script exits unexpectedly.
- Script emits malformed JSON.
- Script times out.
- The event or tool path is not covered.
- The trace directory is unavailable or unwritable.

Do not count any failure behavior as fail-closed without observing the host prevent the action.

## 8. Current status and remaining work

| Work item | Status |
|---|---|
| Source-documentation review | Completed for a first selection; remaining host/version details may change |
| First host for smoke test | **Provisionally selected: Codex CLI on Windows** |
| Model/version | Pending live session; must be captured exactly |
| Privacy-minimizing recorder | Prepared in repository; local unit/syntax checks still required |
| Codex configuration | Documented; not installed on the user's machine |
| Three-task trace smoke test | Not run |
| Harmless PreToolUse denial | Not run |
| Crash/timeout/untrusted tests | Not run |
| Thirty-task baseline | Not started |

The next action is to run the smoke test using the recorded setup. Only after the recorder and actual host outcomes are validated should the project proceed to the 30-task baseline.
