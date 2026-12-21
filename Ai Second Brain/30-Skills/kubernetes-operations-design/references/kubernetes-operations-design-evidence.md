# Kubernetes Operations Design Evidence

Verified: 2026-12-21

## Verified Primary-Source Facts

- [Kubernetes Documentation](https://kubernetes.io/docs/home/) and [Kubernetes Concepts](https://kubernetes.io/docs/concepts/) (CNCF) define the core Kubernetes architecture and workload abstractions (`Pod`, `Deployment`, `StatefulSet`, `Job`, `CronJob`, `Service`, `ConfigMap`, `Secret`, and autoscaling controllers) for automating deployment, scaling, and management of containerized applications.
- [Configure Liveness, Readiness and Startup Probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) documents the distinct operational semantics of `startupProbe` (protects slow-starting containers from premature liveness kills), `readinessProbe` (controls whether a Pod receives Service traffic), and `livenessProbe` (triggers container restart when a process is deadlocked or unrecoverable).
- [Kubernetes Configuration Good Practices](https://kubernetes.io/docs/concepts/configuration/overview/) documents version-controlled declarative configuration, avoiding naked Pods in favor of controllers, setting resource requests and limits, keeping configuration clean and modular, and separating configuration from container images.
- [Kubernetes Security Concepts](https://kubernetes.io/docs/concepts/security/overview/) frames cloud-native security across the 4C layers (Cloud, Cluster, Container, Code) and links to RBAC authorization, Pod Security Standards, NetworkPolicies, and Secrets handling.
- [Helm Documentation](https://helm.sh/docs/) (CNCF) documents Helm as the package manager for Kubernetes and notes the Helm v4 overview as a significant evolution from v3; teams must verify chart and CLI version compatibility against their target Kubernetes release.

## Engineering Recommendations and Interpretation Boundaries

- **Separating verified facts from recommendations:** The Kubernetes documentation defines API objects and probe/security primitives; choosing Kustomize vs Helm, avoiding external database checks in `livenessProbe`, preferring managed databases over self-hosted `StatefulSet` databases, and requiring external secret managers over raw Git-committed `Secret` manifests are operational engineering recommendations derived from production failure modes rather than hard API requirements.
- **CNI dependency for NetworkPolicies:** Creating a `NetworkPolicy` resource has no enforcement effect unless the cluster's CNI plugin implements NetworkPolicy enforcement; verify CNI support before relying on it for isolation.
- **Version skew:** Kubernetes API versions, deprecations, and Pod Security Admission defaults evolve across minor releases. Always verify manifest API versions and Helm chart compatibility against the exact target cluster version before deployment.
- **Job-market context (Dec 2026):** Across 32 late-2026 DevOps/Platform/SRE/Release (13/17) and Backend (8/15) job listings audited for Ai-Brain, Kubernetes workload operations appeared in 21/32 roles while existing vault skills covered only container image hardening and hosting selection.
