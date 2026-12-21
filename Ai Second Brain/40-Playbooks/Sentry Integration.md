---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-19
review_by: 2027-03-19
risk: R3
tags: [playbook, observability, errors, nextjs, security]
sources:
  - https://docs.sentry.io/platforms/javascript/guides/nextjs/
  - https://sentry.io/pricing/
  - https://sentry.io/changelog/sentry-cli-4/
  - https://docs.sentry.io/pricing/
---

# Sentry Integration

## Scope and Fit

This playbook covers Sentry as the concrete error-tracking default for a Next.js app, covering client, server, and edge errors, plus traces and replays. It is a tool choice, not a new observability theory: the vault's observability-slo-design skill covers SLOs and triage generically, and this playbook covers only how Sentry is wired in.

Use Sentry when the product needs production error signal with release tracking and alerts. Do not use it as a log store, a metrics store, or a substitute for uptime monitoring.

## Trust Boundary

```text
client / server / edge -> Sentry SDK (DSN, public-ish identifier) -> Sentry
Sentry -> alerts (Slack, Linear, or email) -> on-call or founder
application code -> scrubbed error payloads only, never raw user data or secrets
```

The DSN is not a secret in the same sense as an API key, but error payloads can contain secrets and personal data if code is careless. Scrubbing is part of the integration, not an optional extra.

## Prerequisites and Approval Boundaries

- Apply the vault's observability-slo-design skill for what counts as an alert, and its privacy-data-governance skill for what may leave the app.
- Accept an ADR covering volume and cost (see below), sampling rates for traces and replays, alert routing, and data retention.
- Security-review the exact SDK version, Sentry CLI version, source-map upload, and scrubbing configuration before use.
- Creating the Sentry project, uploading source maps, enabling production alerts, changing sampling or retention, enabling `sentry mcp` against a production organization, and enabling Seer automatic PR creation on a production project are R3.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `NEXT_PUBLIC_SENTRY_DSN` | Public, in client bundle | Client error reporting endpoint |
| `SENTRY_DSN` | Server secret, if kept distinct | Server and edge error reporting |
| `SENTRY_AUTH_TOKEN` | CI secret only | Source-map upload and release tracking |
| `SENTRY_ORG` / `SENTRY_PROJECT` | CI config | Release and source-map targeting |

The Next.js wizard generates client, server, and edge instrumentation files and source-map upload. Review every generated file before committing it; a wizard is a starting point, not an approval.

### Sentry CLI 4.0

Verified 2026-12-19 from [Sentry CLI 4.0: It's just `sentry` now](https://sentry.io/changelog/sentry-cli-4/) (published 2026-12-09):

- Sentry CLI v4 is a TypeScript rewrite of `sentry-cli`. The command is now `sentry`. It still uploads source maps and debug files in CI.
- New commands include `sentry auth login` (browser short-code flow), `sentry wizard` (replaces `@sentry/wizard`), `sentry local` (replaces Spotlight for local development telemetry without an account), `sentry mcp` (local MCP server), and `sentry api`. The CLI can auto-detect the project from DSNs, `.env` files, or `SENTRY_DSN`.
- v4 has breaking changes from v3. Recheck the current CLI migration guide before upgrading CI.

Security and governance:

- Keep CI on a least-privilege scoped auth token in `SENTRY_AUTH_TOKEN`. Do not use interactive `sentry auth login` as the CI credential.
- Pin the CLI version in CI. Do not install an unpinned `latest` binary in a production pipeline.
- Treat `sentry mcp` and Seer automatic PR creation as R2/R3 capabilities. Review them, and obtain explicit approval, before enabling either on a production project. `sentry local` is for local development telemetry; do not point it at production secrets or production user data.

## Integration Rules

- Instrument client, server, and edge. An app that only instruments the client is blind to the server errors that actually break a SaaS.
- Upload source maps in CI so stack traces are readable, and tie every release to a deploy so a new error spike can be traced to a specific release and rolled back.
- Scrub personally identifiable information and secrets from error payloads before they leave the app. Do not rely on Sentry's server-side scrubbing alone for data the app should never have sent.
- Set trace and replay sampling deliberately, and lower it before a traffic spike. Pricing scales with volume, so an unbounded sampling rate is a billing risk, not just a performance risk.
- Route alerts to one channel with a triage rule, and require an owner for every alert. An alert nobody owns is noise, and noise trains people to ignore real errors.
- Do not duplicate logs: decide what goes to Sentry (errors and traces) and what goes to a log store (Axiom or Grafana Cloud in the catalog), and write that retention rule down.

## Cost Shape

Vendor-verified from [sentry.io/pricing](https://sentry.io/pricing/) on 2026-12-19, with included volumes also listed on [Pricing & Billing](https://docs.sentry.io/pricing/) (docs last updated 2026-12-18). The earlier secondary note of Team at $26 per month is withdrawn as the monthly list price. Sentry's pricing page lists Team at $29/mo on monthly billing and $26/mo when billed annually.

| Plan | Price | Users | Included baseline |
|---|---|---|---|
| Developer | Free | 1 user | 5,000 errors, 5M spans, 50 session replays, 5 GB logs, 1 GB attachments, 1 uptime monitor, 1 cron monitor, 5 GB application metrics, 10 custom dashboards, CLI and MCP access. No overage beyond the included volume. |
| Team | $29/mo monthly, $26/mo annual | Unlimited | 50,000 errors, 5M spans, 50 session replays, 5 GB logs, 1 GB attachments, 1 uptime monitor, 1 cron monitor, 5 GB application metrics, 20 custom dashboards, 30-day Insights lookback, third-party integrations, $5/mo Seer credit, plus pay-as-you-go overages |
| Business | $89/mo monthly, $80/mo annual | Unlimited | Same baseline telemetry volumes as Team, plus 90-day Insights lookback, unlimited custom dashboards, unlimited metric alerts with anomaly detection, advanced quota management, SAML + SCIM, and HIPAA BAA |
| Enterprise | Custom | Custom | Custom |

Team pay-as-you-go overage examples from the same 2026-12-19 pricing page: from $0.000363/error, $0.0000020/span, $0.00375/replay, and $0.50/GB logs.

Recheck [sentry.io/pricing](https://sentry.io/pricing/) before budgeting. On paid plans, configure quota and spend controls, because usage above the included volume bills pay-as-you-go. The Developer plan does not allow additional volume beyond the included amount.

## Verification

Before production use, verify in an isolated project: a client error, a server error, and an edge error each appear with a readable stack trace and a release tag; a payload containing a test secret is scrubbed; an alert reaches the configured channel; and a release rollback is possible from the deploy that introduced the error.

Also verify:

- CI uploads source maps with a pinned Sentry CLI version and a scoped `SENTRY_AUTH_TOKEN`, without an interactive user login.
- The selected plan's included volumes, sampling rates, and paid-plan quota or spend controls match the ADR. Confirm the paid-plan budget is set before production traffic, and confirm the Developer plan has no overage path beyond its included volume.
- `sentry mcp` and Seer automatic PR creation are off on the production project unless they have been reviewed and explicitly approved.

## Rollback and Recovery

If Sentry volume spikes, lower sampling first, then fix the underlying error. If a secret or personal data reaches Sentry, rotate the secret, request deletion through Sentry's data controls, and record the incident — do not silently leave the data in place.

If a CLI upgrade breaks source-map upload, pin back to the last reviewed CLI version and restore readable stack traces before the next production release. If `sentry mcp` or Seer automatic PR creation was enabled, disable it and revoke any tokens or app access it used.

## Re-Review Triggers

- Sentry plan, pricing, included volume, overage rate, quota, or spend-control change
- Sentry CLI major version, command name, CI auth model, wizard, local telemetry, MCP server, or Seer automatic PR behavior
- SDK major version, source-map upload, scrubbing, sampling, retention, or alert-routing change
- Secret or personal-data leak into Sentry, quota exhaustion, missing production errors, or unexpected overage bill
