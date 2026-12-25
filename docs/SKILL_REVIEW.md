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
