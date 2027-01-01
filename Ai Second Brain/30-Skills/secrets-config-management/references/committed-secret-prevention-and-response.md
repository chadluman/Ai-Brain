---
status: draft
owner: vault-owner
created: 2027-01-01
last_verified: 2027-01-01
review_by: 2027-04-01
risk: R0
tags: [skill, reference, security, secrets, github]
sources:
  - https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret
  - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
  - https://docs.github.com/en/code-security/concepts/secret-security/push-protection
  - https://git-scm.com/docs/gitignore
---

# Committed Secret Prevention and Response

Verified 2027-01-01 against public official documentation. Use when a credential may have been committed to a Git repository, especially a GitHub repository, or when setting up controls to prevent that. Route overall incident coordination through [Incident Response](../../incident-response/SKILL.md). Credential changes, repository-protection changes, and shared-history rewrites require separate authorization. Credential changes and history rewrites are R3 under the root safety gate.

## Respond

[GitHub: Remediating a leaked secret](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret) says to consider any leaked secret immediately compromised. Removing the secret from the codebase, pushing a new commit, or deleting and recreating the repository does not prevent the secret from being exploited.

1. Identify the secret type, provider, repository, file, owner, and dependent services. Record only names and locations in incident notes. Do not copy the value into issues, chat, pull requests, AI prompts, or this vault.
2. Assess repository visibility and the credential's permissions. Do not assume a private repository makes the leak harmless; GitHub says medium- and low-risk leaks still need remediation. The secret provider is the most reliable source for whether a credential is still valid.
3. Prioritize immediate revocation for an active high-risk secret, such as one exposed publicly or used in production. If an abrupt revocation would cause an outage, GitHub describes generating a replacement with the same permissions, switching the application to it, and then revoking the old one. Keep any overlap short and record the owner.
4. Store the replacement in the approved secret store, update every consumer, redeploy or restart as those consumers require, and verify that services work with the new credential and that the old credential is no longer accepted.
5. Remove the value from the current files as cleanup, not as containment. Review GitHub and provider audit logs for unauthorized use during the exposure window, and check other copies such as issues, pull requests, CI logs, artifacts, and local files.
6. Close the incident only after revocation is confirmed at the provider. If GitHub secret scanning raised an alert, resolve it as "Revoked" after revocation. Document the timeline, affected secret names, and lessons without values.

## Decide Whether to Rewrite History

[GitHub: Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) requires revoking or rotating a secret first. Once the secret can no longer be used, GitHub says rewriting history is generally unnecessary; it recommends rewriting only for data that cannot be revoked or rotated, such as personal data or intellectual property.

If a rewrite is still required, obtain explicit authorization and coordinate with every collaborator before starting. GitHub lists these consequences:

- An old clone can push the sensitive data back into the repository.
- Concurrent work can be lost, and commit hashes change, breaking tooling that depends on them.
- Branch protection against force pushes may need to be disabled temporarily.
- Commit and tag signatures can be lost, and open and closed pull request diffs and comments can be affected.
- Copies can remain in clones, forks, cached GitHub views, and pull request references.

Before an authorized rewrite, merge or close open pull requests as GitHub recommends, preserve a restricted recovery copy, pause concurrent pushes, and restore any temporarily disabled branch protection afterward. GitHub's documented tool is `git-filter-repo`; review its exact version under the root safety gate before installing or running it.

## Prevent Recurrence

- Keep real local configuration files untracked. [Git documentation for gitignore](https://git-scm.com/docs/gitignore) states that ignore rules apply to untracked files and do not affect files Git already tracks. Adding an ignore rule therefore does not clean up a file that was committed earlier.
- Keep example configuration files, such as `.env.example`, to variable names with empty values or unmistakably fictitious placeholders. Review the staged diff before every commit, including commits made by coding agents.
- On GitHub, [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) blocks supported secrets before they reach a repository. It covers partner patterns, plus generic and custom patterns when enabled, and AI-detected generic secrets, which GitHub describes as public preview.
- Repository push protection is disabled by default and can be enabled by a repository administrator, organization owner, security manager, or enterprise owner. GitHub's remediation guide says secret scanning is free for public repositories and is part of GitHub Secret Protection for private repositories on GitHub Team and GitHub Enterprise Cloud plans.
- Push protection for users is enabled by default on GitHub.com and protects against pushing secrets to public repositories. Bypassing it does not generate an alert unless repository push protection is also enabled.
- By default, anyone with write access can bypass repository push protection by giving a reason. Consider delegated bypass so only designated people can bypass or approve bypasses, and review bypass alerts.
- Add a custom pattern for provider credentials that default patterns do not recognize, where the plan supports custom patterns. Test with synthetic values only.

Push protection does not replace rotation of a secret that has already been exposed. A passing scan is not proof that a repository contains no secrets.

## Verification

Use synthetic test data in an isolated repository or a repository-owner-approved test environment:

- Confirm local environment files are ignored and absent from the tracked-file list.
- Confirm the example configuration file contains no real credentials.
- Confirm from repository settings that the intended push-protection options are enabled, and identify who can bypass them.
- Walk through the response steps and record who can revoke each credential, who updates each consumer, and how revocation is verified.

## Sources and Boundaries

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Remediating a leaked secret in your repository](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret) | GitHub | Living page, accessed 2027-01-01 | Incident response sequence and secret-scanning availability |
| [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) | GitHub | Living page, accessed 2027-01-01 | Decision and side effects of rewriting history |
| [Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) | GitHub | Living page, accessed 2027-01-01 | Detection coverage, defaults, and bypass controls |
| [gitignore](https://git-scm.com/docs/gitignore) | Git | Living documentation, accessed 2027-01-01 | Scope of ignore rules |

All content is summarized under the publishers' terms; documentation licenses were not separately checked. Other hosting providers' scanning controls were not evaluated. Re-check when GitHub changes secret-scanning plans or push-protection behavior. This reference has not been exercised in a project.
