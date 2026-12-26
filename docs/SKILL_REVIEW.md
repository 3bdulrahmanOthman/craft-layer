# CraftLayer — Skill Review Register

**Status: OPEN. No final skill bundle is approved.**  
**Target:** the smallest coherent set that improves engineering outcomes; approximately 8–13 skills is a ceiling for initial planning, not a quota.

## 1. Purpose

This register records an evidence-based review of actual skill files and their supporting assets. Repository names, README descriptions, popularity, or skill titles are not sufficient grounds for adoption.

The review must determine what to adopt, adapt, merge, split, reference only, or reject. It must also identify conflicts with native host features and with other installed skill systems.

## 2. Candidate source repositories

| Source | Intended review focus | Repository |
|---|---|---|
| Superpowers | Brainstorming, planning, subagent development, TDD, debugging, verification | https://github.com/obra/superpowers |
| Matt Pocock Skills | Codebase design, debugging, code review, project context, retrospectives | https://github.com/mattpocock/skills |
| Well Architected | Architecture, API design, authorization, injection defense, migrations, resilience | https://github.com/DrHazemAli/well-architected |
| Compound Engineering | Compound learning, retrospectives, reusable improvements | https://github.com/EveryInc/compound-engineering-plugin |
| Agent Skills specification | Portable skill packaging and metadata | https://agentskills.io/ |

These are candidate sources, not approved dependencies. Verify canonical repository, branch/commit, current content, license, and redistribution terms before copying anything.

## 3. Candidate capability map

| Capability | Candidate material to inspect | Decision question |
|---|---|---|
| Engineering entry and routing | CraftLayer-owned | Can one short entry policy select relevant work without becoming a second orchestrator? |
| Requirements discovery | Superpowers brainstorming; Matt project-context/grilling material where present | Which procedure finds consequential ambiguity without forcing unnecessary questions? |
| Repository understanding | Matt codebase-design; relevant Superpowers exploration practices | Which gives the best repository-first behavior with minimal repeated instructions? |
| Research | Matt research-related skills where present; source-evaluation practices | Does it require authoritative, current sources and distinguish fact from assumption? |
| Architecture/domain modeling | Well Architected architecture/domain/API skills; Matt design skills | Which produces useful boundaries and trade-offs without speculative abstractions? |
| Planning | Superpowers writing-plans; subagent-driven-development | Does the plan include dependencies and verification while leaving execution to the host? |
| TDD/testing | Superpowers test-driven-development; relevant Well Architected testing guidance | Which teaches behavioral tests and avoids tautological tests, mock drift, and ceremony? |
| Debugging | Matt diagnosing-bugs; Superpowers systematic-debugging | Compare exact procedure, fast path, hypothesis discipline, root-cause focus, and regression behavior; merge if overlap is substantial. |
| Code review | Matt code-review; relevant Well Architected review/security practices | Does it inspect the actual diff and separate requirement compliance from engineering quality? |
| Completion verification | Superpowers verification-before-completion; other verification procedures | Does it demand fresh execution evidence and calibrated reporting? |
| Security specialists | Well Architected authorization-design, injection-defense, migration, resilience candidates | Are they correct, actionable, scoped, and safe for optional activation? |
| Learning from corrections | Matt retro; Compound Engineering ce-compound | Which parts create useful candidate improvements without autonomous uncontrolled self-modification? |
| Handoff/resumption | CraftLayer-owned, informed by source practices | Can state remain concise, current, and explicitly revalidated? |

The map is a research agenda, not a claim that every named skill exists in the latest upstream revision. Confirm exact paths and names during inspection.

## 4. Required inspection record

Create one record for every actual candidate skill:

- Source repository and exact path.
- Commit SHA/revision and inspection date.
- License and attribution obligations.
- Full instruction content reviewed (yes/no).
- Supporting references, scripts, templates, and dependencies reviewed.
- Concrete failure mode addressed.
- Positive triggers and explicit exclusions.
- Procedure and expected output.
- Validation/evaluation case.
- Overlap with other candidates and host-native capabilities.
- Instruction quality, ambiguity, conflicts, and safety concerns.
- Approximate context/token footprint and execution overhead.
- Compatibility with Open Vetta and Antigravity.
- Decision and rationale.
- Required adaptation, merge destination, or follow-up.

## 5. Decision rules

- **Adopt:** clear, focused, safe, compatible, appropriately licensed, and useful as-is.
- **Adapt:** method is valuable but needs narrower triggers, host-neutral language, evidence requirements, or CraftLayer conventions.
- **Merge:** two or more candidates teach substantially the same procedure; keep one canonical skill and preserve useful unique steps.
- **Split:** only where independent triggers, procedures, and outputs justify separate activation.
- **Reference only:** useful source material that should not be redistributed or maintained inside CraftLayer.
- **Reject:** redundant, weakly justified, unsafe, incompatible, unclear, or too costly.

## 6. Mandatory overlap decisions

### Debugging
Compare Matt's diagnosing-bugs material with Superpowers systematic-debugging in full. The target is one coherent debugging skill unless distinct triggers demonstrably justify separate entry points. Preserve a fast path for obvious defects and a disciplined reproduce → isolate → hypothesize → test → root cause → regression path for difficult defects.

### TDD and test design
Compare Superpowers TDD with other test-design guidance. Avoid multiple skills that repeat the same red/green/refactor or test-first procedure. Keep behavioral test quality, acceptance criteria, and regression coverage explicit.

### Planning and orchestration
Use planning and subagent collaboration guidance only where useful. The host owns agent orchestration, subagent runtime, worktrees, and parallel execution. CraftLayer may describe task boundaries and verification contracts; it must not implement a competing scheduler.

### Review and verification
Code review and completion verification are related but distinct: review assesses the change; verification reports fresh executed checks. Avoid copying the same checklist into both.

### Retrospective and compound learning
Compare Matt retro and Compound Engineering's compound workflow. Keep correction capture lightweight. Shared CraftLayer rules change only through review and regression checks; user-approved project-local notes may be simpler.

### Security
Specialist skills are loaded only when relevant. They advise and guide; host permissions and sandboxing enforce actual tool restrictions.

## 7. Superpowers coexistence policy

Superpowers may be installed independently in a host. CraftLayer must document overlap and activation behavior for each supported host.

For every overlapping procedure, choose and document one of:
- CraftLayer uses a reviewed/adapted equivalent and recommends disabling the duplicate trigger.
- CraftLayer delegates to the installed Superpowers skill when the host supports reliable discovery.
- The two remain separate because their triggers and outcomes differ.

Do not create two always-on entry points that both impose full workflows. Do not assume the host will resolve conflicting instructions correctly. Provide explicit manual invocation and conflict troubleshooting.

## 8. Skill quality checklist

A skill is eligible for release only if it has:
- A concise purpose and useful description.
- Specific positive triggers and negative triggers.
- Clear prerequisites and bounded scope.
- A short, ordered procedure.
- Expected outputs only when they add value.
- Evidence/validation guidance.
- No duplicated policy that belongs in the entry file or another skill.
- No unsupported claims of enforcement.
- Host-compatible metadata and installation behavior.
- Provenance, license, and attribution record.
- At least one focused activation or behavior regression case.

## 9. Current decision register

No source skill is approved by this document alone. Fill this table only after inspecting actual upstream files.

| Candidate | Revision/path inspected | License checked | Decision | Rationale / follow-up |
|---|---|---|---|---|
| Superpowers candidates | Pending | Pending | Pending | Inspect full skill files and coexistence behavior |
| Matt Pocock candidates | Pending | Pending | Pending | Inspect full skill files and identify unique value |
| Well Architected candidates | Pending | Pending | Pending | Inspect full skill files, scripts, security, and license |
| Compound Engineering candidates | Pending | Pending | Pending | Inspect compound/retro workflow and side effects |
| Agent Skills format | Pending | N/A / verify spec | Reference | Validate packaging compatibility per host |

## 10. Audit completion criteria

The audit is complete only when:
1. Every proposed first-release skill has been inspected beyond its summary.
2. Supporting scripts and references have been reviewed.
3. License and attribution checks are recorded.
4. Duplicates and conflicts are resolved.
5. Superpowers coexistence is documented per host.
6. The final first-release skill list is explicit and approved.
7. Deferred capabilities are labeled as deferred—not silently treated as shipped.
8. Every shipped skill has triggers, exclusions, expected outputs, and a focused evaluation case.


## 11. Initial sampled source audit — 2026-12-26

**Status: partial source sampling only. Nothing is approved for bundling.** The current source revisions were fetched from each repository's default branch on 2026-12-26. The samples below are useful preliminary observations; they do not meet the full-audit completion criteria in section 10.

### Revisions and repository license files

| Source | Branch-head revision inspected | Latest commit date observed | Repository license |
|---|---|---|---|
| Superpowers | `522986dabe61efd8bee711a6ffe30df679cf6195` | 2026-12-12 | MIT |
| Matt Pocock Skills | `688f28b1fffc493a91d0d92e4f41? verified SHA in Phase 0 report` | 2026-12-23 | MIT |
| Well Architected | `9c71c926e07f8f7e8cdedf6d39b7ea1e9ed24e95` | 2026-12-17 | MIT |
| Compound Engineering | `35101871e3b6af8974f05a2f042e8c12ba141bbf` | 2026-12-26 | MIT |

Cognee is not a skill source but an optional Project Intelligence provider candidate. Its core repository uses Apache-2.0; the AGY integration and all included assets still require their own provenance/redistribution review before any bundling.

### Sampled content findings

| Source/file | Early observation | Provisional handling |
|---|---|---|
| Superpowers `brainstorming` | Has a fast route for clear/small tasks, but its broad mandatory trigger and design approval sequence should not become a universal CraftLayer ceremony. | Adapt the useful discovery method; narrow triggers. |
| Superpowers `writing-plans` | Strong file-level, dependency-aware, independently testable plan decomposition; includes a required subagent execution assumption in its template. | Adapt planning guidance; remove dependence on a host-specific executor. |
| Superpowers `test-driven-development` | Strong red/green evidence and minimal implementation; absolute "always" rules need task-sensitive exceptions for non-behavioral work and justified prototypes/config. | Merge with Matt TDD's behavioral seam/test-quality guidance. |
| Superpowers `systematic-debugging` | Structured reproduction, root-cause investigation, pattern analysis, hypotheses, and verification. | Merge with Matt diagnosing-bugs unless full audit proves distinct triggers. |
| Superpowers `verification-before-completion` | Clear fresh-evidence-before-claim rule. | Strong candidate; compare with CraftLayer evidence schema to avoid duplicate rules. |
| Matt `diagnosing-bugs` | Adds tight feedback-loop construction (test/API/CLI/browser/trace/fuzz/bisect) and explicit secret redaction. | Merge useful unique steps into one debugging skill. |
| Matt `tdd` | Public behavioral seams, vertical slices, tautological-test avoidance, and mock-drift guidance complement strict red/green loop. | Merge into one Behavioral TDD skill. |
| Matt `code-review` | Separates Spec compliance from repo Standards; assumes two parallel subagents and a tracker. | Retain the two review axes; make parallel delegation conditional and host-native. |
| Matt `domain-modeling` / `codebase-design` | Useful domain vocabulary, ADR discipline, deep-module/interface/seam concepts. | Inspect further for focused skill or reference-only use. |
| Well Architected `requirements-clarification` | Repository-first discovery and short measurable brief; asks only when consequential information is missing. | Candidate to adapt; avoid over-questioning when context already answers. |
| Well Architected `reuse-and-compatibility` | Strong reuse/compatibility procedure and a scanner. Scanner internals, dependencies, and false positives are not yet audited. | Procedure is promising; inspect scripts before adoption. |
| Well Architected `checked-plan` | Binds requirements/constraints to verification and proof artifacts; adds plan-drift hook model. | Candidate for high-assurance tasks; too heavy as default until evaluated. |
| Well Architected `test-architecture` | Balances test confidence/cost, hermeticity, flaky test control, and boundary tests. | Candidate as conditional reference/skill; inspect scripts. |
| Compound `ce-compound` | Only records durable lessons after a solved and verified problem; selects the cheapest durable form. | Useful source for a lightweight reviewed correction loop. |
| Compound `ce-retro` | Broader session/environment friction review with evidence, approval, and ledger. | Do not adopt whole runtime/ledger without evidence; inspect dependencies and side effects. |

### Selected source file revisions/hashes

These are Git blob SHAs for the sampled files. They identify the inspected content and are not adoption approvals.

- Superpowers: brainstorming `742286abdee17f63de7dde95b3e665ab0ebea124`; writing-plans `28c09bbf30026af83b23a6f51749f6cbbe65b7df`; TDD `46838cc9e893c06259e3bdad0fc2425b36242f15`; systematic-debugging `49ac00f03e8d6cd4e5bcc231baab562530e0841d`; verification-before-completion `7d45333cc4a49c57a80df6c1fe2fa777a207afbc`.
- Matt: diagnosing-bugs `d039541ddd1c46e6ddbd662fe99d49b686fc5e12`; TDD `2b63efb42ec0ed6884b33a2e4e0bf9eb3383a1dd`; code-review `fff8fcd6ef95b61c3d7deaa2b6d65b5be1a71ef5`; domain-modeling `bf06c98006c3f43b739b7ae0a16f7a427e789392`; codebase-design `3f63c8146dd2604b419c929e9876b90c30d410e9`; research `ffc9eb89849cc4cf74962ce93d786ffd17c6a5dc`.
- Well Architected: requirements-clarification `2f42c104d694386807b2f625c6f9b91921c0ccdd`; reuse-and-compatibility `81d9bf762e1e1dc1cedb87ea319fb7f662647b1f`; checked-plan `2d80215679ffb05c3b5ff45e2b0ad20589c03bd3`; test-architecture `abd35ef15f0f974b90db1bb0250729a818767bbe`.
- Compound: ce-compound `b6ef078c4addc7ecadf51c8dff9c3b227b6f3c66`; ce-retro `481464310b2cfff03f4f7c3bbf85eee3041e67b9`.

### Required next pass

- Read each candidate skill in full and inspect all linked references.
- Enumerate supporting scripts/templates/hooks and inspect behavior, dependencies, test coverage, and side effects.
- Verify license and attribution for every shipped file, including transitive third-party material.
- Verify current AGY/Open Vetta compatibility and avoid hard-coded assumptions about subagents.
- Fill the final decision register only when each candidate meets the full review bar.
