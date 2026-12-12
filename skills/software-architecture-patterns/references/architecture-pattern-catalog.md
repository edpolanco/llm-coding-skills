# Software Architecture Pattern Catalog

Use this catalog to generate plausible options, then compare them against the system's actual requirements. The terms “style,” “pattern,” and “architecture” are used differently across sources; the useful question is what boundaries and runtime behavior the choice creates.

## Application and system structures

| Pattern or style | Useful fit | Costs and risks to examine |
|---|---|---|
| **Layered / n-tier** | Conventional business applications with clear presentation, application, domain, and infrastructure responsibilities. Start with logical layers; use separate physical tiers only when deployment, security, or scaling needs justify them. | Layers can become pass-through ceremony, encourage one-way dependency violations, or make simple operations traverse too many abstractions. |
| **Modular monolith** | A cohesive product that benefits from one deployable unit while keeping capabilities separated into modules with explicit interfaces and data ownership. Often a strong starting point when domain and team boundaries are still evolving. | Modules can erode into a shared-code and shared-database tangle unless dependency rules are enforced. Independent module scaling and deployment are limited. |
| **Hexagonal / Ports and Adapters** | Core application rules should remain independent of databases, APIs, messaging, or UI technologies; infrastructure can be replaced or tested through adapters. | Interfaces around every dependency can add boilerplate. Keep ports meaningful and owned by the core capability. |
| **Clean / Onion architecture** | Dependency direction should point inward toward domain rules, with application and infrastructure details on the outside. Useful where domain logic must remain stable despite framework or storage changes. | These names have overlapping variants. Avoid layers that merely rename the same pass-through operation; match the structure to real change boundaries. |
| **Pipe and Filter** | Work can be expressed as a sequence of independent transformations, such as compilers, ETL, media processing, or message pipelines. | Error handling, ordering, backpressure, intermediate formats, and side effects need clear contracts. |
| **Client-server** | Multiple clients use shared server-side capabilities and data through explicit contracts. | Central service availability, network latency, API compatibility, and trust boundaries become important. For multi-channel product API decisions, also read `headless-architecture`. |

## Distributed system patterns

| Pattern or style | Useful fit | Costs and risks to examine |
|---|---|---|
| **Service-based architecture** | A small number of coarse-grained services align to stable business or operational boundaries, with more deployment separation than a monolith but less fragmentation than fine-grained microservices. | Shared data and unclear ownership can reduce autonomy; service boundaries still add network and operational failure modes. |
| **Microservices** | Capabilities need independent deployment, scaling, failure isolation, or ownership by teams that can operate services independently. | Distributed transactions, network failure, contract evolution, observability, security, platform tooling, on-call load, and data duplication. Do not use as a default starting point. |
| **Event-driven architecture** | Producers and consumers should be decoupled in time, workflows are asynchronous, or many consumers react to domain events. | Eventual consistency, duplicate delivery, ordering, schema evolution, replay, dead-letter handling, and harder end-to-end tracing. Begin with the business event and required delivery guarantees. |
| **Serverless / managed functions** | Work is event-triggered or bursty, managed scaling reduces operational burden, and platform limits fit the workload. | Cold starts, execution limits, provider coupling, local testing, observability, cost surprises, and state management. “Serverless” still requires architecture and operations. |
| **SOA** | Enterprise integration requires coarse-grained reusable services across multiple applications and governance is available to manage shared contracts and policies. | Central governance or shared middleware can become a bottleneck; distinguish useful service boundaries from centralized coordination that blocks delivery. |

## Data and consistency patterns

| Pattern | Useful fit | Costs and risks to examine |
|---|---|---|
| **CQRS** | Read and write needs differ enough to justify distinct models, such as a complex query view alongside invariant-protecting commands. It can be scoped to one capability. | More models, synchronization, and eventual consistency. It is not required for DDD, microservices, or every CRUD application. |
| **Event Sourcing** | The event history itself is a durable source of truth, and auditability, temporal reconstruction, or event-driven projections justify storing changes as events. | Event schema evolution, replay, snapshots, projections, privacy erasure, debugging, and operational expertise. Avoid adopting only to create an audit log. |
| **Saga / Process Manager** | A long-running business transaction spans multiple services and must coordinate local transactions with compensating actions or explicit state. | Compensation is not true rollback; workflows can fail midstream and need durable state, idempotency, observability, and recovery. |
| **Transactional Outbox** | A service must reliably publish a message corresponding to a database update without a distributed transaction. | Adds an outbox table, relay, cleanup, duplicate handling, and monitoring. Usually paired with idempotent consumers. |
| **Database per service** | Independently owned services need autonomy over schema and persistence, and data access is mediated through owned contracts or events. | Cross-service queries and transactions become harder; data duplication and read projections need explicit ownership. |

## Cross-cutting deployment and resilience patterns

| Pattern | Useful fit | Costs and risks to examine |
|---|---|---|
| **API Gateway** | A system needs a controlled external entry point for routing, authentication integration, quotas, or edge policy. | Avoid putting domain logic in the gateway or creating a single overloaded dependency. For detailed gateway/BFF choice, use `headless-architecture`. |
| **Backend for Frontend (BFF)** | A particular client has distinct composition, security, latency, or release needs and a tailored backend boundary is justified. | Extra service, duplicated composition logic, and another deployment to operate. Use only when client-specific needs are real. |
| **Circuit Breaker / Bulkhead / Retry** | Dependencies fail intermittently or one workload could exhaust shared resources; isolate failures and recover deliberately. | These are resilience tactics, not architecture styles. Retries need bounded attempts, backoff, jitter, timeouts, and idempotency to avoid amplification. |
| **Strangler Fig** | An existing system needs incremental replacement while continuing to serve users. | Routing, data ownership, compatibility, and temporary dual operation need explicit plans. Avoid indefinite coexistence without a retirement path. |

## Decision prompts

For each candidate, answer:

1. Which stated quality attribute or business constraint does it improve?
2. What new failure modes, operational duties, or coordination costs does it introduce?
3. Which boundaries become explicit: module, process, data, deployment, or team?
4. Can the same need be met with a simpler structure or platform capability?
5. How can the choice be validated and, if necessary, reversed or evolved?

## References

- [Microsoft Azure Architecture Center: architecture styles](https://learn.microsoft.com/azure/architecture/guide/architecture-styles/)
- [Microsoft Azure Architecture Center: microservices design patterns](https://learn.microsoft.com/azure/architecture/microservices/design/patterns)
- [Microsoft Azure Architecture Center: microservices architecture style](https://learn.microsoft.com/azure/architecture/guide/architecture-styles/microservices)
- [Microsoft Azure Architecture Center: CQRS](https://learn.microsoft.com/azure/architecture/patterns/cqrs)
- [Microsoft Azure Architecture Center: Event Sourcing](https://learn.microsoft.com/azure/architecture/patterns/event-sourcing)
- [Microsoft .NET microservices architecture: application and domain patterns](https://learn.microsoft.com/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/)
