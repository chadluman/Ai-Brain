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

# ADR-002 — Identity and auth

## Status

Proposed

Baseline record of existing `main` implementation, pending Chad's acceptance. Authentication is already present on `chadluman/Streamcontrol` `main` at `0822ec4`. Clerk Production cutover is out of scope for this record and remains R3.

## Context

Stream Control uses Clerk for authentication. Route protection lives in `apps/web/src/proxy.ts`. The live site is `https://streamcontrol.studio`. Issue #1 covers production provisioning: Clerk Production plus signup to organization, workspace, and membership.

Verified 2026-12-21:

- `@clerk/nextjs` 7.9.23
- Clerk currently in Development mode
- Signed-out `/app/control-room` and `/account` return HTTP 404 with `x-clerk-auth-reason: protect-rewrite`
- `/app/control-room?demo=true` returns HTTP 200
- Draft PR #9 (`add/production-provisioning`, `7582b95`) addresses the development provisioning flow; automated checks were not run by the author; Clerk Production cutover was left as R3

Unmerged Streamcontrol [PR #22](https://github.com/chadluman/Streamcontrol/pull/22) proposes `@clerk/nextjs` `7.9.23` -> `7.9.26` for GHSA-wpqf-h9rq-rg73. The new transitive UI packages from that bump are recorded in the draft [Clerk Mosaic 0.24.0 and Floating UI Security Review](../../20-Catalog/Reviews/Clerk%20Mosaic%200.24.0%20and%20Floating%20UI%20Security%20Review.md). This ADR still records the `main` baseline at `@clerk/nextjs` 7.9.23.

Secret names used by the app include `CLERK_SECRET_KEY` and `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`. Values are not recorded here.

## Decision Drivers

- Record the identity provider already integrated on `main`
- Separate Development-mode operation from Production cutover
- Keep demo-mode Control Room reachable without treating protected-route 404s as acceptable

## Non-Negotiable Gates

- Clerk Production cutover requires explicit R3 authorization immediately before the change
- Secret values stay out of this vault
- Production keys, if later created, must not be committed

## Options Considered

| Option | Evidence verified on | Key strengths | Key weaknesses | Gate result |
|---|---|---|---|---|
| Keep Clerk via `@clerk/nextjs` 7.9.23 with protection in `apps/web/src/proxy.ts` | 2026-12-21 | Already implemented on `main`; live site uses Clerk protection | Development mode only; signed-out protected routes currently 404 | pass |
| Replace Clerk during onboarding | 2026-12-21 | Could reopen provider choice | No comparison evidence; would expand scope | fail |
| Cut over to Clerk Production as part of this baseline | 2026-12-21 | Needed for real production signup | R3; Issue #1 still open; not authorized | fail |

## Evidence

Verified facts, 2026-12-21:

- `apps/web` depends on `@clerk/nextjs` 7.9.23
- `apps/web/src/proxy.ts` uses Clerk middleware, protects `/account` and non-demo `/app/` routes, and sets `signInUrl` to `/sign-in`
- Live-site checks: signed-out `/app/control-room` and `/account` return HTTP 404 (`x-clerk-auth-reason: protect-rewrite`)
- Issue #1 remains open: Clerk is not on a completed Production provisioning path

See [Clerk Integration](../../40-Playbooks/Clerk%20Integration.md) for provider procedure. That playbook does not authorize Production cutover.

## Decision

Keep Clerk as the Stream Control identity provider:

- Package: `@clerk/nextjs` 7.9.23
- Route protection: `apps/web/src/proxy.ts`
- Current mode: Development
- Production cutover: R3, not authorized

Scope: Stream Control authentication baseline only. Entitlements enforcement is Issue #2 and is not decided here.

## Consequences

### Benefits

- Auth work can cite the current Clerk integration and known live-site defect
- Production cutover stays gated

### Costs and Tradeoffs

- Development mode is not production identity
- Signed-out users currently see 404 instead of `/sign-in` on `/app/control-room` and `/account` (SC-2)

### Risks and Mitigations

| Risk | Likelihood/impact | Mitigation | Owner |
|---|---|---|---|
| Signed-out protected routes return 404 | High / Medium | SC-2 fixes redirects in `apps/web/src/proxy.ts` | Frontend |
| Accidental Clerk Production cutover | Low / High | R3 log in the Delivery Plan; no authorization yet | Chad Luman |
| Draft PR #9 merged without local lint/typecheck/test/build | Medium / High | Verify PR #9 in dev after SC-1; do not treat preview green as full qualification | QA & Release |

## Cost and Operations

- Initial cost assumptions: Clerk is already integrated; this ADR is documentation only
- Ongoing cost model: pending current Clerk plan confirmation; do not record account secrets
- Operational burden: environment-separated Clerk keys; Development vs Production instances
- Monitoring and cost controls: pending

## Exit Strategy

- Portability boundary: session and user identity currently depend on Clerk
- Export or migration path: a later ADR would be required to change identity providers
- Replacement triggers: Clerk Production cannot meet domain, session, or recovery requirements after Issue #1 work
- Expected switching cost: high once production users exist

## Validation

- Proof of concept or benchmark needed: SC-2 signed-out redirect check; later Issue #1 production qualification after R3 authorization
- Success threshold: signed-out `/app/control-room` and `/account` redirect to `/sign-in`; demo route remains reachable
- Result and evidence: 2026-12-21 live checks still show the 404 rewrite; demo route returns 200

## Re-Evaluation

- Review date: 2027-03-21
- Triggering events: Clerk Production cutover, `@clerk/nextjs` major change, proxy matcher change, Issue #1 completion
- Supersedes or is superseded by: none

## Links

- [Project Intake](Project%20Intake.md)
- [Delivery Plan](Delivery%20Plan.md)
- [ADR-001](ADR-001-monorepo-and-web-stack.md)
- [ADR-003](ADR-003-database-and-orm.md)
- [Clerk Integration](../../40-Playbooks/Clerk%20Integration.md)
- [Clerk Mosaic 0.24.0 and Floating UI Security Review](../../20-Catalog/Reviews/Clerk%20Mosaic%200.24.0%20and%20Floating%20UI%20Security%20Review.md)
