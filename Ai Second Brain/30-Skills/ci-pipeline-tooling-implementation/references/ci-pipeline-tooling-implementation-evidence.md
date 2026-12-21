# CI Pipeline Tooling Implementation Evidence

Verified: 2026-12-21

## Verified Primary-Source Facts

- [GitHub Actions Documentation](https://docs.github.com/en/actions) and [Secure use reference (Security hardening for GitHub Actions)](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) document pinning third-party actions to a full-length commit SHA, granting minimum required `GITHUB_TOKEN` permissions, and handling secrets with least privilege.
- [GitHub Actions — OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect) documents exchanging short-lived OIDC tokens directly with cloud providers (AWS, Azure, GCP, HashiCorp Vault) instead of storing long-lived cloud credentials as secrets.
- [GitHub Actions — Reuse workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows) and [Manage environments for deployment](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) document callable reusable workflows and environment protection rules (such as required reviewers and branch policies).
- [GitLab CI/CD Documentation](https://docs.gitlab.com/ci/) and [GitLab CI/CD Components](https://docs.gitlab.com/ci/components/) document reusable single pipeline configuration units with input parameters (GA since GitLab 17.0).
- [GitLab CI/CD — OpenID Connect (OIDC) Authentication Using ID Tokens](https://docs.gitlab.com/ci/secrets/id_token_authentication/) documents generating short-lived JWT `id_tokens` in CI jobs for authenticating to cloud services and secrets providers.
- [GitLab CI/CD — Deployment Approvals](https://docs.gitlab.com/ci/environments/deployment_approvals/) documents blocking deployments to protected environments until required approvals are granted (noting Premium/Ultimate tier availability).
- [Playwright — Continuous Integration](https://playwright.dev/docs/ci) and [Playwright — Sharding](https://playwright.dev/docs/test-sharding) document CI setup (Docker image or `npx playwright install --with-deps`), recommending conservative worker counts (e.g., `workers: 1`) in CI for stability and reproducibility, and scaling test suites across multiple CI jobs via sharding.

## Engineering Recommendations and Interpretation Boundaries

- **Separating verified facts from recommendations:** GitHub, GitLab, and Playwright documentation define platform primitives (SHA pinning, OIDC tokens, reusable workflows/components, protected environments, deployment approvals, and Playwright sharding). Operational conventions—such as canceling superseded PR runs while protecting in-flight production deploys, keying caches on lockfiles while never trusting caches for security decisions, running `actionlint` before merging, and retaining Playwright traces on first retry—are production CI engineering recommendations.
- **Tier and hosting differences:** Certain governance features (such as GitLab deployment approvals and GitHub required reviewers on private repos) depend on plan tier; verify exact tier availability for the target organization before designing mandatory gates.
- **Job-market context (Dec 2026):** CI/CD pipelines appeared in 14/17 sampled late-2026 DevOps/Platform/SRE/Release/QA listings, with GitHub Actions (6/17) and GitLab CI (6/17) named explicitly in ~12/17 combined, complementing tool-neutral `ci-cd-release-design`.
