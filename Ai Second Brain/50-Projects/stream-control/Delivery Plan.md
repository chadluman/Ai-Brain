---
status: draft
owner: Chad Luman
created: 2026-12-21
last_verified: 2026-12-31
review_by: 2027-03-21
risk: R0
tags: [project, delivery]
sources:
  - https://github.com/chadluman/Streamcontrol
  - https://streamcontrol.studio
---

# Delivery Plan — Stream Control

This plan tracks Stream Control against [Web Application Delivery](../../40-Playbooks/Web%20Application%20Delivery.md). Intake facts live in [Project Intake](Project%20Intake.md). Baseline stack records: [ADR-001](ADR-001-monorepo-and-web-stack.md), [ADR-002](ADR-002-identity-and-auth.md), [ADR-003](ADR-003-database-and-orm.md), [ADR-004](ADR-004-billing-and-payments.md). Goals and alerts persistence draft: [ADR-005](ADR-005-workspace-goals-and-alerts.md). Hosted overlay transport: [ADR-006](ADR-006-hosted-overlay-transport.md) (Accepted 2026-12-31). Authorized TikTok LIVE adapter: [ADR-007](ADR-007-tiktok-live-adapter.md) (Accepted 2026-12-31).

This note does not authorize R3 actions. Phase states use only `not-started`, `active`, `blocked`, or `complete`. Tracker statuses recorded 2026-12-21 use `assigned`, `in-review`, and `verified`.

## Delivery State

| Phase | State | Owner | Evidence | Blocking decision |
|---|---|---|---|---|
| Discover | active | Chad Luman | Baseline intake drafted for existing repo: [Project Intake](Project%20Intake.md) | Awaiting Chad's sign-off |
| Decide | active | Architect | Baseline ADRs 001–004 drafted for existing stack on `main` `0822ec4`; [ADR-005](ADR-005-workspace-goals-and-alerts.md) drafted from Streamcontrol [PR #17](https://github.com/chadluman/Streamcontrol/pull/17); [ADR-006](ADR-006-hosted-overlay-transport.md) and [ADR-007](ADR-007-tiktok-live-adapter.md) Accepted 2026-12-31 | Chad acceptance of baseline ADRs and ADR-005 |
| Prove | active | Architect | Core web/auth/DB foundation live at `https://streamcontrol.studio`; Batch-1 and Batch-2 code verified 2026-12-21; production `main` `7088d2c` (`dpl_A3B2MK22z3pddqCUW8YkSVxNwuq1`) after Streamcontrol [PR #29](https://github.com/chadluman/Streamcontrol/pull/29) | Signed-in provisioning still untested |
| Build | active | Frontend / Backend / QA & Release | Batch-1 `SC-1`–`SC-4` and Batch-2 `SC-5`–`SC-8` verified; Issues #1–#3 remain open; open PRs #17, #19, #21, #23, #27, #30, and #31 | Issue #1 Clerk Production remains R3; applying migrations `0005`–`0009` remains R3 |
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

Verified 2026-12-21 (America/Chicago). GitHub states checked 2026-12-21 evening CT.

| ID | Task | Owner | Risk | Status |
|---|---|---|---|---|
| SC-5 | Dev org/workspace provisioning, Issue #1. [PR #9](https://github.com/chadluman/Streamcontrol/pull/9) merged to `main` (`272f294`) 2026-12-21 ~9:48 PM CT by Chad Luman; Vercel production `dpl_F4T9ksUpASL2LCZyDGipEh9ik8M9` READY. Clerk Production remains R3. Signed-in provisioning is untested. | Backend | R2 (Clerk Production remains R3) | verified |
| SC-6 | Live-site polish and README cleanup. [PR #13](https://github.com/chadluman/Streamcontrol/pull/13) merged to `main` (`b91801f`) 2026-12-21 ~11:24 PM CT by Chad Luman; Vercel production `dpl_2kccJ8CFphQ3AtbqGzvYwTzcbbtE` READY. | Frontend | R2 | verified |
| SC-7 | Post-deploy live verification of Batch-1 on `streamcontrol.studio` | QA & Release | R0 | verified (all 5 HTTP probes passed on `dpl_6etBpLdg3ZHfk5kLnZfwdzTTXfQZ` / `69dfa43` at 2026-12-21 ~6:46 PM CT) |
| SC-8 | Issue #2 follow-up: org-owner plan resolution in `entitlements.ts`, deterministic `ORDER BY`, loader/route tests. [PR #14](https://github.com/chadluman/Streamcontrol/pull/14) merged to `main` (`255c13c`) 2026-12-21 ~11:24 PM CT by Chad Luman; Vercel production `dpl_GeFyKkxJwS1SFQnpMXKCCXfay86e` READY. Issue #2 remains open. | Backend | R2 | verified |

## 2026-12-21 evening production record

Recorded 2026-12-21 (America/Chicago). Chad Luman approved and merged Streamcontrol PRs #9, #13, #14, and #15; each merge deployed to production.

| PR | Merge | When (CT) | Production deploy |
|---|---|---|---|
| [#9](https://github.com/chadluman/Streamcontrol/pull/9) | `272f294` | 2026-12-21 ~9:48 PM | `dpl_F4T9ksUpASL2LCZyDGipEh9ik8M9` READY |
| [#13](https://github.com/chadluman/Streamcontrol/pull/13) | `b91801f` | 2026-12-21 ~11:24 PM | `dpl_2kccJ8CFphQ3AtbqGzvYwTzcbbtE` READY |
| [#14](https://github.com/chadluman/Streamcontrol/pull/14) | `255c13c` | 2026-12-21 ~11:24 PM | `dpl_GeFyKkxJwS1SFQnpMXKCCXfay86e` READY |
| [#15](https://github.com/chadluman/Streamcontrol/pull/15) | `2a9bb70` | 2026-12-21 ~11:32 PM | `dpl_6fdeZvW87UZeP1BVewZEjDU2mLSs` READY; aliases include `streamcontrol.studio` |

Current production `main` is `2a9bb70`. [PR #15](https://github.com/chadluman/Streamcontrol/pull/15) blanked `VOICEMOD_CLIENT_KEY` and `TIKTOK_CLIENT_ID` in `.env.example`. Secret values are not recorded here.

### Signed-out production probes

Re-run 2026-12-21 ~11:35 PM CT on `https://streamcontrol.studio` after `2a9bb70` / `dpl_6fdeZvW87UZeP1BVewZEjDU2mLSs`. All signed-out probes passed:

- `GET /account` -> `307 /sign-in?redirect_url=...`
- `GET /account/onboarding` -> `307 /sign-in?redirect_url=...`
- `GET /app/control-room` -> `307 /sign-in?redirect_url=...`
- `GET /app/control-room?demo=true` -> `200`
- `GET /api/account/entitlements` signed-out -> `401` JSON
- `POST /api/billing/checkout` signed-out -> `401` JSON
- `POST /api/account/provision` signed-out -> `401` JSON
- `GET /favicon.ico` -> `200`
- unmatched route -> `404` with a single `<meta name="robots" content="noindex"/>`

Signed-in provisioning is still untested.

### Production Neon schema check

A read-only schema check on 2026-12-21 found production Neon has one branch, `main`, shared by Production, Preview, and Development. Vercel preview deployments write to that shared production Neon database, so writing data from preview is R3. That branch has everything migrations `0000`–`0004` need, plus drift that is not in the repo:

- A 6th journal row, hash `d054e522...`, applied Nov 2
- Tables `clerk_webhook_events` and `platform_staff_access`
- Columns `users.identity_status`, `users.identity_synced_at`, `users.last_authenticated_at`, `users.deleted_at`
- Origin unknown

This vault update did not reconnect to Neon. See [ADR-003](ADR-003-database-and-orm.md) and [ADR-005](ADR-005-workspace-goals-and-alerts.md).

### Open follow-up

Chad needs to rotate the Voicemod client key. A value was committed in git history. The value is not recorded here. Blanking `.env.example` in PR #15 does not remove the historical value.

### 2026-12-21 ~11:17 PM CT `.env.example` incident

On 2026-12-21 at 11:17 PM CT, a direct push to Streamcontrol `main` (`721b534`, later `1678c3e`) committed real-looking client values to `.env.example`. Those values were blanked in [PR #15](https://github.com/chadluman/Streamcontrol/pull/15). Voicemod client key rotation is still open. Secret values are not recorded here.

## Open Issues and PRs Mapping

Repository: `chadluman/Streamcontrol`. Issues #1–#8 were created 2026-11-02. Mapping verified 2026-12-31. Vercel preview deployments write to the shared production Neon database, so writing data from preview is R3.

| Item | Title / ref | Maps to | Notes |
|---|---|---|---|
| Issue #1 | Production provisioning: Clerk Production + signup to organization, workspace, and membership | [PR #9](https://github.com/chadluman/Streamcontrol/pull/9) merged (`272f294`); SC-5; R3 for Clerk Production | Issue #1 remains open. Dev provisioning code is on production `main`. Clerk Production activation remains R3 and is not authorized. Signed-in provisioning is untested. |
| Issue #2 | Entitlements: plans, seats, roles, and permissions that actually enforce | [PR #11](https://github.com/chadluman/Streamcontrol/pull/11) merged (`0322614`); [PR #14](https://github.com/chadluman/Streamcontrol/pull/14) merged (`255c13c`); SC-3; SC-8 | Issue #2 remains open. Org-owner plan resolution is on production `main`. Remaining enforcement follow-ups stay open. |
| Issue #3 | Durable persistence: goals, alerts, widgets, automations, and audience data | [PR #17](https://github.com/chadluman/Streamcontrol/pull/17); [PR #19](https://github.com/chadluman/Streamcontrol/pull/19); [PR #21](https://github.com/chadluman/Streamcontrol/pull/21); [PR #23](https://github.com/chadluman/Streamcontrol/pull/23); [PR #27](https://github.com/chadluman/Streamcontrol/pull/27); [PR #30](https://github.com/chadluman/Streamcontrol/pull/30); [ADR-005](ADR-005-workspace-goals-and-alerts.md) | Issue #3 remains open. Persistence merge order: #17, #19, #21, #23, #27, #30. Merging these PRs does not apply migrations `0005`–`0008`. Applying `0005`–`0009` to production is R3 and not approved. 2026-12-31 ADR-005 amendment: goals, alerts, widgets, automations, and hosted overlays are available on every plan while billing stays disabled. |

| Issue #4 | Authorized TikTok adapter (currently permanent mock adapter) | [ADR-007](ADR-007-tiktok-live-adapter.md); [PR #25](https://github.com/chadluman/Streamcontrol/pull/25) merged (`9e93e25`); [PR #29](https://github.com/chadluman/Streamcontrol/pull/29) merged (`7088d2c`) | Status: Accepted 2026-12-31, with a 2026-12-31 account-linking amendment. Contracts and capability docs are on production `main`. Mock adapter remains in place as a clearly labeled demo feed. TikTok app registration, credentials, the encryption key and the production migration remain R3 and are not authorized. |
| Issue #5 | Twitch, Kick, and YouTube adapters (planned only) | Later Build increment | Planned only |
| Issue #6 | Hosted overlay transport (currently signed URLs + in-memory SSE; `apps/overlay-renderer` reserved) | [ADR-006](ADR-006-hosted-overlay-transport.md); [PR #26](https://github.com/chadluman/Streamcontrol/pull/26) merged (`eb72314`); [PR #31](https://github.com/chadluman/Streamcontrol/pull/31) | Status: Accepted 2026-12-31. Hosted overlay contracts are on production `main`. PR #31 proposes `overlay_sources` schema and migration `0009`, stacked on #30, and is in QA. Neon-backed snapshot plus short SSE from `apps/web` with a polling fallback; about 1–2 s latency accepted; no push vendor. Reserved app is not a hosted transport. Hosted routes and production enablement remain later slices. Applying `0009` is R3 and not authorized. |
| Issue #7 | Signed desktop distribution (Electron 45 packaging/updater exists; no production signing cert or release host) | Later Release / R3 | Signing certificate and release host not present |
| Issue #8 | Live billing and production ops (Stripe disabled; Vercel/Neon free plans; no production backup policy; R3) | ADR-004; ADR-005 amendment; R3 log | Live billing and paid-plan changes are not authorized. Revisit per-plan gating of goals, alerts, widgets, automations, and hosted overlays with Issue #8. |
| PR #9 | Dev org/workspace provisioning; merged `272f294` | Issue #1; SC-5 | Merged and deployed 2026-12-21 ~9:48 PM CT. Clerk Production cutover remains R3. |
| PR #13 | Live-site polish and README cleanup; merged `b91801f` | SC-6 | Merged and deployed 2026-12-21 ~11:24 PM CT. |
| PR #14 | Org-owner entitlements; merged `255c13c` | Issue #2; SC-8 | Merged and deployed 2026-12-21 ~11:24 PM CT. |
| PR #15 | Blanked values in `.env.example`; merged `2a9bb70` | Secret hygiene | Merged and deployed 2026-12-21 ~11:32 PM CT. Voicemod client key rotation remains open. |
| PR #16 | Keep `/account` and `/account/onboarding` noindex; merged `6512e3f` | Account robots | Merged 2026-12-21 ~11:58 PM CT. Production deploy `dpl_877n5GMFbmbv8UNBRjr6sgnDCP2c` READY 2026-12-21 ~11:59 PM CT. |
| PR #17 | Goals/alerts persistence; open; head `5ef5f9b` | Issue #3; ADR-005 | [QA approved](https://github.com/chadluman/Streamcontrol/pull/17#pullrequestreview-6576704018) at `5ef5f9b` on 2026-12-31. Chad put PR #17 on hold on 2026-12-31 at ~11:12 AM CT after that QA approval. Not merged. Merging does not apply migration `0005`, which is R3 and not approved. |
| PR #18 | Skip abandoned checkout rows in entitlement subscription lookup; merged `b4cfd68` | Issue #2 follow-up | Merged 2026-12-21 ~11:58 PM CT. Production deploy `dpl_EFGGLapMtu57ynYWZxFg1QHtbUB9` READY 2026-12-21 ~11:59 PM CT. |
| PR #19 | Goals/Alerts UI; open; stacked on #17; head `9d6f6e2` | Issue #3 | R2 and unmerged. [QA provisional approval](https://github.com/chadluman/Streamcontrol/pull/19#pullrequestreview-6577040015) at `9d6f6e2` on 2026-12-31. Earlier head `fef1cc3` is superseded. Plan gating is decided in the ADR-005 2026-12-31 amendment. |
| PR #20 | Next.js 16.4.3 -> 16.5.2 security bump; merged `c310dc5` | Security advisory; Ai-Brain #56 | Merged 2026-12-31 ~11:30 AM CT. Production deploy `dpl_4HLNuQS863wcKsaYnz8mRZmhp7zM` READY. Live probes passed ~11:31 AM CT. |
| PR #21 | Issue #3 slice 2 widgets persistence; migration `0006` file only; stacked on #17; open; head `1587d97` | Issue #3 | R2 and unmerged. QA approved at `1587d97`. Merging does not apply migration `0006`, which is R3 and not approved. |
| PR #22 | Clerk `@clerk/nextjs` 7.9.26; merged `c339835` | Security advisory; Ai-Brain #57 | Conditionally approved at `f125ac5`. Merged 2026-12-31 ~11:41 AM CT. Production deploy `dpl_CrdMhGmJ8suh6SBtaELV5hYkH1ZA` READY. Live probes passed ~11:42 AM CT. |
| PR #23 | Issue #3 automations persistence; migration `0007`; stacked on #21; open; head `c1d0110` | Issue #3 | R2 and unmerged. QA approved at `c1d0110`. Merging does not apply migration `0007`, which is R3 and not approved. |
| PR #25 | TikTok LIVE contracts and event-source port; merged `9e93e25` | Issue #4; ADR-007 | QA approved at `b010cff`. Merged 2026-12-31 after Chad Luman's explicit approval at ~11:42 AM CT. Production deploy `dpl_7VxfHdaVZ1S91Yd1zQCDj3dbu8t8` was canceled; #25's changes are included in #29's production deploy `dpl_A3B2MK22z3pddqCUW8YkSVxNwuq1`. |
| PR #26 | Hosted overlay transport contracts; merged `eb72314` | Issue #6; ADR-006 | QA approved at `45f4ab0`. Merged 2026-12-31 after Chad Luman's explicit approval at ~11:42 AM CT. Production deploy `dpl_HXf2HrkHHobzewimeNCPYqmj9jy6` READY. |
| PR #27 | Control Room, Widgets, and Automation read saved goals/alerts; stacked on #19; open; head `cea8e08` | Issue #3 | R2 and unmerged. [QA requested changes](https://github.com/chadluman/Streamcontrol/pull/27#pullrequestreview-6577069962) at `cea8e08` on 2026-12-31: the module cache is not isolated per session or invalidated after writes, and it caches failures. |
| PR #29 | TikTok capability docs; merged `7088d2c` | Issue #4; ADR-007 | QA approved at `1003828`. Merged 2026-12-31 after Chad Luman's explicit approval at ~11:42 AM CT. Production deploy `dpl_A3B2MK22z3pddqCUW8YkSVxNwuq1` READY. Live probes passed ~11:44 AM CT. |
| PR #30 | Persistence hardening; migration `0008`; stacked on #23; open; head `d2b98b5` | Issue #3 | R2 and unmerged. [QA approved](https://github.com/chadluman/Streamcontrol/pull/30#pullrequestreview-6577084283) at `d2b98b5` on 2026-12-31. Merging does not apply migration `0008`, which is R3 and not approved. |
| PR #31 | `overlay_sources` schema, migration `0009`, and repository; stacked on #30; open; head `f88fdab` | Issue #6; ADR-006 | R2 and unmerged. In QA. Merging does not apply migration `0009`, which is R3 and not approved. |

Persistence stack merge order: #17, #19, #21, #23, #27, #30.

## R3 Authorization Log

Chad Luman's explicit production-deploy approvals on 2026-12-21 and 2026-12-31 are recorded below. Remaining listed R3 items stay **not yet authorized**. This note does not authorize R3 actions.

### Authorized 2026-12-21

| When | Action | Evidence |
|---|---|---|
| 2026-12-21 ~6:10 PM CT | Approved merging Streamcontrol [PR #11](https://github.com/chadluman/Streamcontrol/pull/11) (`036cd95` -> `0322614`) to `main` (Vercel production deploy) | Chad Luman explicit R3 approval |
| 2026-12-21 ~6:44 PM CT | Approved merging Streamcontrol [PR #10](https://github.com/chadluman/Streamcontrol/pull/10) (`e5fa573` -> `fa14445`) and [PR #12](https://github.com/chadluman/Streamcontrol/pull/12) (`3865547` -> `69dfa43`) to `main` (Vercel production deploy) | Chad Luman explicit R3 approval |
| 2026-12-21 ~9:48 PM CT | Approved merging Streamcontrol [PR #9](https://github.com/chadluman/Streamcontrol/pull/9) (`272f294`) to `main` (Vercel production deploy) | Chad Luman merge; production `dpl_F4T9ksUpASL2LCZyDGipEh9ik8M9` |
| 2026-12-21 ~11:24 PM CT | Approved merging Streamcontrol [PR #13](https://github.com/chadluman/Streamcontrol/pull/13) (`b91801f`) and [PR #14](https://github.com/chadluman/Streamcontrol/pull/14) (`255c13c`) to `main` (Vercel production deploy) | Chad Luman merge; production `dpl_2kccJ8CFphQ3AtbqGzvYwTzcbbtE` and `dpl_GeFyKkxJwS1SFQnpMXKCCXfay86e` |
| 2026-12-21 ~11:32 PM CT | Approved merging Streamcontrol [PR #15](https://github.com/chadluman/Streamcontrol/pull/15) (`2a9bb70`) to `main` (Vercel production deploy) | Chad Luman merge; production `dpl_6fdeZvW87UZeP1BVewZEjDU2mLSs` |
| 2026-12-21 ~11:58 PM CT | Approved merging Streamcontrol [PR #16](https://github.com/chadluman/Streamcontrol/pull/16) (`6512e3f`) and [PR #18](https://github.com/chadluman/Streamcontrol/pull/18) (`b4cfd68`) to `main` (Vercel production deploy) | Chad Luman explicit R3 approval; production deploys READY by 2026-12-21 ~11:59 PM CT (`dpl_877n5GMFbmbv8UNBRjr6sgnDCP2c`, `dpl_EFGGLapMtu57ynYWZxFg1QHtbUB9`) |
| 2026-12-21 ~11:58 PM CT | Accepted Ai-Brain [PR #42](https://github.com/chadluman/Ai-Brain/pull/42) PGlite security review | Chad Luman explicit R3 approval |

### Authorized 2026-12-31

| When | Action | Evidence |
|---|---|---|
| 2026-12-31 ~11:30 AM CT | Accepted the Next.js 16.5.2 Security Review in Ai-Brain [PR #56](https://github.com/chadluman/Ai-Brain/pull/56) (merged `2584ecb`) and approved merging Streamcontrol [PR #20](https://github.com/chadluman/Streamcontrol/pull/20) to `main` | Chad Luman acceptance and R3 merge approval. #20 merged as `c310dc5`. Production deploy `dpl_4HLNuQS863wcKsaYnz8mRZmhp7zM` succeeded. Live probes passed ~11:31 AM CT. |
| 2026-12-31 ~11:40 AM CT | Accepted the Clerk 7.9.26 Security Review in Ai-Brain [PR #57](https://github.com/chadluman/Ai-Brain/pull/57) (merged `dc1e342`) and approved merging Streamcontrol [PR #22](https://github.com/chadluman/Streamcontrol/pull/22) to `main` | Chad Luman acceptance and R3 merge approval. #22 merged as `c339835`. Production deploy `dpl_CrdMhGmJ8suh6SBtaELV5hYkH1ZA` succeeded. Live probes passed ~11:42 AM CT. |
| 2026-12-31 ~11:42 AM CT | Approved merging Streamcontrol [PR #26](https://github.com/chadluman/Streamcontrol/pull/26), [PR #25](https://github.com/chadluman/Streamcontrol/pull/25), and [PR #29](https://github.com/chadluman/Streamcontrol/pull/29) to `main` | Chad Luman explicit R3 approval. #26 merged as `eb72314`, #25 as `9e93e25`, and #29 as `7088d2c`. #25's production deploy `dpl_7VxfHdaVZ1S91Yd1zQCDj3dbu8t8` was superseded by #29's deploy. Production deploy `dpl_A3B2MK22z3pddqCUW8YkSVxNwuq1` succeeded. Live probes passed ~11:44 AM CT. |

### 2026-12-31 production probes

Signed-out probes re-run 2026-12-31 ~11:45 AM CT on `https://streamcontrol.studio` after `7088d2c` / `dpl_A3B2MK22z3pddqCUW8YkSVxNwuq1`. All signed-out probes passed:

- `GET /account` -> `307 /sign-in?redirect_url=...`
- `GET /account/onboarding` -> `307 /sign-in?redirect_url=...`
- `GET /app/control-room` -> `307 /sign-in?redirect_url=...`
- `GET /app/control-room?demo=true` -> `200`
- `GET /api/account/entitlements` signed-out -> `401` JSON
- `POST /api/billing/checkout` signed-out -> `401` JSON
- `POST /api/account/provision` signed-out -> `401` JSON
- `GET /favicon.ico` -> `200`
- unmatched route -> `404`

Signed-in provisioning is still untested.

### Not yet authorized

| Item | Related record | Status |
|---|---|---|
| Clerk Production cutover | Issue #1; ADR-002 | Not yet authorized |
| Production security-header deploy to `main` | Live production change | Not yet authorized |
| Stripe live mode and paid billing | Issue #8; ADR-004 | Not yet authorized |
| Vercel/Neon paid plans or domain changes | Issue #8 | Not yet authorized |
| Applying migrations `0005`–`0009` to production | Issue #3; Issue #6; PR #17; PR #21; PR #23; PR #30; PR #31; ADR-005; ADR-006 | R3 and not authorized. This is a release gate. Before each apply, check the latest `drizzle.__drizzle_migrations.created_at` against that migration's `when`. Before `0008`, run the `config.kind` pre-check SQL first, together with the drizzle `created_at` check. |
| Writing data from a Vercel preview to the shared production Neon database | Shared Neon branch | Not yet authorized; R3 |
| Deleting stale branches | Repository cleanup | Not yet authorized |
| Voicemod client key rotation | PR #15 follow-up | Open; owner action |

## Links

- [Project Intake](Project%20Intake.md)
- [ADR-001 — Monorepo and web stack](ADR-001-monorepo-and-web-stack.md)
- [ADR-002 — Identity and auth](ADR-002-identity-and-auth.md)
- [ADR-003 — Database and ORM](ADR-003-database-and-orm.md)
- [ADR-004 — Billing and payments](ADR-004-billing-and-payments.md)
- [ADR-005 — Workspace-scoped durable goals and alerts](ADR-005-workspace-goals-and-alerts.md)
- [ADR-006 — Hosted overlay transport for production browser sources](ADR-006-hosted-overlay-transport.md)
- [ADR-007 — Authorized TikTok LIVE adapter](ADR-007-tiktok-live-adapter.md)
- [Projects Map](../Projects%20Map.md)
- [Web Application Delivery](../../40-Playbooks/Web%20Application%20Delivery.md)
