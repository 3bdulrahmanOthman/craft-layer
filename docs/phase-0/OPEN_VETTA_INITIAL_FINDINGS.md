# Open Vetta — Initial Host Capability Findings

**Review date:** 2026-12-26  
**Source snapshot:** `openvetta/open-vetta@726b4c645ea71fcb0053c6b3b6ecde0006640dd2` (default branch `main`, commit dated 2026-12-25).  
**Status:** Documentation/source audit in progress. No plugin has been built or tested in a running Vetta installation.

## 1. Initial finding

Open Vetta already exposes a substantial native plugin contract for the capabilities CraftLayer needs. Its plugin system documents:

- A packaged plugin manifest and plugin SDK.
- Skill contributions through `agent.skillPaths`, including internal/hidden skills.
- Plugin-owned MCP server contributions that are combined with global and project MCP servers.
- Dynamic Coding Agent lifecycle hooks through `ctx.agent.registerHook()`.
- Permission declaration and runtime checks for plugin APIs.
- Optional command/tool contributions and dynamic system-prompt providers.

This means CraftLayer does not need to recreate a runtime or global integration layer. It can package a thin Open Vetta plugin around the shared CraftLayer core, and expose only the host capabilities it actually needs.

## 2. Plugin and skill contribution contract

The manifest documentation describes a `plugin.json` with an `agent` section that can contribute:

- `systemPrompt` prompt files;
- `skillPaths`;
- plugin-owned `mcpServers`;
- a `toolPolicy`.

The skill presentation policy allows implementation skills to remain hidden from the visible skill picker while still being discoverable by the agent. This is a useful default for CraftLayer's internal engineering skills: expose a clear user-facing entry while keeping supporting procedures out of the user's way.

The packaged distribution format is `.vettapkg`. Current documentation describes a plugin SDK/CLI build and install path; the exact minimum plugin API and the smallest valid non-UI package must be confirmed in the implementation spike.

### Agent roles and teams: important current limitation

The current manifest reference states that plugin-contributed `agent.agents` and `agent.teams` have been removed. It says Vetta no longer ships preset plugin personas/teams; tasks can express responsibilities through skills, and multi-worker execution is handled by the host's native swarm capability.

**CraftLayer implication:** do not design fixed plugin-owned Researcher/Architect/Implementer agent instances for Open Vetta. Keep role descriptions as conditional methodology/skill guidance, and let the host decide whether to use its current native swarm/subagent mechanisms.

## 3. Native lifecycle hook coverage

The current Plugin API documents dynamic registration using `ctx.agent.registerHook()`. The documented event family includes:

- `SessionStart` / `SessionEnd`
- `UserPromptSubmit`
- `PreToolUse`
- `PermissionRequest`
- `PostToolUse` / `PostToolUseFailure`
- `PreCompact` / `PostCompact`
- `SubagentStart` / `SubagentStop`
- `Stop`
- `AssistantMessagePreCommit`

This is a strong match for CraftLayer's lifecycle needs: project context entry, optional pre-action checks, post-action evidence capture, completion checks, and compact/handoff support.

### Hook failure semantics — critical

The documented default is a **3-second handler timeout** (Desktop accepts up to 30 seconds). Exceptions, timeouts, or invalid returns are logged and **fail open**. An explicit validated event result is required to alter agent behavior.

There is one important exception: `PreToolUse` supports `required: true` from Plugin API `^2.18.0`. A required check blocks the tool call if the handler fails, times out, returns an invalid result, or is unreachable. This must be used narrowly: a global required hook can stop all tool use if its service is unhealthy.

Other non-negotiable limitations:

- A hook cannot expand host permissions or bypass execution mode, sandbox, or confirmation.
- A hook only exists while its plugin is enabled and successfully loaded.
- Unsupported/older hosts may ignore the `required` field; packages relying on it must declare a sufficient `pluginApiVersion`.
- Plugin hooks need the documented permissions `agent.hooks.register` and `agent.hookHandler.execute`.

**CraftLayer implication:** distinguish advisory checks from hard gates in the evidence report. For a critical tool precondition, use a narrowly matched required PreToolUse hook only when the installed host API is verified. Never present a normal fail-open hook as a security guarantee.

## 4. Native MCP integration

Open Vetta supports plugin-owned MCP servers through `agent.mcpServers`. Its MCP manager combines three sources:

1. User-global MCP configuration.
2. Project MCP configuration.
3. Plugin-contributed MCP servers.

Plugin-provided MCP servers are lifecycle-scoped: they enter the agent tool set when the plugin is enabled and are removed/reconciled when it is disabled or removed. The plugin does not rewrite the user's global or project MCP configuration.

This provides a viable path to make an optional Cognee MCP server available from the CraftLayer plugin. It does **not** prove that a Cognee session-capture integration works automatically: that requires a tested hook-to-Cognee bridge, permission review, correct dataset/session identifiers, and duplicate-hook handling.

## 5. Permission and trust boundary

The official permission documentation makes an important distinction:

- Plugins must declare permissions.
- Users grant those permissions separately.
- Host APIs check the grants at runtime.
- Undeclared permissions are unavailable; missing grants either throw or cause some optional registrations to be skipped with a warning.

However, the same documentation explicitly states that plugin permissions are an API capability/consent gate, **not a security sandbox**: plugins share the renderer realm. CraftLayer must therefore minimize plugin code and permissions, audit any bundled scripts/MCP server, and continue to rely on native host sandboxing and user confirmations for execution control.

## 6. Preliminary integration mapping

| CraftLayer concern | Open Vetta capability | Current assessment |
|---|---|---|
| Portable engineering skills | `agent.skillPaths` | Native support documented; verify install/discovery in a live build. |
| Compact entry prompt/rules | Plugin system prompt contribution | Available; test prompt scope and token overhead. |
| Hide internal methodology skills | `skillPresentation` | Supported by manifest reference. |
| Context/verification hooks | `ctx.agent.registerHook()` | Broad event coverage; default fail-open semantics require careful policy. |
| Critical pre-tool gate | Required `PreToolUse` | Supported from Plugin API `^2.18.0`; test exact current host build and failure modes. |
| Cognee / external knowledge | Plugin-owned MCP | Viable contribution path; automatic session capture remains a separate spike. |
| Native role delegation | Host-native swarm/subagents | Keep execution decisions with Vetta; do not package removed agent/team declarations. |
| Security | Declared permissions + host sandbox/confirmation | API grants are not a plugin sandbox; package trust matters. |
| Completion review | `Stop` / `AssistantMessagePreCommit` | Available; test retry behavior, billing, and exhaustion semantics before use. |

## 7. Design implications

1. Keep a single host-neutral methodology/evidence core.
2. Implement one small Open Vetta plugin that packages the core and maps only the needed APIs.
3. Keep most skills hidden/internal; publish only the user-facing CraftLayer entry.
4. Do not implement custom agent/team definitions. Express conditional roles inside skills and leave execution to native Vetta capabilities.
5. Use a narrow set of lifecycle hooks: likely session entry, selected sensitive pre-tool checks, and completion/evidence checks. Add PostToolUse only when a measured evidence requirement justifies its overhead.
6. Use required hooks only for critical checks with reliable deterministic handlers and a scoped matcher; all other checks should report honestly as advisory.
7. Treat optional Cognee as a separate provider. A plugin-scoped MCP contribution is available, but a real capture/recall test is required.
8. Declare the minimum permissions and explain them to the user. Do not infer that a permission grant creates a sandbox.

## 8. Remaining validation tasks

- Build the smallest plugin that only contributes a skill and confirm the package/install/update path.
- Confirm the current Vetta Desktop and CLI versions and supported Plugin API versions.
- Verify `skillPaths` discovery, hidden skill activation, manual fallback, and prompt behavior.
- Implement and test a non-blocking SessionStart hook, a normal PostToolUse hook, and a narrowly scoped required PreToolUse hook.
- Test timeout, exception, invalid return, disabled plugin, and missing-permission behavior.
- Confirm plugin-owned MCP lifecycle and coexistence with global/project servers.
- Validate Cognee MCP connectivity and separately test automatic session capture/recall.
- Confirm no additional host plugin permission or sandbox bypass is required.
- Measure startup/turn latency and token overhead.

## 9. Source files inspected

Pinned to `openvetta/open-vetta@726b4c645ea71fcb0053c6b3b6ecde0006640dd2`:

- [Plugin manifest reference](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/manifest.md)
- [Plugin permissions](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/permissions.md)
- [Plugin MCP](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/mcp.md)
- [Agent conversation and lifecycle hooks](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/conversation-and-agent.md)
- [Plugin quick start](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/getting-started.md)

This report records a documentation/source audit only. It does not claim the behavior has been reproduced in a running Open Vetta host.
