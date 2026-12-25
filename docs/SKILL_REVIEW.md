# CraftLayer Skill Review Register

**Status: OPEN — no final skill bundle approved.**

This register governs the review of candidate engineering skills before they are shipped. The names below are capability candidates, not a frozen implementation list.

## Review objective

Identify the smallest coherent set of skills that materially improves engineering outcomes. For each source skill, inspect the full instruction file and supporting references/scripts, identify its actual behavior, then decide whether to adopt, adapt, merge, split, reference only, or reject it.

## Candidate capabilities to investigate

| Capability | What the review must establish |
|---|---|
| Engineering entry / task classification | Whether a compact CraftLayer-owned entry policy can route reliably without becoming an orchestrator |
| Requirements clarification | Whether it catches consequential ambiguity and creates usable acceptance criteria |
| Brainstorming | Whether it adds value only for uncertain product/design decisions and avoids unnecessary ceremony |
| Repository reuse and compatibility | Whether it reliably inspects existing code, dependencies, interfaces, and conventions |
| Research and source evaluation | Whether sources are authoritative, current, version-appropriate, and cited in consequential decisions |
| Domain modeling | Whether it improves domain language, invariants, and edge-case discovery |
| Architecture and codebase design | Whether its guidance produces simpler, more maintainable boundaries rather than overengineering |
| Implementation planning | Whether plans are useful, dependency-aware, and proportionate |
| Behavioral TDD | Whether tests exercise meaningful public behavior and avoid tautological tests or mock drift |
| Systematic debugging | Whether it provides a useful fast path and a rigorous root-cause path for difficult failures |
| Code review | Whether it separately checks requested behavior and engineering quality |
| Verification before completion | Whether it requires fresh, relevant evidence and accurate reporting |
| Handoff and resume | Whether saved state is concise, validated, and useful across sessions |
| Security and specialist engineering | Whether specialist guidance is correct, actionable, and triggered only when relevant |

## Sources to inspect

- Superpowers: https://github.com/obra/superpowers
- Matt Pocock skills: https://github.com/mattpocock/skills
- Well Architected: https://github.com/DrHazemAli/well-architected
- Compound Engineering: https://github.com/EveryInc/compound-engineering-plugin
- Agent Skills specification: https://agentskills.io/specification

## Required review record

Create one record per inspected source skill with:

- Source repository and exact path.
- Revision or commit inspected.
- License and attribution obligations.
- Skill purpose and actual procedure.
- Supporting files, scripts, templates, and dependencies.
- Trigger conditions and exclusions.
- Expected output and verification method.
- Overlap with other candidate skills and host-native capabilities.
- Estimated context and execution cost.
- Open risks, contradictions, or host compatibility concerns.
- Decision: Adopt / Adapt / Merge / Split / Reference only / Reject.
- Rationale and required follow-up work.

## Decision standards

- **Adopt** only when the content is already clear, safe, appropriately scoped, and compatible.
- **Adapt** when the method is useful but needs CraftLayer-specific triggers, evidence requirements, or host-neutral wording.
- **Merge** when multiple skills teach the same procedure or divide one coherent capability without a useful activation boundary.
- **Split** only when separate use cases have distinct triggers, procedures, and outputs.
- **Reference only** when the source is useful but redistribution is unnecessary or licensing/maintenance favors linking.
- **Reject** when the content is redundant, weakly evidenced, incompatible, unsafe, or too expensive relative to its value.

## Audit completion criteria

The audit is complete only when:
1. Every skill proposed for the first release has been inspected beyond its summary.
2. Supporting files and scripts have been reviewed where relevant.
3. License and attribution checks are recorded.
4. Overlap and duplication are resolved.
5. The final first-release skill list is explicitly approved.
6. Deferred specialist capabilities are documented without being silently treated as shipped.
7. Each shipped skill has triggers, exclusions, expected outputs, and at least one focused evaluation case.

Until these criteria are met, the skill inventory remains provisional.
