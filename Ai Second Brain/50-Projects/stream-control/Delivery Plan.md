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

This note does not authorize R3 actions. Phase states use only `not-started`, `active`, `blocked`, or `complete`. Tracker statuses recorded 2026-12-21 use `assigned`, `in-review`, and `verified`.

## Delivery State

| Phase | State | Owner | Evidence | Blocking decision |
|---|---|---|---|---|
| Discover | active | Chad Luman | Baseline intake drafted for existing repo: [Project Intake](Project%20Intake.md) | Awaiting Chad's sign-off |
| Decide | active | Architect | Baseline ADRs 001–004 drafted for existing stack on `main` `0822ec4` | Chad acceptance of baseline ADRs |
| Prove | active | Architect | Core web/auth/DB foundation live at `https://streamcontrol.studio`; Batch-1 CI, signed-out redirects, and entitlements foundation verified 2026-12-21 on Streamcontrol `main` `69dfa43` | Remaining Prove evidence after Batch-2 |
| Build | active | Frontend / Backend / QA & Release | Batch-1 `SC-1`–`SC-4` verified; Batch-2 `SC-5`–`SC-8` tracked below; open issues #1–#8 mapped below | SC-5, SC-6, and SC-8 completion; Issue #1 and Issue #2 remain open |
| Qualify | not-started |  |  | Prove and Build exit evidence |
| Release | not-started |  |  | Qualification plus explicit R3 authorization |
| Operate | not-started |  |  | Release |
| Handoff | not-started |  |  | Operate |

## Batch-1 Task Tracker

Verified 2026-12-21. All four Batch-1 items are `verified`.

| ID | Task | Owner | Risk | Status |
|---|---|---|---|---|
| SC-1 | GitHub Actions PR CI (`lint`, `typecheck`, `test`, `build`). [PR #10](https://github.com/chadluman/Streamcontrol/pull/10) merged to `main` (`fa14445`); peer-reviewed by Backend (`e5fa573`), CI green, subsequently verified running automatically on PR #9 and PR #13. | QA & Release | R2 | verified |
| SC-2 | Signed-out protected route redirects in `proxy.ts`. [PR #12](https://github.com/chadluman/Streamcontrol/pull/12) merged to `main` (`69dfa43`); QA & Release approved (`3865547`) and verified live on `https://streamcontrol.studio` (`dpl_6etBpLdg3ZHfk5kLnZfwdzTTXfQZ`: `GET /account` -> `307 /sign-in?redirect_url=...`, `GET /app/control-room` -> `307 /sign-in?redirect_url=...`, `GET /app/control-room?demo=true` -> `200`). | Frontend | R2 | verified |
| SC-3 | Server-enforced entitlements, Issue #2 foundation. [PR #11](https://github.com/chadluman/Streamcontrol/pull/11) merged to `main` (`0322614`); QA & Release approved (`036cd95`) and verified live on `https://streamcontrol.studio` (`GET /api/account/entitlements` signed-out -> `401` JSON, `POST /api/billing/checkout` signed-out -> `401` JSON). Issue #2 remains open pending SC-8 follow-ups. | Backend (review: QA & Release) | R2 | verified |
| SC-4 | Ai-Brain project onboarding (Intake, Delivery Plan, baseline ADRs). [Ai-Brain PR #39](https://github.com/chadluman/Ai-Brain/pull/39) merged to `main` (`8e9b558`) after QA & Release approval (`2e9df73`). | Architect | R2 | verified |

## Batch-2 Task Tracker

Recorded 2026-12-21.

| ID | Task | Owner | Risk | Status |
|---|---|---|---|---|
| SC-5 | Rebase, resolve conflicts, and verify dev provisioning [PR #9](https://github.com/chadluman/Streamcontrol/pull/9) (Issue #1 dev flow) | Backend | R2 (Clerk Production remains R3) | in-review ([PR #9](https://github.com/chadluman/Streamcontrol/pull/9), 2026-12-21 handoff head `3132beb`, CI & Vercel green, handed to QA & Release; current head `8247683`) |
| SC-6 | Live-site polish and README cleanup: `/favicon.ico`, single `noindex` on 404s, logo 659 KB -> 225 KB, README update | Frontend | R2 | in-review ([PR #13](https://github.com/chadluman/Streamcontrol/pull/13), head `1385172`, CI & Vercel green, handed to QA & Release) |
| SC-7 | Post-deploy live verification of Batch-1 on `streamcontrol.studio` | QA & Release | R0 | verified (all 5 HTTP probes passed on `dpl_6etBpLdg3ZHfk5kLnZfwdzTTXfQZ` / `69dfa43` at 2026-12-21 ~6:46 PM CT) |
| SC-8 | Issue #2 follow-up: org-owner plan resolution in `entitlements.ts`, deterministic `ORDER BY`, loader/route tests | Backend | R2 | assigned |

## Open Issues and PRs Mapping

Repository: `chadluman/Streamcontrol`. Issues #1–#8 were created 2026-11-02. Mapping verified 2026-12-21.

| Item | Title / ref | Maps to | Notes |
|---|---|---|---|
| Issue #1 | Production provisioning: Clerk Production + signup to organization, workspace, and membership | [PR #9](https://github.com/chadluman/Streamcontrol/pull/9); SC-5; R3 for Clerk Production | PR #9 (`3132beb` at the 2026-12-21 QA handoff) is ready for review (`draft: false`), CI green, in QA review. Later review-fix head `8247683` is on the PR. Clerk Production activation remains R3 and is not authorized. |
| Issue #2 | Entitlements: plans, seats, roles, and permissions that actually enforce | [PR #11](https://github.com/chadluman/Streamcontrol/pull/11) merged (`0322614`); SC-3; SC-8 | PR #11 merged (`0322614`). Issue #2 remains open. SC-8 is assigned to Backend for org-owner plan resolution and remaining enforcement/tests. |
| Issue #3 | Durable persistence: goals, alerts, widgets, automations, and audience data | ADR-003 follow-up | Product tables still pending; migrations `0000`–`0004` are the current foundation |
| Issue #4 | Authorized TikTok adapter (currently permanent mock adapter) | Later Build increment | Mock adapter remains in place |
| Issue #5 | Twitch, Kick, and YouTube adapters (planned only) | Later Build increment | Planned only |
| Issue #6 | Hosted overlay transport (currently signed URLs + in-memory SSE; `apps/overlay-renderer` reserved) | Later Build increment | Reserved app is not a hosted transport |
| Issue #7 | Signed desktop distribution (Electron 45 packaging/updater exists; no production signing cert or release host) | Later Release / R3 | Signing certificate and release host not present |
| Issue #8 | Live billing and production ops (Stripe disabled; Vercel/Neon free plans; no production backup policy; R3) | ADR-004; R3 log | Live billing and paid-plan changes are not authorized |
| PR #9 | `add/production-provisioning`; 2026-12-21 handoff `3132beb`; later head `8247683` | Issue #1; SC-5 | Ready for review (`draft: false`); CI green on `3132beb`; in QA review. Clerk Production cutover remains R3. |
| PR #13 | Live-site polish and README cleanup; head `1385172` | SC-6 | CI & Vercel green; handed to QA & Release |

## R3 Authorization Log

Chad Luman's explicit production-deploy approvals on 2026-12-21 are recorded below. Remaining listed R3 items stay **not yet authorized**. This note does not authorize R3 actions.

### Authorized 2026-12-21

| When | Action | Evidence |
|---|---|---|
| 2026-12-21 ~6:10 PM CT | Approved merging Streamcontrol [PR #11](https://github.com/chadluman/Streamcontrol/pull/11) (`036cd95` -> `0322614`) to `main` (Vercel production deploy) | Chad Luman explicit R3 approval |
| 2026-12-21 ~6:44 PM CT | Approved merging Streamcontrol [PR #10](https://github.com/chadluman/Streamcontrol/pull/10) (`e5fa573` -> `fa14445`) and [PR #12](https://github.com/chadluman/Streamcontrol/pull/12) (`3865547` -> `69dfa43`) to `main` (Vercel production deploy) | Chad Luman explicit R3 approval |

### Not yet authorized

| Item | Related record | Status |
|---|---|---|
| Clerk Production cutover | Issue #1; ADR-002 | Not yet authorized |
| Production security-header deploy to `main` | Live production change | Not yet authorized |
| Stripe live mode and paid billing | Issue #8; ADR-004 | Not yet authorized |
| Vercel/Neon paid plans or domain changes | Issue #8 | Not yet authorized |
| Real data migrations | Issue #3 and later persistence work | Not yet authorized |
| Deleting stale branches | Repository cleanup | Not yet authorized |

## Links

- [Project Intake](Project%20Intake.md)
- [ADR-001 — Monorepo and web stack](ADR-001-monorepo-and-web-stack.md)
- [ADR-002 — Identity and auth](ADR-002-identity-and-auth.md)
- [ADR-003 — Database and ORM](ADR-003-database-and-orm.md)
- [ADR-004 — Billing and payments](ADR-004-billing-and-payments.md)
- [Projects Map](../Projects%20Map.md)
- [Web Application Delivery](../../40-Playbooks/Web%20Application%20Delivery.md)
