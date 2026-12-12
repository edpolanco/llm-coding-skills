# Storage model practices

Use this reference after the selection workflow identifies a candidate model. “NoSQL” is an umbrella, not one data model. Guarantees and limits vary by product, configuration, and version; verify current official documentation before relying on them.

## Contents

- Relational and embedded relational
- Document
- Key-value and in-memory
- Wide-column
- Graph
- Time-series
- Search and vector indexes
- Analytics stores
- Object, file, and block storage
- Event logs and streams
- Ledger
- Evaluation sources

## Relational databases

**Choose for:** structured entities, referential integrity, constraints, joins, flexible querying, and transactions over related records. Common for operational systems of record (OLTP).

**Use well:**

- Model primary and foreign keys, uniqueness, nullability, checks, and domain constraints in the database where they protect invariants.
- Normalize canonical transactional data to reduce update anomalies. Denormalize only for a measured query or reporting need, with an explicit update strategy.
- Group writes in transactions around business invariants; keep transactions short and understand isolation, locking, retries, and optimistic concurrency.
- Add indexes for demonstrated access paths; account for index write cost. Review query plans and avoid N+1 queries, unbounded reads, and accidental table scans.
- Manage schema changes through versioned migrations. Use expand/migrate/contract for changes that must coexist with old and new application versions.
- Store bounded flexible attributes as JSON only where useful; keep frequently filtered, constrained, or joined fields typed and queryable. Avoid using JSON to evade a stable model.
- Choose decimal types for exact currency; choose time-zone-aware representation and consistent UTC handling for instants; define collation and case-sensitivity expectations.

**Watch for:** overloading one database with large file payloads, long-running reports, uncontrolled connection pools, weak tenant filters, and relying on application checks when database constraints are needed.

## Embedded/local relational databases

**Choose for:** single-device, local-first, desktop/mobile, offline, test, or small embedded workloads. SQLite is a common example.

**Use well:** own the database file lifecycle; use transactions and migrations; use parameterized SQL; define encryption needs; test concurrent access and file-lock behavior; make backups consistent with writes; plan synchronization/conflict resolution explicitly if multiple devices or servers will modify the same logical data. Do not treat a local file as a multi-user network database without verified support.

## Document databases

**Choose for:** independently addressable aggregate records with nested or variable fields and predictable query patterns.

**Use well:**

- Define the document/aggregate boundary around data commonly read and updated together.
- Embed bounded child data when it benefits aggregate reads and shares lifecycle; reference independently owned, high-churn, or unbounded collections.
- Design indexes and partition/shard keys from actual query patterns; plan for every required lookup and sort.
- Make denormalized copies intentional. Identify the canonical value, propagation mechanism, acceptable staleness, and repair/rebuild path.
- Keep documents bounded; understand product-specific transaction scope, atomic update semantics, size limits, and consistency options.

**Watch for:** growing documents, expensive cross-document joins, unbounded arrays, hot partitions, hidden duplication, and an evolving schema with no versioning or validation plan.

## Key-value stores

**Choose for:** retrieving or updating a value by a known key, often at very high throughput or low latency.

**Use well:** design key namespace, cardinality, TTL, value size, atomic operations, and partition behavior up front. Include tenant or entity scope in keys without exposing secrets. Make retries idempotent. If using a distributed key-value database as the system of record, verify durability, consistency, backup, query/index, and transactional guarantees rather than assuming cache-like semantics.

**Watch for:** needing arbitrary queries, key collisions, hot keys, unbounded values, ambiguous TTL behavior, and accidental dependence on a cache for durable data.

## In-memory stores and caches

**Choose for:** recomputable reads, short-lived session/state, rate limiting, coordination primitives, or low-latency ephemeral data, if the store's durability matches the need.

**Use well:**

- Name the source of truth and decide whether a cache miss or total cache loss is safe.
- Set TTLs and an invalidation/update strategy. Document acceptable staleness.
- Prevent cache stampedes with request coalescing, jitter, or controlled refresh where needed.
- Bound memory, value size, key cardinality, and eviction behavior. Monitor hit rate, evictions, latency, and memory.
- Avoid caching sensitive data unless access, encryption, expiry, and deletion requirements are satisfied.

**Watch for:** stale authorization/business decisions, synchronized expiry spikes, unbounded growth, and treating eviction-prone cache state as durable truth.

## Wide-column / column-family stores

**Choose for:** distributed, high-ingest workloads with known access patterns and very large, sparse, or wide records.

**Use well:** design tables around the query; choose partition keys for both locality and even load; choose clustering/sort columns for required order and range access; cap partition size and query fan-out; plan TTL/retention and repair/compaction behavior; understand consistency and conditional-write support.

**Watch for:** hot partitions, large partitions, scans, unbounded tombstones, trying to recreate relational joins, and selecting partition keys only for uniqueness rather than traffic distribution.

## Graph databases

**Choose for:** relationship traversal is a primary operation—multi-hop paths, neighborhood analysis, recommendations, fraud rings, dependency mapping, or knowledge graphs.

**Use well:** define node and edge types, direction, properties, and identity; index selective traversal start points; keep traversals bounded by depth and result count; profile queries and control cycles; decide which facts belong as edge properties versus nodes; establish consistency and deletion rules for connected data.

**Watch for:** using a graph only because relationships exist (relational systems also represent relationships), broad unbounded traversal, unclear ownership, duplicated edge facts, and assuming graph query semantics or transactions are portable across products.

## Time-series databases

**Choose for:** timestamped events or measurements with high ingest, time-window queries, aggregations, and retention/downsampling needs.

**Use well:** standardize event time (typically UTC instants) separately from ingestion time; define precision, late/out-of-order data behavior, deduplication, retention, rollups, and backfill policy; keep tag/label cardinality bounded; partition or bucket according to time and query patterns; distinguish raw from aggregated values.

**Watch for:** unbounded labels, mixing event time and local wall time, querying without time bounds, retention surprises, and using a time-series engine for ordinary transactional entity updates.

## Search indexes

**Choose for:** tokenized full-text, relevance ranking, fuzzy matching, facets, autocomplete, or indexing across multiple source stores.

**Use well:** treat the index as derived unless the product explicitly guarantees the needed authoritative writes; define source-of-truth records, analyzer/tokenization, mapping, ranking, freshness, reindexing, and delete propagation; make indexing idempotent and observable; filter by authorization and tenant scope on every relevant query.

**Watch for:** expecting immediate consistency, letting search results authorize access without rechecking authoritative permissions, schema mapping drift, stale deleted content, and unbounded index growth.

## Vector search

**Choose for:** semantic or nearest-neighbor retrieval over embeddings, sometimes combined with structured filters and keyword search.

**Use well:** retain source record and content version identifiers; track embedding model/version, dimensions, chunking, and generation status; define update/delete and re-embedding workflows; test retrieval quality with representative evaluation queries; use metadata filters for tenant/access constraints; assess recall, latency, index size, and cost; consider hybrid keyword/vector ranking where appropriate.

**Watch for:** treating vector similarity as truth or authorization, missing stale vectors after source changes, changing embedding models without re-indexing, and creating a separate vector service when the existing database can satisfy requirements.

## Analytical warehouse, lake, and lakehouse

**Choose for:** large historical aggregation, BI, exploration, or batch/stream analytics that should not compete unpredictably with operational transactions.

**Use well:** define ingestion latency, data contracts, quality checks, schema evolution, lineage, retention, and access policy; distinguish raw, curated, and serving datasets; partition/cluster by common analytical filters; protect source systems with bounded extraction; document whether metrics are delayed or approximate.

**Watch for:** using analytical copies as live transactional truth without a consistency contract, uncontrolled duplicate data, undocumented transformations, and costly unbounded scans.

## Object, file, and block storage

These are persistence/storage systems, not interchangeable database models.

- **Object storage:** choose for durable files and large binary/unstructured objects. Keep application ownership, permissions, content type, size, checksum, lifecycle, and object key in a suitable metadata/system-of-record layer. Use opaque unguessable identifiers; authorize each access; use short-lived signed access only when appropriate; scan/validate uploads; define versioning, retention, deletion, and orphan cleanup. Do not assume object storage provides relational transactions or rich metadata queries.
- **Shared file storage:** choose when applications require mounted filesystem semantics, shared paths, or file locking. Define permissions, concurrent writes, backup, and platform compatibility. Avoid using a shared file system as an ad hoc database.
- **Block storage:** choose as a low-level volume for a server, VM, or database engine. The attached filesystem/database owns data layout and consistency; snapshots need application/database-aware coordination.

## Event logs and streaming platforms

**Choose for:** durable ordered event distribution, replay, and decoupling producers from multiple consumers. A stream is not automatically a general-purpose application database.

**Use well:** define event schema/versioning, partition key and ordering scope, retention/replay window, consumer offsets, idempotent processing, poison-message handling, and observability. Use an outbox/CDC or another reliable bridge when committing a business change must also emit an event. Consumers should tolerate duplicates and retries.

**Watch for:** assuming global ordering, indefinite retention, exactly-once business effects, or using a stream as a current-state query store without a deliberate projection/materialized view.

## Ledger stores

**Choose for:** a requirement for append-only, tamper-evident, cryptographically verifiable history or a trusted transaction log with independent verification needs.

**Use well:** define writers, verification process, retention, privacy/deletion constraints, query model, export, and independent audit access. Separate immutable history from mutable current state if both are required.

**Watch for:** adopting a ledger merely to call ordinary audit logs immutable, unclear legal retention/privacy interactions, and assuming cryptographic evidence replaces access control or backups.

## Evaluation sources

Check current official guidance for the chosen engine and hosting environment before relying on feature guarantees:

- [Microsoft: Understand data store models](https://learn.microsoft.com/azure/architecture/data-guide/technology-choices/understand-data-store-models)
- [Microsoft: Prepare to choose a data store](https://learn.microsoft.com/azure/architecture/guide/technology-choices/data-store-considerations)
- [Microsoft: OLTP and transaction selection](https://learn.microsoft.com/azure/architecture/data-guide/relational-data/online-transaction-processing)
- [AWS Well-Architected: Use a purpose-built data store](https://docs.aws.amazon.com/wellarchitected/latest/framework/perf_data_use_purpose_built_data_store.html)
- [AWS Decision Guide: Choosing a database](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html)
- [PostgreSQL JSON types](https://www.postgresql.org/docs/current/datatype-json.html)
- [PostgreSQL full-text search](https://www.postgresql.org/docs/current/textsearch.html)
