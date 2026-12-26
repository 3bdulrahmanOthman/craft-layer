# MCP Host Compatibility & Later Native Integrations

## 1. Strategy

**CraftLayer ships first as one host-neutral MCP server.** Compatible hosts connect to that server using their existing MCP client. Native plugins/extensions are evaluated after the MCP product is working and measured; they are not required for the first release.

This audit is a documentation/source review dated **2026-12-26**. No CraftLayer server has yet been installed in these hosts or tested end-to-end. The matrix below establishes a documented connection path, not runtime validation or equivalent behavior.

## 2. Cross-host MCP capability matrix

| Host | MCP support found in official/current docs | Configuration / transport notes | Current conclusion |
|---|---|---|---|
| OpenAI Codex (CLI/IDE) | MCP servers configurable; server tools exposed to Codex | `codex mcp add`; local STDIO and Streamable HTTP in IDE setup; shared config under `~/.codex/config.toml` and project config options | MCP-first path documented; validate exact client surfaces and prompt/resource support |
| Claude Code | MCP servers support local process and remote URL | `claude mcp add`; project, user, and local scopes; local STDIO and HTTP; project MCP requires user approval | MCP-first path documented; verify current CLI/IDE/Desktop behavior and approval flow |
| Cursor | MCP servers supported in editor/CLI; tools can be discovered and loaded as needed | `.cursor/mcp.json` project config or `~/.cursor/mcp.json`; local command server and remote URL config | MCP-first path documented; lazy tool visibility/activation must be measured |
| Qoder CLI / IDE | MCP servers connect external tools/data; tools available in interactive and non-interactive CLI sessions | `qoder mcp add`; STDIO plus HTTP/Streamable HTTP; docs also list legacy SSE and WS; user/local/project scopes and permission approvals | MCP-first path documented; choose STDIO initially and Streamable HTTP for remote; test IDE separately |
| Google Antigravity (AGY) | MCP supported in Antigravity App, CLI, IDE extensions, and IDE | CLI `agy mcp add`; local STDIO and remote Streamable HTTP; global `~/.gemini/config/mcp_config.json`, workspace `.agents/mcp_config.json`; plugins may bundle MCP | MCP-first path documented; existing Cognee plugin must be accounted for |
| Open Vetta | Plugin API supports plugin-scoped MCP server contributions; agent tool integration and lifecycle hooks are documented | MCP servers can be contributed through the plugin manifest/config; live standalone MCP connection path and client feature details still need validation | Compatible route appears available, but standalone connection and runtime behavior remain unverified |

## 3. Source references

- [MCP architecture and primitives](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture) — tools, resources, prompts; new implementations should follow the current protocol guidance.
- [MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) — deprecates Roots, Sampling, and Logging; recommends explicit resource/tool parameters or server configuration instead of Roots, and Streamable HTTP instead of legacy HTTP+SSE.
- [Codex MCP setup](https://learn.chatgpt.com/docs/extend/mcp) — CLI, IDE, STDIO, Streamable HTTP and configuration.
- [Claude Code MCP guide](https://code.claude.com/docs/en/mcp) — server configuration, transports, project/user scopes and approvals.
- [Cursor MCP guide](https://cursor.com/guides/coding-agent-mcp) — `mcp.json`, local and remote server configuration, and client behavior.
- [Qoder CLI MCP servers](https://docs.qoder.com/cli/mcp-servers) and [MCP reference](https://docs.qoder.com/cli/mcp-reference) — configuration, scopes, transport and permissions.
- [Antigravity MCP guide](https://antigravity.google/docs/mcp/) and [Build MCP servers](https://antigravity.google/docs/build-mcp-servers/) — client availability, CLI configuration and transports.
- [Open Vetta plugin manifest](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/manifest.md) and [plugin MCP contribution](https://github.com/openvetta/open-vetta/blob/726b4c645ea71fcb0053c6b3b6ecde0006640dd2/docs/plugin/mcp.md).

## 4. What MCP provides — and what it does not

MCP provides a standard protocol for a host to discover and invoke server tools, read resources, and retrieve prompts. This is enough to expose CraftLayer's methodology and selected services through one server.

MCP does **not** guarantee:
- Every user request automatically invokes CraftLayer.
- The host always includes every server instruction, prompt, or resource in model context.
- A consistent tool discovery or approval UX across clients.
- Visibility into every prompt, file edit, shell command, or tool result.
- Native skill installation, slash-command registration, or host lifecycle interception.
- Permission enforcement, sandboxing, or approval overrides.

The model still decides when to call MCP tools unless the host has a native entry point or hook. Therefore the first release needs concise tool descriptions, a minimal explicit prompt/tool entry, and clear setup instructions. Avoid claims of always-on deterministic routing.

## 5. Initial server design constraints

### Transport
- Start with **local STDIO**. It gives the server proximity to the active local workspace and avoids the need for a hosted service.
- Use **Streamable HTTP** only when remote/shared use is justified and authentication, authorization, project isolation, and data retention are designed.
- Do not build new dependencies on legacy HTTP+SSE.
- STDIO protocol messages go to stdout; diagnostic output goes to stderr.

### Workspace binding
- Pass an explicit, trusted workspace root through configuration or a validated tool argument.
- Do not rely on deprecated MCP Roots in new work.
- Do not accept arbitrary model-supplied filesystem paths. Enforce root containment and protect against traversal and symlink escapes.
- A remote server cannot observe an unpushed local working tree unless a local bridge/client integration supplies it. Evidence freshness must identify the actual workspace/commit state it covers.

### Tool surface
Keep the MCP surface intentionally small. Candidate capabilities:
- Assess task scope, uncertainty, risk and recommended engineering depth.
- Retrieve the relevant reviewed engineering procedure.
- Query Project Intelligence through an optional provider (Cognee if approved).
- Record structured evidence and handoff state.
- Capture corrections as reviewable candidates.

Final names/schemas are decided in Phase 1 after the Phase 0 audit. Do not expose arbitrary shell or unrestricted filesystem capabilities through CraftLayer.

## 6. Cognee and host-specific overlap

Cognee is the leading optional Project Intelligence candidate under review. The current Antigravity integration source audit already found a Cognee plugin with codebase and memory skills plus session capture/recall/sync hooks. CraftLayer must not duplicate these functions if a user has that integration installed.

Open Vetta documents plugin-scoped MCP and lifecycle hooks. Whether CraftLayer can run as a standalone MCP server there without a wrapper, and how project-level workspace context is passed, still needs runtime testing.

The CraftLayer MCP server should use one narrow provider interface for Cognee if approved. The MCP server is not itself a replacement for Cognee's graph/index/memory engines.

## 7. Later native plugins/extensions

After the MCP server and core method have demonstrated value, evaluate thin host packages only where they measurably improve:
- Automatic/always-available Engineering Entry.
- Native Skill discovery and progressive disclosure.
- Slash commands or explicit invocation UX.
- Session/tool/completion lifecycle hooks.
- Managed install, update, permissions and configuration.
- Local workspace/session capture where MCP alone cannot observe host activity.

Candidate hosts for later native integration include AGY, Open Vetta, Qoder, Codex, Claude Code, and Cursor. Prioritize based on user demand, host capabilities and measured activation/reliability improvements. Each package must reuse the same core and not fork Engineering Intelligence.

## 8. Required runtime validation

For each host, use the same small acceptance suite:
1. Add the MCP server using documented setup.
2. Confirm connection and list available tools/resources/prompts.
3. Invoke task assessment and relevant guidance on the same simple and high-risk tasks.
4. Verify the agent can call the tools in interactive mode; test non-interactive mode where supported.
5. Test workspace scoping, path rejection, permissions and approval prompts.
6. Measure activation misses, duplicate tool exposure, context/token overhead and latency.
7. Test disconnection, timeout, server restart and removal.
8. Record exact host version/build, config, transport, results and limitations.

A host passes MCP compatibility only after this is tested. A later plugin is justified only when it adds a required capability MCP did not provide reliably.
