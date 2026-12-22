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

# ADR-004 — Billing and payments

## Status

Proposed

Baseline record of existing `main` implementation, pending Chad's acceptance. The billing foundation is already present on `chadluman/Streamcontrol` `main` at `0822ec4`. Live billing cutover is R3 under Issue #8 and is not authorized.

## Context

Stream Control includes Stripe foundation code. Billing stays disabled by default. Issue #2 records that plans, seats, roles, and permissions do not yet enforce. Issue #8 covers live billing and production ops.

Verified 2026-12-21:

- `stripe` 23.1.0
- `STRIPE_BILLING_MODE=disabled` by default
- Foundation only
- Live billing cutover is R3 (Issue #8)
- Unmerged `add/entitlements` at `dd27d3f` addresses Issue #2 and is not on `main`

Secret names include `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET`. Values are not recorded here. Price ID names may be documented later; values stay out of this vault.

Payment systems must use auditable ledger principles. This baseline does not claim that live money movement or entitlement enforcement is complete.

## Decision Drivers

- Record Stripe as the existing billing provider without enabling live charges
- Keep `STRIPE_BILLING_MODE=disabled` as the default until an authorized cutover
- Separate billing foundation from entitlements enforcement (Issue #2)

## Non-Negotiable Gates

- Stripe live mode and paid billing require explicit R3 authorization
- No secret values in this vault
- Do not treat a disabled billing foundation as a working paid plan
- Economic access must not rely on an informal mutable balance

## Options Considered

| Option | Evidence verified on | Key strengths | Key weaknesses | Gate result |
|---|---|---|---|---|
| Keep Stripe 23.1.0 with `STRIPE_BILLING_MODE=disabled` as the foundation | 2026-12-21 | Matches `main`; live charges stay off | Entitlements do not enforce; live ops unfinished | pass |
| Enable Stripe live mode during onboarding | 2026-12-21 | Would start paid billing | R3; Issue #8 open; not authorized | fail |
| Replace Stripe during onboarding | 2026-12-21 | Could reopen provider choice | No comparison evidence; would expand scope | fail |

## Evidence

Verified facts, 2026-12-21:

- `apps/web` depends on `stripe` 23.1.0
- `.env.example` sets `STRIPE_BILLING_MODE=disabled` and states billing remains disabled unless set to `test` or `live`
- Issue #8 remains open: live Stripe config, production hosting tiers, and backup policy are unfinished
- Issue #2 remains open: subscription state does not yet grant enforcing entitlements

See [Stripe Integration](../../40-Playbooks/Stripe%20Integration.md) and [Payments and Ledger Design](../../30-Skills/payments-ledger-design/Payments%20and%20Ledger%20Design.md). Those notes do not authorize live billing.

## Decision

Keep Stripe as the Stream Control billing foundation:

- Package: `stripe` 23.1.0
- Default: `STRIPE_BILLING_MODE=disabled`
- Live billing cutover: R3, Issue #8, not authorized
- Entitlements enforcement: still pending Issue #2 / SC-3

Scope: Stream Control billing baseline only.

## Consequences

### Benefits

- Live charges stay off until Chad authorizes cutover
- Billing and entitlements remain separate workstreams

### Costs and Tradeoffs

- Checkout/portal/webhook foundation cannot grant product access by itself
- `add/entitlements` is unmerged and its Vercel preview failed

### Risks and Mitigations

| Risk | Likelihood/impact | Mitigation | Owner |
|---|---|---|---|
| Live billing enabled without entitlements or ops readiness | Low / High | R3 log; Issue #2 and Issue #8 stay open until evidenced | Chad Luman |
| Entitlements branch fails to build | High / Medium | SC-3 fixes exports and opens a PR | Backend |
| Secret keys committed or copied into the vault | Low / High | Record names only; keep values in approved secret storage | Chad Luman |

## Cost and Operations

- Initial cost assumptions: Stripe foundation exists; live mode is off
- Ongoing cost model: no live Stripe revenue path is authorized; Vercel/Neon remain on free plans per Issue #8
- Operational burden: webhook handling, idempotency, and subscription projection still need live-mode qualification after authorization
- Monitoring and cost controls: pending

## Exit Strategy

- Portability boundary: Stripe customer, subscription, and webhook records in Postgres
- Export or migration path: provider export plus local billing tables; not exercised in this onboarding
- Replacement triggers: Stripe cannot meet tax, payout, or ledger-reconciliation needs after qualified review
- Expected switching cost: moderate while billing is disabled; high after live subscriptions exist

## Validation

- Proof of concept or benchmark needed: after R3 authorization, a live or sandbox checkout must change entitlements and reconcile webhook events
- Success threshold: billing remains disabled until authorized; a later paid plan actually changes workspace access
- Result and evidence: `STRIPE_BILLING_MODE=disabled` on `main`; Issues #2 and #8 open on 2026-12-21

## Re-Evaluation

- Review date: 2027-03-21
- Triggering events: Stripe live-mode request, entitlements merge, webhook or Price ID changes, Issue #8 plan upgrades
- Supersedes or is superseded by: none

## Links

- [Project Intake](Project%20Intake.md)
- [Delivery Plan](Delivery%20Plan.md)
- [ADR-001](ADR-001-monorepo-and-web-stack.md)
- [ADR-002](ADR-002-identity-and-auth.md)
- [ADR-003](ADR-003-database-and-orm.md)
- [Stripe Integration](../../40-Playbooks/Stripe%20Integration.md)
- [Payments and Ledger Design](../../30-Skills/payments-ledger-design/Payments%20and%20Ledger%20Design.md)
