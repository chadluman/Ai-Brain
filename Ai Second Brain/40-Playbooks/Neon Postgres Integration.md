---
status: draft
owner: vault-owner
created: 2026-10-21
last_verified: 2026-12-19
review_by: 2027-03-19
risk: R3
tags: [playbook, backend, database, neon, postgres, security]
sources:
  - https://neon.com/docs/introduction
  - https://neon.com/docs/connect/connection-pooling
  - https://neon.com/docs/manage/endpoints/
  - https://neon.com/docs/postgres/backup-restore/backups
  - https://neon.com/docs/security/security-overview
  - https://neon.com/pricing
  - https://neon.com/docs/changelog/2026-12-18
  - https://neon.com/docs/introduction/spending-limits
  - https://neon.com/docs/changelog/2026-11-20
  - https://neon.com/docs/changelog/2026-12-11
  - https://neon.com/docs/changelog/2026-12-04
---

# Neon Postgres Integration

## Scope and Fit

This playbook covers Neon's managed Postgres/Lakebase Postgres capability behind trusted application code. Neon's current platform also advertises Auth, Object Storage, Functions, Realtime, AI Gateway, and search features; each is a separate selection and integration decision and is not approved by this playbook.

Use Neon when standard Postgres, database branches, autoscaling/scale-to-zero, and serverless-friendly connections fit an application that already has a trusted backend. Do not connect an untrusted browser or mobile client with a Postgres role. Do not assume a database service supplies end-user identity, object authorization, abuse protection, or an API.

Verify the current [platform scope](https://neon.com/docs/introduction), [pooling behavior](https://neon.com/docs/connect/connection-pooling), [backup options](https://neon.com/docs/postgres/backup-restore/backups), [security features](https://neon.com/docs/security/security-overview), and [pricing](https://neon.com/pricing) for the selected plan, cloud, and region. Postgres 19 availability, spending-limit suspension, post-quantum TLS, and paid-plan egress pricing were rechecked on 2026-12-19; see the sections below and Operations, Cost, and Exit.

### Postgres 19 and query-plan advice

Verified 2026-12-19 from the [Neon changelog for 2026-11-20](https://neon.com/docs/changelog/2026-11-20):

- Neon added Postgres 19 support on 2026-11-19, with 64 supported extensions at launch. To try it, create a new project and select 19 as the Postgres version. To test an existing app, create a Postgres 19 project beside the current one and copy data with Neon's documented version-upgrade steps.
- Postgres 19 projects can use the `pg_stash_advice` extension. It stashes verified query-plan advice by query ID so Postgres can reuse that plan without rewriting application SQL. Try advice in a session, keep it only if `EXPLAIN ANALYZE` shows the query is faster, then stash it. Exercise this on an isolated branch first, then apply a reviewed production change.
- Neon released an official Terraform provider, `neondatabase/neon`, in beta. It replaces the previous community provider. Pin the exact provider version in Terraform; do not float on `latest` or an unpinned beta. Security-review that exact version before use.

Record the Postgres major version in the ADR. Do not move production to Postgres 19 until the application's required extensions, driver, ORM, and restore path have been verified on that version.

## Trust Boundary

```text
untrusted client -> application authentication + authorization -> server data-access module
server -> least-privilege Postgres runtime role -> Neon
migration/backup operator -> separate direct connection and elevated role -> Neon
```

The backend derives user and tenant context from verified identity. The database connection string never enters client code. A database branch copied from production remains production-sensitive even if used for development.

## Prerequisites and Approval Boundaries

- Apply the [Managed Database Security Baseline](Managed%20Database%20Security%20Baseline.md).
- Accept an ADR covering region/cloud, Postgres version, compute range, scale-to-zero, branching, restore history, networking, cost, and exit.
- Security-review the exact driver/ORM, migration tool, Neon CLI/API client, integrations, and IaC module before use. If Terraform is used, pin and review the official `neondatabase/neon` provider version; the community provider is the previous option.
- Project creation, paid activation, credentials, IP allow/private network changes, production branching, remote migrations, restore/reset, spending-limit changes, and deletion are R3.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `DATABASE_URL_RUNTIME` | Server secret | Pooled endpoint for ordinary application queries |
| `DATABASE_URL_MIGRATION` | CI/operator secret | Direct endpoint and migration owner for DDL, `pg_dump`, and `pg_restore` |
| `NEON_API_KEY` | Automation secret only if approved | Control-plane automation; never needed by normal application requests |

Require TLS with certificate and hostname verification supported by the selected driver. Verified 2026-12-19 from the [Neon changelog for 2026-12-11](https://neon.com/docs/changelog/2026-12-11): Neon endpoints now support post-quantum TLS encryption. Confirm the selected driver and runtime negotiate TLS successfully against the current endpoint; do not disable certificate or hostname verification to work around a client that cannot complete the handshake. Use separate projects or branches and separate roles per environment; never reuse production credentials in previews.

## Connection and Branch Rules

- Use the pooled endpoint for serverless functions, web applications, and high connection churn. Neon's pooler uses transaction mode.
- Use a direct connection for schema migrations, `pg_dump`/`pg_restore`, logical replication, long admin sessions, and features that depend on a persistent session.
- Pooled transaction mode does not support session-level `SET`/`RESET`, `LISTEN`/`NOTIFY`, session advisory locks, and several other session-dependent features. Qualify the selected driver and ORM against the current list.
- Configure application reconnect and bounded retry for compute restarts and wake events. Retry only safe/idempotent work or retry the whole database transaction.
- Measure scale-to-zero wake latency against the product SLO. Disable it only with a documented cost tradeoff.
- Protect production branches where the plan supports it. Do not create data-bearing branches for previews unless privacy, retention, deletion, credential rotation, and cleanup are approved.
- Verified 2026-12-19 from the [Neon changelog for 2026-12-18](https://neon.com/docs/changelog/2026-12-18): edits to a protected branch in the Tables editor can be tested in a disposable `testing-changes-<timestamp>` branch before they are applied to the protected branch. The protected branch stays unchanged while the change is checked. Prefer versioned migrations over ad-hoc UI edits for production schema changes. A Tables-editor apply to a protected branch is still an R3 production change.

## Reference Schema and Least-Privilege Role

Run reviewed DDL as the migration owner over a direct connection. Keep passwords and provider-created login roles out of migration files.

```sql
revoke all on schema public from public;

create schema if not exists app;
revoke all on schema app from public;

create role app_runtime
  nologin
  nosuperuser
  nocreatedb
  nocreaterole
  noreplication
  nobypassrls;

create table app.projects (
  id uuid not null default gen_random_uuid(),
  tenant_id uuid not null,
  owner_id text not null,
  name text not null check (char_length(name) between 1 and 120),
  created_at timestamptz not null default now(),
  primary key (tenant_id, id)
);

create index projects_tenant_owner_idx
  on app.projects (tenant_id, owner_id);

grant usage on schema app to app_runtime;
grant select, insert, update, delete on app.projects to app_runtime;

alter default privileges in schema app revoke all on tables from public;
alter default privileges in schema app revoke all on sequences from public;
```

Create or rotate the environment-specific login identity through an approved provider/secret workflow, then grant it membership in `app_runtime`. Do not grant object ownership. Add read-only, job, or admin group roles only when their operations differ.

This example relies on the trusted backend to scope every query. If database RLS is required as defense in depth, design a trustworthy per-request identity propagation mechanism and prove it under transaction pooling; do not rely on a session variable that can leak or disappear between pooled transactions.

## Reference Server Data Access

After the exact `pg` version is reviewed, keep a bounded shared pool and include tenant scope in the SQL itself:

```ts
import { Pool } from "pg";

const pool = new Pool({
  connectionString: process.env.DATABASE_URL_RUNTIME,
  max: 10,
  connectionTimeoutMillis: 5_000,
  idleTimeoutMillis: 30_000,
});

export async function getProject(tenantId: string, projectId: string) {
  if (!tenantId || !projectId) throw new Error("Missing scoped identifier");
  const result = await pool.query(
    `select id, tenant_id, owner_id, name, created_at
       from app.projects
      where tenant_id = $1 and id = $2`,
    [tenantId, projectId],
  );
  return result.rows[0] ?? null;
}
```

`tenantId` must come from a completed authorization decision, not directly from the request. Use explicit columns and fields. Apply statement, request, and transaction timeouts appropriate to the project.

## Verification

- Runtime role can perform only the named DML and cannot create/alter/drop schema, roles, databases, or policies.
- Every repository operation requires verified tenant context; wrong-tenant IDs return no data and cannot mutate.
- Parameters prevent injection; dynamic sort/identifier choices use a fixed allow-list.
- Clean migration, upgrade, rollback/roll-forward, and seed work on isolated branches with synthetic data.
- Pooled and direct modes are used correctly; connection leaks, saturation, queue timeout, compute restart, autoscale, and wake behavior are measured.
- Critical constraints survive concurrent writes and transaction retries.
- Instant restore/history and an independent `pg_dump`/`pg_restore` path are evaluated against RPO/RTO. Restore into an isolated destination and verify roles, permissions, data, and journeys.
- TLS connections succeed with certificate and hostname verification on the selected driver, including after the 2026-12-11 post-quantum TLS support.
- If a spending limit is set, the organization mode is recorded: suspension for a named dev/test organization, or "Only send email alerts" for a production organization. A production organization is not left on a newly created suspend-by-default limit.
- A protected-branch Tables editor change, if used, was first applied on a `testing-changes-<timestamp>` branch, and production schema still has a versioned migration as the source of truth.

## Operations, Cost, and Exit

Monitor compute activity, scale-to-zero, connection and pool waits, query latency/errors, storage/history growth, branch count and age, backup/export health, transfer, quotas, and spend. Alert before the maximum compute range or cost ceiling.

### Spending limits

Verified 2026-12-19 from the [Neon changelog for 2026-12-18](https://neon.com/docs/changelog/2026-12-18) and [Spending limits](https://neon.com/docs/introduction/spending-limits) (page last updated 2026-12-18):

- Launch and Scale plans support a monthly organization spending limit. When the current invoice reaches the limit and suspension is on, Neon suspends Postgres compute, Neon Functions, and Object Storage until the limit is raised or disabled, or the month resets.
- New limits suspend services by default. Existing notification-only limits remain email-only until an admin enables suspension.
- Operational boundary: use automatic suspension for development and test organizations. For production organizations, choose "Only send email alerts" so a spend spike does not take the application offline.
- Manage the limit from the Console Billing page, the Neon CLI, the Neon API, the TypeScript SDK, or the Neon MCP Server. Changing a spending limit is R3.
- A spending limit is not a guaranteed maximum bill. Neon documents a 1 to 2 hour usage-detection delay, and storage charges continue while services are suspended. Set the limit with that delay in mind, and keep application alerts independent of Neon's email.

### Cost

Verified 2026-12-19 from the [Neon changelog for 2026-12-04](https://neon.com/docs/changelog/2026-12-04): paid-plan public network transfer above the included 500 GB per project per month dropped from $0.10/GB to $0.09/GB, effective 2026-12-01. Recheck [pricing](https://neon.com/pricing) before budgeting; this figure can change.

For exit, use a direct connection and native Postgres schema/data export. Inventory extensions, including `pg_stash_advice` if used, logical replication, branching automation, provider API use, Terraform state, networking, Auth/storage/functions if separately adopted, and features unavailable on the target. Revoke roles/API keys only after the target and rollback copy are verified. If a spending limit with suspension is on, raise or disable it before any exit step that needs compute, Functions, or Object Storage.

## Re-Review Triggers

- plan, pricing, Postgres major version, cloud/region, pooling, scale-to-zero, history/restore, branching, private networking, or platform ownership changes
- spending-limit modes, automatic suspension behavior, paid-plan egress rate, post-quantum TLS support, official Terraform provider status, or Tables editor protected-branch testing
- new extension, including `pg_stash_advice`, database branch with sensitive data, replica, control-plane automation, or optional Neon backend product
- wake-latency SLO miss, connection exhaustion, role escalation, cross-tenant result, restore failure, unexpected production suspension, or cost anomaly

