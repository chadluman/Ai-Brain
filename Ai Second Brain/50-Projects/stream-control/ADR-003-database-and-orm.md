---
status: draft
owner: Chad Luman
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [architecture, adr]
sources:
  - https://github.com/chadluman/Streamcontrol
  - https://streamcontrol.studio
---

# ADR-003 — Database and ORM

## Status

Proposed

Baseline record of existing `main` implementation, pending Chad's acceptance. The database stack is already present on `chadluman/Streamcontrol` `main` at `0822ec4`. Product persistence for goals, alerts, widgets, automations, and audience data remains pending under Issue #3.

## Context

Stream Control uses Neon Serverless Postgres with Drizzle ORM. The hosted foundation is on `main`; Issue #3 records that durable product data is still outstanding. Issue #8 records free-plan Neon use and no production backup policy.

Verified 2026-12-21:

- `@neondatabase/serverless` 1.2.0
- Drizzle ORM 0.45.4
- `drizzle-kit` 0.31.11
- Migrations `0000`–`0004`
- Product tables for goals, alerts, widgets, automations, and audience still pending (Issue #3)

Secret names include `DATABASE_URL` and optional `DATABASE_MIGRATION_URL`. Values are not recorded here.

## Decision Drivers

- Record the database and ORM already used on `main`
- Distinguish identity/billing foundation tables from pending product persistence
- Keep real data migrations behind R3 authorization

## Non-Negotiable Gates

- Do not record connection strings or other secret values
- Real data migrations require explicit R3 authorization
- Paid Neon plan changes and production backup-policy changes are R3 and not authorized

## Options Considered

| Option | Evidence verified on | Key strengths | Key weaknesses | Gate result |
|---|---|---|---|---|
| Keep Neon Serverless Postgres + Drizzle ORM 0.45.4 + drizzle-kit 0.31.11 | 2026-12-21 | Already implemented; migrations `0000`–`0004` exist | Product tables still pending; free plan; no production backup policy | pass |
| Replace the database or ORM during onboarding | 2026-12-21 | Could reopen storage choice | No comparison evidence; would expand scope | fail |

## Evidence

Verified facts, 2026-12-21, from `packages/database` on `main` `0822ec4`:

- `@neondatabase/serverless` 1.2.0, `drizzle-orm` 0.45.4, `drizzle-kit` 0.31.11
- Migration files `0000_hosted_database_bootstrap.sql` through `0004_shallow_mercury.sql`
- Issue #3 remains open for durable goals, alerts, widgets, automations, and audience data

See [Neon Postgres Integration](../../40-Playbooks/Neon%20Postgres%20Integration.md) and [Managed Database Security Baseline](../../40-Playbooks/Managed%20Database%20Security%20Baseline.md). Those notes do not authorize production migrations or plan changes.

## Decision

Keep Neon Serverless Postgres and Drizzle as the Stream Control data baseline:

- Driver: `@neondatabase/serverless` 1.2.0
- ORM: Drizzle ORM 0.45.4
- Migrations: `drizzle-kit` 0.31.11, files `0000`–`0004`
- Pending: product tables named in Issue #3

Scope: Stream Control persistence baseline only.

## Consequences

### Benefits

- Data work can start from the existing Neon/Drizzle foundation
- Issue #3 stays visible as unfinished product persistence

### Costs and Tradeoffs

- Migrations `0000`–`0004` provide the hosted foundation; creator product state named in Issue #3 is not yet durable
- Free-plan restore limits are not a production backup policy (Issue #8)

### Risks and Mitigations

| Risk | Likelihood/impact | Mitigation | Owner |
|---|---|---|---|
| Treating the DB foundation as complete product persistence | High / High | Keep Issue #3 open until product tables and repositories exist | Backend |
| Unapproved production migration | Low / High | R3 log; no real data migrations authorized | Chad Luman |
| `add/entitlements` missing package re-exports | Medium / High | SC-3 repairs exports and opens a PR after preview failure | Backend |

## Cost and Operations

- Initial cost assumptions: Neon project already exists; this ADR is documentation only
- Ongoing cost model: Issue #8 records Neon free plan; paid plan change is R3 and not authorized
- Operational burden: TLS database URLs, migrations, and connection checks via existing `db:migrate` / `db:check` scripts
- Monitoring and cost controls: pending; production backup policy pending

## Exit Strategy

- Portability boundary: Postgres schema and Drizzle migrations
- Export or migration path: SQL dump/restore once a production backup policy exists
- Replacement triggers: Neon cannot meet recovery, residency, or cost gates after owner review
- Expected switching cost: moderate now; higher after product tables and production data exist

## Validation

- Proof of concept or benchmark needed: Issue #3 persistence slice; restore exercise before production reliance
- Success threshold: a goal, alert, widget, automation, or audience record survives reload for the correct workspace
- Result and evidence: migrations `0000`–`0004` exist on `main`; Issue #3 remains open as of 2026-12-21

## Re-Evaluation

- Review date: 2027-03-21
- Triggering events: Issue #3 schema work, Neon plan or backup-policy change, driver or Drizzle major change, production migration request
- Supersedes or is superseded by: none

## Links

- [Project Intake](Project%20Intake.md)
- [Delivery Plan](Delivery%20Plan.md)
- [ADR-001](ADR-001-monorepo-and-web-stack.md)
- [ADR-002](ADR-002-identity-and-auth.md)
- [ADR-004](ADR-004-billing-and-payments.md)
- [Neon Postgres Integration](../../40-Playbooks/Neon%20Postgres%20Integration.md)
