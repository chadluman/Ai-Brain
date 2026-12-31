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

# ADR-001 — Monorepo and web stack

## Status

Proposed

Baseline record of existing `main` implementation, pending Chad's acceptance. The stack is already present on `chadluman/Streamcontrol` `main` at `0822ec4`. This is not a fresh architecture selection and not a claim that later production gates are complete.

## Context

Stream Control is an existing product, live at `https://streamcontrol.studio`. Onboarding into this vault needs a durable record of the monorepo and web stack already shipped on `main`, so later work does not re-litigate the current baseline without evidence.

Verified 2026-12-21:

- pnpm 11.22.0 and Turborepo 2.10.11
- Apps: `apps/web`, `apps/desktop` (Electron 45), reserved `apps/overlay-renderer`
- Shared packages: `broadcast`, `config`, `contracts`, `database`, `desktop-bridge`, `events`, `ui`
- Web: Next.js 16.4.3 (App Router), React 19.2.8, Tailwind CSS 4.3.3, TypeScript 6.0.3, Zod 4.6.7, Vitest 4.1.12
- Hosted on Vercel
- Root scripts: `corepack pnpm lint`, `typecheck`, `test`, `build` (Node `>= 24`)
- No `.github/workflows/` yet

Identity, data, and billing are recorded separately in [ADR-002](ADR-002-identity-and-auth.md), [ADR-003](ADR-003-database-and-orm.md), and [ADR-004](ADR-004-billing-and-payments.md).

## Decision Drivers

- Keep one recorded baseline for the already-implemented repository layout and web runtime
- Preserve the existing app and package boundaries
- Avoid treating this onboarding as a new stack search

## Non-Negotiable Gates

- Do not replace the recorded `main` stack in this ADR without a new decision and evidence
- Do not store secret values
- Do not treat Vercel production deploys, plan changes, or domain changes as authorized by this record

## Options Considered

| Option | Evidence verified on | Key strengths | Key weaknesses | Gate result |
|---|---|---|---|---|
| Keep the existing pnpm + Turborepo monorepo and Next.js web stack on Vercel | 2026-12-21 | Matches `main` `0822ec4` and the live site | CI workflows are still missing; overlay renderer is reserved only | pass |
| Re-select a new monorepo or web framework during onboarding | 2026-12-21 | Could reopen tradeoffs | No intake sign-off or comparison evidence; would expand scope | fail |

A structured [decision matrix](../../30-Skills/architecture-selection/references/decision-matrix.md) was not used. This ADR records the implemented baseline.

## Evidence

Verified facts, 2026-12-21, from `chadluman/Streamcontrol` `main` `0822ec4` and `https://streamcontrol.studio`:

- Root package manager pin: pnpm 11.22.0; Turborepo 2.10.11
- `apps/web` depends on Next.js 16.4.3, React 19.2.8, Tailwind CSS 4.3.3, TypeScript 6.0.3, Zod 4.6.7, Vitest 4.1.12
- `apps/desktop` uses Electron 45
- `apps/overlay-renderer` is reserved
- Live site responds at `https://streamcontrol.studio`
- `/app/control-room?demo=true` returns HTTP 200

Not re-verified in this onboarding: current vendor pricing, quotas, or "latest version" claims.

Streamcontrol [PR #20](https://github.com/chadluman/Streamcontrol/pull/20) merged `next` `16.4.3` -> `16.5.2` as `c310dc5` on 2026-12-31. That bump added transitive `@next/safe-image-optimization@0.0.5` and 11 optional platform packages. Those packages are recorded in the [Next Safe Image Optimization 0.0.5 Security Review](../../20-Catalog/Reviews/Next%20Safe%20Image%20Optimization%200.0.5%20Security%20Review.md), accepted by Chad Luman on 2026-12-31. The Decision section below still records the 2026-12-21 onboarding baseline at Next.js 16.4.3.

Streamcontrol [PR #22](https://github.com/chadluman/Streamcontrol/pull/22) merged `@clerk/nextjs` `7.9.23` -> `7.9.26` as `c339835` on 2026-12-31. That bump added transitive `@clerk/mosaic@0.24.0`, five `@floating-ui/*` packages, and `tabbable@6.5.3`. Those packages are recorded in the [Clerk Mosaic 0.24.0 and Floating UI Security Review](../../20-Catalog/Reviews/Clerk%20Mosaic%200.24.0%20and%20Floating%20UI%20Security%20Review.md), accepted by Chad Luman on 2026-12-31. The Decision section below still records the 2026-12-21 onboarding baseline at `@clerk/nextjs` 7.9.23.

## Decision

Keep the existing monorepo and web stack as the Stream Control baseline:

- pnpm 11.22.0 + Turborepo 2.10.11
- `apps/web`, `apps/desktop` (Electron 45), reserved `apps/overlay-renderer`
- shared packages `broadcast`, `config`, `contracts`, `database`, `desktop-bridge`, `events`, `ui`
- Next.js 16.4.3 App Router + React 19.2.8 + Tailwind CSS 4.3.3 + TypeScript 6.0.3 + Zod 4.6.7 + Vitest 4.1.12
- Vercel hosting for the web app

Scope: Stream Control only. This is not a vault-wide default stack.

## Consequences

### Benefits

- Later tasks can cite one baseline instead of rediscovering package versions
- App and package boundaries stay aligned with the existing repository

### Costs and Tradeoffs

- The baseline inherits current gaps: no GitHub Actions CI, reserved overlay renderer, Electron distribution still unsigned for production (Issue #7)
- Version pins will age and need review by 2027-03-21 or sooner if a pin changes

### Risks and Mitigations

| Risk | Likelihood/impact | Mitigation | Owner |
|---|---|---|---|
| Undetected lint/type/test/build regressions | High / High | SC-1 adds PR CI for `lint`, `typecheck`, `test`, `build` | QA & Release |
| README or docs drift from `main` | Medium / Medium | Keep this ADR pinned to `0822ec4` until a later verification | Architect |
| Treating this ADR as production-release approval | Medium / High | Release remains a separate playbook phase; R3 actions stay unauthorized | Chad Luman |

## Cost and Operations

- Initial cost assumptions: repository already exists; this ADR adds documentation only
- Ongoing cost model: Vercel hosting is in use; Issue #8 records free-plan operation. Paid plan changes are R3 and not authorized
- Operational burden: Node `>= 24`, pnpm 11.22.0, and the four root scripts above
- Monitoring and cost controls: pending; not in the 2026-12-21 verified fact set

## Exit Strategy

- Portability boundary: application code lives in the Stream Control repo; this vault stores the decision record only
- Export or migration path: a later ADR can supersede this baseline after intake sign-off and a compared alternative
- Replacement triggers: framework end-of-support, hosting change, or a failed Prove/Qualify gate
- Expected switching cost: high while `apps/web` and shared packages remain on this stack

## Validation

- Proof of concept or benchmark needed: none for recording the existing baseline; SC-1 must prove `lint`, `typecheck`, `test`, and `build` in CI
- Success threshold: `main` continues to match this recorded stack, or a superseding ADR is written
- Result and evidence: live site reachable 2026-12-21; CI workflow still absent

## Re-Evaluation

- Review date: 2027-03-21
- Triggering events: Next.js, React, pnpm, Turborepo, Electron, or Vercel hosting change; Node engine change; overlay-renderer implementation
- Supersedes or is superseded by: none

## Links

- [Project Intake](Project%20Intake.md)
- [Delivery Plan](Delivery%20Plan.md)
- [ADR-002](ADR-002-identity-and-auth.md)
- [ADR-003](ADR-003-database-and-orm.md)
- [ADR-004](ADR-004-billing-and-payments.md)
- [Vercel Integration](../../40-Playbooks/Vercel%20Integration.md)
- [Next Safe Image Optimization 0.0.5 Security Review](../../20-Catalog/Reviews/Next%20Safe%20Image%20Optimization%200.0.5%20Security%20Review.md)
- [Clerk Mosaic 0.24.0 and Floating UI Security Review](../../20-Catalog/Reviews/Clerk%20Mosaic%200.24.0%20and%20Floating%20UI%20Security%20Review.md)
