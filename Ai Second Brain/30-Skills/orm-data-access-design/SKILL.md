---
name: orm-data-access-design
description: Design backend data-access layers choosing ORM, typed query builder, or raw SQL: safe migrations, N+1 prevention, explicit transactions, runtime pooling, and domain decoupling.
---

# ORM and Data-Access Layer Design

## Outcome

Select and structure a maintainable, type-safe database access layer (ORM, typed SQL query builder, or raw SQL) that keeps schema migrations deterministic, avoids N+1 and over-fetching pitfalls, enforces explicit transaction boundaries, sizes connection pools for the target runtime, and decouples domain logic from persistence models.

## Required Inputs

- database engine, version, and relational schema design from [Relational Data Modeling](../relational-data-modeling/Relational%20Data%20Modeling.md)
- backend language/runtime (Node.js/TypeScript, Go, Python, etc.) and hosting topology (long-lived servers vs. serverless/edge functions)
- query complexity profile (CRUD-heavy vs. reporting/analytics, complex joins, CTEs, PostgreSQL-specific features)
- team SQL fluency, type-safety expectations, and performance SLOs from [Database Performance Tuning](../database-performance-tuning/Database%20Performance%20Tuning.md)
- deployment and zero-downtime migration constraints from [Data Migration Design](../data-migration-design/Data%20Migration%20Design.md)

## Safety and Permission Constraints

- **Never run schema auto-sync or push commands in production** (e.g., `synchronize: true` in TypeORM, `drizzle-kit push`, or `prisma db push` against staging/production databases)—auto-sync can silently drop columns/tables or acquire table-wide locks. Production schema changes must flow through versioned, reviewed SQL migration files per [Data Migration Design](../data-migration-design/Data%20Migration%20Design.md).
- Always use parameterized queries or bound ORM placeholders; never interpolate untrusted user input into raw SQL fragments (`$queryRawUnsafe`, unescaped `sql.raw`, or string concatenation).
- Running migrations against production data, altering connection-pool topologies, or changing default transaction isolation levels are R3 actions requiring explicit authorization, backups, and rollback plans; adding a new ORM/driver package is an R2 action requiring supply-chain review.
- Never return raw ORM model instances directly as public API responses—explicitly map to response DTOs/schemas so internal fields (password hashes, internal flags, tenant metadata) cannot leak when columns are added.

## Workflow

1. **Choose the right abstraction level (and allow an escape hatch):**
   - **Full ORM (e.g., Prisma ORM, TypeORM, SQLAlchemy ORM):** Best when rapid CRUD productivity, declarative schema management, and relation modeling dominate—provided you inspect generated SQL for hot paths.
   - **SQL-first typed ORM / query builder (e.g., Drizzle ORM, Kysely):** Best when you want TypeScript type safety close to actual SQL with predictable query plans, explicit joins, and minimal runtime overhead.
   - **Raw parameterized SQL / codegen (e.g., `sqlc`, `pgx`, `pg`):** Best for latency-critical services, complex analytical queries, or teams deeply fluent in SQL.
   - Always keep a clean raw-SQL escape hatch for complex queries, window functions, CTEs, and bulk operations instead of contorting ORM syntax.
2. **Establish a single schema source of truth and versioned migrations:** Pick either codebase-first (declarative schema file generating timestamped SQL migrations, such as Prisma Migrate or Drizzle Kit `generate`/`migrate`) or database-first (SQL migration tool as source of truth, introspecting types into code). Commit generated SQL migrations to Git, review every migration for lock impact before merging, and apply migrations via CI/CD release steps—never on application boot across concurrent replicas.
3. **Prevent N+1 queries and over-fetching by default:** Enable query logging or query-count assertions in integration tests to catch N+1 loops early. Fetch required relations intentionally via SQL joins, batched `IN`/`ANY` loaders, or explicit eager loading—avoid implicit lazy-loading proxies. Select only needed columns rather than pulling wide rows or large JSON/text blobs on list endpoints.
4. **Define explicit transaction boundaries and isolation levels:** Wrap multi-step invariant-preserving writes in explicit transactions (`db.transaction(...)`) owned by the application service/use-case layer, not hidden inside individual repository methods. Keep transactions short—never perform external HTTP calls, email sends, or file uploads inside an open DB transaction. Choose the right isolation level (default `Read Committed` vs. `Repeatable Read`/`Serializable` or `SELECT ... FOR UPDATE`) when preventing lost updates or double-spends, and handle serialization retries explicitly.
5. **Match connection pooling to the runtime:** For long-lived servers, configure bounded per-process pools sized to total database connection limits. For serverless or edge runtimes, use a server-side connection pooler (PgBouncer, RDS Proxy, Neon/Supabase/Prisma managed pooling) or HTTP/WebSocket serverless drivers so bursty cold starts do not exhaust database connections, and audit ORM features against transaction-pooling constraints (e.g., prepared statements).
6. **Decouple domain logic from ORM models:** Keep business rules, authorization checks, and API response mapping separate from ORM entity classes or generated schema types. Put persistence behind focused data-access modules or repository functions that accept explicit domain inputs and return explicit projections, so changing a table layout or swapping a query to raw SQL does not ripple across the codebase.
7. **Verify generated SQL and failure modes:** Inspect actual SQL and `EXPLAIN (ANALYZE, BUFFERS)` plans for every high-traffic or multi-join ORM query against realistic row counts, and test transaction rollback paths, unique-constraint conflict handling, and migration apply/rollback behavior in an isolated database.

## Stopping Conditions

- Stop if production environments rely on schema auto-sync/`push` or run migrations concurrently during app startup without advisory locking.
- Stop if raw SQL string interpolation is used with untrusted inputs instead of parameterized bindings.
- Stop before applying R3 production migrations or pooler changes without explicit authorization and backup/rollback verification.

## Required Outputs and Evidence

- Data-access ADR (choice of ORM vs. typed query builder vs. raw SQL, plus raw-SQL escape-hatch policy)
- Migration workflow specification (single source of truth, versioned SQL migration review checklist, non-boot execution step)
- Transaction and pooling design (explicit service-layer transaction boundaries, isolation-level exceptions, serverless vs. server pooling config)
- Query verification evidence (generated SQL / `EXPLAIN` checks for hot paths, N+1 test assertions, DTO mapping boundary)

## References

- [ORM and Data-Access Layer Design Evidence](references/orm-data-access-design-evidence.md)
- [Relational Data Modeling](../relational-data-modeling/Relational%20Data%20Modeling.md)
- [Data Migration Design](../data-migration-design/Data%20Migration%20Design.md)
- [Database Performance Tuning](../database-performance-tuning/Database%20Performance%20Tuning.md)
