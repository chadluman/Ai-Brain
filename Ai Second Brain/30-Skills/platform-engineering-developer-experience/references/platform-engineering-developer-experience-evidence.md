---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags:
  - skills
  - references
  - platform-engineering
  - developer-experience
sources:
  - https://tag-app-delivery.cncf.io/whitepapers/platforms/
  - https://martinfowler.com/articles/micro-frontends.html
  - https://pnpm.io/workspaces
---

# Platform Engineering and Developer Experience Evidence

Verified: 2026-12-21

## Verified Primary Sources

- [CNCF Platforms White Paper (CNCF TAG App Delivery)](https://tag-app-delivery.cncf.io/whitepapers/platforms/) defines internal platforms as curated foundational capabilities, frameworks, and experiences serving internal customers (application developers, data scientists, information workers) to enable faster, more secure, and more resilient product delivery while reducing cognitive load; emphasizes treating the platform as a product with leadership alignment and iterative evolution.
- [Micro Frontends (Cam Jackson, martinfowler.com)](https://martinfowler.com/articles/micro-frontends.html) documents microfrontend goals (incremental upgrades, decoupled codebases, independent deployment, autonomous teams), integration patterns (server-side composition, build-time integration, runtime via iframes/JavaScript/Web Components), and explicit operational and payload-size trade-offs.
- [pnpm Workspaces Documentation](https://pnpm.io/workspaces) documents multi-package monorepo workspace configuration via `pnpm-workspace.yaml` (and, as of pnpm v12.7.0, automatic conversion from a root `package.json` `workspaces` field when no `pnpm-workspace.yaml` exists).

## Design Recommendations vs. Verified Facts

- **Verified facts:** The CNCF definition of internal platforms and customer-centric platform-as-a-product framing, the microfrontend integration patterns and trade-offs on martinfowler.com, and pnpm's `pnpm-workspace.yaml` workspace configuration model are directly verified in the sources above.
- **Engineering recommendations:** Starting with a thinnest viable platform (TVP), defaulting away from microfrontends unless independent deployment cadence is genuinely blocked across multiple teams, enforcing ephemeral-environment TTLs, and pairing qualitative DX surveys with non-punitive system metrics are established engineering recommendations.

## Interpretation Boundaries and Safety Notes

- All sources above are R0 reference material. Adopting specific internal developer portals (such as Backstage), workspace tools, CI runners, or microfrontend frameworks requires exact-version R2 dependency review.
- Enabling self-service cloud provisioning, IAM role creation, or production environment mutation is an R3 operational boundary requiring explicit approval controls, least-privilege scoping, and cost guardrails.
