---
name: headless-architecture
description: Design, evaluate, or implement headless software architectures that separate core capabilities and business rules from presentation clients through explicit interfaces. Use when building API-first products for web, mobile, desktop, partner, voice, IoT, or other channels; when decoupling a CMS, commerce engine, or service from its frontend; or when deciding whether to use a shared API, backend-for-frontend, gateway, or event interface.
---

# Headless Architecture

Design software so presentation clients can consume core capabilities through explicit, stable interfaces. Apply this skill alongside the project's software architecture, API, data, security, and operations guidance. Treat headless as a boundary and delivery choice, not a requirement to adopt microservices, cloud hosting, or a particular framework.

## Workflow

1. **Clarify the outcome and channels.** Identify user journeys, client types, operators and administrative tools, business capabilities, existing systems, constraints, scale, latency, availability, privacy, compliance, accessibility, SEO, and delivery model. Confirm whether the task is architecture only or includes implementation.
2. **Inspect the current system.** Map clients, business logic, data stores, integrations, identity providers, and deployment units. Mark trust boundaries, data owners, and any existing API or event contracts. Preserve existing constraints and user work.
3. **Test whether headless helps.** Name the concrete benefit sought, such as multiple channels, independent release cadence, reusable domain capabilities, or a frontend technology change. Compare with a conventional server-rendered or modular application. If the benefits do not justify the API, security, operations, and coordination costs, recommend the simpler design.
4. **Choose the smallest suitable shape.** Prefer a cohesive backend or modular monolith behind a versioned API when that meets the needs. Add an API gateway for shared edge concerns; use a backend-for-frontend (BFF) when a client has distinct composition, security, or performance needs; use asynchronous events for durable cross-system workflows or fan-out. Split independently deployable services only for demonstrated ownership, scaling, reliability, or deployment needs.
5. **Define boundaries and contracts before implementation.** Identify capability owners and consumers. Specify resources or commands, schemas, validation, errors, pagination, filtering, idempotency, version and compatibility policy, authentication and authorization, rate limits, and deprecation. Use OpenAPI, GraphQL schema, AsyncAPI, or another repository-standard contract format where appropriate. Keep clients off internal databases and private service interfaces.
6. **Design runtime and failure behavior.** Cover timeouts, retries with limits and jitter, idempotency, circuit breaking where justified, partial failure, caching and invalidation, ordering and duplicate events, consistency, observability, scaling, and recovery. Avoid retry storms and unbounded synchronous dependency chains.
7. **Review security and data handling.** Authenticate every caller; authorize each operation and object against the user's tenant and role; minimize scopes and returned data; validate inputs; protect secrets; apply abuse controls; and record security-relevant events. Treat browser and mobile clients as public environments. Never embed private API keys or privileged service credentials in client code. Separate public client APIs from privileged server-to-server interfaces.
8. **Trace decisions and verify.** Connect architecture choices to requirements and quality attributes. Record important alternatives and tradeoffs. Validate contracts and critical flows using representative clients, failure cases, and security boundaries. State evidence, assumptions, unresolved risks, and what was not verified.

## Architecture deliverable

Produce a concise architecture description or update the existing one. Include:

- System context, client channels, operators, external systems, and trust boundaries.
- Component responsibilities, ownership, and deployment boundaries.
- A request/data-flow description, including authentication, authorization, and any asynchronous paths.
- Contract format and location, consumer/provider ownership, compatibility rules, and error semantics.
- Persistence and data ownership, consistency expectations, and any cache or event behavior.
- Reliability, performance, availability, observability, deployment, and recovery concerns relevant to the requirements.
- At least one viable alternative and the reason for the selected design.
- Assumptions, risks, open decisions, and focused validation steps.

For a code task, treat this architecture description as a guide to the actual implementation, not as a substitute for it. Follow the repository's software-development workflow and authorization boundaries.

## Pattern selection guide

| Need | Start with | Watch for |
|---|---|---|
| One or few clients; cohesive product | Modular backend with server-rendered UI or a small API | Do not create network boundaries without an operational reason |
| Several clients share stable capabilities | Shared domain API | Client-specific response needs can accumulate; protect compatibility |
| One client needs different data composition or release cadence | BFF for that client | Extra service, latency, duplicated logic, and support burden |
| Shared routing, TLS, quotas, or edge policy | API gateway | Keep domain behavior out of the gateway; avoid a single overloaded bottleneck |
| CMS or commerce functions need several presentation channels | Headless core plus client-facing APIs | Content modeling, preview, publishing, search, caching, and editor workflow remain product requirements |
| Long-running work, durable integration, or fan-out | Queue or event interface | Define ownership, schema evolution, idempotent consumers, ordering, and dead-letter recovery |

Use REST, GraphQL, RPC, or events according to the interaction and consumer needs; headless does not imply one protocol. Avoid treating each frontend as a separate system if its differences can be handled cleanly by a shared contract. Avoid turning every domain operation into a chatty client round trip.

## Headless pitfalls and self-checks

- A usable operator/admin workflow exists for managing the core capability, content, configuration, or data; headless does not mean admin-less.
- Client-side rendering, server-side rendering, or static generation is chosen deliberately for performance, accessibility, SEO, and preview requirements.
- API responses expose business concepts rather than framework-specific view models unless a BFF deliberately owns that adaptation.
- Public and privileged operations have separate trust boundaries; authorization is enforced by the backend, not only by the client.
- Each consumer can be tested against the contract without sharing backend internals.
- Cross-channel data consistency, publishing, personalization, localization, and cache invalidation have explicit owners when applicable.
- The operational cost of independently deployed clients and APIs is included in the decision.

## Related skills

- Use `identity-authorization-and-tenant-isolation` to define caller, resource, and tenant permissions across channels and background jobs.
- Use `workflow-and-state-machine-design` when a channel initiates durable handoffs or exposes long-running process state.
- Use `ai-application-engineering` when an assistant or model tool consumes application capabilities.

## References

Read [Headless architecture patterns and tradeoffs](references/headless-patterns.md) for concise definitions, decision notes, and primary-source links. Recheck versioned vendor documentation for framework or platform specifics before implementation.
