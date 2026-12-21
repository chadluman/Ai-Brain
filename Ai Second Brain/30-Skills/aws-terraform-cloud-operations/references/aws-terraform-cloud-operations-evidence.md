---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [evidence, aws, terraform, opentofu, iac, cloud]
sources:
  - https://developer.hashicorp.com/terraform/language/backend/s3
  - https://developer.hashicorp.com/terraform/language/state/sensitive-data
  - https://opentofu.org/docs/language/settings/backends/s3/
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
  - https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html
---

# AWS Terraform Cloud Operations — Evidence Notes

Verified against official primary documentation on **2026-12-21**.

## Verified Primary-Source Facts

- [Terraform S3 Backend Documentation](https://developer.hashicorp.com/terraform/language/backend/s3) documents storing state as an S3 object, enabling native S3 state locking with `use_lockfile = true`, strongly recommends enabling S3 Bucket Versioning for state recovery, and recommends partial configuration for credentials.
- [OpenTofu S3 Backend Documentation](https://opentofu.org/docs/language/settings/backends/s3/) documents S3-native locking via conditional writes (`If-None-Match` header) with `use_lockfile = true` as the preferred locking mechanism, while maintaining full support for DynamoDB locking (`dynamodb_table`) with no plans to deprecate either option, and strongly recommends S3 Bucket Versioning.
- [Terraform Sensitive Data in State](https://developer.hashicorp.com/terraform/language/state/sensitive-data) documents that Terraform state and plan files record resource attributes and metadata—including sensitive values such as initial database passwords or API tokens—in plaintext locally, and must be excluded from Git and protected via encrypted remote state and least-privilege access.
- [AWS IAM Security Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) documents requiring federated temporary credentials for human users, requiring IAM roles with temporary credentials for workloads, enforcing MFA, applying least-privilege permissions, validating and generating policies with IAM Access Analyzer, using permissions boundaries, and establishing multi-account guardrails.
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) (updated November 16, 2026) documents the six pillars for designing and operating AWS workloads: operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability.

## Engineering Recommendations vs. Verified Facts

- **Verified facts:** S3 `use_lockfile = true` locking semantics, OpenTofu's continued DynamoDB support, state/plan plaintext sensitivity warnings, and AWS IAM temporary-credential/Access Analyzer controls are directly documented by HashiCorp, OpenTofu, and AWS.
- **Operational recommendations:** Separating production into dedicated AWS accounts/state keys instead of workspaces, gating applies on saved `tfplan` artifacts with human approval, scheduling read-only `plan -detailed-exitcode` drift checks, and enforcing FinOps `default_tags` are production operational practices built on those controls.
