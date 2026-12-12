---
name: domain-modeling-and-business-rules
description: Discover, model, and verify business concepts, ownership, and rules. Use for domain discovery, domain-driven design, legacy rule extraction, bounded contexts, invariants, decision tables, policy conflicts, and translating requirements into testable behavior.
---

# Domain Modeling and Business Rules

## Workflow

1. Collect the language used by stakeholders, requirements, real examples, and existing behavior. Record rule source, owner, status, and effective date when material. Distinguish approved policy, observed behavior, proposed behavior, and unresolved conflicts. Use sanitized examples.
2. Identify actors, capabilities, events, entities with identity, value objects, and authoritative owners. Give ambiguous terms a context and record how meanings translate across boundaries. Introduce bounded contexts when ownership, meaning, or change patterns justify them. Choose the smallest model that captures the decisions.
3. Classify each rule as an invariant, eligibility or calculation policy, permission, or workflow transition. Use a decision table where inputs interact. Record precedence, defaults, missing inputs, exceptions, and who can decide unresolved cases. Distinguish constraints that must hold at commit time from conditions evaluated later.
4. Identify what must change atomically and who can write it. Choose an enforcement point and protect it against concurrent writes and alternate entry points. Account for existing data, imports, effective dates, and historical decisions when rules change. Map persistence after establishing business semantics.
5. Deliver a glossary or context map when useful, a rule register, and representative examples. Link each consequential rule to a requirement and a verification case. For implementation, map the rule to its enforcement point and run applicable checks. Expose unresolved decisions that materially affect the result.

A rule register can include ID, statement, source or owner, scope, trigger, effective period, exception, enforcement point, and example. Keep records proportional to the task.

## Common failure checks

- Two simultaneous operations cannot both pass a check when only one is allowed to commit.
- Create, update, import, and administrative paths enforce the same applicable invariant.
- A policy override has a defined scope, owner, and lifetime. An undefined override stays open.
- The meaning of a status, date, or identifier stays clear across contexts. Historical decisions retain the information needed to explain them.
- Examples cover valid, invalid, boundary, missing-data, and conflicting cases that change behavior.

## Related skills

Use `software-development` for requirements baselining, implementation, and verification. Pair with `workflow-and-state-machine-design` for lifecycles, `identity-authorization-and-tenant-isolation` for permissions, `uml-modeling` for diagrams, and `data-persistence` for storage enforcement.

Read the workflow skill's scheduling and time guide when rules depend on shifts, recurrence, overlaps, or local time. See [Shift handoff example](references/shift-handoff.md) for a rule register and acceptance cases.
