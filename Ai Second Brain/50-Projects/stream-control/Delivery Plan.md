---
status: draft
owner: Chad Luman
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [project, delivery]
sources:
  - https://github.com/chadluman/Streamcontrol
  - https://streamcontrol.studio
---

# Delivery Plan — Stream Control

This plan tracks Stream Control against [Web Application Delivery](../../40-Playbooks/Web%20Application%20Delivery.md). Intake facts live in [Project Intake](Project%20Intake.md). Baseline stack records: [ADR-001](ADR-001-monorepo-and-web-stack.md), [ADR-002](ADR-002-identity-and-auth.md), [ADR-003](ADR-003-database-and-orm.md), [ADR-004](ADR-004-billing-and-payments.md).

This note does not authorize R3 actions. Phase states use only `not-started`, `active`, `blocked`, or `complete`.

## Delivery State

| Phase | State | Owner | Evidence | Blocking decision |
|---|---|---|---|---|
| Discover | active | Chad Luman | Baseline intake drafted for existing repo: [Project Intake](Project%20Intake.md) | Awaiting Chad's sign-off |
| Decide | active | Architect | Baseline ADRs 001–004 drafted for existing stack on `main` `0822ec4` | Chad acceptance of baseline ADRs |
| Prove | active | Architect | Core web/auth/DB foundation live at `https://streamcontrol.studio`; CI and entitlements in progress | CI workflow and entitlements build still open |
| Build | active | Frontend / Backend / QA & Release | Batch-1 R2 quick wins underway; open issues #1–#8 mapped below | SC-1 through SC-4 completion |
| Qualify | not-started |  |  | Prove and Build exit evidence |
| Release | not-started |  |  | Qualification plus explicit R3 authorization |
| Operate | not-started |  |  | Release |
| Handoff | not-started |  |  | Operate |

## Batch-1 Task Tracker

| ID | Task | Owner | Risk | Status |
|---|---|---|---|---|
| SC-1 | Add GitHub Actions PR CI workflow (`lint`, `typecheck`, `test`, `build`) | QA & Release | R2 | assigned |
| SC-2 | Fix signed-out protected route redirects in `apps/web/src/proxy.ts` (`/app/control-room`, `/account` -> `/sign-in` instead of 404). PR: https://github.com/chadluman/Streamcontrol/pull/12 | Frontend | R2 | in-review |
| SC-3 | Fix build/exports and open PR for `add/entitlements` (`dd27d3f`, Issue #2; overlaps `account/page.tsx` with draft PR #9). PR: https://github.com/chadluman/Streamcontrol/pull/11 | Backend (review: QA & Release) | R2 | in-review |
| SC-4 | Ai-Brain project onboarding (Intake, Delivery Plan, baseline ADRs) | Architect | R2 | in-progress |

Next R2 backlog items queued after SC-1–SC-4:

- Verify draft PR #9 (`add/production-provisioning`) in dev
- Live-site polish: `/favicon.ico` 404, duplicate robots meta tags on 404 pages, oversized 659 KB logo `apps/web/public/brand/stream-control-logo.png`, outdated README

## Open Issues and PRs Mapping

Repository: `chadluman/Streamcontrol`. Issues #1–#8 were created 2026-11-02. Mapping verified 2026-12-21.

| Item | Title / ref | Maps to | Notes |
|---|---|---|---|
| Issue #1 | Production provisioning: Clerk Production + signup to organization, workspace, and membership | Draft PR #9; R3 for Clerk Production | Dev provisioning flow is in PR #9; Production cutover is not authorized |
| Issue #2 | Entitlements: plans, seats, roles, and permissions that actually enforce | Unmerged `add/entitlements` `dd27d3f`; SC-3 | No PR yet; Vercel preview failed; overlaps `apps/web/src/app/(auth)/account/page.tsx` with PR #9 |
| Issue #3 | Durable persistence: goals, alerts, widgets, automations, and audience data | ADR-003 follow-up | Product tables still pending; migrations `0000`–`0004` are the current foundation |
| Issue #4 | Authorized TikTok adapter (currently permanent mock adapter) | Later Build increment | Mock adapter remains in place |
| Issue #5 | Twitch, Kick, and YouTube adapters (planned only) | Later Build increment | Planned only |
| Issue #6 | Hosted overlay transport (currently signed URLs + in-memory SSE; `apps/overlay-renderer` reserved) | Later Build increment | Reserved app is not a hosted transport |
| Issue #7 | Signed desktop distribution (Electron 45 packaging/updater exists; no production signing cert or release host) | Later Release / R3 | Signing certificate and release host not present |
| Issue #8 | Live billing and production ops (Stripe disabled; Vercel/Neon free plans; no production backup policy; R3) | ADR-004; R3 log | Live billing and paid-plan changes are not authorized |
| Draft PR #9 | `add/production-provisioning` `7582b95` | Issue #1 | Vercel preview green; automated checks not run by author; Clerk Production cutover left as R3 |

## R3 Authorization Log

None of the following items are authorized.

| Item | Related record | Status |
|---|---|---|
| Clerk Production cutover | Issue #1; ADR-002 | Not authorized |
| Production security-header deploy to `main` | Live production change | Not authorized |
| Stripe live mode and paid billing | Issue #8; ADR-004 | Not authorized |
| Vercel/Neon paid plans or domain changes | Issue #8 | Not authorized |
| Real data migrations | Issue #3 and later persistence work | Not authorized |
| Deleting stale branches | Repository cleanup | Not authorized |

## Links

- [Project Intake](Project%20Intake.md)
- [ADR-001 — Monorepo and web stack](ADR-001-monorepo-and-web-stack.md)
- [ADR-002 — Identity and auth](ADR-002-identity-and-auth.md)
- [ADR-003 — Database and ORM](ADR-003-database-and-orm.md)
- [ADR-004 — Billing and payments](ADR-004-billing-and-payments.md)
- [Projects Map](../Projects%20Map.md)
- [Web Application Delivery](../../40-Playbooks/Web%20Application%20Delivery.md)
