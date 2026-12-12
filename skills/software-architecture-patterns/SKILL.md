---
name: software-architecture-patterns
description: Compare, select, document, or evolve software architecture patterns and system structures based on requirements, quality attributes, constraints, and operating capabilities. Use when decisions affect module or service boundaries, deployment units, data ownership, communication styles, scaling, reliability, or team ownership; when comparing modular monoliths, layered, hexagonal, event-driven, microservice, CQRS, or related architectures; or when reviewing an architecture proposal. Use `headless-architecture` for detailed API-first and channel-decoupling decisions.
---

# Software Architecture Patterns

Select a system structure to meet explicit product and operational needs. An architecture pattern is a tradeoff, not a maturity level. Prefer the simplest structure that satisfies current quality requirements and preserves reasonable options for likely change.

## Workflow

1. **Establish context and constraints.** Inspect project requirements and current system. Identify users, workloads, integrations, data sensitivity, team ownership, technology constraints, release model, and whether this is a greenfield design or a change to a running system. Do not redesign unrelated parts of the system.
2. **Capture quality attributes as scenarios.** State measurable needs where possible: throughput, latency, availability, recovery time, consistency, security, auditability, deploy independence, accessibility, or cost. Clarify which are requirements and which are preferences.
3. **Map boundaries and ownership.** Identify capabilities, modules, data owners, external dependencies, trust boundaries, and deployment units. Distinguish logical modules from independently deployed services; do not infer one from the other.
4. **Choose a baseline and compare alternatives.** Start from the existing structure or a modular monolith for a new conventional product. Compare only plausible alternatives against the important quality attributes, delivery constraints, operational capability, and complexity. Use [Architecture pattern catalog](references/architecture-pattern-catalog.md) as a guide.
5. **Resolve decisions at the right level.** Decide separately on code organization, process boundaries, data ownership, and communication. For example, modular monoliths can use hexagonal boundaries; event-driven communication can exist within one deployment; CQRS can apply to one bounded capability without splitting the entire system.
6. **Design the important flows.** Describe synchronous and asynchronous paths, contract ownership, identity and authorization, transaction and consistency boundaries, failure behavior, retries, idempotency, observability, deployment, recovery, and migration where relevant.
7. **Check operational fit and simpler options.** Include the people, tooling, monitoring, incident response, data governance, and deployment practices needed to run the choice. Prefer a monolith or managed platform when it meets the need with lower total complexity.
8. **Record and validate.** Produce a concise decision record with context, chosen structure, alternatives, consequences, assumptions, and a validation plan. Validate high-risk assumptions with a focused prototype, load or failure test, integration spike, or review of authoritative platform documentation.

## Scope boundaries

- Use `application-design-patterns` for class-, object-, and module-level patterns such as Strategy, Adapter, Decorator, Factory, or Repository. This skill may establish architectural boundaries, but should not prescribe those local implementation patterns unless relevant.
- Use `headless-architecture` when the main decision is decoupling core capabilities from presentation clients, selecting API or client-facing boundaries, or designing multi-channel products. That skill contains specific API, BFF, gateway, and headless tradeoffs; avoid duplicating its detailed workflow here.
- Use the project's `software-development` skill and relevant architecture/requirements procedures for repository work, implementation, and verification. This skill guides architecture choices; it does not replace the project lifecycle.
- Use `domain-modeling-and-business-rules` for domain boundaries, business vocabulary, ownership, and invariants.
- Use `workflow-and-state-machine-design` for durable process design and workflow engine decisions.
- Use `identity-authorization-and-tenant-isolation` for access and resource or tenant boundaries, and `ai-application-engineering` for model, retrieval, and tool architecture.

## Decision rules

- Do not choose an architecture from trend, familiarity alone, or anticipated scale without evidence.
- Do not treat microservices, cloud hosting, event-driven communication, CQRS, or headless delivery as synonyms or automatic defaults.
- Keep domain boundaries cohesive and minimize distributed transactions. Split a deployment unit only when independent ownership, scaling, fault isolation, compliance, or release needs justify the operational and consistency costs.
- Keep architecture decision drivers explicit. A choice that improves one quality attribute may weaken another; state those tradeoffs rather than calling an option universally “best.”
- Distinguish current facts, forecasts, and assumptions. Give recommendations conditional on uncertain assumptions and identify what evidence could change the decision.
- Use a decision matrix only for the few requirements that matter. Avoid false precision and a numeric score that conceals hard constraints.
- For existing systems, prefer incremental migration seams and reversible steps. Account for data migration, compatibility, dual running, rollback, and observability before recommending a structural rewrite.
- Do not present a diagram as sufficient architecture documentation. Include responsibilities, contracts, data ownership, failure behavior, and operating model.

## Failure modes and validation checks

- Check whether every proposed service or deployment boundary has a clear owner, data boundary, contract, and operational reason. A logical module does not automatically need a network boundary.
- For asynchronous flows, make duplicate delivery, ordering, schema evolution, poison messages, and recovery explicit when they affect correctness. Do not imply exactly-once effects without evidence.
- For synchronous dependencies, examine timeout, retry, partial-outage, and overload behavior. Retries without bounded policy and idempotency can amplify an outage.
- For shared persistence or distributed transactions, identify the authoritative data owner and consistency behavior. Flag designs that leave conflicting writers or recovery ownership unresolved.
- Validate decision-driving assumptions with focused evidence: a prototype, representative load or failure exercise, contract check, or authoritative platform source. Record the limits of each check.
- For a migration, check consumer compatibility, data movement, observability, rollback or forward-recovery, and a stop condition before recommending execution.

## Expected output

For architecture advice, review, or design, include:

- The problem, constraints, and key quality attributes.
- A concise context and boundary description.
- The recommended pattern or combination and why it fits.
- At least one viable alternative and the decisive tradeoffs.
- Data ownership, communication, consistency, failure, security, and operational implications that apply.
- Assumptions, risks, open decisions, and a focused validation or migration plan.

For implementation requests, make the authorized change and verify it; do not stop at a diagram or recommendation.
