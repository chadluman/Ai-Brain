---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [evidence, docker, containers, security, buildkit]
sources:
  - https://docs.docker.com/build/building/best-practices/
  - https://docs.docker.com/build/building/secrets/
  - https://docs.docker.com/engine/security/
  - https://github.com/GoogleContainerTools/distroless
---

# Docker Container Hardening — Evidence Notes

Verified against official primary documentation on **2026-12-21**.

## Verified Primary-Source Facts

- [Docker Building Best Practices](https://docs.docker.com/build/building/best-practices/) documents multi-stage builds to separate build toolchains from final runtime artifacts, reusable build stages, selecting minimal trusted base images, `.dockerignore` usage, and BuildKit caching/layer hygiene.
- [Docker Build Secrets](https://docs.docker.com/build/building/secrets/) explicitly documents that build arguments (`ARG`) and environment variables (`ENV`) are inappropriate for secrets because they persist in the final image, and documents BuildKit secret mounts (`--mount=type=secret`) and SSH mounts (`--mount=type=ssh`) that expose credentials only for the duration of a single `RUN` instruction.
- [Docker Engine Security](https://docs.docker.com/engine/security/) documents the four primary security domains—kernel namespaces/cgroups, Docker daemon attack surface, container configuration profile loopholes, and kernel hardening features (capabilities, seccomp, AppArmor/SELinux).
- [GoogleContainerTools/distroless](https://github.com/GoogleContainerTools/distroless) documents language-focused container images that omit the underlying operating system, shells, and package managers to minimize runtime attack surface.

## Engineering Recommendations vs. Verified Facts

- **Verified facts:** Multi-stage build mechanics, `ARG`/`ENV` persistence vs. BuildKit secret/SSH mounts, Docker Engine namespace/cgroup/kernel-hardening surfaces, and distroless image composition are directly documented by Docker and GoogleContainerTools.
- **Hardening recommendations:** Pinning base images by `@sha256` digest, pairing numeric non-root `USER` with `--read-only`, `--cap-drop=ALL`, and `--security-opt=no-new-privileges:true`, requiring SBOM + Trivy CI gates, and using JSON exec-form `ENTRYPOINT`/`CMD` for reliable `SIGTERM` delivery are production engineering recommendations built on those mechanisms.
