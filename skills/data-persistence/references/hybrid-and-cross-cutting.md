# Hybrid persistence and cross-cutting design

Load this reference whenever a design proposes multiple stores or stores files, indexes, caches, events, or analytics separately from transactional data.

## Contents

- Hybrid justification
- Authority and consistency
- Reliable propagation
- Files and object storage
- Cache and index operations
- Security and tenancy
- Migrations, recovery, and operations
- Example workload map

## Justify every store

For each store, document one distinct workload or constraint, why the authoritative store cannot reasonably satisfy it, and which service owns writes. A reasonable hybrid may separate different data lifecycles: transactional records in a relational system, large objects in object storage, and a rebuildable index for discovery. Do not create a second copy without defining its purpose and freshness.

A second store increases failure modes, cost, credentials, backup/restore procedures, monitoring, security review, deployment dependencies, local development needs, and expertise requirements. Include those costs in the decision, not only request latency or storage price.

## Authority, consistency, and distributed updates

- Identify one authoritative owner for each business fact. Avoid dual writes from multiple services to the same fact unless a conflict-resolution protocol is explicit.
- State whether each projection is strongly consistent, bounded-stale, eventually consistent, or best-effort. Map that choice to user-visible behavior.
- Never imply a transaction spans independent databases or object storage unless the exact platform guarantees it.
- Use idempotent handlers and stable event/operation identifiers. Expect retries and duplicates; handle ordering only within the guarantees of the transport.
- For a database commit plus message/index work, use a transactional outbox, change data capture (CDC), or equivalent mechanism to close the dual-write gap. Define delivery, retry, poison-event, replay, and idempotency behavior.
- For multi-step business workflows spanning stores or services, use explicit state transitions and compensating actions (a saga/process manager) where rollback is impossible. Surface pending/failed states instead of pretending all writes were atomic.
- Provide reconciliation jobs or comparisons for important derived copies. Give every copy a full rebuild path and a way to detect missed updates.
- Propagate deletes and access revocation to caches, search/vector indexes, object versions, backups/archives as required by retention and privacy rules.

## Files and object storage pattern

Keep file bytes in object storage or a filesystem chosen for required access semantics. Persist a metadata record with an opaque object key, owner/tenant, content type, byte size, checksum, creation time, lifecycle/deletion state, and authorization relationship. Do not expose raw storage paths as authorization. Enforce access through a trusted service or appropriately scoped, expiring URL.

For upload workflows, define temporary/quarantine state, size/type validation, malware/content scanning where required, finalization, and cleanup of abandoned uploads. For deletion, coordinate metadata and object removal with retry/reconciliation; define retention/versioning behavior. For downloads, authorize at request time, avoid trusting client-supplied paths or MIME types, and log access where required.

Store searchable text or extracted metadata in a search index only as a derived projection. Record source versions and ensure updates/deletes trigger re-indexing. Keep the source file retrievable even if the search service is unavailable.

## Cache and index operations

Treat caches and indexes as replaceable unless there is an explicit durability contract. Define:

- source of truth, cache/index key and schema version;
- update path, acceptable staleness, invalidation/TTL, and delete propagation;
- behavior when cache/index is unavailable or stale;
- backfill/rebuild and catch-up process;
- metrics for lag, failures, hit rate, stale reads, rebuild progress, and storage growth.

Use cache-aside or another explicit pattern; avoid implicit magic caching of authorization-sensitive or rapidly changing facts. Recheck access against authoritative policy where needed. For search/vector results, resolve identifiers to authoritative records and enforce current tenant/access rules before returning content.

## Security and tenancy

Classify sensitive data and apply least privilege independently to every store and replication path. Separate tenant boundaries in keys, partitioning, indexes, encryption, and authorization as required; never rely only on a client-provided tenant identifier. Ensure logs, caches, event payloads, analytics extracts, object URLs, and backups do not bypass the same data policy. Define data minimization, deletion, retention, key rotation, and access auditing across the full storage topology.

## Schema evolution, backup, and operations

- Version schemas and events. Make migrations compatible with the rolling deployment strategy; test upgrade and rollback/roll-forward paths.
- Back up every authoritative store and configuration needed for recovery. Derived stores can often be rebuilt, but document source availability, replay window, and rebuild time.
- Define RPO/RTO per data domain and test restore/failover. A successful backup job alone does not prove recoverability.
- Monitor connections, latency, errors, saturation, replication/index lag, disk/memory, partition skew, retention/deletion, and costs.
- Define circuit breakers/timeouts and degraded behavior for noncritical stores. A search outage should not necessarily stop a transactional workflow; an authorization store outage may need fail-closed behavior.
- Revisit the topology when measured workload changes. Remove a store when its separate role no longer justifies its complexity.

## Example: shift scheduling and workflow platform

A reasonable starting map, subject to workload validation:

| Data/workload | Likely model | Reason and boundary |
|---|---|---|
| Organizations, staff, locations, qualifications, shifts, assignments, approvals, task/workflow state | Relational operational database | Relationships, constraints, auditability, and atomic schedule/workflow transitions are central. Keep one authoritative owner per domain. |
| Staff photos, policy documents, task attachments | Object storage plus relational metadata | Large binary payloads have a different lifecycle; relational rows retain ownership, tenant, authorization, and object identity. |
| Fast, repeated schedule lookups or short-lived sessions | Optional cache | Add only after measuring; reads must remain correct on misses or eviction, with a staleness policy. |
| Search across staff, shifts, notes, and documents | Optional search index | Add if database queries cannot meet relevance/fuzzy discovery needs; index must honor tenant and access filters. |
| Operational metrics and workforce trend reporting | Later analytical store | Separate large historical aggregation from live scheduling transactions when scale or reporting needs justify it. |
| Notifications and cross-service workflow events | Message/stream platform with outbox or CDC | Durable asynchronous delivery; handlers must be idempotent and event schema versioned. |

Do not add cache, search, analytics, or streaming infrastructure before a concrete requirement exists. Revisit after query patterns, scale, integrations, and compliance needs are known.

## Sources

- [Microsoft: Polyglot persistence and architecture strategies](https://learn.microsoft.com/azure/well-architected/reliability/simplify)
- [Microsoft: Transactional outbox pattern](https://learn.microsoft.com/azure/architecture/databases/guide/transactional-out-box-cosmos)
- [Microsoft: Index file content and metadata using object storage and search](https://learn.microsoft.com/azure/architecture/ai-ml/architecture/search-blob-metadata)
- [Microsoft: Cache optimization guidance](https://learn.microsoft.com/azure/well-architected/scalability/optimize-cache)
- [AWS Well-Architected: Purpose-built data stores](https://docs.aws.amazon.com/wellarchitected/latest/framework/perf_data_use_purpose_built_data_store.html)
