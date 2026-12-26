# CraftLayer

**Engineering Intelligence for AI coding agents.**

CraftLayer is a portable engineering layer that helps existing AI coding agents work with better software-engineering discipline: understand the task, inspect the codebase, choose the right practices, implement proportionately, verify with evidence, and preserve useful context.

> You define the outcome. CraftLayer guides the engineering process. Evidence makes completion inspectable.

## Why CraftLayer

AI coding harnesses already provide agent runtimes, orchestration, tools, subagents, terminals, workspaces, and often skills or hooks. The gap CraftLayer targets is the engineering judgment that determines **which practices are appropriate, when they should be used, and what evidence is needed before calling work complete**.

CraftLayer first ships as a standalone MCP server exposing a compact engineering entry policy, reviewed task-triggered guidance, project-context access, evidence/state tools, and correction capture. Native plugins and extensions are a later layer for host-specific skills, commands, hooks, and installation UX.

## What it helps with

- Clarifying consequential requirements before implementation.
- Exploring and reusing existing code, interfaces, dependencies, and conventions.
- Choosing proportionate architecture and planning.
- Applying disciplined testing and root-cause debugging.
- Reviewing changes against requirements and engineering quality.
- Reporting what was actually verified—and what was not.
- Preserving concise handoff state across sessions.
- Capturing corrections as candidates for reviewed, reusable improvements.

## How it fits

CraftLayer extends the host; it does not replace it.

- **CraftLayer core:** engineering methodology, routing policy, skills, evidence formats, shared checks, and correction workflow.
- **Host plugin:** maps the same core to the host's manifests, skill discovery, commands, hooks, and optional MCP configuration.
- **Host runtime:** remains responsible for agent execution, native orchestration, tools, permissions, sandboxing, and approvals.

One shared core lives in the repository. Host-specific packaging lives under `plugins/`; the core is not copied or reimplemented per host.

## Adaptive by design

CraftLayer uses a proportionate quick, standard, or high-assurance path. Small reversible changes stay lightweight. Changes involving authentication, authorization, secrets, migrations, production, destructive operations, or other high-impact areas receive stronger discovery, review, and verification guidance.

CraftLayer does not claim to override host permissions. Native approval and sandbox controls remain authoritative.

## Skills and source projects

The skill inventory is **provisional**. No final bundle is approved until the actual upstream skill files, supporting scripts, licenses, overlap, host compatibility, and context cost have been reviewed.

Candidate sources:
- [Superpowers](https://github.com/obra/superpowers)
- [Matt Pocock Skills](https://github.com/mattpocock/skills)
- [Well Architected](https://github.com/DrHazemAli/well-architected)
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin)
- [Agent Skills specification](https://agentskills.io/)

CraftLayer will adopt, adapt, merge, split, reference, or reject individual skills based on their actual content and value—not their names or popularity.

## Project intelligence and retrieval

CraftLayer distinguishes live codebase inspection, procedural skills, reference knowledge, and persistent engineering memory. Graph-based project context and systems such as Cognee, Memless, and KVCARD are optional research candidates, not required MVP dependencies. They will be integrated only if evaluation demonstrates a concrete improvement over host-native search and lightweight project state.

## MCP-first delivery

The first product is an MCP server, not a host plugin. It will start with local STDIO for workspace-local access; Streamable HTTP can be added later if remote operation is justified and security, authentication, isolation, and data handling are designed. MCP gives compatible hosts a portable way to discover and call CraftLayer capabilities, but it does not guarantee that every task invokes CraftLayer or provide universal lifecycle hooks. Native plugins are a post-MCP enhancement when they materially improve activation or UX.

Initial host compatibility research covers Codex, Claude Code, Cursor, Qoder, Antigravity, and Open Vetta. Support means connecting to MCP; it does not imply equal behavior or runtime validation.

## Current status

**Phase 0 — Source Audit & Baseline is underway.** The product blueprint and skill-review process are documented; implementation and the final skill bundle are not yet complete. Initial source-audit findings are recorded in [docs/phase-0/INITIAL_FINDINGS.md](docs/phase-0/INITIAL_FINDINGS.md), and the [issue roadmap](docs/phase-0/README.md) tracks the ordered work.

- [Complete Product Blueprint](docs/PROJECT_PLAN.md)
- [Skill Review Register](docs/SKILL_REVIEW.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Host Compatibility](docs/HOST_COMPATIBILITY.md)

## Repository layout

```text
craft-layer/
├── docs/       # Product, architecture, host, and skill decisions
├── core/       # Shared host-neutral methodology and schemas
├── mcp-server/ # First delivery surface; local STDIO initially
├── skills/     # Audited, task-triggered engineering skills
├── hooks/      # Later host lifecycle bindings and shared checks
├── plugins/    # Optional later thin host-specific packages
├── scripts/    # Setup and validation utilities
├── evals/      # Baselines, fixtures, rubrics, and regression cases
└── tests/      # Automated tests for CraftLayer itself
```

This is the intended structure. Directories are added when they contain reviewed implementation; the diagram does not imply that all components are already built.

## Design principles

- **Native-first:** use host capabilities rather than rebuilding them.
- **MCP-first, one core:** expose portable capabilities before host-specific packaging.
- **Thin plugins later:** add only host capabilities MCP cannot provide, such as lifecycle hooks and native skill discovery.
- **Focused skills:** load only what the task needs.
- **Evidence over claims:** report checks accurately and disclose gaps.
- **Adaptive depth:** scale process to scope, uncertainty, and risk.
- **Human authority:** respect host permissions and user approval.
- **Evaluation before expansion:** retain only components with demonstrated value.

## Contributing

Before adding a skill, hook, integration, or retrieval dependency, document the failure mode it addresses, its trigger, expected behavior, host support, license/provenance, context and runtime cost, and how its value will be evaluated. Avoid speculative infrastructure and duplicated policy.

## License

Project license: **TBD**. No third-party skill, script, or source content is bundled until its license and attribution requirements are verified.
