# GitOps Delivery Evidence

Verified 2026-12-21 from official project and CNCF documentation. Provider and tool examples support evaluation after Kubernetes or declarative cluster delivery is selected; they are not universal defaults.

## Verified Facts (2026-12-21)

- [OpenGitOps Principles v1.0.0](https://opengitops.dev/) (CNCF GitOps Working Group) defines four normative GitOps principles: (1) desired state is expressed declaratively, (2) desired state is versioned and immutable with complete version history, (3) software agents automatically pull desired state declarations from the source, and (4) software agents continuously observe actual state and reconcile toward desired state.
- [Argo CD Documentation](https://argo-cd.readthedocs.io/en/stable/) and [Argo CD Automated Sync Policy](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/) document pull-based declarative CD for Kubernetes where automated sync detects drift between Git and live cluster state without giving CI pipelines direct cluster or Argo CD API write access; `prune` and `selfHeal` are distinct opt-in controls under automated sync.
- [Argo CD Sync Phases and Waves](https://argo-cd.readthedocs.io/en/stable/user-guide/sync-waves/) defines ordered execution hooks (`PreSync`, `Sync`, `Skip`, `PostSync`, `SyncFail`) and numeric waves so prerequisite resources or jobs complete before dependent manifests apply.
- [Argo CD Secret Management](https://argo-cd.readthedocs.io/en/stable/operator-manual/secret-management/) distinguishes two patterns — populating secrets on the destination cluster versus injecting them during manifest generation — and explicitly recommends destination-cluster management (such as External Secrets Operator, Sealed Secrets, or Kubernetes Secrets Store CSI Driver) so the GitOps controller does not hold or leak secret values.
- [Flux Documentation](https://fluxcd.io/flux/) documents Kubernetes continuous delivery via the GitOps Toolkit controllers that reconcile clusters against Git repositories, Helm repositories, and OCI artifacts, with automated drift detection and correction.
- [Flux SOPS Guide](https://fluxcd.io/flux/guides/mozilla-sops/) documents encrypting Kubernetes secrets in Git using SOPS with OpenPGP, Age, or Cloud KMS so decryption happens inside the cluster controller rather than storing plaintext in Git.
- [External Secrets Operator Documentation](https://external-secrets.io/latest/) documents synchronizing secrets from external secret managers (such as AWS Secrets Manager, HashiCorp Vault, GCP Secret Manager, and Azure Key Vault) into Kubernetes `Secret` objects on the destination cluster.

## Design Recommendations and Tradeoffs

- **Promotion topology (folders/overlays vs. branches):** Directory/overlay promotion on a protected branch avoids merge conflicts and drift between environment branches and is generally simpler to audit than long-lived per-environment branches. Separate repositories are warranted when environments have distinct compliance or access-control boundaries.
- **Automated self-heal vs. manual sync:** Enabling `selfHeal` and `prune` in lower environments surfaces drift early; high-risk production apps may restrict `prune` or require reviewed PR merges before sync, combined with drift alerts.
- **Rollback discipline:** Because reconciliation loops overwrite manual `kubectl` patches, rollbacks should revert the Git commit (or update the pinned image digest in Git) rather than patching the live cluster directly, unless automated sync is explicitly paused during an emergency.
- **Boundary:** This evidence covers declarative GitOps delivery patterns only; it does not approve a specific Argo CD, Flux, SOPS, or ESO version without an R2/R3 security review.
