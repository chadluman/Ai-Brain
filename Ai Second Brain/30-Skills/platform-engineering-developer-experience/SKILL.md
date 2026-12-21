---
name: platform-engineering-developer-experience
description: Design internal developer platforms, golden paths, self-service environments, shared package governance, and web platform boundaries (including microfrontend trade-offs). Use when building or scaling internal engineering platforms or DX; use CI/CD Release Design or IaC Design for single-pipeline or raw infrastructure setup.
---

# Platform Engineering and Developer Experience

## Outcome

Produce an internal platform and developer-experience design that reduces cognitive load and speeds safe delivery—via opt-in golden paths, self-service provisioning, clear package/app-shell governance, and outcome-focused measurement—without creating bureaucratic bottlenecks or premature microfrontend complexity.

## Required Inputs

- Organization and team topology: number of product teams, shared services/apps, release cadence, and primary recurring developer friction points.
- Target runtime and repository landscape: backend services, web apps, monorepo vs polyrepo layout (see [Repository Topology Selection](../repository-topology-selection/SKILL.md)), and existing CI/CD or cloud foundations.
- Security, compliance, and cost guardrails that every service or web app must satisfy by default.
- Current platform team capacity (to avoid building custom portals or abstractions the team cannot maintain).

## Workflow

1. **Treat the internal platform as an internal product.** Following the CNCF Platforms White Paper, identify internal customers (application developers, SREs, data/ML teams), validate their highest-friction workflows through interviews and shadowing, and design the thinnest viable platform (TVP) that solves real recurring pain rather than building speculative abstractions.
2. **Build paved roads (golden paths), not rigid cages.** Provide well-supported templates and defaults for common workloads (service/app scaffolds, CI/CD pipelines from [CI/CD Release Design](../ci-cd-release-design/SKILL.md), IaC modules from [Infrastructure as Code Design](../infrastructure-as-code-design/SKILL.md), observability, and auth wiring) with documented escape hatches when a team has a justified exception.
3. **Make environments reproducible and self-service.** Standardize local onboarding with [Developer Environment Reproducibility](../developer-environment-reproducibility/SKILL.md) and provide automated, ephemeral preview environments for pull requests with bounded lifetimes, synthetic/masked test data, and automatic teardown to control cloud spend.
4. **Govern shared internal packages deliberately.** Whether using workspace monorepos (such as `pnpm-workspace.yaml`) or an internal package registry:
   - Assign a named owner and support tier to every shared package.
   - Define versioning (workspace protocol vs semantic releases), changelog generation, and explicit deprecation windows with migration codemods or guides before breaking changes.
   - Keep shared libraries focused and cohesive; avoid dumping unrelated domain logic into a single "common" package that couples every deploy.
5. **Evaluate web app shells and microfrontends skeptically.** Default to a single well-modularized web application (or monorepo workspace) unless independent team deployment cadence genuinely blocks delivery across multiple autonomous teams. Before adopting microfrontends:
   - Compare integration approaches (build-time packages, server-side composition, runtime JS/module federation, or isolated routes/iframes) against bundle duplication, shared design-system drift, routing/auth state coordination, and end-to-end testing overhead.
   - Reject microfrontends when the real problem is slow CI, unclear module boundaries, or lack of automated tests—fix those first.
6. **Measure developer experience with balanced, non-punitive signals.** Combine qualitative developer-friction surveys (onboarding time, build/PR wait pain, documentation usefulness) with system-level flow metrics (time to first PR, build/CI p95 duration, self-service adoption rate, and golden-path compliance). Never turn platform or DX metrics into individual developer surveillance or stack-ranking KPIs.

## Safety and Scope

- Golden-path templates and IaC modules must bake in least-privilege IAM, secret-management references (never hardcoded secrets), dependency pinning, and security scanning by default.
- Ephemeral preview environments must be isolated from production data, credentials, and networks, and must enforce automated TTL/teardown and budget caps.
- Self-service provisioning of cloud accounts, production infrastructure, IAM roles, or paid SaaS seats is an R3 boundary requiring explicit approval controls and audit trails.
- Internal developer portal software, scaffolding CLIs, monorepo task runners, and module-federation plugins are executable dependencies requiring exact-version R2 review.

## Outputs and Evidence

Deliver:

- Platform product charter (target internal users, top friction problems, thinnest viable platform scope, and non-goals)
- Golden-path catalog and escape-hatch policy (supported templates, defaults, and ownership)
- Self-service and ephemeral-environment design (lifecycle, isolation, data policy, and cost/TTL controls)
- Shared package governance and (if applicable) web-platform/microfrontend ADR with explicit adoption criteria
- Balanced DX measurement plan (qualitative + system-level metrics and anti-gaming guardrails)

See [Platform Engineering and Developer Experience Evidence](references/platform-engineering-developer-experience-evidence.md) for verified primary sources and interpretation boundaries.
