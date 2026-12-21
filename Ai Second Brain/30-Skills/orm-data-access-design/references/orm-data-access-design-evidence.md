# ORM and Data-Access Layer Design Evidence

Verified: 2026-12-21

## Verified Primary-Source Facts

- [Prisma Documentation](https://www.prisma.io/docs) documents Prisma ORM as a type-safe TypeScript data-modeling and querying layer alongside Prisma's broader platform tooling.
- [Prisma ORM — The Migration Graph](https://www.prisma.io/docs/orm/prisma-migrate/understanding-prisma-migrate/overview) documents Prisma ORM 7's migration model: keeping migrations as timestamped SQL directories applied in deterministic order across developer, staging, and production databases (noting Prisma ORM 7's `contract.prisma` evolution from `schema.prisma`).
- [Prisma ORM — Transactions](https://www.prisma.io/docs/orm/prisma-client/queries/transactions) documents grouping multiple writes into an atomic unit via `db.transaction(...)` across supported relational engines (PostgreSQL, SQLite, MySQL, MariaDB) so all writes commit together or roll back together.
- [Drizzle ORM Overview](https://orm.drizzle.team/docs/overview) documents Drizzle as a headless TypeScript ORM offering both relational and SQL-like query APIs designed to stay close to SQL and support serverless runtimes.
- [Drizzle ORM — Migrations](https://orm.drizzle.team/docs/migrations) documents both database-first and codebase-first migration workflows, distinguishing declarative schema push (`drizzle-kit push`) from versioned SQL migration workflows.
- [Drizzle ORM — Transactions](https://orm.drizzle.team/docs/transactions) documents `db.transaction(async (tx) => ...)` for executing multiple SQL statements as a single atomic unit with automatic rollback on failure.

## Engineering Recommendations and Interpretation Boundaries

- **Separating verified facts from recommendations:** Prisma and Drizzle documentation define their APIs, migration artifacts, and transaction primitives. Architectural rules—such as prohibiting schema auto-sync/push in production, keeping transactions out of external HTTP call paths, separating response DTOs from ORM models, running N+1 query-count checks in tests, and preserving a raw-SQL escape hatch—are production engineering recommendations across ORMs and languages.
- **Version awareness:** Prisma ORM has evolved rapidly through v7 (including `contract.prisma` and `db.transaction` syntax changes). Always verify exact CLI commands, generated client APIs, and pooling adapters against the pinned major version in the project's lockfile before implementing.
- **Job-market context (Dec 2026):** Prisma, Drizzle, and TypeORM appeared in 3–4/15 sampled late-2026 Full-Stack listings alongside PostgreSQL/SQL in 8/15 Full-Stack and 10/15 Backend listings, bridging schema design (`relational-data-modeling`) and query optimization (`database-performance-tuning`).
