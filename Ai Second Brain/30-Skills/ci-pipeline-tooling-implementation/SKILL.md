---
name: ci-pipeline-tooling-implementation
description: Implement secure GitHub Actions and GitLab CI pipelines: reusable workflows/components, SHA-pinned actions, keyless cloud OIDC, caching, matrix builds, R3 approvals, and Playwright sharding.
---

# CI Pipeline Tooling Implementation

## Outcome

Implement fast, reproducible, and supply-chain-hardened CI/CD pipelines in GitHub Actions or GitLab CI that reuse shared workflow logic, authenticate to cloud providers via short-lived OIDC tokens instead of static keys, gate production deployments with protected environments and manual approvals, and run unit/E2E test suites (including sharded Playwright tests) reliably with actionable failure artifacts.

## Required Inputs

- target CI platform (GitHub Actions, GitLab CI, or both), repository topology (monorepo vs. multi-repo), and runner model (hosted vs. self-hosted)
- release stages, quality gates, and rollback strategy from [CI-CD and Release Design](../ci-cd-release-design/CI-CD%20and%20Release%20Design.md)
- supply-chain policy and artifact provenance expectations from [Software Supply Chain Review](../software-supply-chain-review/Software%20Supply%20Chain%20Review.md)
- cloud targets and secret boundaries from [Secrets and Configuration Management](../secrets-config-management/Secrets%20and%20Configuration%20Management.md)
- test suite requirements (unit, integration, Playwright E2E sharding, trace/report retention) from [Frontend Testing Practice](../frontend-testing-practice/Frontend%20Testing%20Practice.md)

## Safety and Permission Constraints

- **Pin third-party actions and container images immutably:** In GitHub Actions, pin every third-party action to a full-length 40-character commit SHA (with a version comment for readability) rather than mutable tags like `@v4` or `@main`. In GitLab CI and container jobs, pin runner/tool images by digest (`@sha256:...`) and pin CI/CD Components to exact semantic versions or SHAs.
- **Least-privilege tokens and injection hygiene:** Set explicit minimal `permissions:` blocks at the workflow/job level in GitHub Actions (`contents: read` by default, adding `id-token: write` only on OIDC jobs). Never interpolate untrusted PR metadata (`github.event.pull_request.title`, branch names, commit messages) directly into `run:` shell scripts—pass them via environment variables to prevent script injection. Never run `pull_request_target` with untrusted fork checkout and write permissions or secrets.
- **Prefer keyless OIDC over static cloud secrets:** Exchange short-lived OIDC JWTs (GitHub Actions OIDC or GitLab CI `id_tokens`) scoped to exact repository, branch/tag, and protected environment claims rather than storing long-lived AWS/GCP/Azure static keys in CI variables.
- Modifying repository CI workflows, self-hosted runner configs, or OIDC trust policies are R2/R3 actions depending on blast radius; enabling or triggering production deployments, altering protected environment approval rules, or rotating cloud IAM trust policies are R3 actions requiring explicit authorization.

## Workflow

1. **Modularize with reusable workflows or CI/CD Components:** Avoid copy-pasting pipeline YAML across repositories. Use GitHub Actions reusable workflows (`workflow_call`) or composite actions, and GitLab CI/CD Components (with typed `spec.inputs`) to centralize lint, test, security scan, build, and deploy logic under versioned governance.
2. **Harden permissions, pinning, and concurrency:**
   - Pin all external actions by full commit SHA and container images by digest; automate updates via Dependabot/Renovate with review gates.
   - Declare explicit minimal `permissions:` per job in GitHub Actions; restrict CI variables to protected branches/tags and mask sensitive outputs in GitLab CI.
   - Configure `concurrency:` (GitHub Actions) or `interruptible: true` (GitLab CI) on PR/MR validation jobs to cancel superseded runs, while never auto-canceling in-progress production deployment jobs.
3. **Configure keyless cloud OIDC authentication:** Set up cloud IAM trust policies that restrict subject (`sub`) claims to the exact repository/project, protected ref, and deployment environment (e.g., `environment:production`). Request `id-token: write` (GitHub Actions) or define `id_tokens` with explicit `aud` (GitLab CI) only in the jobs that need cloud access.
4. **Optimize speed with deterministic caching and matrix builds:** Cache package-manager stores (npm/pnpm/yarn, Go module/build cache, pip/uv) keyed on OS and lockfile hashes (`hashFiles('**/pnpm-lock.yaml')`, GitLab `cache:key:files`), keeping caches strictly non-trusted for security decisions. Use `strategy.matrix` (GitHub Actions) or `parallel:matrix` (GitLab CI) for multi-runtime or multi-OS verification with `fail-fast` chosen intentionally.
5. **Run E2E and Playwright suites reliably in CI:** Use official Playwright container images or `npx playwright install --with-deps` with deterministic `npm ci`/`pnpm install --frozen-lockfile`. Follow Playwright's CI guidance: keep workers conservative (e.g., `workers: 1` on small hosted runners for stability), scale horizontally via `--shard=i/N` across matrix jobs, merge blob reports into a single HTML report, and upload traces/screenshots on failure (`trace: 'on-first-retry'`) with bounded retention days.
6. **Gate R3 production deployments with protected environments:** Model `staging` and `production` as GitHub Environments or GitLab Protected Environments with required human reviewers (deployment approvals), deployment branch/tag rules, and environment-scoped secrets/OIDC subjects so no PR or unreviewed commit can deploy to production.
7. **Verify pipeline changes safely:** Validate workflow syntax (`actionlint` for GitHub Actions, GitLab CI Lint API/CLI), test reusable workflows on a non-production branch or fork, verify that secrets are never echoed in logs, and confirm deployment approval gates block unauthorized runs.

## Stopping Conditions

- Stop if any third-party GitHub Action is referenced by a mutable tag/branch without a full commit SHA, or if `pull_request_target` checks out untrusted PR code with secrets/write permissions.
- Stop if untrusted PR/MR context fields are interpolated directly into inline shell commands.
- Stop before deploying to production or modifying R3 protected environment/IAM OIDC trust policies without explicit authorization.

## Required Outputs and Evidence

- Workflow/pipeline architecture summary (reusable workflow or CI/CD Component boundaries, triggers, concurrency rules)
- Security hardening checklist (SHA/digest pinning audit, minimal `permissions:`, script-injection audit, OIDC `sub` claim scoping)
- Caching, matrix, and Playwright sharding configuration with artifact retention limits
- Protected environment and R3 manual approval gate verification + linter output (`actionlint` / GitLab CI lint)

## References

- [CI Pipeline Tooling Implementation Evidence](references/ci-pipeline-tooling-implementation-evidence.md)
- [CI-CD and Release Design](../ci-cd-release-design/CI-CD%20and%20Release%20Design.md)
- [Software Supply Chain Review](../software-supply-chain-review/Software%20Supply%20Chain%20Review.md)
- [Frontend Testing Practice](../frontend-testing-practice/Frontend%20Testing%20Practice.md)
- [Secrets and Configuration Management](../secrets-config-management/Secrets%20and%20Configuration%20Management.md)
