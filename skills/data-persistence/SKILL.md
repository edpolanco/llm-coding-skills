---
name: data-persistence
description: Select, design, and implement application persistence. Use when choosing a database or storage model, reviewing data architecture, deciding between relational and NoSQL stores, adding files, search, caching, analytics, or event storage, or designing a hybrid persistence solution. Includes a workload-fit scoring rubric, model-specific practices, and cross-store consistency guidance.
---

# Data Persistence

Choose storage from the data's access patterns, integrity needs, lifecycle, and operating constraints. Evaluate each workload separately, prefer the smallest design that meets its requirements, and add another store only when it has a distinct, documented job.

## Workflow

1. **Inspect the application and constraints.** Read existing architecture, data models, deployment limits, security requirements, team expertise, and provider commitments. Do not assume a greenfield system or replace an established store without evidence.
2. **Inventory data domains.** For each domain, record its owner, authoritative source, sensitivity/tenant scope, shape, approximate size and growth, write/read patterns, queries, consistency needs, retention, recovery objectives, and lifecycle. Separate operational, derived, ephemeral, binary/file, and analytical data.
3. **Write hard requirements first.** Examples: atomic updates across related records; referential integrity; offline operation; a required query or traversal; low-latency global reads; append-only audit; immutable retention; very high ingest; or storing large binary content. Reject any candidate that cannot satisfy a hard requirement with supported guarantees. Verify transaction scope, consistency, durability, limits, and recovery behavior in the selected product's current documentation.
4. **Shortlist storage models per workload.** Use the matrix below and `references/storage-models.md`. Compare models before comparing vendors. A product can support multiple models; select the model and capabilities the workload needs rather than adopting a product label.
5. **Score viable candidates.** Rate each candidate 0–4 against the weighted rubric below. Use stated requirements and evidence, not familiarity or trend. Treat the result as a comparison aid, not a substitute for hard constraints or judgment. Record assumptions and uncertainty.
6. **Test the simplest viable design.** Prefer one authoritative operational store when it meets the requirements. Consider a hybrid only where workloads have materially different needs or one store misses a requirement at acceptable cost and complexity. A cache, search index, vector index, replica, warehouse, and object store are often supporting or derived stores—not extra sources of truth.
7. **Define ownership and consistency.** For every store, identify the authoritative owner, what data is copied, how copies update, acceptable lag, replay/rebuild method, deletion behavior, outage behavior, and reconciliation. Use an outbox/CDC or equivalent reliable mechanism when a committed change must drive asynchronous work.
8. **Design operations and security.** Define schema/index migrations, backup and restore, retention and deletion, encryption, access control, tenant isolation, observability, capacity limits, cost, and failure recovery before implementation is considered complete.
9. **Record and revisit the decision.** Use the template below. Reassess when data shape, workload, scale, compliance, team capability, or service limits materially change.

## Candidate-fit rubric

Apply this rubric to each viable candidate for each data workload. Rate 0 (poor or unknown), 1 (weak), 2 (adequate with trade-offs), 3 (strong), or 4 (excellent). Unknowns are not a 4: note how they will be verified.

| Criterion | Weight | Ask |
|---|---:|---|
| Integrity and transaction fit | 25% | Can it enforce invariants and provide the required atomicity/consistency boundary? |
| Query and access-pattern fit | 20% | Does it support the actual reads, writes, joins, filters, traversals, and sort/order needs directly? |
| Data-model fit | 15% | Does its native model match the shape and rate of schema change without harmful duplication or awkward mapping? |
| Performance and scale fit | 15% | Can it meet measured or justified latency, throughput, concurrency, growth, and regional needs? |
| Lifecycle and recovery fit | 10% | Can it meet retention, deletion, backup, restore, durability, and recovery objectives? |
| Operational, security, and cost fit | 15% | Can the team operate it securely and affordably, including monitoring, upgrades, skills, and vendor/hosting limits? |

Calculate `sum(weight × rating) / 4` for a 0–100 candidate score. Rank candidates only after applying hard-requirement gates. A high score cannot compensate for a failed mandatory requirement. If candidates are close, prefer the simpler store the team can operate and validate with a workload-shaped prototype. Do not assign false precision: explain the decisive trade-off and low-confidence ratings.

## Workload-to-model shortlist

| Workload need | Start by evaluating |
|---|---|
| Business entities, constraints, relationships, multi-record transactions | Relational database |
| Aggregate-shaped records with flexible or nested fields and known access paths | Document database; also test relational JSON support where appropriate |
| Exact lookup by a known key at high request volume | Key-value store |
| Repeated, recomputable reads or short-lived state needing very low latency | Cache/in-memory store |
| Large distributed writes and predictable query patterns over sparse/wide rows | Wide-column store |
| Deep traversal of highly connected relationships | Graph database |
| Timestamped measurements, windows, rollups, and time-based retention | Time-series database |
| Relevance-ranked text, fuzzy matching, facets, or broad content discovery | Search index |
| Similarity search over embeddings | Vector-capable database or vector/search service |
| Historical aggregation and business intelligence at large scale | Warehouse or data lake/lakehouse |
| Images, documents, media, backups, or large binary objects | Object storage; shared file storage only when filesystem semantics are needed |
| Durable event distribution/replay between producers and consumers | Event log/stream platform, with explicit retention and replay semantics |
| Local, embedded, offline-first or single-device persistence | Embedded database such as SQLite, after checking concurrency and sync needs |
| Tamper-evident, verifiable append-only transaction history | Ledger capability when the requirement is real and explicit |

## Hybrid decision gate

For every proposed additional store, answer all of these before adopting it:

- Which named workload or hard requirement does it serve?
- Why can the existing store not meet that need within the required performance, reliability, security, and cost limits?
- Is it authoritative, or is it a derived copy/cache/index? Which component owns writes?
- How are writes propagated, how stale may the copy be, and what happens on duplicate, delayed, failed, or out-of-order delivery?
- How are deletes, privacy requests, tenant boundaries, rebuilds, failover, backup, and restore handled?
- What new cost, operational burden, monitoring, skills, and failure modes does it introduce?
- What evidence will trigger keeping, replacing, or removing it?

Use more than one persistence model when independently justified—for example relational records plus object storage for files, or a transactional store plus a rebuildable search index. Do not add a database merely for hypothetical scale, fashion, or a vague “NoSQL” requirement. Prefer a multimodel capability already operated by the team when it satisfies the need without creating a worse fit. See `references/hybrid-and-cross-cutting.md`.

## Model-specific implementation guidance

Read `references/storage-models.md` for the selected model before designing its schema, queries, consistency, or operational behavior. Apply only relevant sections; do not mechanically add every store type to an application.

At minimum:

- **Relational:** model keys and constraints explicitly; define transaction boundaries around business invariants; use migrations, appropriate indexes, parameterized queries, and concurrency controls; inspect query plans and avoid storing large files as ordinary row payloads.
- **Document:** design around aggregates and query paths; embed data read/changed together and reference independently owned or high-churn entities; treat denormalization as a consistency obligation; verify indexing and transaction scope.
- **Key-value:** design stable, namespaced keys and access patterns first; specify atomic operations, TTL semantics, hot-key behavior, and idempotency; avoid assuming arbitrary querying or relational constraints.
- **Cache:** keep a durable source of truth; set expiry and invalidation behavior; make cache loss safe; account for stale reads, stampedes, and sensitive data.
- **Wide-column:** model from queries and partition keys; distribute load; guard against hot partitions and oversized partitions; avoid relying on joins or ad hoc access patterns the model does not support efficiently.
- **Graph:** define node/edge meaning and traversal boundaries; index entry points; bound depth and result size; use it when relationship traversal is a core query, not just because entities relate.
- **Time-series:** standardize timestamps and time zones; define retention, downsampling, late-arrival behavior, tag/label cardinality, and rollups.
- **Search/vector:** treat indexes as derived unless explicitly designed otherwise; define indexing freshness, delete propagation, rebuilds, relevance/quality evaluation, and authorization filters.
- **Object/file:** store bytes in durable object/file storage and application metadata/ownership in the appropriate system of record; secure upload/download paths and define lifecycle, scanning, and orphan cleanup.
- **Analytics:** keep analytical workloads from unpredictably degrading transactional paths; define ingestion freshness, data quality, lineage, retention, and access controls.

## Decision record

Capture a concise decision in the project architecture record:

```text
Data domain/workload:
Authoritative owner:
Hard requirements and evidence:
Candidate models and scores:
Chosen model/service and decisive reason:
Schema/query/transaction boundaries:
Hybrid stores and their role (if any):
Consistency, lag, failure, replay, and deletion behavior:
Security, tenancy, retention, backup/restore:
Cost and operational owner:
Assumptions, risks, validation plan, and revisit trigger:
```

## Related skills

- Use `domain-modeling-and-business-rules` to determine invariants and authoritative ownership before selecting storage constraints.
- Use `workflow-and-state-machine-design` when persisted state, scheduled deadlines, or durable side effects need explicit semantics.
- Use `identity-authorization-and-tenant-isolation` for tenant scope and storage enforcement. Use `ai-application-engineering` for model-facing retrieval and evaluation, including scoped use of vector and search indexes.

## Common failure checks

- Do not equate SQL/NoSQL with consistency guarantees; verify the exact engine, configuration, and transaction scope.
- Do not choose by raw data shape alone; use access patterns, invariants, and lifecycle.
- Do not assume an index, cache, replica, or warehouse is current or authoritative.
- Do not split data across stores without a clear owner and failure/reconciliation plan.
- Do not store sensitive files under guessable public paths or trust client-provided metadata; enforce authorization at access time.
- Do not assume backups are usable until restore has been exercised against recovery objectives.
- If workload estimates are uncertain, label them, design a representative benchmark, and avoid irreversible optimization before evidence exists.
