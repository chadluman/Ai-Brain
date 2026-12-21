---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-20
review_by: 2027-03-20
risk: R3
tags: [playbook, analytics, experiments, feature-flags, privacy]
sources:
  - https://posthog.com/docs/feature-flags/start-here.md
  - https://posthog.com/pricing
  - https://posthog.com/docs/feature-flags/local-evaluation
  - https://posthog.com/docs/session-replay/privacy
  - https://posthog.com/docs/privacy/data-storage
  - https://posthog.com/docs/experiments/start-here
---

# PostHog Integration

## Scope and Fit

This playbook covers PostHog as the consolidated analytics, feature-flag, experiment, survey, and session-replay choice for a Next.js app: one event model instead of three or four vendors. It is a tool choice, not a new analytics or flag theory: the vault's feature-flag-rollout-design skill covers flag rollout generically, and its analytics and SEO skills cover measurement generically.

Use PostHog when the product needs product analytics, flags, A/B tests, and replay in one SDK, and when its free tier fits (see cost shape). Do not use it as marketing-site analytics alone if privacy positioning matters — Plausible or Umami in the catalog are the cookieless marketing-site choice, and duplicating PostHog events into a second analytics tool is waste.

## Trust Boundary

```text
client / server -> PostHog SDK (project key, public-ish) -> PostHog
PostHog -> flags, experiments, replay, surveys -> product decisions
application code -> scrubbed events only, never raw user data or secrets
```

The project key is not a secret in the same sense as an API key, but events can contain personal data if code is careless. Event design is a privacy decision, not just a tracking decision.

## Prerequisites and Approval Boundaries

- Apply the vault's feature-flag-rollout-design skill for rollout, and its privacy-data-governance skill for what may be tracked.
- Accept an ADR covering the event taxonomy, flag naming, experiment design, replay sampling, and cost (see below).
- Security-review the exact SDK version, event taxonomy, and replay masking configuration before use.
- Enabling production analytics, flags that gate paid features, experiments that change pricing or overlay behaviour, and session replay are R3.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `NEXT_PUBLIC_POSTHOG_KEY` | Public, in client bundle | PostHog project identification |
| `NEXT_PUBLIC_POSTHOG_HOST` | Public config | PostHog host: US Cloud, EU Cloud (Frankfurt, for GDPR data residency), or a first-party reverse proxy |
| `POSTHOG_PERSONAL_API_KEY` | Server secret, if used | Server-side local feature-flag evaluation and private API calls. Never expose to the client. The Go SDK also supports workload identity instead of storing this key |

Use the JS snippet or Next.js SDK, autocapture plus custom events, the feature-flag SDK, an experiment as a flag plus a goal metric, and session replay with masking.

Verified ([local evaluation](https://posthog.com/docs/feature-flags/local-evaluation), 2026-12-20): local evaluation requires a secret API key that must not be used in the frontend or exposed to users. PostHog currently recommends a project secret API key with the `feature_flag:read` scope; a personal API key continues to work. In the Go SDK, a server can use workload identity instead, so it stores no key. Operational recommendation: keep `POSTHOG_PERSONAL_API_KEY` as the vault name for whichever server secret the reviewed SDK version expects, store the value only in the approved server secret store, and never put it in a `NEXT_PUBLIC_` variable.

## Integration Rules

- Design the event taxonomy before instrumenting: one event per meaningful action, with a stable name and a small set of properties. An event added casually in three places with three names is three events, not one.
- Gate paid features with server-side flag checks, not client-side checks alone. A client-side flag that gates a paid feature is a suggestion, not a gate.
- Run experiments as a flag plus a goal metric, and pre-register the goal and the sample size before launching. An experiment whose goal is chosen after seeing the data is a story, not a test. Verified ([experiments start here](https://posthog.com/docs/experiments/start-here), 2026-12-20): experiments are billed with feature-flag requests.
- Mask sensitive fields in session replay, and sample replay deliberately. Unmasked replay of a dashboard that shows revenue, emails, or tokens is a data leak.
- Keep marketing-site analytics separate: use Plausible or Umami for the marketing site, and PostHog for the product. Do not duplicate the same events into both.
- Verified ([experiments start here](https://posthog.com/docs/experiments/start-here), 2026-12-20): an experiment is created in PostHog, then the app checks the experiment's feature flag in code to choose the variant. Do not promise that a non-technical user can ship an experiment without that code check.
- Self-hosting PostHog is heavy in the research run's account. Do not self-host unless there is a specific data-residency or compliance reason, and then budget the operations work explicitly.
- **Data residency and pre-storage privacy.** Verified ([controlling data storage](https://posthog.com/docs/privacy/data-storage), 2026-12-20): PostHog Cloud EU (Frankfurt) is available for GDPR data-storage residency. Realtime Hog transformations can hash PII, anonymize or discard client IPs at the project level, disable default GeoIP enrichment, or drop filtered events before storage. Data that must never reach a third party must still be omitted before collection. Operational recommendation: choose the EU host when residency applies, and treat transformations as a last filter after the event taxonomy has already omitted secrets and unnecessary personal data.
- **Server-side local evaluation and the serverless caveat.** Verified ([local evaluation](https://posthog.com/docs/feature-flags/local-evaluation), 2026-12-20): prefer server-side local evaluation for lower latency and fewer flag API requests. Creating a new client per invocation in serverless, edge, or Lambda runtimes loses the default in-memory flag cache between requests and adds fetches and cold-start latency unless you reuse a shared module or process client, configure an external cache provider, or use remote evaluation. Operational recommendation: on a Next.js serverless or edge route, reuse a module-level client or an external cache, or fall back to remote evaluation, rather than constructing a fresh client on every request.
- **Session replay privacy defaults.** Verified ([session replay privacy](https://posthog.com/docs/session-replay/privacy), 2026-12-20): privacy masking runs client-side (browser or mobile) so masked data is never transmitted over the network. Input elements are masked by default. If selective un-masking is configured via `maskAllInputs: false`, `maskInputOptions`, or `maskInputFn`, keep `password: true` enforced as a minimum. Operational recommendation: treat any un-masking as a reviewed privacy change, and verify password fields stay masked after that change.

## Cost Shape

Verified ([PostHog pricing](https://posthog.com/pricing), 2026-12-20):

- **Free:** `$0`, no credit card required, 1 project, 1-year data retention. Usage stops at free limits, so there are no surprise overage charges. Monthly free allowances: 1M analytics events, 1M feature-flag requests (experiments billed with feature flags), 5,000 session recordings, 100K error-tracking exceptions, 1,500 survey responses, 10 GB logs ingested.
- **Pay-as-you-go:** retains the same monthly free allowances, expands to 6 projects and 2-year data retention, and supports per-product billing limits.

Operational recommendation: check [posthog.com/pricing](https://posthog.com/pricing) for current unit rates above free allowances before budgeting. Do not quote a unit rate from this playbook.

## Verification

Before production use, verify in an isolated project: a custom event arrives with the designed name and properties; a flag gates a feature server-side and client-side consistently; an experiment reports its goal metric; a replay masks a sensitive field; and an event containing a test secret is scrubbed before it leaves the app.

Also verify:

- **EU/US host routing**, when residency applies: the SDK and server calls use the selected region's host (or the approved first-party reverse proxy), and events appear in that region's project rather than the other cloud.
- **Server-side local evaluation cache behavior**, or the remote fallback: a reused module or process client (or an external cache) serves later invocations without a cold definition fetch, and a per-invocation client is not used unless remote evaluation is the chosen path.
- **Client-side replay masking** of input and password fields: a test recording masks input values, and password fields remain masked even if selective un-masking is configured.

## Rollback and Recovery

If analytics volume spikes, lower replay sampling and autocapture scope first, then fix the underlying event spam. If personal data reaches PostHog, use its deletion controls, record the incident, and fix the event taxonomy — do not silently leave the data in place. A flag that gates a paid feature can be rolled back by turning the flag off, but only if the server-side check is the real gate.

## Re-Review Triggers

- Pricing, free-tier allowance, or data-retention changes
- SDK or local-evaluation caching changes
- Session-replay masking default changes
- EU/US data-residency policy changes
