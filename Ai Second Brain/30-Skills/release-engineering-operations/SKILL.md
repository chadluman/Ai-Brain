---
name: release-engineering-operations
description: Design end-to-end release coordination and operations, covering release calendars, production readiness reviews, change/hotfix governance, versioning, coordinated rollbacks, and DORA metrics. Use for release management and operational governance; use CI/CD Release Design for pipeline mechanics and Release Quality Evaluation for go/no-go test evidence.
---

# Release Engineering Operations

## Outcome

Produce a repeatable, auditable release-operations model where software ships predictably in small batches, high-risk changes pass clear readiness and governance gates, emergency hotfixes and multi-service rollbacks are rehearsed, and DORA delivery metrics drive systemic improvements rather than punitive individual tracking.

## Required Inputs

- Release cadence, product criticality, regulatory or customer-SLA constraints (for example SOC 2 change control or contracted maintenance windows), and service/client topology (backend services, web apps, mobile apps, or multi-service releases).
- Existing CI/CD pipeline capabilities ([CI/CD Release Design](../ci-cd-release-design/SKILL.md)), quality gates ([Release Quality Evaluation](../release-quality-evaluation/SKILL.md)), and feature-flag tooling ([Feature Flag and Rollout Design](../feature-flag-rollout-design/SKILL.md)).
- On-call, incident-response, and escalation ownership ([Incident Response](../incident-response/SKILL.md)).

## Workflow

1. **Enforce hermetic, repeatable release builds.** Follow Google SRE release-engineering principles: every release artifact and configuration must be built reproducibly from version-controlled inputs via automated tooling—never hand-assembled "snowflake" builds—so any release can be audited, reproduced, or rolled back cleanly.
2. **Define release calendars, freeze windows, and versioning.**
   - Prefer small, frequent, low-ceremony releases over large batched releases; use explicit freeze windows only for defined peak-traffic or compliance periods, with a documented exception path.
   - Choose a single versioning scheme per artifact class: Semantic Versioning (`MAJOR.MINOR.PATCH` per SemVer 2.0.0) for libraries, SDKs, and public APIs where compatibility contracts matter; calendar or build-traceable versioning (`YYYY.MM.DD+sha`) for continuously deployed SaaS services where traceability matters more than major/minor semantics.
   - Keep release branching minimal (trunk-based with short-lived release branches or tags when cherry-picking patches) so stabilization branches do not diverge from `main`.
3. **Establish Production Readiness Reviews (PRRs) and go/no-go gates.** Before launching a new service or high-risk release, run a lightweight PRR verifying: architecture and dependency failure modes, SLOs/alerts/dashboards, runbooks and on-call ownership, capacity/cost bounds, security/compliance sign-off, and tested backup/rollback procedures. Pair PRRs with the release-level evidence checklist in [Release Quality Evaluation](../release-quality-evaluation/SKILL.md).
4. **Right-size change approval and emergency hotfix governance.**
   - Replace slow, manual blanket Change Advisory Boards (CABs) with automated policy checks, peer code review, and risk-tiered approvals (low-risk standard changes pre-approved via CI gates; high-risk or regulated changes routed to explicit change review aligned with [SOC 2 Change Control Design](../soc2-change-control-design/SKILL.md)).
   - Define an explicit **emergency hotfix protocol**: who can declare an emergency fix, the minimum mandatory verification checks that still run (build, targeted smoke/security checks), how the fix is back-merged to `main` immediately, and mandatory post-incident audit logging.
5. **Plan coordinated multi-service rollbacks and roll-forwards.** Require every release to state its rollback boundary before deployment:
   - Keep schema and contract changes backward-compatible (expand-and-contract) so application code can roll back independently of database migrations.
   - For multi-service or client-server releases, document dependency order, feature-flag kill switches, and when to roll forward instead of rolling back (for example, irreversible data transforms).
   - Rehearse rollback steps in staging before relying on them during an incident.
6. **Measure delivery performance with DORA's five metrics—as system signals.** Track DORA's current five-metric model per application or service (not blended blindly across dissimilar teams):
   - *Throughput:* **Change lead time**, **Deployment frequency**, and **Failed deployment recovery time** (which replaced legacy MTTR).
   - *Instability:* **Change fail rate** and **Deployment rework rate** (unplanned deployments triggered by production incidents).
   - Treat these as lagging indicators of delivery practices and leading indicators of organizational performance—never as individual developer KPIs or cross-team leaderboards. Pair measurement with smaller batch sizes and team retrospectives targeting the biggest delivery bottleneck.

## Safety and Scope

- Production releases, freeze-window overrides, emergency hotfixes, production database migrations, and coordinated rollbacks are R3 actions requiring explicit authorization and audit trails.
- Never bypass code review, artifact provenance, or secret-scanning gates permanently for convenience; any emergency exception must be time-bounded, logged, and reconciled afterward.
- Release automation tools, signing services, and DORA telemetry collectors are executable dependencies requiring exact-version R2 review and least-privilege credentials.

## Outputs and Evidence

Deliver:

- Release policy (cadence, freeze-window rules, versioning convention, and branching/tagging model)
- Production Readiness Review (PRR) checklist and risk-tiered change/hotfix governance matrix
- Coordinated rollback / roll-forward runbook template (including schema compatibility rules)
- DORA five-metric measurement plan scoped per service, with explicit anti-gaming guardrails

See [Release Engineering Operations Evidence](references/release-engineering-operations-evidence.md) for verified primary sources and interpretation boundaries.
