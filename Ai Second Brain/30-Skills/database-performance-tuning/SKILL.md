---
name: database-performance-tuning
description: Diagnose and tune relational database performance—especially PostgreSQL—using EXPLAIN (ANALYZE, BUFFERS), index design (B-tree, composite column order, partial, GIN, covering), connection pooling (PgBouncer transaction-pooling caveats), keyset vs offset pagination, N+1 and ORM query fixes, vacuum/bloat hygiene, and partitioning thresholds. Use when optimizing queries or scaling relational workloads; use relational-data-modeling for schema design and data-migration-design for safe schema changes.
---

# Database Performance Tuning

## Outcome

Identify measured relational database bottlenecks from real query plans and runtime telemetry, and apply low-risk, verified query, indexing, pooling, pagination, and maintenance improvements without causing lock outages, write amplification, or subtle pooling bugs.

## Required Inputs

- database engine and exact major version (e.g., PostgreSQL 16–19, MySQL 8.x), hosting topology, and hardware/IOPS limits
- concrete slow queries, latency/throughput SLOs, and representative parameter distributions (with PII scrubbed)
- table row counts, write-to-read ratio, existing indexes, and current `EXPLAIN (ANALYZE, BUFFERS)` or slow-query telemetry (`pg_stat_statements`)
- application data-access layer (raw SQL, query builder, ORM) and connection-pooling architecture (app pool + PgBouncer/proxy)
- maintenance windows, lock-timeout rules, and migration constraints from [Data Migration Design](../data-migration-design/Data%20Migration%20Design.md)

## Safety and Permission Constraints

- Never run `EXPLAIN ANALYZE` on `INSERT`, `UPDATE`, or `DELETE` statements against real data without wrapping them in an explicit rolled-back transaction (`BEGIN; EXPLAIN (ANALYZE, BUFFERS) ...; ROLLBACK;`)—`EXPLAIN ANALYZE` actually executes the statement! Even read-only `EXPLAIN ANALYZE` on an unindexed multi-million-row table can saturate production CPU/IO; test on a production-sized staging clone or read replica first.
- Creating indexes (`CREATE INDEX CONCURRENTLY`), dropping unused indexes, altering autovacuum/server parameters, changing connection-pool modes, or introducing table partitioning on production databases are R3 actions requiring explicit authorization, lock-timeout guards (`lock_timeout`, `statement_timeout`), and rollback steps.
- Never tune blindly from intuition or synthetic 100-row dev datasets. Require realistic row volumes and planner statistics (`ANALYZE`) before adding indexes or rewriting queries.
- Do not sacrifice data integrity (removing `NOT NULL`, `UNIQUE`, or foreign-key constraints) for speculative speed without a documented ADR and reconciliation plan aligned with [Relational Data Modeling](../relational-data-modeling/Relational%20Data%20Modeling.md).

## Workflow

1. **Measure before changing anything:** Identify the top queries by total execution time, p95/p99 latency, buffer reads, and call frequency (e.g., `pg_stat_statements` and slow-query logs). Capture baseline `EXPLAIN (ANALYZE, BUFFERS)` plans on representative data volumes and verify table statistics are fresh.
2. **Read query plans systematically:** Inspect estimated vs actual row counts (large mismatches signal stale stats, correlated columns needing extended statistics, or non-sargable predicates like `LOWER(col) = ...` without an expression index). Check scan types (`Seq Scan` vs `Index Scan` vs `Index Only Scan` vs `Bitmap Heap Scan`), `Heap Fetches`, `Buffers: shared hit/read`, disk sorts/spills, and join order.
3. **Design indexes deliberately and avoid over-indexing:**
   - **B-tree (default):** Use for equality, range, and sort predicates. Order composite index columns by equality predicates first, then sort/range columns (left-prefix rule).
   - **Partial indexes:** Index only the active subset (e.g., `WHERE status = 'pending'` or `WHERE deleted_at IS NULL`) to shrink index size and write cost.
   - **Covering indexes (`INCLUDE`):** Enable index-only scans for hot read queries when visibility maps are healthy.
   - **GIN / GiST / BRIN:** Use GIN for JSONB/array/full-text containment, GiST for geometric/range/exclusion predicates, and BRIN for very large append-only time-series tables with physical correlation.
   - **Prune unused/redundant indexes:** Every extra index slows `INSERT`/`UPDATE`/`DELETE`, increases WAL volume, and can defeat HOT (Heap-Only Tuple) updates.
4. **Fix application and ORM anti-patterns:** Eliminate N+1 query loops with explicit joins, batching (`ANY($1)` / `IN`), or DataLoader patterns. Select only required columns instead of `SELECT *`, keep transactions short (never hold open DB transactions across external HTTP calls), and replace deep `OFFSET` pagination with keyset (cursor) pagination on an indexed tie-breaker column (e.g., `(created_at, id)`).
5. **Size connection pooling correctly:** Bound per-instance application pools and use a server-side pooler (such as PgBouncer) when connection counts scale across many app instances or serverless workers. When using PgBouncer **transaction pooling**, audit for incompatible session-scoped features: session-level prepared statements (unless supported/configured in protocol mode), `LISTEN/NOTIFY`, advisory session locks, `SET` session variables, and temp tables.
6. **Monitor vacuum, bloat, and visibility maps:** Ensure autovacuum keeps up with high-churn tables so dead tuples do not cause table/index bloat, slow index-only scans, or transaction-ID wraparound risk. Tune per-table autovacuum scale factors for very large high-update tables rather than disabling autovacuum.
7. **Evaluate partitioning and sharding only at clear thresholds:** Consider declarative table partitioning when single tables grow large enough to hurt maintenance (vacuum, index rebuilds, bulk retention drops via `DROP TABLE` on old partitions) or working-set cache locality. Avoid premature sharding until vertical scaling, indexing, caching, read replicas, and partitioning are exhausted.
8. **Roll out safely and verify after change:** Build production indexes with `CREATE INDEX CONCURRENTLY` (noting it cannot run inside a transaction block and leaves an `INVALID` index if interrupted—verify validity afterward). Compare post-change `EXPLAIN (ANALYZE, BUFFERS)`, p95/p99 latency, and write throughput against the baseline.

## Stopping Conditions

- Stop if no realistic baseline telemetry or `EXPLAIN (ANALYZE, BUFFERS)` output exists for the claimed bottleneck.
- Stop before running `EXPLAIN ANALYZE` on mutating SQL without an explicit rolled-back transaction, or before applying any R3 production index/config/pooling change without authorization and lock-timeout guards.
- Stop if a proposed optimization requires dropping core relational integrity constraints without an approved ADR.

## Required Outputs and Evidence

- Baseline vs post-change query telemetry (`EXPLAIN (ANALYZE, BUFFERS)` excerpts, p95/p99 latency, buffer reads)
- Index proposal table (definition, target queries, selectivity, write-cost impact, and concurrent rollout/rollback SQL)
- Application/ORM fix list (N+1 removals, keyset pagination changes, transaction-scope reductions)
- Connection-pooling and autovacuum/partitioning assessment with PgBouncer transaction-mode compatibility checks

## References

- [Database Performance Tuning Evidence](references/database-performance-tuning-evidence.md)
- [Relational Data Modeling](../relational-data-modeling/Relational%20Data%20Modeling.md)
- [Data Migration Design](../data-migration-design/Data%20Migration%20Design.md)
- [Observability and SLO Design](../observability-slo-design/Observability%20and%20SLO%20Design.md)
