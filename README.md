# CraftLayer

**An Engineering Intelligence layer for AI coding agents.**

CraftLayer helps existing AI coding harnesses follow a more reliable software-engineering process: understand the task, use focused engineering practices, plan proportionately, implement with appropriate tests, verify outcomes with evidence, and preserve useful project context.

CraftLayer is designed to extend the host—not replace it. It provides portable engineering guidance, carefully selected skills, lightweight quality checks, and host-specific integration packages while relying on the host for its native agent runtime, orchestration, tools, permissions, and execution environment.

> You define the outcome. CraftLayer guides the engineering process. Evidence makes completion inspectable.

## What CraftLayer is

CraftLayer is a cross-host plugin / extension toolkit that adds an engineering methodology to AI coding agents.

It aims to improve recurring weak points in agent-assisted development:

- Requirements are underspecified or misunderstood.
- Agents start coding before exploring the relevant codebase.
- Architectural choices are made without checking project constraints.
- Existing project conventions and documentation are overlooked.
- Large tasks are poorly decomposed or dependencies are missed.
- Tests are absent, insufficient, or unrelated to acceptance criteria.
- Agents report success without showing what was actually verified.
- Debugging becomes trial-and-error instead of a disciplined investigation.
- Important decisions and handoff context disappear between sessions.

CraftLayer does not promise to eliminate these failures. Its value must be demonstrated through practical use and evaluation.

## Design principles

- **Native-first:** use the host's existing agent runtime, orchestration, subagents, tools, MCP support, hooks, and workspace features where available.
- **Portable core:** keep engineering guidance and reusable assets independent of any single coding harness.
- **Focused skills:** prefer a small set of high-value, task-triggered skills over a large library of always-loaded instructions.
- **Evidence over claims:** distinguish what was run, what passed, what was not checked, and what still needs human review.
- **Adaptive depth:** scale discovery, planning, testing, and review to task scope and risk.
- **Human control:** never imply that a plugin can override host permissions or authorize actions the host disallows.
- **Measured improvement:** retain components only when they solve a demonstrated problem without disproportionate cost.

## Project status

CraftLayer is in the **design and validation stage**. The skill inventory is intentionally provisional. Candidate skills and source projects are research inputs—not an approved final bundle. Each candidate must be inspected, compared, tested for overlap, and either adopted, adapted, merged, or rejected before implementation.

See [the complete project plan](docs/PROJECT_PLAN.md) for scope, architecture, workflows, implementation phases, and acceptance criteria.

## Repository structure

```text
craft-layer/
├── README.md
├── docs/
│   ├── PROJECT_PLAN.md
│   └── SKILL_REVIEW.md
├── core/                 # Host-neutral engineering guidance and shared logic
├── skills/               # Curated, task-triggered engineering skills
├── hooks/                # Optional deterministic checks; host support varies
├── plugins/              # Host-specific packaging and integration
├── scripts/              # Setup, validation, and maintenance utilities
└── evals/                # Small, reproducible quality checks and fixtures
```

The implementation directories are planned structure, not a claim that those components already exist.

## Candidate source material

The project will review—not blindly copy—useful practices from:

- [Superpowers](https://github.com/obra/superpowers)
- [Matt Pocock's skills](https://github.com/mattpocock/skills)
- [Well Architected](https://github.com/you?tab=repositories) <!-- replace with verified upstream URL during source audit -->
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin)
- [Agent Skills specification](https://agentskills.io/)

Exact upstream repositories, licenses, versions, and individual skill contents must be verified in the skill audit before any code or content is imported.

## Planned integrations

The shared core is intended to be host-neutral. Each supported host will receive a small package under `plugins/` that maps the shared assets to that host's actual conventions—for example skill discovery, plugin manifests, commands, hooks, and MCP configuration. A host integration must not assume that every host exposes the same capabilities.

## Non-goals

CraftLayer is not intended to become a new coding harness, agent runtime, general-purpose orchestrator, vector database, GraphRAG platform, project wiki service, or replacement for CI. It will not duplicate native host features without evidence that an integration gap requires it.

## Contributing and development

Implementation has not started. Before adding a skill or automation, document the failure it addresses, its trigger, expected behavior, host compatibility, token/runtime cost, and how it can be checked. Avoid adding speculative components.

## License

License: **TBD**. No upstream skill or source code should be copied until its license and attribution requirements have been checked.
