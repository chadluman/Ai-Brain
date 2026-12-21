---
name: aws-terraform-cloud-operations
description: Use when operating AWS infrastructure with Terraform or OpenTofu: encrypted S3 state and locking, pinned providers, keyless OIDC IAM, plan-gated R3 applies, drift checks, FinOps tags, and secret stores.
---

# AWS Terraform Cloud Operations

## Purpose

Design and operate production AWS infrastructure with Terraform or OpenTofu using encrypted, locked remote state, strict environment isolation, keyless OIDC federation, plan-gated production applies, drift detection, and cost/secret guardrails.

## When To Use

- Setting up or auditing AWS Terraform/OpenTofu backends, state locking, and multi-environment repository layouts.
- Replacing static AWS access keys in CI/CD with keyless OIDC IAM role federation and least-privilege policies.
- Establishing safe `plan` -> review -> `apply` gates, drift detection, tagging/FinOps controls, and secret management.

## Pair With

- [Infrastructure as Code Design](../infrastructure-as-code-design/SKILL.md) for tool-agnostic IaC module boundaries and testing strategy.
- [Hosting and Runtime Selection](../hosting-runtime-selection/SKILL.md) for choosing compute/runtime targets before provisioning.
- [Secrets and Configuration Management](../secrets-config-management/SKILL.md) and [CI Pipeline Tooling Implementation](../ci-pipeline-tooling-implementation/SKILL.md) for CI secret handling and pipeline gates.

## Core Engineering Rules

1. **Encrypted remote state & locking:** Store state in a dedicated, versioned, encrypted Amazon S3 bucket with public access blocked and least-privilege bucket policies—never commit `terraform.tfstate` to Git. Enable native S3 state locking with `use_lockfile = true` (supported in current Terraform and OpenTofu via S3 conditional writes) or retain DynamoDB locking (`dynamodb_table`) where legacy compatibility requires it.
2. **Environment separation & version pinning:** Isolate `dev`, `staging`, and `prod` using separate state keys—and preferably separate AWS accounts via AWS Organizations—rather than sharing one state file or relying solely on workspaces for prod isolation. Pin exact or tightly bounded Terraform/OpenTofu CLI, AWS provider, and module versions, and commit `.terraform.lock.hcl`.
3. **Keyless IAM & least privilege:** Follow AWS IAM best practices: require federated temporary credentials for humans and IAM roles via OIDC/STS for CI/CD and workloads—never use long-term static IAM access keys. Scope deployment roles to required services/regions, attach permissions boundaries where teams self-serve, and validate policies with IAM Access Analyzer.
4. **Plan-gated `R3` production applies:** Run `fmt -check`, `validate`, policy/security checks, and `plan -out=tfplan` on pull requests. Require human review of the saved plan artifact and explicit approval before any production `apply` or `destroy`, and never auto-approve destructive replacements.
5. **Drift detection & FinOps guardrails:** Run scheduled read-only `plan -detailed-exitcode` jobs to detect out-of-band console edits before they cause failed releases. Enforce default provider tags (`default_tags`: `env`, `service`, `owner`, `cost-center`) and AWS Budgets/cost alerts aligned with the AWS Well-Architected Cost Optimization pillar.
6. **Keep secrets out of state and variables:** Remember that Terraform/OpenTofu state and plan files can persist resource attributes in plaintext. Store runtime credentials in AWS Secrets Manager or SSM Parameter Store (`SecureString`), pass secret ARNs/references rather than plaintext values into infrastructure configs, and use ephemeral/write-only patterns when provisioning initial credentials.

## Safety & Risk Boundaries

- This skill is `R0` documentation. Running `terraform validate`, `fmt`, or read-only `plan` against non-production/sandbox environments is `R2`.
- Any `terraform apply`, `destroy`, state manipulation (`state mv/rm`), IAM/SCP modification, or billable AWS resource change in staging/production is `R3` and requires explicit user authorization immediately prior to execution plus a verified rollback/recovery plan (including S3 state version recovery).

## Evidence & References

- See [evidence notes](references/aws-terraform-cloud-operations-evidence.md) for verified primary documentation (checked 2026-12-21) and the separation between documented AWS/IaC behavior and operational recommendations.
