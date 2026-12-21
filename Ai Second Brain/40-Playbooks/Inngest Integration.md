---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-20
review_by: 2027-03-20
risk: R3
tags: [playbook, backend, workflows, jobs, webhooks, durability]
sources:
  - https://www.inngest.com/pricing
  - https://www.inngest.com/docs/durable-execution/limits
  - https://www.inngest.com/docs/platform/signing-keys
  - https://www.inngest.com/docs/sdk/environment-variables
---

# Inngest Integration

## Scope and Fit

This playbook covers Inngest for durable, multi-step workflows on a Vercel and Next.js stack: Stripe webhook handling, payout and overlay jobs, and scheduled cleanups that must survive deploys and function timeouts. Inngest functions checkpoint at each step, retry only the failed step, and support long sleeps.

Use Inngest when a workflow has multiple steps, must survive a deploy or timeout, or needs step-level retries. Use QStash (Upstash playbook) instead for simple fire-and-forget or scheduled jobs, and do not run both for the same workflow.

Do not use Inngest for code that must run outside the app, and do not use it for simple jobs where QStash is cheaper.

## Trust Boundary

```text
event source (Stripe webhook, cron, app event) -> Inngest -> durable function (steps) -> Neon, Stripe, email, overlays
untrusted client -> application authentication + authorization -> server only
```

Inngest functions run in the app's own server environment, so they inherit the app's secrets and database access. A workflow that touches money, entitlements, or user data is as sensitive as the endpoint that triggers it.

## Prerequisites and Approval Boundaries

- Apply the vault's background-job-queue-design skill, webhook-integration-design skill, and subscription-entitlement-design skill (grant only on verified paid events, idempotent and ordered events, scheduled reconciliation).
- Accept an ADR covering which workflows are durable, step boundaries, retry policy, and cost (see below).
- Security-review the exact SDK version, event schemas, and signing-key handling before use.
- Creating production workflows, changing step boundaries or retry policy, and enabling workflows that move money or grant entitlements are R3.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `INNGEST_EVENT_KEY` | Server secret | Sending events to Inngest |
| `INNGEST_SIGNING_KEY` | Server secret | Verifying Inngest requests to the app |
| `INNGEST_SIGNING_KEY_FALLBACK` | Server secret | Used during zero-downtime signing key rotation; the SDK automatically retries signing-key auth failures with the fallback key |
| `INNGEST_SERVE_PATH` | Server config | Usually `/api/inngest` |
| `INNGEST_DEV` | Local development only | `INNGEST_DEV=1` forces Dev Mode and disables signature verification for the local Dev Server. The SDK defaults to Cloud mode, which requires a signing key. Never set `INNGEST_DEV=1` or `isDev: true` in staging or production |

Define functions with the Inngest SDK and `step.*` calls, serve them at the API route, and use the local dev server during development. Triggers are events or crons.

Verified ([environment variables](https://www.inngest.com/docs/sdk/environment-variables), [signing keys](https://www.inngest.com/docs/platform/signing-keys), 2026-12-20): `INNGEST_SIGNING_KEY_FALLBACK` is only used during signing key rotation. `INNGEST_DEV=1` or `isDev: true` turns signature verification off. Store signing keys and the event key only in the approved server secret store. Record names and purpose here; never record secret values.

## Integration Rules

- Make every step idempotent. A step that is retried must not double-charge, double-grant, or double-send. This is the same rule as the vault's entitlement skill, applied to workflow steps.
- Keep steps small and named. Verified ([durable execution limits](https://www.inngest.com/docs/durable-execution/limits), 2026-12-20): **1 execution = 1 function run or 1 step execution**, so a 5-step function uses 6 executions. Design steps deliberately, because step-count billing multiplies cost.
- Never provision from a checkout-completion event alone. Provision only on verified paid events, with the entitlement skill's reconciliation, as the Stripe playbook already requires.
- Use `step.sleep` for delays instead of a cron that polls. Polling for a future date is a job that runs forever for no reason.
- Handle Stripe webhooks through a durable function: verify the webhook signature first, then hand the verified event to Inngest, so a deploy or timeout during processing does not lose a payment event.
- Version workflows explicitly. A workflow that changes shape mid-flight (for example, a step added between a job starting and finishing) must either complete on the old shape or be re-run safely on the new one — never half on each.
- **Platform hard limits that shape workflow design.** Verified ([durable execution limits](https://www.inngest.com/docs/durable-execution/limits), 2026-12-20): max 1,000 steps per function; 4 MiB max step return payload (store large payloads externally and return a reference); 32 MiB total function run state; 2-hour max step timeout (bounded by the hosting provider's shorter request timeout); `step.sleep()` / `step.sleepUntil()` up to 1 year (bounded by the plan's maximum function run length: 30 days on Free, 90 days on Pro); 5,000 events per `inngest.send` / `step.sendEvent` request; and a 10 MiB hard cap per event batch. Operational recommendation: split long work into steps that fit the host timeout, and keep large payloads out of step and run state.
- **Signing-key security controls.** Verified ([signing keys](https://www.inngest.com/docs/platform/signing-keys), 2026-12-20): signing keys authenticate serve endpoints, authenticate SDK-to-API sync calls, and embed timestamps to prevent replay attacks. Rotate keys with zero downtime using `INNGEST_SIGNING_KEY_FALLBACK`. Operational recommendation: treat an unsigned or replayed request as a rejected request in every non-local environment.

## Cost Shape

Verified ([Inngest pricing](https://www.inngest.com/pricing), [durable execution limits](https://www.inngest.com/docs/durable-execution/limits), 2026-12-20). This resolves the 2026-11-02 unverified `$75` vs `$99` conflict: Pro starts at `$99/mo`.

- **Free:** `$0/mo` (no credit card), 5 seats, 50,000 executions/mo, 5 concurrent steps, 500,000 events/mo, 256 KiB max event size, 100,000 queue depth, 24-hour trace history, 30-day max function run length (including sleeps).
- **Pro:** Starting at `$99/mo`, 15 seats, 1M executions/mo + add-on, 100+ concurrent steps, 5M+ events/mo, 3 MiB max event size, 7-day trace history, 90-day max function run length, HIPAA add-on.
- **Business:** Starting at `$499/mo`, 30 seats, 10M executions/mo + add-on, 500 concurrent steps, 50M+ events/mo, 14-day trace history.
- **Enterprise:** Custom pricing, SAML/RBAC/audit trails, HIPAA included, up to 90-day trace history.

Operational recommendation: check [inngest.com/pricing](https://www.inngest.com/pricing) before budgeting, and model cost by execution count (runs plus steps), not by function count.

## Verification

Before production use, verify in an isolated project: a workflow completes across a simulated deploy (function code changed mid-flight is handled safely); a failing step retries only that step, without re-running earlier steps' side effects; a Stripe webhook event is verified, then processed durably, then reconciled against the entitlement record; and a duplicate event does not double-grant.

Also verify that `INNGEST_DEV` is unset and cloud signing enforcement is active in staging and production (unsigned or replayed requests rejected), and that key rotation works with `INNGEST_SIGNING_KEY_FALLBACK`.

## Rollback and Recovery

If a workflow misbehaves, pause that workflow's triggers, not the whole app. In-flight jobs that already granted something must be reconciled against the entitlement record before any re-run, so a recovery does not double-grant. Rotate signing keys if ever exposed. For zero-downtime rotation, configure `INNGEST_SIGNING_KEY_FALLBACK` before revoking a compromised or aging `INNGEST_SIGNING_KEY`.

## Re-Review Triggers

- Pricing, execution or step-counting, or plan-limit changes
- SDK or signing-key verification changes
- Hosting-provider timeout changes affecting step boundaries
