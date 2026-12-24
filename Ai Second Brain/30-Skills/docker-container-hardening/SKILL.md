---
name: docker-container-hardening
description: Use when hardening Dockerfiles and container runtimes: multi-stage distroless builds pinned by digest, BuildKit secret/cache mounts, non-root read-only roots, dropped capabilities, SBOM scans, and SIGTERM.
---

# Docker Container Hardening

## Purpose

Implement production-hardened Dockerfiles and Docker Engine container runtime configurations using multi-stage builds, digest-pinned minimal/distroless bases, BuildKit secret and cache mounts, least-privilege runtime isolation, supply-chain scanning, and clean PID 1 shutdown.

## When To Use

- Writing or reviewing Dockerfiles and `docker buildx` / BuildKit workflows for production services.
- Hardening container runtime flags (`docker run`, Compose, or orchestrator specs) for non-root, read-only filesystems, and dropped Linux capabilities.
- Fixing leaked build credentials, bloated build contexts, missing SBOM/vulnerability gates, or abrupt container shutdowns.

## Pair With

- [Container Design and Hardening](../container-design-and-hardening/SKILL.md) for overarching container architecture principles and signing concepts.
- [Kubernetes Operations Design](../kubernetes-operations-design/SKILL.md) for Pod Security Standards, probes, and cluster-level runtime enforcement.
- [Software Supply Chain Review](../software-supply-chain-review/SKILL.md) for provenance, SBOM governance, and dependency admission rules.

## Core Engineering Rules

1. **Multi-stage builds & digest-pinned minimal bases:** Compile and install build toolchains in a dedicated builder stage, then copy only runtime artifacts into a minimal or distroless runtime stage (e.g., `gcr.io/distroless/*:nonroot`, which omits shells and package managers). Pin base images by immutable `@sha256:...` digest—never `:latest`—and pair with automated digest updates.
2. **`.dockerignore` & BuildKit cache hygiene:** Maintain a strict `.dockerignore` excluding `.git`, `.env*`, local credentials, test fixtures, and build outputs so secrets never enter the build context and layer caches stay fast. Use BuildKit `RUN --mount=type=cache,...` for package manager caches instead of leaving cache directories in image layers.
3. **BuildKit secrets—never `ARG` or `ENV`:** Never pass tokens, private registry credentials, or SSH keys through `ARG`, `ENV`, or `COPY`, because they persist in image history and layers. Use `RUN --mount=type=secret,id=...` (or `--mount=type=ssh`) so credentials exist only transiently during that single `RUN` instruction.
4. **Non-root, read-only rootfs & dropped capabilities:** Set a non-root `USER` (numeric UID/GID for Kubernetes compatibility) in the Dockerfile. At runtime, enforce a read-only root filesystem (`--read-only` with explicit `tmpfs` only for required temp paths), drop all Linux capabilities (`--cap-drop=ALL`, adding back only a justified minimum), and set `--security-opt=no-new-privileges:true` alongside default seccomp/AppArmor profiles.
5. **SBOM generation & vulnerability gates:** Generate an SBOM per built image (e.g., BuildKit `--sbom=true` or Syft) and scan every image in CI (e.g., Trivy) against a documented severity/fixable-CVE gate before pushing to production registries.
6. **Healthchecks & graceful `SIGTERM` shutdown:** Use JSON exec-form `ENTRYPOINT ["..."]` / `CMD ["..."]` instead of shell form so your application receives `SIGTERM` directly rather than being orphaned under `/bin/sh`. Where a runtime needs PID 1 zombie reaping, use `--init` (or `tini`), handle `SIGTERM` to drain in-flight requests cleanly, and define lightweight `HEALTHCHECK` (or orchestrator probes) that avoid heavy side effects.

## Safety & Risk Boundaries

- This skill is `R0` documentation. Building images locally, scanning images, or running containers in an isolated environment is `R2` (inspect Dockerfiles, base image provenance, and mount scopes first).
- Pushing images to production registries, modifying production runtime security profiles, or running privileged/host-mounted containers is `R3` and requires explicit user authorization and a verified rollback image digest.

## Evidence & References

- See [evidence notes](references/docker-container-hardening-evidence.md) for verified primary documentation (checked 2026-12-21) and the separation between documented Docker/BuildKit mechanics and hardening recommendations.
