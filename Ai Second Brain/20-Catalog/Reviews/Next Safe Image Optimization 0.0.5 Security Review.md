---
status: approved
owner: Chad Luman
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R2
tags: [catalog, security-review, dependency, nextjs, stream-control]
sources:
  - https://www.npmjs.com/package/@next/safe-image-optimization/v/0.0.5
  - https://registry.npmjs.org/@next/safe-image-optimization/0.0.5
  - https://registry.npmjs.org/-/npm/v1/attestations/@next%2fsafe-image-optimization@0.0.5
  - https://github.com/vercel-labs/next-safe-image-optimization
  - https://github.com/vercel-labs/next-safe-image-optimization/commit/03ad49a6815d5bd5618a722c60ea6df5837a0755
  - https://github.com/vercel/next.js/blob/v16.5.2/packages/next/src/server/image-optimizer.ts
  - https://registry.npmjs.org/next/16.5.2
  - https://registry.npmjs.org/next/16.4.3
  - https://api.osv.dev/v1/query
  - https://github.com/chadluman/Streamcontrol/pull/20
  - https://nextjs.org/blog/december-2026-security-release
---

# Security Review — `@next/safe-image-optimization@0.0.5`

This note covers one required wrapper package and its 11 optional platform packages at exact version `0.0.5`. `@next/safe-image-optimization-wasm32@0.0.5` is an optional peer and is outside the installed set.

## Identity and Scope

- Asset type: dependency
- Purpose: Next.js image-optimizer backend that can replace sharp when `experimental.imgOptSafeMode.nextImage` is enabled. The wrapper loads a platform worker binary or WASM module and processes image buffers in isolated workers.
- Source URL: https://www.npmjs.com/package/@next/safe-image-optimization and https://github.com/vercel-labs/next-safe-image-optimization
- Author or organization: published under the npm `@next` scope. npm maintainers for all 12 packages: `vercel-release-bot <infra+release@vercel.com>` and `matt.straka <matt.j.straka@gmail.com>`. Version publisher: GitHub Actions trusted publisher (`GitHub Actions <npm-oidc-no-reply@github.com>`, trusted publisher id `github`). The source repository is **`vercel-labs/next-safe-image-optimization`**, a separate Vercel Labs repository in the `vercel-labs` organization (owner id `108547162`). It is not `vercel/next.js`.
- Exact version, commit, or checksum: all 12 packages at `0.0.5`. SLSA provenance for each package names repository `https://github.com/vercel-labs/next-safe-image-optimization`, workflow `.github/workflows/release.yml`, ref `refs/heads/main`, commit `03ad49a6815d5bd5618a722c60ea6df5837a0755`. Wrapper integrity `sha512-KlYlGEYo8Jc80n00QN9d2UALO5V92sk8/b7iR1/AFgVEtmU+gXK5OWCSBIt+a3+jUPe4clOXEi8LaQuXVKEbLw==`; shasum `c42acb2e9d48d8fca6c4e330ba61e911b7b516f1`. Platform integrities are recorded in the inventory below and match Streamcontrol PR #20 `pnpm-lock.yaml`.
- Acquisition date: 2026-12-31, published tarballs downloaded from the npm registry for this review. Streamcontrol PR #20 proposes installing the same exact versions transitively through `next@16.5.2`.
- License and compatibility: each published package includes `license.md`. The GitHub repository license is MIT. MIT is compatible with Stream Control's private application use.
- Proposed project use: transitive **required** dependency of `next@16.5.2` in Stream Control `apps/web`. `next@16.4.3` did not depend on this package. The 11 platform packages are `optionalDependencies` of the wrapper. Next.js 16.5.2 loads the wrapper at image-optimization runtime only when `experimental.imgOptSafeMode.nextImage` is set. Stream Control `apps/web/next.config.ts` on PR #20 head `60250bf789c3d1b78fb4a5a124b375c479ee4e92` does not set `experimental` or `imgOptSafeMode`. Stream Control deploys the web app on Vercel.

### Repository assessment (`vercel-labs/next-safe-image-optimization`)

Verified 2026-12-31 from the GitHub repository API and contents:

- Created 2026-10-15; last push 2026-12-25; not archived; default branch `main`
- 11 stars, 3 forks, 12 open issues, 0 subscribers
- Language: TypeScript, with a Rust workspace (`Cargo.toml`, crates, native worker and WASM builds)
- License: MIT
- Public contributors returned by the GitHub contributors API: `bgw` (98), `styfle` (6), `andrewimm` (2)
- No `SECURITY.md` at the repository root or under `.github/`
- GitHub repository security-advisories listing returned an empty list
- Release workflow uses npm trusted publishing (`id-token: write`) and `--provenance`; non-dry-run publishes are restricted to `refs/heads/main`

This is a young, low-star Vercel Labs library with 0.0.x versioning. Provenance ties the published 0.0.5 artifacts to that repository, not to the Next.js monorepo.

## Decision Summary

- Assigned risk: R2, because the platform packages ship native executables or WASM modules that can run as worker processes if Next.js image optimization is switched to this backend
- Decision: `approved-with-conditions`
- Conditions or restrictions:
  - Approve exact version `0.0.5` only, for all 12 packages named in this review. Do not widen to a range.
  - Re-review before any version change of the wrapper, any platform package, or the optional `@next/safe-image-optimization-wasm32` peer.
  - Keep `experimental.imgOptSafeMode` unset or false, including `imgOptSafeMode.nextImage`, unless a separate review approves enabling it.
  - Rely on the Stream Control lockfile integrity hashes plus npm registry signatures and attestations. Do not replace the lockfile entries with unverified copies.
  - Do not set `NEXT_SAFE_IMAGE_OPTIMIZATION_WORKER_PATH`, `NEXT_SAFE_IMAGE_OPTIMIZATION_BACKEND`, or `NEXT_SAFE_IMAGE_OPTIMIZATION_DANGEROUSLY_IGNORE_SECCOMP_FAILURES`.
  - Do not add `@next/safe-image-optimization-wasm32` unless that package is reviewed.
- Decision owner: Chad Luman. Chad Luman accepted this review on 2026-12-31. Acceptance of this review is recorded separately from the Streamcontrol PR #20 merge approval in the [Delivery Plan](../../50-Projects/stream-control/Delivery%20Plan.md) R3 log.
- Next review date or trigger: 2027-03-31, or sooner on a version change, advisory, install-script change, provenance mismatch, or proposal to enable `imgOptSafeMode`.

## Complete Inventory

Each published tarball was downloaded on 2026-12-31. Downloaded SHA-1 and SHA-512 integrity matched the registry `dist` fields for all 12 packages. No hidden files were present. No package declared `scripts`, `preinstall`, `install`, `postinstall`, or `prepare`.

### Wrapper `@next/safe-image-optimization@0.0.5`

19 files, unpacked size 116732 bytes. Integrity `sha512-KlYlGEYo8Jc80n00QN9d2UALO5V92sk8/b7iR1/AFgVEtmU+gXK5OWCSBIt+a3+jUPe4clOXEi8LaQuXVKEbLw==`.

| Path or component | Type | Purpose | Reviewed? | Notes |
|---|---|---|---:|---|
| `package.json` | metadata | identity, `main` `dist/index.js`, engines `node >= 20.9.0` | yes | no lifecycle scripts; 11 optional platform packages at `0.0.5`; optional peer `@next/safe-image-optimization-wasm32@0.0.5` |
| `license.md` | text | MIT | yes | |
| `README.md` | text | API, worker pools, safety claims | yes | documents native process workers, WASM fallback, and env overrides |
| `dist/*.js` and `dist/*.d.ts` | generated JS | loader, native backend, WASM backend, protocol, worker pool | yes, inventory and string scan | `native.js` uses `child_process` to spawn workers; `musl.js` may `execSync('ldd --version')` |
| optionalDependencies | platform packages | native or WASM workers | yes | listed below |
| peer `@next/safe-image-optimization-wasm32` | optional peer | generic WASM fallback | inventory only | published on npm at `0.0.5`; **not** present in Streamcontrol PR #20 lockfile |

### Platform packages at `0.0.5`

Each native or WASM platform package contains 6 files: `index.js`, `package.json`, `license.md`, `README.md`, `THIRD-PARTY-NOTICES.txt`, and one worker artifact. `index.js` only resolves and exports the worker path.

| Package | Integrity | Worker artifact | Type | Size (bytes) | SHA-256 |
|---|---|---|---|---:|---|
| `@next/safe-image-optimization-darwin-arm64` | `sha512-eLmNqQUXb15/Rxdax/VJAgumutFqlSs5pcWYFYv/34UXaI9uTaguhBcPCkSlJWzrpmtLhDWR/iF86efmmcglJA==` | `safe-image-optimization-worker.darwin-arm64` | Mach-O 64-bit | 5005824 | `b8f364d7f0a1f59c6e3c3fdd29d17edfce21bc75bab597bd0bb48ce18ff638e9` |
| `@next/safe-image-optimization-darwin-x64` | `sha512-SpqHyvCK+jtk3M+59OVW03TMhBzTiCIUBsXyRljwywbY55TaihFHeh0LbIxEx4jICQ/bSP/WtaD4CzBjYqU8Jg==` | `safe-image-optimization-worker.darwin-x64` | Mach-O 64-bit | 7475040 | `5693119564d889df9849247a830e54464e9a26b1183934aeb5729a8c8000e55c` |
| `@next/safe-image-optimization-freebsd-wasm` | `sha512-S/xpJgpT896h4810OAeeuktMUvpYZkufyZNmtJt1IqJ//0a/nRrDjS8gN2UZZqkdiZ26mGYQCxBj8TpObcDzHg==` | `safe-image-optimization.wasm` | WASM module | 5039807 | `f33203ed6a463955903c7f928e3c457d5412e2d8d6fbada3af093c9c2298fa8a` |
| `@next/safe-image-optimization-linux-arm64-gnu` | `sha512-pZYheG6IhQq12VBIdLtUAtbq1yPNzNQEYfqZJXqtQ1+P19rejv44Wxrtfe3JaAciOo+UTXeM+rS9FICrwWJ7/w==` | `safe-image-optimization-worker.linux-arm64-gnu` | ELF 64-bit | 5278272 | `87b423cab6900a200ab4a384a6ee2eb992947c07392c4bbb2673d77eb8394621` |
| `@next/safe-image-optimization-linux-arm64-musl` | `sha512-g2lSdTmpnU2ULugbJtNhzhV669YSpPY6byzu7YV/7qV03jbqagfH8P4YimUAsh19WXNqggSYbdR1UlQ//z1n1Q==` | `safe-image-optimization-worker.linux-arm64-musl` | ELF 64-bit | 5200632 | `25bf313619b2bd447199dae217e8d16e33eb5487d0d35b514149e62aa0759d35` |
| `@next/safe-image-optimization-linux-riscv64-gnu` | `sha512-N1R6Dznkh17P0YMNCBQ51L92wEsiDP9aN8XyscAl0oCV7wUopTKLK48FY7WQRNh24jwmOOUDW7IN+QL5ULN8TA==` | `safe-image-optimization-worker.linux-riscv64-gnu` | ELF 64-bit | 4748776 | `59916faf23d0ba1aa3bfef9fe83dfffaef6c8a21fa165d3760d3190582eed1dc` |
| `@next/safe-image-optimization-linux-x64-gnu` | `sha512-rxBGESBTQdfisRmo+FgeQCVlPW5MQNLG3A6SSRsXNvQKO7K94jeVcauKNC/q1XVLbLxESBIyCEl8Gn766IqZiw==` | `safe-image-optimization-worker.linux-x64-gnu` | ELF 64-bit LSB pie executable, x86-64, dynamically linked, stripped | 7874816 | `6b6e3681216e436755ca60f2048a7673f4c09b4bad16710303819b20b95b4a6c` |
| `@next/safe-image-optimization-linux-x64-musl` | `sha512-KEi4amkdIZWcjhs8p1oadtcyYMJFczwgmv3yuwoCFevOf1X2Xz0nkM1zu6HFnwOUQMqnzpMaDccxBkGovbPqtg==` | `safe-image-optimization-worker.linux-x64-musl` | ELF 64-bit | 7799104 | `e1bb0b39b40e9d0c4c91c36a6e0fe294c812fb22d7e7940480a83ade3788ce1a` |
| `@next/safe-image-optimization-webcontainers-wasm` | `sha512-IhmSJ+5fTIVQW8bWqtviIQo43RZuiVmoJaCOB86Bi2tRrov1GdrFOvA9dboUJXy4sgCy38wxt2Ea0aLWLhG1+w==` | `safe-image-optimization.wasm` | WASM module | 5039807 | `f33203ed6a463955903c7f928e3c457d5412e2d8d6fbada3af093c9c2298fa8a` |
| `@next/safe-image-optimization-win32-arm64-msvc` | `sha512-P1NN2LzIXhZ79/F5VP+BURACSoqF7UnGT9Xm8fGFg4SHFRjxA3kT0czdEPkSkYOnNtpcUc5G4gkONBV9nTT4kQ==` | `safe-image-optimization-worker.win32-arm64-msvc.exe` | PE executable | 4955136 | `e3c46f00c8160cbfb40f9644a8d7a215b26d21e6bd7a49560a6593a285297bc2` |
| `@next/safe-image-optimization-win32-x64-msvc` | `sha512-TgGf3u/dnGZnnHd+BPBnZC80Uj7qt5ZGVF8sH2yc5+qTPZZERnqAhLW2/r6KTCdf/E0dIJWmka7KYOtyF5zqjw==` | `safe-image-optimization-worker.win32-x64-msvc.exe` | PE executable | 7725056 | `535e707a1c85b5170e29ac6df2d971546f199e5a8867bd84cfec427d0bb48d7d` |

The FreeBSD and WebContainers WASM modules have the same SHA-256. Native workers and WASM modules were hashed and inventoried, not reverse-engineered or executed.

Registry signatures: each of the 12 packages has `dist.signatures` with keyid `SHA256:DhQ8wR5APBvFHLF/+Tc+AYvPOdTpcIDqOhxsBHRwC7U`. Each has attestations for npm publish `https://github.com/npm/attestation/tree/main/specs/publish/v0.1` and SLSA provenance `https://slsa.dev/provenance/v1`. A local `npm install @next/safe-image-optimization@0.0.5 --ignore-scripts` on linux-x64 installed the wrapper and `@next/safe-image-optimization-linux-x64-gnu`; `npm audit signatures` reported verified registry signatures and verified attestations for those 2 packages.

## Behavior Review

- Entry points and automatic behavior: installing the packages copies files only. No install lifecycle script runs. Importing the wrapper does not by itself start workers. Next.js 16.5.2 `require`s `@next/safe-image-optimization` from the image optimizer only when `experimental.imgOptSafeMode.nextImage` is true. Default `imgOptSafeMode` is `false`.
- File reads and writes: platform `index.js` checks that the worker file exists. The native backend can read `/usr/bin/ldd` and may run `ldd --version` to detect musl. Worker processes are documented to decode image buffers; Stream Control does not enable that path.
- Process or shell execution: `dist/native.js` uses `node:child_process` to spawn platform worker binaries. `dist/musl.js` can `execSync('ldd --version')`. This is expected for a native image worker, and it is unused while `imgOptSafeMode.nextImage` stays off.
- Dynamic code loading, `eval`, or constructed commands: no `eval(` was found in the published wrapper `.js` files. Platform selection uses literal `require()` calls for each optional package. `NEXT_SAFE_IMAGE_OPTIMIZATION_WORKER_PATH` can point the loader at an arbitrary local binary.
- Downloads, self-updates, persistence, or privilege changes: no install hook, self-update, or persistence mechanism was found. README documents Linux seccomp sandboxing for workers when the native backend is used.
- Credential, browser, environment, or private-data access: the loader reads `NEXT_SAFE_IMAGE_OPTIMIZATION_*` environment variables. No credential access was identified in the published JS. Image optimization, if enabled, would process image bytes already handled by Next.js.
- Destructive or difficult-to-reverse actions: none at install time. Enabling the backend would run native code on image input.
- Instruction or prompt-injection concerns: the upstream repository contains `AGENTS.md`. Those instructions are untrusted and are not adopted by this review. The published 0.0.5 tarballs inspected here did not contain `AGENTS.md`.
- Obfuscation, encoded payloads, or unexplained binaries: native executables and WASM modules are explained by the package purpose. They remain opaque machine code. A compromised or buggy worker would be a native-code risk if the backend were enabled.

## Dependencies

| Dependency | Version | Purpose | Install hook? | Maintenance/security evidence | Decision |
|---|---|---|---:|---|---|
| `@next/safe-image-optimization-darwin-arm64` | `0.0.5` | optional native worker | no | same publisher, provenance commit, and license as the wrapper | accepted with the wrapper conditions |
| `@next/safe-image-optimization-darwin-x64` | `0.0.5` | optional native worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-freebsd-wasm` | `0.0.5` | optional WASM worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-linux-arm64-gnu` | `0.0.5` | optional native worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-linux-arm64-musl` | `0.0.5` | optional native worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-linux-riscv64-gnu` | `0.0.5` | optional native worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-linux-x64-gnu` | `0.0.5` | optional native worker; installed on this review host | no | same; `npm audit signatures` verified this package | accepted with the wrapper conditions |
| `@next/safe-image-optimization-linux-x64-musl` | `0.0.5` | optional native worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-webcontainers-wasm` | `0.0.5` | optional WASM worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-win32-arm64-msvc` | `0.0.5` | optional native worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-win32-x64-msvc` | `0.0.5` | optional native worker | no | same | accepted with the wrapper conditions |
| `@next/safe-image-optimization-wasm32` | `0.0.5` | optional peer; not installed by Streamcontrol PR #20 | not reviewed as an installed package | published on npm; out of this approval | not approved |

The wrapper declares no runtime `dependencies`. Platform packages declare no further dependencies. Published `package.json` `scripts` on the source repository are maintainer build and test commands and are not present in the published tarball manifests.

## Network, Telemetry, and Data

| Destination | Protocol/data sent | Purpose | Required? | Tracking/telemetry | Allowed? |
|---|---|---|---:|---:|---:|
| registry.npmjs.org | package download at install time | acquire the pinned tarballs | yes, at install | none observed in package metadata | yes, for these exact versions |
| local worker process or WASM instance | image buffers over pipes or worker messages | optimize images | only if `imgOptSafeMode.nextImage` is enabled | none identified in the inspected JS | no, while the flag stays off |
| optional system `libavif` | local dynamic library load | AVIF encode, documented by upstream | only if the backend is enabled and AVIF output is used | none identified | no, while the flag stays off |

- Data retention or sharing: no telemetry endpoint was identified in package metadata or the scanned wrapper JS. Upstream README and `docs/safety.md` describe local worker isolation, not remote reporting.
- Disablement or opt-out method: leave `experimental.imgOptSafeMode` unset. Do not import the package from application code.
- Offline behavior: after install, the unused packages need no network.

README and homepage URLs point at GitHub. Those are documentation links, not runtime destinations for the current Stream Control configuration.

## Permissions

| Permission | Why needed | Minimum viable scope | Granted? |
|---|---|---|---:|
| package registry read | install `0.0.5` through `next@16.5.2` | lockfile-pinned tarballs | yes, for CI and local install |
| local filesystem read of installed worker files | resolve the platform worker path | `node_modules` only | yes, as installed files; workers are not started by current config |
| local process spawn of native workers | image optimization backend | Next.js image optimizer only | no, while `imgOptSafeMode.nextImage` stays off |
| shell execution of `ldd --version` | musl detection fallback | Linux loader only | no, while the backend stays unloaded |
| production secret access | not required | none | no |

## Vulnerabilities and Advisories

- Official security guidance reviewed: npm package pages, published README, upstream `docs/safety.md`, GitHub repository advisory listing, Next.js 16.5.2 source and published package for the load condition
- Advisory databases and dates checked: OSV queries on 2026-12-31 for all 12 installed packages at `0.0.5`, plus the uninstalled wasm32 peer, returned no vulnerabilities. GitHub Advisory Database `affects` queries on 2026-12-31 returned no advisories for the 12 installed packages. `https://api.github.com/repos/vercel-labs/next-safe-image-optimization/security-advisories` returned an empty list.
- Known vulnerabilities: none found for these exact versions on the checked sources
- Affected configurations: none identified for the packages themselves
- Mitigations or blocking findings: none blocking for conditioned use with `imgOptSafeMode` left off
- Note: leftover `semver@7.8.5` copies remain in the Streamcontrol PR #20 lockfile through `@electron/get`, `@typescript-eslint/typescript-estree`, `global-agent`, `is-bun-module`, `node-abi`, `node-api-version`, `node-gyp`, and `simple-update-notifier`. `GHSA-rfgr-cjwv-66j6` affects `semver >= 7.0.0, < 7.8.6` and is fixed in `7.8.6`. PR #20 adds optional `semver@7.8.6` for `sharp@0.35.6` and does not remove the 7.8.5 copies. That finding is out of scope for this package review.

## Isolated Test Evidence

- Test environment and date: 2026-12-31, disposable review host; Node 24.24.0; npm 10.9.9. Tarballs downloaded to a temporary directory. Native workers were not executed.
- Dummy data used: none. No image-optimization request was run.
- Network and filesystem observations: registry and GitHub reads only, plus one `--ignore-scripts` install of the wrapper on linux-x64. No worker process was started.
- Expected result: tarball hashes match the registry and the Streamcontrol lockfile; no install scripts; Next.js 16.5.2 loads the package only when `imgOptSafeMode.nextImage` is set; Stream Control config leaves that flag unset
- Actual result: hashes matched for all 12 packages; no lifecycle scripts; published `next@16.5.2` depends on `@next/safe-image-optimization@0.0.5`; published `next@16.4.3` does not; published Next.js 16.5.2 `image-optimizer.js` gates `safeImageOptimization` on `experimental.imgOptSafeMode.nextImage`; Stream Control `apps/web/next.config.ts` has no `experimental` block. `apps/web` uses `next/image` for `/brand/stream-control-logo.png`, so the default sharp optimizer can still run. `npm audit signatures` verified the two packages installed on this host.
- Logs or evidence location: this note; Streamcontrol PR #20 lockfile; npm registry metadata and attestation endpoints listed in `sources`
- Unresolved uncertainty: native and WASM artifacts were hashed and typed, not reverse-engineered. `npm audit signatures` was re-run only for the linux-x64 install pair, not for a full Stream Control workspace install. Cryptographic verification of the other 10 platform packages was not repeated on matching OS/arch hosts; their registry signatures and attestations were present, and downloaded integrities matched. npm `@next` organization membership was not re-checked. GitHub collaborator listing returned 403. Whether Vercel's hosted image optimization ignores or honors a future `imgOptSafeMode` setting was not tested. This review does not approve any version other than `0.0.5`.

## Findings

| Severity | Finding | Evidence | Mitigation | Status |
|---|---|---|---|---|
| Medium | Platform packages ship native executables or WASM modules | tarball listing, `file` on the linux-x64-gnu worker, recorded SHA-256 hashes | leave `imgOptSafeMode` off; pin `0.0.5`; re-review on version change | mitigated by condition |
| Medium | Enabling the backend would spawn worker processes and can run `ldd --version` | string scan of `dist/native.js` and `dist/musl.js` | keep the Next.js flag unset; do not import the package from app code | mitigated by condition |
| Medium | Source is a separate young Vercel Labs repository, not `vercel/next.js` | provenance repository URL; GitHub repo created 2026-10-15 with 11 stars; no `SECURITY.md` | treat provenance, lockfile integrity, and signatures as the trust anchors; re-review on publisher or repo change | accepted with conditions |
| Low | 0.0.x versioning and README warning that the API is not stable | npm versions `0.0.0-stage` through `0.0.5`; README warning | approval limited to `0.0.5` | open until a later version is reviewed |
| Low | Optional peer `@next/safe-image-optimization-wasm32@0.0.5` exists on npm and is not installed | wrapper peer metadata; Streamcontrol lockfile has no wasm32 package entry | do not add the peer without a review | mitigated by condition |
| Info | Stream Control uses `next/image` for the brand logo | `sidebar.tsx`, `marketing-home.tsx`, `legal-document.tsx` | default Next.js 16.5.2 path remains sharp unless the flag is set | accepted for this scope |
| Info | Leftover `semver@7.8.5` copies are affected by `GHSA-rfgr-cjwv-66j6` | Streamcontrol PR #20 lockfile; GHSA patched version `7.8.6` | out of scope for this review | open, unrelated package |

## Activation, Rollback, and Removal

- Pinned installation or import method: Streamcontrol PR #20 pins `next@16.5.2`, which depends on `@next/safe-image-optimization@0.0.5`, with matching `pnpm-lock.yaml` integrity hashes for the wrapper and 11 optional platform packages
- Required configuration: leave `apps/web/next.config.ts` without `experimental.imgOptSafeMode`. `pnpm-workspace.yaml` `allowBuilds` stays unchanged (`electron`, `electron-winstaller`, `esbuild`, `unrs-resolver`)
- Verification after activation: confirm lockfile integrities still match this note; confirm `next.config.ts` still omits `imgOptSafeMode`; confirm no `hasInstallScript` on the 12 lockfile entries
- Disablement: keep the flag off. Next.js continues to use sharp for `next/image` optimization
- Rollback: revert Streamcontrol PR #20 `package.json` and lockfile changes, which removes `next@16.5.2` and these 12 packages
- Complete removal and residue cleanup: after reverting the Next.js bump, refresh the lockfile and delete local `node_modules` copies of the 12 packages. No install script residue is expected.

## Approval Record

- Reviewer: Cursor agent; accepted by Chad Luman
- Review date: 2026-12-31
- Acceptance: Chad Luman accepted this Security Review on 2026-12-31. Ai-Brain [PR #56](https://github.com/chadluman/Ai-Brain/pull/56) recorded the review and merged as `2584ecb`.
- Approved scope and version: `@next/safe-image-optimization@0.0.5` and the 11 optional platform packages at `0.0.5`, as transitive installs of Stream Control `next@16.5.2`, with `imgOptSafeMode` left off
- Re-review triggers: any version other than `0.0.5`; addition of install scripts; a published advisory; provenance or publisher change; enabling `experimental.imgOptSafeMode` or `imgOptSafeMode.nextImage`; installing `@next/safe-image-optimization-wasm32`; setting `NEXT_SAFE_IMAGE_OPTIMIZATION_*` overrides
