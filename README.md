# CraftLayer

**Engineering Intelligence for AI coding agents.**

CraftLayer is a shared engineering engine that helps existing AI coding agents work with professional software-engineering discipline. It assesses the task, selects an appropriate methodology, guides execution, checks evidence, preserves project continuity, and learns from reviewed corrections.

> You define the outcome. CraftLayer guides the engineering process. Hooks make it present at the right moments. Evidence determines what can be called complete.

## Why CraftLayer

AI coding hosts already provide models, agent runtimes, tools, terminals, subagents, workspaces, and sometimes Skills or project knowledge. The missing piece is a consistent Engineering Intelligence layer that guides the process and is invoked at the lifecycle moments where important checks must happen.

An agent may forget to call a tool or load a Skill. CraftLayer therefore uses native lifecycle Hooks wherever available: the host invokes the same CraftLayer Engine automatically at supported session, prompt, pre-tool, post-tool, and completion events. This reduces reliance on the model remembering to ask for help.

Hooks do not create universal guarantees. Each host has different events, tool coverage, trust requirements, blocking capabilities, and failure behavior. CraftLayer records these differences and treats a check as enforced only when the specific host/event can actually apply the decision.

## Architecture

- **One shared CraftLayer Engine:** owns engineering methodology, task/risk assessment, Skill routing, evidence logic, state, and reviewed improvement.
- **Thin host Hook bridges:** translate native events to a shared contract and map decisions back. They contain no duplicate engineering policy.
- **Optional MCP interface:** exposes project decisions, engineering lessons, ADRs, and Project Intelligence search—or provides advisory access to hosts without suitable Hooks. MCP alone is not enforcement.
- **Host runtime:** remains responsible for model calls, agent orchestration, tools, permissions, sandboxing, and approvals.

Host-specific packaging lives in the plugins directory only when required to register native hooks or provide host UX. The Engine stays unified.

## What it helps with

- Clarifying consequential requirements before implementation.
- Exploring and reusing existing code, interfaces, dependencies, and conventions.
- Choosing proportionate architecture and planning.
- Applying disciplined testing and root-cause debugging.
- Reviewing changes against requirements and engineering quality.
- Detecting missing evidence before a completion claim.
- Preserving concise handoff state across sessions.
- Capturing corrections as candidates for reviewed, reusable improvements.
- Applying deterministic policy checks at host lifecycle events where real blocking is supported.

## Adaptive by design

CraftLayer uses a proportionate quick, standard, or high-assurance path. Small reversible changes stay lightweight. Changes involving authentication, authorization, secrets, migrations, production, destructive operations, or other high-impact areas receive stronger discovery, review, and verification guidance.

Deterministic invariants can be blocked only through a host event that truly supports synchronous denial. Semantic judgments remain subject to model reasoning and human review. A fail-open hook is not a security boundary; native permissions, approvals, and sandbox controls remain authoritative.

## Skills and source projects

The Skill inventory is **provisional**. No final bundle is approved until actual upstream files, scripts, licenses, overlaps, host compatibility, and context cost have been reviewed.

Candidate sources:
- [Superpowers](https://github.com/obra/superpowers)
- [Matt Pocock Skills](https://github.com/mattpocock/skills)
- [Well Architected](https://github.com/DrHazemAli/well-architected)
- [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin)
- [Agent Skills specification](https://agentskills.io/)

CraftLayer will adopt, adapt, merge, split, reference, or reject individual procedures based on their actual content and measured value—not their names or popularity.

## Project Intelligence

CraftLayer separates live codebase inspection, procedural Skills, reference knowledge, and persistent engineering memory. Cognee is the leading optional Project Intelligence candidate because it may cover much of the graph, retrieval, and memory substrate. It is not an approved mandatory dependency: Phase 0 must verify indexing quality, isolation, privacy, freshness, operating cost, and overlap with existing host integrations.

MCP may later expose search over Cognee-backed project knowledge, lessons, and decisions to hosts or tools that need it. The same provider contract is used by Hooks and MCP; neither interface owns a separate knowledge engine.

## Current status

**Phase 0 — Source Audit & Baseline is underway.** Initial Cognee/Skill findings and the host Hook audit are documented. Codex CLI on Windows is the provisional first host for the three-task trace smoke test; the actual model, quota, and live Hook behavior are not yet validated. A metadata-only probe, repeatable synthetic tests, and three independent task fixtures are prepared.

- [Complete Product Blueprint](docs/PROJECT_PLAN.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Host Hook Compatibility](docs/HOST_COMPATIBILITY.md)
- [Skill Review Register](docs/SKILL_REVIEW.md)
- [Issue Roadmap](docs/phase-0/README.md)
- [Hook audit and first-host selection](docs/phase-0/HOOK_AUDIT_AND_FIRST_HOST.md)
- [Codex Hook smoke-test protocol](docs/phase-0/CODEX_HOOK_SMOKE_TEST.md)
- [Phase 0 Evidence Register](docs/phase-0/EVIDENCE_REGISTER.md)

## Repository layout

~~~text
craft-layer/
├── docs/          # Product, architecture, host, skill, and evidence decisions
├── core/          # The one shared Engineering Intelligence Engine
│   ├── entry/     # Task entry and classification
│   ├── policy/    # Methodology and risk rules
│   ├── assurance/ # Evidence and deterministic checks
│   ├── state/     # Project continuity and correction capture
│   └── hooks/     # Shared event/decision contract and runner
├── skills/        # Audited, task-triggered engineering procedures
├── scripts/       # Portable checks and validation utilities
├── evals/         # Baselines, fixtures, rubrics, and regression cases
├── tests/         # Automated Engine and contract tests
└── plugins/       # Thin host-specific Hook registration/configuration
~~~

Directories are added when they contain reviewed implementation. The diagram does not imply that all components are already built.

## Design principles

- **One Engine:** no per-host fork of engineering policy.
- **Hook-triggered by default:** invoke shared logic at supported lifecycle events rather than relying on the model to remember an MCP call.
- **MCP where useful:** optional knowledge retrieval and advisory entry, not an enforcement substitute.
- **Focused procedures:** load only what the task needs.
- **Evidence over claims:** report checks accurately and disclose gaps.
- **Adaptive depth:** scale process to scope, uncertainty, and risk.
- **Human authority:** respect host permissions and user approval.
- **Evaluation before expansion:** retain only components with demonstrated value.

## Contributing

Before adding a Skill, Hook, provider, MCP endpoint, or host package, document the failure mode it addresses, trigger, expected behavior, host event and blocking semantics, license/provenance, context and runtime cost, failure policy, and evaluation method. Keep all engineering logic in the shared Engine.

## License

Project license: **TBD**. No third-party Skill, script, or source content is bundled until its license and attribution requirements are verified.
