# Database Performance Tuning Evidence

Verified: 2026-12-21

## Verified Primary-Source Facts

- [PostgreSQL 19 Documentation — Chapter 14: Performance Tips](https://www.postgresql.org/docs/current/performance-tips.html) and [14.1: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) document how PostgreSQL builds query plans, how `EXPLAIN` and `EXPLAIN ANALYZE` report estimated vs actual costs and execution times, and the critical caveat that `EXPLAIN ANALYZE` actually executes the query (requiring a rolled-back transaction if testing data-modifying statements).
- [PostgreSQL 19 Documentation — Chapter 11: Indexes](https://www.postgresql.org/docs/current/indexes.html) documents PostgreSQL's index types (B-Tree, Hash, GiST, SP-GiST, GIN, BRIN), multicolumn index behavior, unique, expression, partial, and covering indexes, and planner cost considerations.
- [PostgreSQL 19 Documentation — 24.1: Routine Vacuuming](https://www.postgresql.org/docs/current/routine-vacuuming.html) documents vacuuming fundamentals: recovering disk space from dead tuples, updating planner statistics, maintaining the visibility map (required for index-only scans), and preventing transaction ID wraparound.
- [PgBouncer Documentation](https://www.pgbouncer.org/usage.html) documents PgBouncer as a lightweight connection pooler for PostgreSQL with session, transaction, and statement pooling modes.

## Engineering Recommendations and Interpretation Boundaries

- **Separating verified facts from recommendations:** PostgreSQL 19 and PgBouncer documentation define engine behavior, index types, `EXPLAIN ANALYZE` execution semantics, and vacuum mechanics. Operational guidelines—such as equality-before-range composite column ordering, preferring keyset pagination over deep `OFFSET`, avoiding open transactions across HTTP calls, auditing session features under PgBouncer transaction pooling, and deferring sharding until simpler levers are exhausted—are production engineering recommendations rather than hard engine rules.
- **Engine specificity:** While core relational principles (measuring plans, selectivity, N+1 elimination, keyset pagination, pooling) transfer across SQL engines, exact syntax (`CREATE INDEX CONCURRENTLY`, `INCLUDE`, autovacuum, `pg_stat_statements`, GIN/BRIN) is PostgreSQL-specific. Verify exact capabilities on MySQL, SQL Server, or SQLite when targeting other engines.
- **Version awareness:** PostgreSQL `current` documentation reflects PostgreSQL 19 as of December 2026; verify exact planner, index, and PgBouncer prepared-statement behaviors against the exact production engine version in use.
- **Job-market context (Dec 2026):** Explicit database query tuning/indexing/partitioning appeared in 6/15 Backend listings alongside PostgreSQL/SQL in 10/15 Backend and 8/15 Full-Stack listings, filling the operational performance gap between `relational-data-modeling` and `data-migration-design`.
