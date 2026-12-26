# Phase 0 — Initial Source Audit Findings

**Review date:** 2026-12-26  
**Status:** Initial desk audit in progress — not a completed Phase 0 and not an adoption decision.  
**Primary tracking:** [Phase 0 plan and evidence register issue](../../issues/2) · [Skill source audit](../../issues/3) · [Cognee Project Intelligence assessment](../../issues/4) · [Host capability audit](../../issues/5)

## 1. Executive finding

Cognee is materially broader than a conventional vector RAG or chat-memory component. Its current codebase and Antigravity integration provide a substantial set of Project Intelligence primitives:

- A structural code graph with symbol and relation exploration.
- Code-oriented queries such as neighborhood exploration, traversal, path finding, and impact analysis.
- A separate semantic/graph memory path for project documents and decisions.
- Session memory, prompt/tool capture, prompt-time recall, session-to-graph synchronization, and feedback/lesson distillation.
- MCP tools and host integrations, including a maintained Antigravity plugin.

**Initial conclusion:** Cognee should be the first Project Intelligence candidate evaluated, ahead of building or combining Graphify, Graphiti/MemoryGraph, Memless, KVCARD, or a CraftLayer-owned graph/RAG system.

This does **not** mean Cognee should become a mandatory CraftLayer dependency or that it solves all Project Intelligence. It appears capable of covering much of the *knowledge substrate* (code structure, retrieval, and persistent memory). CraftLayer still owns engineering judgment: task classification, adaptive engineering depth, skill selection, requirement traceability, risk policy, evidence assurance, evaluation, and controlled promotion of lessons into methodology.

No integration has been approved yet. The practical requirements—local/free provider setup, privacy, dataset isolation, host behavior, graph accuracy, and evaluation value—remain open.

## 2. Cognee capability map

| Project Intelligence need | Initial coverage | Evidence / limitation |
|---|---|---|
| Structural codebase graph | **Strong candidate** | The Antigravity codebase skill uses Cognee's server-side `enola` code-graph pipeline and describes structural facts and relations. Its docs claim deterministic indexing without LLM/embedding calls. This claim still needs a local reproducibility check. |
| Code relationship navigation | **Strong candidate** | Documented operations include `query_facts`, `explore`, `traverse`, `find_path`, `impact_analysis`, and `delta`. |
| Repository impact analysis | **Strong candidate** | The code skill explicitly documents caller/path and impact queries. Treat output as a navigation map, then confirm against current source files. |
| Conceptual project knowledge | **Available with conditions** | Cognee's general memory pipeline extracts entities/relationships and embeddings from ingested documents. This is a different path from the structural code graph; it may need an LLM and an embedding provider. |
| Project docs / ADR / decisions retrieval | **Available, not authoritative by itself** | Documents and decisions can be stored and recalled, but repository ADRs and current source remain the source of truth. Need provenance/freshness checks. |
| Session memory | **Strong candidate** | The AGY plugin captures prompts and tool results, stores them in session memory, and syncs completed sessions to the graph. |
| Durable learning from feedback | **Partial** | `improve` can distill session material and apply feedback weights. It does not mean CraftLayer policies or skills are automatically changed, reviewed, or proven better. |
| Cross-session / cross-host continuity | **Available with configuration** | Cognee's plugin identity/shared-memory configuration can let host plugins recall across sessions and hosts. Scope and isolation need deliberate configuration and testing. |
| Project state / handoff | **Partial** | Memory can help retrieve previous context. CraftLayer must still verify live Git state, changed files, completed checks, blockers, and resume point. |
| Engineering methodology / skill routing | **Not covered** | Cognee is not CraftLayer's Engineering Intelligence decision policy. |
| Requirement-to-implementation-to-evidence traceability | **Not covered as CraftLayer needs it** | Requires CraftLayer-owned requirements/evidence contracts and validators. |
| Risk-based process and permission governance | **Not covered** | Native host permissions remain authoritative; CraftLayer must define its risk policy and honest host mapping. |
| Quality assurance and evaluation of CraftLayer | **Not a substitute** | Cognee's retrieval/memory evaluation does not prove correct skill choice, implementation correctness, acceptance coverage, or evidence integrity. |

### Important distinction: code graph vs semantic memory

The current Antigravity codebase skill documents two query lanes:

1. **Structural code lane** — exact symbol/file relationship questions, such as who calls a function, how one component reaches another, and what may be affected by a change.
2. **Conceptual/semantic lane** — questions such as “how does authentication work in this project?” that require semantic or hybrid retrieval over indexed code facts and/or ingested project documents.

The integration documentation states that code facts are invisible to the general semantic lane unless vector indexing is enabled or the project documents are ingested. Therefore, a zero-embedding structural graph is not equivalent to full conceptual project understanding.

## 3. Existing Cognee integration for Antigravity (AGY)

A major finding is that Cognee already ships a native Antigravity plugin. CraftLayer must not recreate its memory hooks or codebase integration.

The current integration inventory lists Antigravity plugin version **1.6.10**. Its `hooks.json` currently maps:

| Host event | Cognee action |
|---|---|
| `PreInvocation` | Session bootstrap |
| `PreInvocation` | Recall relevant context |
| `PreInvocation` | Capture user prompt |
| `PostToolUse` | Store tool activity/results in session memory |
| `Stop` | Store final turn and sync session into the knowledge graph |

The plugin includes distinct `codebase` and `memory` skills. Installation instructions use `agy plugin validate` and `agy plugin install`.

**Implication for CraftLayer on AGY:** treat Cognee as an existing optional provider/plugin that may already be installed. The CraftLayer AGY package should integrate with or coexist alongside it; it should not register duplicate session capture/recall hooks, start a second Cognee server, or assume that Cognee's hooks and CraftLayer's hooks can be stacked safely without checking event order and duplication.

### AGY codebase indexing behavior and caveats documented by the integration

- The skill requires Cognee server version 1.5.3 or newer.
- The integration describes the `enola` code-graph pipeline as deterministic and as making no LLM or embedding calls for structural indexing. Treat this as an integration claim until tested in the chosen environment.
- Automatic indexing is documented for a new Git repository when using a local server with access to the working tree.
- Local indexing can include uncommitted and untracked changes; the plugin records a Git fingerprint and can re-index when the working tree changes.
- A remote/cloud server works from a Git URL. Its graph represents the last pushed commit; unpushed local edits are invisible.
- Automatic indexing skips certain cases, including repositories with more than 3,000 source files. Explicit indexing has different behavior.
- `--index-vectors` adds vector embeddings for semantic/hybrid retrieval and needs an embedding provider.
- The docs warn users to treat graph results as a map and verify important claims against actual files before editing.

These constraints make graph freshness a first-class evidence issue. A graph result must identify whether it reflects a local working tree or only a pushed revision.

## 4. Memory, learning, and shared-context risks

The AGY integration captures session events and has a session-to-graph synchronization step. Its `store-to-session` implementation can invoke session improvement in the background, with throttling and error logging. Cognee's official data-flow documentation describes `improve(session_ids=...)` as bridging session Q&A/traces into the permanent graph and applying feedback weights.

This is useful, but it is **not** autonomous CraftLayer improvement. A memory system can preserve a lesson; it cannot decide by itself that a new shared skill/policy is correct, safe, generally applicable, and regression-tested. CraftLayer's reviewed promotion loop remains necessary.

Key configuration issues to test:

- The AGY README documents shared agent memory as enabled by default across a user's Cognee plugin agents; Antigravity may therefore recall material that another supported host stored. A configuration option can disable shared cross-plugin memory.
- The memory skill instructs the agent to select a clear dataset and avoid ingesting secrets, credentials, private keys, token dumps, and unrelated generated artifacts.
- The capture policy includes deny-listed paths and secret-pattern sanitization, but code comments describe its limits. It is a safety layer, not proof that every arbitrary secret or indirect file read is captured/redacted correctly.
- The local Cognee server is shared by host plugins and has a global coding-memory mode. The AGY README warns that enabling coding mode can allow local file-path reads by clients logged into that server, depending on configuration. This must be reviewed before enabling it.
- Shared memory and per-project code datasets are different concepts. We must test whether every read/write is correctly scoped to the intended user, workspace, repository, and session.

Do not enable broad shared memory or local path ingestion by default in CraftLayer. Require opt-in, explicit project boundaries, verified access controls, capture policy review, and a data deletion path.

## 5. Cost, deployment, and privacy implications

Cognee's structural code-graph path may avoid LLM/embedding calls, according to the AGY integration's documentation. That does **not** make the entire Project Intelligence stack free or independent of model providers:

- General document ingestion, graph enrichment, semantic/hybrid retrieval, and session improvement may use LLM and/or embedding providers.
- The AGY plugin supports local and remote server modes. The local path requires a compatible Python runtime (the plugin README currently states Python 3.10–3.14 for its Cognee server virtual environment); the hooks themselves use a smaller Python requirement.
- Local mode may still need configured LLM credentials unless a suitable local model/provider is configured. Remote mode needs the endpoint and credentials.
- Remote code indexing uses a Git URL and cannot see local unpushed changes.
- Cognee's security documentation describes per-user/per-dataset isolation and authenticated access as the default when backend access control is enabled. Disabling it switches to shared single-user storage and also disables API authentication unless explicitly overridden.
- The security documentation also describes outbound URL/file-read controls and telemetry configuration; these must be reviewed before any project repository is sent to a remote service.

The no-paid-subscription constraint therefore requires a real test of structural-only local code graph first, followed by a separate cost decision for semantic memory and learning. Do not imply that all Cognee functions are zero-cost.

## 6. Preliminary skill-source observations

This is a **sampled first pass**, not the completed upstream skill audit. Source files and hashes below were inspected on the recorded main-branch snapshots.

### Source snapshots

| Source | Main revision checked (2026-12-26) | Repository license found |
|---|---|---|
| [Superpowers](https://github.com/obra/superpowers) | `522986dabe61efd8bee711a6ffe30df679cf6195` | MIT |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | `688f28b1fffc493a91d0d92f4a41ec1a8a853194` | MIT |
| [Well Architected](https://github.com/DrHazemAli/well-architected) | `9c71c926e07f8f7e8cdedf6d39b7ea1e9ed24e95` | MIT |
| [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) | `35101871e3b6af8974f05a2f042e8c12ba141bbf` | MIT |

Repository-level licenses do not remove the need to inspect file-level notices, bundled scripts, references, and third-party material before redistribution.

### Early content findings

- **Superpowers brainstorming** recognizes the difference between a clear/small request and non-trivial ambiguity. Its full methodology has a broad “use before creative work” trigger, so CraftLayer should adapt the entry rule to avoid forcing a full design workflow on small, clear tasks.
- **Superpowers TDD** is intentionally strict: failing test first, observe the correct failure, implement minimally, then verify. Its absolute language must be adapted for non-behavioral tasks, prototypes, configuration, and other justified exceptions while preserving real red/green evidence when TDD is appropriate.
- **Matt TDD** adds useful distinctions around public behavioral seams, vertical slices, tautological tests, mock drift, and agreement on the interface under test. This complements rather than simply duplicates the Superpowers red/green method.
- **Superpowers systematic debugging** emphasizes root-cause investigation, reproduction, pattern analysis, hypotheses, and verification. **Matt diagnosing-bugs** emphasizes creating a tight feedback loop (tests, HTTP/CLI/browser, trace replay, fuzzing, bisection) and redacting secrets. These appear complementary enough to justify one merged CraftLayer debugging skill, subject to full procedure/script review.
- **Matt code review** separates spec compliance from repository standards and asks for parallel subagents. The two review axes are useful; unconditional parallel subagents are not. CraftLayer should use host-native review capabilities only when the task warrants them.
- **Matt domain modeling/codebase design** contain reusable vocabulary and guidance about domain terms, ADRs, module interfaces, seams, leverage, and locality. These may be a focused skill/reference rather than mandatory always-on steps.
- **Well Architected requirements clarification** emphasizes looking in the repository before asking, asking only when the request is meaningfully underspecified, and turning the answers into a concise brief. This fits adaptive discovery, subject to avoiding unnecessary user interruption.
- **Well Architected reuse-and-compatibility** describes a repository/dependency reuse scanner plus compatibility guidance. The scanner's exact scripts, dependency requirements, and false-positive behavior still need inspection before adoption.
- **Well Architected checked-plan** is more than a checklist: it defines a change contract tying requirements and constraints to verifications and proof artifacts, with plan drift hooks. It is promising for high-assurance work but may be too heavy as an unconditional MVP ceremony.
- **Compound ce-compound** sets a high bar: only capture a durable lesson from solved and verified work, and use the cheapest durable form. **ce-retro** is a broader session/environment-friction review with evidence and approval. The former looks suitable as a source for a lightweight correction loop; the full retro runtime/ledger should not be adopted without proving its value.

### Selected inspected file hashes

These are source-content hashes (Git blob SHAs), not release approvals:

- Superpowers: `brainstorming` `742286abdee17f63de7dde95b3e665ab0ebea124`; `writing-plans` `28c09bbf30026af83b23a6f51749f6cbbe65b7df`; `test-driven-development` `46838cc9e893c06259e3bdad0fc2425b36242f15`; `systematic-debugging` `49ac00f03e8d6cd4e5bcc231baab562530e0841d`; `verification-before-completion` `7d45333cc4a49c57a80df6c1fe2fa777a207afbc`; `requesting-code-review` `be75605981baf26ef0b1d450129894c8fbb92c52`.
- Matt: `diagnosing-bugs` `d039541ddd1c46e6ddbd662fe99d49b686fc5e12`; `tdd` `2b63efb42ec0ed6884b33a2e4e0bf9eb3383a1dd`; `code-review` `fff8fcd6ef95b61c3d7deaa2b6d65b5be1a71ef5`; `domain-modeling` `bf06c98006c3f43b739b7ae0a16f7a427e789392`; `codebase-design` `3f63c8146dd2604b419c929e9876b90c30d410e9`; `research` `ffc9eb89849cc4cf74962ce93d786ffd17c6a5dc`.
- Well Architected: `requirements-clarification` `2f42c104d694386807b2f625c6f9b91921c0ccdd`; `reuse-and-compatibility` `81d9bf762e1e1dc1cedb87ea319fb7f662647b1f`; `checked-plan` `2d80215679ffb05c3b5ff45e2b0ad20589c03bd3`; `test-architecture` `abd35ef15f0f974b90db1bb0250729a818767bbe`.
- Compound: `ce-compound` `b6ef078c4addc7ecadf51c8dff9c3b227b6f3c66`; `ce-retro` `481464310b2cfff03f4f7c3bbf85eee3041e67b9`.

The requirements-clarification blob SHA must be confirmed from the live source register before pinning it in any shipped manifest.

## 7. Initial architecture implications for CraftLayer

1. Keep Cognee optional and behind a narrow Project Intelligence provider boundary.
2. Do not build a CraftLayer code graph, graph database, vector database, session-memory engine, or RAG pipeline in parallel before measuring Cognee.
3. On AGY, detect an existing Cognee plugin/provider and avoid duplicate memory hooks or server instances.
4. On Open Vetta, investigate whether MCP-only access is sufficient for interactive search and what additional host lifecycle bridge is required for automatic capture. The current Cognee integration inventory inspected here does not list an Open Vetta plugin.
5. Treat code-graph freshness as explicit metadata (local working tree vs pushed revision).
6. Verify important graph facts against live files before editing or declaring impact complete.
7. Keep requirements traceability, assurance, skill routing, risk policy, and evals in CraftLayer.
8. Only compare Graphify, CodeGraphContext, Graphiti/MemoryGraph, Memless, or KVCARD after identifying a concrete Cognee/native-search gap.

## 8. What remains open in Phase 0

- Full file-by-file skill audit, including scripts, references, dependencies, and exact license/attribution scope.
- Verify Well Architected script behavior and runtime cost; inspect Compound's supporting references/side effects.
- Confirm Open Vetta plugin/MCP/hook contracts against the current host build.
- Confirm AGY + Cognee co-install and hook ordering; test no duplicate capture/recall.
- Validate Cognee graph parser coverage and accuracy for CraftLayer's expected languages.
- Test local code graph indexing on a representative repository, including dirty/untracked files and a repository above the automatic indexing limit.
- Test dataset isolation, shared-memory settings, sanitization, deletion, and permission boundaries.
- Determine whether semantic memory/learning can be run within the available free/local model budget.
- Establish the actual host/model environment and trace logger.
- Complete the 20–30-task design, three-run logging check, native-host baseline, and developer interviews.
- Publish the Go/No-Go MVP decision only after enough evidence is collected.

## 9. Current decision

**Cognee: highest-priority Project Intelligence candidate; not yet approved as a CraftLayer dependency.**

**Skills: selected methods are promising, but no skill is approved for bundling yet.**

**CraftLayer MVP: retain the portable engineering-methodology and assurance core; reuse Cognee/native host capabilities where they prove adequate.**

Phase 0 remains open. The next work should finish the precise source audit and validate host/model feasibility before any runtime or provider integration is implemented.
