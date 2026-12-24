---
status: draft
owner: Chad Luman
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [project, intake]
sources:
  - https://github.com/chadluman/Streamcontrol
  - https://streamcontrol.studio
---

# Project Intake — Stream Control

Baseline intake for the existing Stream Control product. Facts below were verified on 2026-12-21 against `chadluman/Streamcontrol` `main` at `0822ec4` and the live site `https://streamcontrol.studio`. This note records documentation only. It does not authorize implementation, deployment, billing, or other R3 actions.

Related notes: [Delivery Plan](Delivery%20Plan.md), [ADR-001](ADR-001-monorepo-and-web-stack.md), [ADR-002](ADR-002-identity-and-auth.md), [ADR-003](ADR-003-database-and-orm.md), [ADR-004](ADR-004-billing-and-payments.md). Delivery follows [Web Application Delivery](../../40-Playbooks/Web%20Application%20Delivery.md).

## Evidence classes

| Class | Meaning in this intake |
|---|---|
| implemented | Present in `main` at `0822ec4`, or observed on the live site on 2026-12-21 |
| tested | Directly checked on 2026-12-21, with the check named |
| inferred | Reasonable reading of verified facts; not independently re-proven here |
| pending | Unknown, unverified, or still open in issues, PRs, or owner sign-off |

## Product Brief

- Problem to solve: **pending** owner wording. **inferred** from the live Control Room, desktop shell, and open issues #1–#8: creators need one operations console for stream control, alerts, goals, widgets, automations, audience activity, and later authorized platform adapters.
- Target users: **pending** owner confirmation. **inferred**: livestream creators and their workspace members.
- Core user journey: **implemented** public site at `https://streamcontrol.studio`; signed-out `/app/control-room?demo=true` returns HTTP 200. **tested** 2026-12-21. **pending**: signed-out `/app/control-room` and `/account` currently return HTTP 404 (`x-clerk-auth-reason: protect-rewrite`) instead of redirecting to `/sign-in` (Batch-1 `SC-2`).
- Desired outcome: **pending** owner sign-off on this intake. Open issues #1–#8 describe production provisioning, enforcing entitlements, durable product data, authorized platform adapters, hosted overlays, signed desktop distribution, and live billing/ops.
- Measurable success: **pending**. No success metrics were in the 2026-12-21 verified fact set.
- Explicitly out of scope: **pending** owner confirmation. **implemented** constraints already recorded in issues: TikTok remains a permanent mock adapter (#4); Twitch, Kick, and YouTube adapters are planned only (#5); Clerk Production cutover is R3 (#1); Stripe live billing is R3 (#8).

## Delivery Stage

- Stage: **inferred** `MVP` with a live hosted foundation and incomplete production identity, entitlements, persistence, adapters, overlays, desktop signing, and billing. Not regulated production.
- Target date: **pending**
- Budget range: **pending**. **implemented** from Issue #8: Vercel and Neon are on free plans.
- Expected lifespan: **pending**
- Team size and relevant skills: **pending**. Owner recorded here: Chad Luman.
- Maintenance owner and capacity: **pending**. Owner: Chad Luman.

## Product Surfaces

- Web: **implemented** Next.js app hosted for `https://streamcontrol.studio`. See [ADR-001](ADR-001-monorepo-and-web-stack.md).
- iOS: **pending** / not in the verified fact set.
- Android: **pending** / not in the verified fact set.
- Desktop: **implemented** Electron 45 app in `apps/desktop`. Issue #7: packaging and updater exist; no production signing certificate or release host.
- Other clients or integrations: **implemented** reserved `apps/overlay-renderer`; overlays currently use signed URLs and in-memory SSE (Issue #6). TikTok adapter is a permanent mock (Issue #4). Twitch, Kick, and YouTube adapters are planned only (Issue #5).
- Required browsers, devices, or OS versions: **pending**. Root toolchain requires Node.js `>= 24`.
- SEO, accessibility, localization, or app-store requirements: **pending**. **tested** 2026-12-21 live-site defects: `/favicon.ico` returns 404; 404 pages emit duplicate robots meta tags; `apps/web/public/brand/stream-control-logo.png` is 659,529 bytes.

## Experience and Design

- What users must understand, feel, and accomplish: **pending**
- Existing brand, design system, content, and approved assets: **implemented** logo at `apps/web/public/brand/stream-control-logo.png` (659,529 bytes). Broader brand system: **pending** this intake.
- Desired tone or design characteristics: **pending**
- Reference products and the specific working aspects worth studying: **pending**
- Anti-references or styles to avoid: **pending**
- Content density, data extremes, and important empty/loading/error states: **pending**
- Motion, theming, iconography, imagery, or interaction requirements: **pending**
- Usability research, design review, and visual-quality expectations: **pending**

## Functional Capabilities

- Authentication and authorization: **implemented** `@clerk/nextjs` 7.9.23; route protection in `apps/web/src/proxy.ts`; Clerk currently in Development mode. **tested** 2026-12-21: signed-out protected routes rewrite to 404. Production cutover is R3 (Issue #1). See [ADR-002](ADR-002-identity-and-auth.md).
- User or organization management: **pending** Issue #1 (signup to organization, workspace, and membership). Draft PR #9 (`add/production-provisioning`, `7582b95`) addresses the development provisioning flow; Clerk Production cutover remains R3.
- Data and content: **implemented** Neon + Drizzle foundation, migrations `0000`–`0004`. **pending** product tables for goals, alerts, widgets, automations, and audience (Issue #3). See [ADR-003](ADR-003-database-and-orm.md).
- Search: **pending**
- Realtime or collaboration: **implemented** overlay path uses signed URLs and in-memory SSE (Issue #6). Hosted multi-instance transport is **pending**.
- Offline behavior and synchronization: **pending**
- Files, images, video, or other media: **pending** beyond the oversized logo noted above.
- Notifications: **pending**
- External APIs, webhooks, or SDKs: **implemented** Clerk, Neon, Stripe foundation. Platform adapters remain mock or planned (Issues #4 and #5).
- AI features: **pending** / not in the verified fact set.
- Payments, subscriptions, credits, marketplace, or other economic systems: **implemented** Stripe `23.1.0` with `STRIPE_BILLING_MODE=disabled` by default. Live billing is R3 (Issue #8). Entitlements that enforce plans, seats, roles, and permissions are **pending** (Issue #2; unmerged `add/entitlements` at `dd27d3f`). See [ADR-004](ADR-004-billing-and-payments.md).
- Administration, support, and moderation: **pending**
- Analytics and experimentation: **pending**

## Data and Trust

- Main data entities: **implemented** Neon + Drizzle foundation with migrations `0000`–`0004`. **pending** goals, alerts, widgets, automations, and audience persistence (Issue #3).
- Data sensitivity: **inferred** account identity, workspace membership, and later billing records. Classification beyond that is **pending**.
- Personal or regulated data: **pending** owner classification. Clerk identity is in use in Development mode.
- Retention and deletion requirements: **pending**
- Residency or geographic restrictions: **pending**
- Backup and recovery objectives: **pending**. Issue #8: no production backup policy.
- Important trust boundaries: **implemented** Clerk route protection; server-side database access expected via Neon. Secret values are not recorded here. Approved storage locations for credentials remain **pending** documentation in a service playbook.
- Known abuse, fraud, safety, or security risks: **tested** 2026-12-21 signed-out protected-route 404s. **pending** production security-header deploy to `main` (R3, not authorized). Entitlements do not yet enforce (Issue #2).

## Quality and Operations

- Expected users, traffic, or workload: **pending**
- Latency and performance targets: **pending**. Oversized logo is a known live-site polish item.
- Availability and recovery targets: **pending**
- Scaling expectations: **pending**. Overlay transport is currently in-memory SSE (Issue #6).
- Logging, monitoring, and alerting needs: **pending**
- Support and incident-response expectations: **pending**
- CI: **implemented** root scripts `corepack pnpm lint`, `typecheck`, `test`, and `build`. **tested** 2026-12-21: no `.github/workflows/` exists yet (Batch-1 `SC-1`).

## Constraints and Preferences

- Required technology, provider, or integration: **implemented** baseline stack recorded in ADR-001 through ADR-004: pnpm 11.22.0, Turborepo 2.10.11, Next.js 16.4.3, React 19.2.8, Tailwind CSS 4.3.3, TypeScript 6.0.3, Zod 4.6.7, Vitest 4.1.12, Vercel hosting, Clerk, Neon, Drizzle, Stripe.
- Technology or provider to avoid: **pending**
- Hosting or deployment constraints: **implemented** live host `https://streamcontrol.studio` on Vercel. Plan upgrades are R3 and not authorized.
- Open-source, portability, or data-export requirements: **pending**
- Legal, privacy, security, accessibility, or industry obligations: **pending** qualified review. Payments remain disabled.
- Cost ceiling or cost-sensitive behaviors: **pending**. Current Vercel/Neon free plans are recorded in Issue #8.

## Current repository state (verified 2026-12-21)

- Repository: `https://github.com/chadluman/Streamcontrol`
- Default branch: `main` at `0822ec4` (2026-11-01)
- Live site: `https://streamcontrol.studio`
- Open draft PR #9: `add/production-provisioning` at `7582b95`, addressing Issue #1 development provisioning; Vercel preview green; automated checks not run by the author; Clerk Production cutover left as R3
- Unmerged branch with no PR: `add/entitlements` at `dd27d3f` (Issue #2); Vercel preview failed, likely missing `./entitlements` re-exports in `packages/database/src/index.ts` and `packages/contracts/src/index.ts`; overlaps `apps/web/src/app/(auth)/account/page.tsx` with PR #9
- Open issues #1–#8, all created 2026-11-02, mapped in [Delivery Plan](Delivery%20Plan.md)

## Assumptions

| Assumption | Confidence | How to validate | Impact if wrong |
|---|---:|---|---|
| The live site is served from the Vercel project connected to this repository | Medium | Confirm the Vercel project, production deployment, and `main` SHA with Chad | Hosting ADR and release path would be wrong |
| Clerk remains in Development mode on the live site | Medium | Check the Clerk instance mode in the provider dashboard; do not copy keys | Production auth risk would be understated or overstated |
| `add/entitlements` preview failure is caused by missing `./entitlements` re-exports | Medium | Inspect the failed preview logs and the two `index.ts` files on `dd27d3f` | SC-3 could miss the real build break |
| Product goals, alerts, widgets, automations, and audience data are still session-local | High | Confirm Issue #3 against current `main` schema and UI writes | Persistence work could be duplicated or skipped |
| Free Vercel and Neon plans are still in use | Medium | Confirm current plans in provider dashboards without recording secrets | Cost and backup assumptions would be stale |

## Decision-Changing Questions

List only unanswered questions that could materially change architecture, cost, risk, or scope.

- Does Chad accept this baseline intake, the four baseline ADRs, and the Batch-1 task order?
- Should `add/entitlements` (`dd27d3f`) be repaired and opened as a PR before or after draft PR #9, given the `account/page.tsx` overlap?
- When, if ever, should Clerk Production cutover, Stripe live mode, paid Vercel/Neon plans, production security-header deploy, real data migrations, or stale-branch deletion be authorized as R3?
- What measurable success criteria and delivery stage should replace the inferred MVP label?

## Next Deliverables

- [ ] Risk classification — initial R0–R3 boundaries are drafted in the Delivery Plan; owner sign-off pending
- [ ] Architecture proposal — baseline stack recorded; not a fresh option comparison
- [ ] Candidate comparison — not run for this onboarding; existing `main` stack recorded as accepted baseline ADRs
- [x] Material ADRs — ADR-001 through ADR-004 drafted as baseline records of `main` `0822ec4`
- [ ] Thin vertical-slice plan — core web/auth/DB foundation is live; CI and entitlements remain in progress
- [ ] External accounts, costs, and approval boundaries — R3 items listed; none authorized yet
- [ ] Chad sign-off on this draft intake
