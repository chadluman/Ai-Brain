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
  - release-engineering
  - dora
sources:
  - https://sre.google/sre-book/release-engineering/
  - https://dora.dev/guides/dora-metrics/
  - https://semver.org/
---

# Release Engineering Operations Evidence

Verified: 2026-12-21

## Verified Primary Sources

- [Google SRE Book — Release Engineering](https://sre.google/sre-book/release-engineering/) establishes release engineering as the discipline of building and delivering software reproducibly and automatically so binaries and configurations are repeatable rather than "unique snowflakes," with intentional, auditable changes from source code to deployment.
- [DORA's Software Delivery Performance Metrics](https://dora.dev/guides/dora-metrics/) (last updated January 5, 2026; verified 2026-12-21) defines DORA's current **five-metric model** split into **Throughput** (*Change lead time*, *Deployment frequency*, *Failed deployment recovery time*—replacing legacy MTTR) and **Instability** (*Change fail rate*, *Deployment rework rate*). DORA explicitly notes that speed and stability are correlated rather than a tradeoff, that metrics are best applied to one application or service at a time (avoiding naive cross-team blending), and that reducing batch size improves both throughput and stability.
- [Semantic Versioning 2.0.0](https://semver.org/) specifies `MAJOR.MINOR.PATCH` version semantics for public APIs and packages with formal compatibility contracts.

## Design Recommendations vs. Verified Facts

- **Verified facts:** Google SRE's reproducibility and automation principles, DORA's five-metric model (including *Failed deployment recovery time* and *Deployment rework rate* and per-service scoping), and SemVer 2.0.0 rules are directly verified in the official docs above.
- **Engineering recommendations:** Using risk-tiered automated approvals instead of manual blanket CABs, requiring expand-and-contract schema compatibility for independent rollback, defining time-bounded emergency hotfix protocols, and prohibiting use of DORA metrics as individual KPIs are established operational recommendations.

## Interpretation Boundaries and Safety Notes

- All sources above are R0 reference documentation. Release-management platforms, CI/CD runners, artifact signers, and metrics-collection integrations are executable dependencies requiring exact-version R2 review.
- Production deployments, freeze overrides, emergency hotfixes, and rollbacks are R3 actions requiring explicit human authorization and audit trails.
