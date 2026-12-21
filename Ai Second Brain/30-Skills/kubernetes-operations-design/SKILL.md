---
name: kubernetes-operations-design
description: Design, review, or operate production web and backend workloads on Kubernetes, including Deployments, StatefulSets, Services, probes, resource requests and limits, autoscaling, ConfigMaps and external Secrets, Helm or Kustomize packaging, RBAC, NetworkPolicies, rollouts, and pod debugging. Use when a project already runs on or has selected Kubernetes; use hosting-runtime-selection first to decide whether Kubernetes is warranted.
---

# Kubernetes Operations Design

## Outcome

Produce a safe, reproducible, least-privilege Kubernetes workload design and operational runbook covering workload controllers, health probes, resource sizing and autoscaling, externalized secret handling, manifest packaging, network and RBAC boundaries, rollout/rollback procedures, and cluster debugging steps.

## Required Inputs

- workload profile: stateless HTTP/gRPC APIs, background workers, scheduled jobs, or stateful services
- container image build and hardening contract (link to existing image spec rather than redefining it)
- target Kubernetes version, managed vs self-hosted control plane, and multi-environment topology (dev, staging, production)
- SLO targets, traffic patterns, startup time, graceful shutdown requirements, and scaling dimensions
- configuration and secret inventory (secret names, owners, rotation policy, and approved secret manager—never secret values)
- compliance, tenancy, egress/ingress, and cluster RBAC boundaries

## Safety and Permission Constraints

- Do not recommend Kubernetes merely for familiarity or popularity. Confirm via [Hosting and Runtime Selection](../hosting-runtime-selection/Hosting%20and%20Runtime%20Selection.md) that the operational overhead is justified.
- Never commit plaintext Kubernetes `Secret` manifests, kubeconfigs, service-account tokens, or private keys to Git. Kubernetes `Secret` objects are base64-encoded by default, not encrypted at rest unless etcd encryption is explicitly configured; prefer external secret managers or sealed/encrypted delivery workflows.
- Treat third-party Helm charts, operators, CRDs, and admission controllers as untrusted executable assets: inspect templates, container images, RBAC permissions, and pinned versions before adoption.
- Applying manifests to non-production clusters, mutating namespaces, or installing cluster tooling are R2 actions; applying changes to production clusters, modifying cluster-wide RBAC/NetworkPolicies, rotating production secrets, scaling stateful storage, or deleting production workloads/PVCs are R3 actions requiring explicit user authorization, dry-run diff review, and a tested rollback path.
- Enforce least privilege: disable automounting service-account tokens where unused, avoid `cluster-admin` bindings, run non-root read-only root filesystems where possible, and pair workload isolation with [Container Design and Hardening](../container-design-and-hardening/Container%20Design%20and%20Hardening.md).

## Workflow

1. **Confirm workload controllers and topology:** Map stateless HTTP/worker workloads to `Deployment`, scheduled tasks to `CronJob`, one-off migrations to `Job`, and stable-identity/storage workloads to `StatefulSet` (preferring managed databases over self-hosted stateful sets unless justified). Define `PodDisruptionBudget` and topology spread constraints for multi-replica production services.
2. **Configure health probes and graceful shutdown:** Define distinct `startupProbe` (for slow-booting apps), `readinessProbe` (controls Service traffic—must fail when the pod cannot serve requests, without cascading on non-critical dependencies), and `livenessProbe` (restarts wedged containers—avoid checking external databases in liveness probes). Set `terminationGracePeriodSeconds` and handle `SIGTERM` so in-flight requests drain cleanly.
3. **Set resource requests, limits, and autoscaling:** Specify realistic CPU and memory `requests` based on measured baseline load so the scheduler places pods accurately. Set memory `limits` to prevent node OOM cascades; evaluate CPU limits carefully (throttling vs noisy-neighbor isolation). Configure `HorizontalPodAutoscaler` (HPA) with stabilization windows and sane min/max replicas, and avoid conflicting manual replica counts in Git manifests.
4. **Separate configuration from secrets:** Store non-sensitive config in `ConfigMap` objects mounted as files or env vars. Deliver secrets via an approved secret store (e.g., External Secrets Operator, CSI Secrets Store driver, or cloud KMS-backed workflow) aligned with [Secrets and Configuration Management](../secrets-config-management/Secrets%20and%20Configuration%20Management.md). Document secret names, owners, and rotation triggers only.
5. **Choose manifest packaging (Kustomize vs Helm):** Use Kustomize for first-party app overlays across environments when templating complexity is low. Use Helm (noting Helm v4 vs v3 chart/CLI compatibility) when distributing reusable packages or consuming vetted third-party charts; pin chart versions and image digests, and render templates (`helm template` / `kustomize build`) in CI for diff review.
6. **Enforce RBAC and NetworkPolicies:** Create a dedicated `ServiceAccount` per workload with minimum namespace-scoped `Role`/`RoleBinding` permissions. Add default-deny ingress/egress `NetworkPolicy` rules in namespaces backed by a CNI that enforces them, explicitly allowing only required pod-to-pod, DNS, and egress paths.
7. **Design rollout, rollback, and verification:** Configure `RollingUpdate` (`maxUnavailable`, `maxSurge`) or progressive delivery (canary/blue-green) integrated with [CI-CD and Release Design](../ci-cd-release-design/CI-CD%20and%20Release%20Design.md). Require `kubectl diff` or rendered manifest review before apply, automated rollout status checks (`kubectl rollout status`), and documented `kubectl rollout undo` or Git-revert rollback steps.
8. **Prepare debugging and observability runbook:** Pair workload metrics, structured logs, and traces with [Observability and SLO Design](../observability-slo-design/Observability%20and%20SLO%20Design.md). Include deterministic triage commands for `CrashLoopBackOff`, `ImagePullBackOff`, `OOMKilled`, `Pending` scheduling failures, probe failures, and DNS/NetworkPolicy blocks (`kubectl describe`, `kubectl logs --previous`, `kubectl get events`, ephemeral debug containers where permitted).

## Stopping Conditions

- Stop and escalate to [Hosting and Runtime Selection](../hosting-runtime-selection/Hosting%20and%20Runtime%20Selection.md) if the team lacks cluster-operations capacity and a managed PaaS or serverless runtime satisfies requirements at lower risk.
- Stop before applying any R2/R3 cluster mutation, installing a cluster-wide operator/CRD, or modifying production RBAC/NetworkPolicies until explicit authorization and rollback evidence are in place.
- Stop if plaintext secrets or unpinned `:latest` images appear in deployment manifests.

## Required Outputs and Evidence

- Workload architecture table mapping each service to controller type, replica/PDB policy, probes, resource requests/limits, and HPA bounds
- Manifest packaging decision (Kustomize vs Helm) with environment overlay structure and image/chart pinning rules
- Security boundary spec: `ServiceAccount`, RBAC roles, `NetworkPolicy` allow-list, and external secret delivery flow (secret names only)
- Rollout, rollback, and dry-run verification checklist (`kubectl diff`, rollout status, and revert procedure)
- Pod and cluster triage runbook for common failure states

## References

- [Kubernetes Operations Design Evidence](references/kubernetes-operations-design-evidence.md)
- [Container Design and Hardening](../container-design-and-hardening/Container%20Design%20and%20Hardening.md)
- [Hosting and Runtime Selection](../hosting-runtime-selection/Hosting%20and%20Runtime%20Selection.md)
- [Secrets and Configuration Management](../secrets-config-management/Secrets%20and%20Configuration%20Management.md)
- [CI-CD and Release Design](../ci-cd-release-design/CI-CD%20and%20Release%20Design.md)
- [Observability and SLO Design](../observability-slo-design/Observability%20and%20SLO%20Design.md)
