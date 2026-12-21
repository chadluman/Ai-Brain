# Software Supply Chain Evidence

Verified 2026-10-21; registry-incident and publisher-hardening section added 2026-12-10. Standards describe evidence formats and control levels; they do not certify an artifact by existence alone.

- [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) defines secure software-development practices across preparation, protection, production, and vulnerability response.
- [SLSA 1.2](https://slsa.dev/spec/v1.2/about) provides incrementally adoptable source and build supply-chain requirements. Its provenance is verifiable information about where, when, and how an artifact was produced; higher levels increase guarantees and cost.
- [SPDX specifications](https://spdx.dev/use/specifications/) list SPDX 3.0 as current when verified and identify SPDX as ISO/IEC 5962:2021. Select a supported profile and serialization rather than assuming every tool supports the whole model.
- [CycloneDX specification](https://cyclonedx.org/specification/overview/) lists version 1.7 as current when verified and models components, services, dependencies, compositions, vulnerabilities, formulation, and other supply-chain information.
- [OpenSSF Scorecard](https://github.com/ossf/scorecard) is the canonical repository for automated open-source security-health checks. Read individual checks and evidence; the aggregate is a heuristic, not approval.

## Registry Incidents and Publisher Hardening (verified 2026-12-10)

- [CISA alert, 2025-09-23: widespread supply chain compromise impacting the npm ecosystem](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem) — a self-replicating worm known as Shai-Hulud compromised over 500 packages: it harvested developer credentials (GitHub personal access tokens and cloud API keys), exfiltrated them, and used the victim's npm authentication to publish further compromised versions. CISA's recommendations: dependency review through lockfiles, pinning to releases before 2025-09-16, rotating developer credentials, phishing-resistant MFA on developer accounts, anomalous-network monitoring, and GitHub hardening (remove unneeded apps and OAuth apps, audit webhooks and secrets, branch protection, secret scanning, Dependabot security updates).
- [GitHub changelog, 2025-12-09: npm classic tokens revoked](https://blog.github.com/changelog/2025-12-09-npm-classic-tokens-revoked-session-based-auth-and-cli-token-management-now-available/) — all classic tokens permanently revoked; `npm login` now issues two-hour sessions; granular tokens for CI, with write tokens limited to 90 days; 2FA on by default for newly created packages.
- [GitHub changelog, 2026-07-08](https://github.blog/changelog/2026-07-08-npm-install-time-security-and-gat-bypass2fa-deprecation/) — 2FA-bypass granular tokens lose sensitive account, package, and organization management actions (expected early August 2026) and, around January 2027, direct publishing (they are reduced to reading private packages and staging a publish that a human approves with 2FA). Plan automated publishing around trusted publishing or staged publishing.
- [npm Docs: Trusted publishing](https://docs.npmjs.com/trusted-publishers/) — OIDC trusted publishing from GitHub Actions on GitHub-hosted runners, GitLab CI/CD on GitLab.com shared runners, and CircleCI cloud; requires npm CLI 11.5.1 or later and Node 22.14.0 or later; self-hosted runners were not supported when checked; the recommended hardening is to disallow tokens once a trusted publisher is configured and to grant stage-only publishing so a maintainer approves each release with 2FA.
- [GitHub changelog, 2026-10-02: unvalidated trusted publishing configurations now expire](https://blog.github.com/changelog/2026-10-02-unvalidated-npm-trusted-publishing-configurations-now-expire/) — configurations expire 48 hours after creation until a first successful publish validates them; npm also rejects trusted-publishing tokens from `issue_comment` as well as `pull_request_target` workflow events.

## Evidence Boundaries

- An SBOM is an inventory claim. Check completeness, exact versions, hashes, build stage, and whether generated or bundled code is represented.
- Provenance is useful only when its signer, builder identity, inputs, artifact digest, and consumer verification policy are trusted.
- A signature proves control of a key under a policy; it does not prove code safety, maintainer intent, license compatibility, or vulnerability absence.
- A clean vulnerability scan is time-bound and limited to its databases, reachability model, and configured scope.

Keep review records concise and link to immutable evidence instead of copying large external reports into the vault.
- Registry policy dates above describe npm as checked on 2026-12-10. Other registries (PyPI, RubyGems, crates.io, container registries) have their own trusted-publishing and token rules and need their own verification.
