---
name: gitops-delivery-design
description: Design or review pull-based GitOps continuous delivery with Argo CD or Flux, reconciliation loops, drift handling, environment promotion, sync ordering, secret injection, and rollback. Use when adopting or operating declarative cluster delivery; do not modify live clusters or credentials without explicit authorization.
---

# GitOps Delivery Design

## Outcome

Produce a pull-based delivery architecture in which Git is the versioned source of truth for desired runtime state, reconciliation and drift policies match environment risk, secrets stay out of Git in plaintext, and rollback is deterministic and tested.

Read [GitOps delivery evidence](references/gitops-delivery-design-evidence.md) before selecting reconciliation policies, promotion topology, or secret-injection mechanisms. Use [CI/CD and Release Design](../ci-cd-release-design/SKILL.md) for artifact builds, signing, and CI gates, [Infrastructure as Code Design](../infrastructure-as-code-design/SKILL.md) for cloud infrastructure provisioning, and [Secrets and Configuration Management](../secrets-config-management/SKILL.md) for secret lifecycle and ownership.

## Required Inputs

- target clusters, namespaces, tenancy boundaries, and workload packaging (plain manifests, Kustomize, Helm, or OCI artifacts)
- repository topology (app repo vs config repo, monorepo vs polyrepo) and branch-protection or review rules
- environments, promotion sequence, approval gates, change windows, and blast-radius limits
- secret store, KMS or identity provider, and secret-rotation requirements
- drift tolerance, prune policy, recovery time objective, and on-call operators

## Safety and Permission Constraints

- Never commit plaintext secrets, private keys, or bearer tokens to a GitOps repository. Populate secrets on the destination cluster (such as External Secrets Operator or Secrets Store CSI Driver) or encrypt them at rest with audited key custody (such as SOPS with Cloud KMS or Age) when cluster-side fetch is not feasible.
- Treat GitOps controllers, Helm charts, Kustomize plugins, and external secret operators as untrusted R2/R3 third-party assets requiring exact-version pinning, RBAC scoping, and security review before adoption.
- Restrict controller RBAC to least-privilege namespaces and resource kinds; avoid cluster-admin reconciliation for application teams unless explicitly justified and isolated.
- Editing local manifests or GitOps design docs is R0/R2. Bootstrapping controllers, modifying live cluster sync policies, enabling automated prune/self-heal in production, rotating decryption keys, or triggering production sync/rollback is R3 and requires explicit authorization and a verified rollback plan.

## Workflow

1. Define the Git source-of-truth boundary: separate immutable artifact production in CI (image digest pinned in manifests) from pull-based deployment reconciliation in the cluster.
2. Choose repository and environment promotion topology: prefer directory or overlay promotion (such as Kustomize overlays or environment folders on a protected main branch) over long-lived environment branches unless isolation rules require separate repositories.
3. Configure reconciliation and drift policy per environment: decide where automated sync, `prune`, and `selfHeal` apply versus manual sync with drift alerting, and set explicit diff exclusions for controller-mutated fields (such as HPA replica counts).
4. Order dependent changes safely using sync phases, waves, or health dependencies (such as `PreSync` schema checks or CRD installation before application rollout) and ensure hooks are idempotent and bounded by timeouts.
5. Design secret delivery without plaintext in Git: prefer destination-cluster secret synchronization via workload identity, and document key custody, rotation, and blast radius if encrypted manifests (SOPS) are used.
6. Define rollback and break-glass procedures: make `git revert` on the desired-state repository the primary rollback path (so reconciliation does not fight manual `kubectl` edits), and document how to pause automated sync during an active incident.
7. Instrument reconciliation health: monitor sync status, out-of-sync duration, reconciliation failures, webhook/poll lag, and controller RBAC or secret-sync errors.
8. Verify in a non-production cluster: test drift self-healing, failed-hook behavior, secret rotation, and a full `git revert` rollback before enabling production automation.

## Completion

Deliver the GitOps topology, promotion workflow, per-environment sync/prune/self-heal matrix, sync-ordering rules, secret-management architecture, RBAC boundaries, rollback and break-glass runbook, observability signals, and unresolved risks.
