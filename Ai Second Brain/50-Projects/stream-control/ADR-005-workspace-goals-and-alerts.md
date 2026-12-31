---
status: draft
owner: Chad Luman
created: 2026-12-21
last_verified: 2026-12-31
review_by: 2027-03-21
risk: R0
tags: [architecture, adr]
sources:
  - https://github.com/chadluman/Streamcontrol/pull/17
  - https://github.com/chadluman/Streamcontrol/issues/3
  - https://github.com/chadluman/Streamcontrol/issues/8
  - https://github.com/chadluman/Streamcontrol
---

# ADR-005 — Workspace-scoped durable goals and alerts

## Status

Proposed

Draft record of the Issue #3 first-slice decision proposed in Streamcontrol [PR #17](https://github.com/chadluman/Streamcontrol/pull/17). Pending Chad's acceptance. This ADR does not authorize merging PR #17 or applying migration `0005`. Applying `0005` is R3 and not approved.

## Context

Issue #3 requires creator configuration to survive reloads and re-login, isolated by workspace. The repo already has organizations, creator workspaces, Clerk membership authorization, and Drizzle/Neon. Demo Goals and Alerts still live in browser session state.

PR #17 proposes durable, workspace-scoped persistence for goals and alerts only. Widgets, automations, audience data, and Goals/Alerts UI wiring are later slices.

A 2026-12-21 read-only schema check found production Neon (one branch `main`, shared by Production, Preview, and Development) has everything migrations `0000`–`0004` need, plus untracked drift: a 6th journal row (hash `d054e522...`, Nov 2) adding tables `clerk_webhook_events` and `platform_staff_access` and columns `users.identity_status`, `users.identity_synced_at`, `users.last_authenticated_at`, and `users.deleted_at`. Origin unknown. This vault note did not reconnect to Neon.

## Decision Drivers

- Persist goals and alerts so they survive reloads and re-login
- Keep every read and write scoped to `organization_id` and `creator_workspace_id`
- Reuse the existing Neon/Drizzle foundation recorded in [ADR-003](ADR-003-database-and-orm.md)
- Keep UI wiring, widgets, automations, and audience data out of the first slice

## Non-Negotiable Gates

- Real data migrations, including applying `0005`, require explicit R3 authorization
- Merging PR #17 must not be treated as applying migration `0005`
- Do not record connection strings or other secret values
- Tenant isolation must not rely on lookup by row id alone

## Options Considered

| Option | Evidence verified on | Key strengths | Key weaknesses | Gate result |
|---|---|---|---|---|
| Persist goals and alerts in `workspace_goals` and `workspace_alerts`, keyed by UUID and filtered by `organization_id` and `creator_workspace_id`, with a composite FK to `creator_workspaces (id, organization_id)` | 2026-12-21 | Matches PR #17; typed tables; tenant integrity | Migration `0005` still needs a separate R3 apply; UI stays on session state | pass |
| JSON document per workspace | 2026-12-21 | Simpler writes | Weaker querying, constraints, and per-record updates | fail |
| Persist through the existing session stores | 2026-12-21 | No schema change | No durable multi-device state | fail |
| One polymorphic `workspace_records` table | 2026-12-21 | Fewer tables | Weaker typing and checks | fail |
| UI wiring in the same PR | 2026-12-21 | End-to-end demo sooner | Larger change; mixes persistence with interaction work | fail |

## Evidence

From Streamcontrol PR #17 body, verified against GitHub 2026-12-21:

- PR #17 is open, head `f6ae4ec`, CI green, mergeable
- Proposed tables: `stream_control.workspace_goals` and `stream_control.workspace_alerts`
- Proposed migration: `0005_workspace_goals_alerts`
- Authenticated CRUD routes under `/api/account/workspaces/[workspaceId]/goals` and `/alerts`
- Reads require `workspaces.read`; writes require `workspaces.manage`
- Merging to `main` auto-deploys the web app and does not apply `0005`
- If the new routes deploy before `0005`, they fail closed with HTTP 503
- Local throwaway-database migration tests are described in the PR; Neon was not used for those tests
- Test-only `@electric-sql/pglite@0.6.3` is recorded in the draft [Electric SQL PGlite 0.6.3 Security Review](../../20-Catalog/Reviews/Electric%20SQL%20PGlite%200.6.3%20Security%20Review.md)

See [Neon Postgres Integration](../../40-Playbooks/Neon%20Postgres%20Integration.md) and [Managed Database Security Baseline](../../40-Playbooks/Managed%20Database%20Security%20Baseline.md). Those notes do not authorize production migrations.

## Decision

Persist goal and alert definitions in `workspace_goals` and `workspace_alerts`, keyed by UUID and filtered by both `organization_id` and `creator_workspace_id`. Enforce tenant integrity with a composite FK to `creator_workspaces (id, organization_id)`. Expose authenticated CRUD APIs now; keep the current UI on session state until a later wiring slice. Store alert `condition` and `audio` as validated JSON so the shared Zod contracts remain the source of truth.

Scope: Stream Control Issue #3 first slice only. This decision does not cover widgets, automations, audience data, or UI persistence.

## Consequences

### Benefits

- Later slices can attach widgets, automations, audience, and UI to the same tenant boundary
- Goals and alerts can become durable without rewriting the identity/workspace foundation

### Costs and Tradeoffs

- Operators must apply `0005` separately from Vercel deploys
- Goals/Alerts UI remains session-local until a later wiring slice
- Shared-database drift from the untracked Nov 2 migration remains and should be reconciled in the repo before later schema work
- Health checks stay on the previous tables so a deploy-before-migrate window fails only the new routes

### Risks and Mitigations

| Risk | Likelihood/impact | Mitigation | Owner |
|---|---|---|---|
| Treating a PR #17 merge as a completed production migration | High / High | Record that merge does not apply `0005`; keep `0005` in the R3 log | Chad Luman |
| Cross-workspace data leak | Low / High | Composite FK plus repository filters on organization and workspace | Backend |
| Untracked Neon drift colliding with later migrations | Medium / High | Reconcile the Nov 2 journal row and extra objects before later schema work | Backend |
| Applying `0005` without authorization | Low / High | R3 log; no real data migrations authorized | Chad Luman |

## Cost and Operations

- Initial cost assumptions: documentation only; PR #17 is unmerged as of 2026-12-21
- Ongoing cost model: Issue #8 records Neon free plan; paid plan change is R3 and not authorized
- Operational burden: `0005` must be applied in a controlled operator job, not from application startup or Vercel build
- Monitoring and cost controls: pending; production backup policy pending (Issue #8)

## Exit Strategy

- Portability boundary: Postgres tables `workspace_goals` and `workspace_alerts` plus Drizzle migration `0005`
- Export or migration path: if `0005` has been applied, export retained product rows before dropping those tables
- Replacement triggers: tenant isolation fails, or a later Issue #3 slice needs a different persistence model after owner review
- Expected switching cost: low while PR #17 is unmerged and `0005` is unapplied; higher after production rows exist

## Validation

- Proof of concept or benchmark needed: after R3 authorization, apply `0005` and show a goal or alert survives reload for the correct workspace only
- Success threshold: a goal or alert created in one session is still present after reload and re-login, scoped to the correct workspace
- Result and evidence: PR #17 open 2026-12-21; Issue #3 remains open; `0005` not authorized; signed-in persistence untested

## Re-Evaluation

- Review date: 2027-03-21
- Triggering events: PR #17 merge or close, `0005` apply request, Neon drift reconciliation, later Issue #3 slices
- Supersedes or is superseded by: none; extends [ADR-003](ADR-003-database-and-orm.md)

## Amendment — 2026-12-31 (Architect decision)

Goals, alerts, widgets, automations, and hosted overlays are available on every plan. Access is enforced only by workspace role permissions and per-workspace caps:

- Reads require `workspaces.read`
- Writes require `workspaces.manage`
- Caps: 50 records per type; 64 overlay sources

Reason: billing is disabled (`STRIPE_BILLING_MODE=disabled`), so every workspace is effectively Free. Plan gating would make these features unusable.

Revisit gating per plan with [Issue #8](https://github.com/chadluman/Streamcontrol/issues/8) (live billing). This amendment does not authorize merging persistence PRs, applying migrations `0005`–`0008`, or enabling live billing.

## Links

- [Project Intake](Project%20Intake.md)
- [Delivery Plan](Delivery%20Plan.md)
- [ADR-001](ADR-001-monorepo-and-web-stack.md)
- [ADR-002](ADR-002-identity-and-auth.md)
- [ADR-003](ADR-003-database-and-orm.md)
- [ADR-004](ADR-004-billing-and-payments.md)
- [Neon Postgres Integration](../../40-Playbooks/Neon%20Postgres%20Integration.md)
