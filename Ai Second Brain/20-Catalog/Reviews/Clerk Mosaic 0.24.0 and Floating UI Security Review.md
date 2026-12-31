---
status: approved
owner: Chad Luman
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R2
tags: [catalog, security-review, dependency, clerk, stream-control]
sources:
  - https://www.npmjs.com/package/@clerk/mosaic/v/0.24.0
  - https://registry.npmjs.org/@clerk/mosaic/0.24.0
  - https://registry.npmjs.org/-/npm/v1/attestations/@clerk%2fmosaic@0.24.0
  - https://github.com/clerk/javascript
  - https://github.com/clerk/javascript/commit/985ed9be05fb3d105bce9fd33563139ee0a60328
  - https://www.npmjs.com/package/@floating-ui/react/v/0.27.20
  - https://github.com/floating-ui/floating-ui
  - https://github.com/floating-ui/floating-ui/commit/12d94738472e922e1b3fa31b02b2b61b9ed77e6a
  - https://github.com/floating-ui/floating-ui/commit/799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c
  - https://www.npmjs.com/package/tabbable/v/6.5.3
  - https://github.com/focus-trap/tabbable
  - https://github.com/focus-trap/tabbable/commit/4578a025eeddf3548bd07999a671bcee5b83da4e
  - https://api.osv.dev/v1/query
  - https://github.com/clerk/javascript/security/advisories/GHSA-wpqf-h9rq-rg73
  - https://github.com/chadluman/Streamcontrol/pull/22
---

# Security Review — `@clerk/mosaic@0.24.0` and Floating UI transitives

This note covers seven exact versions introduced as required transitive installs of Streamcontrol [PR #22](https://github.com/chadluman/Streamcontrol/pull/22):

- `@clerk/mosaic@0.24.0`
- `@floating-ui/core@1.8.1`
- `@floating-ui/dom@1.8.1`
- `@floating-ui/react@0.27.20`
- `@floating-ui/react-dom@2.1.10`
- `@floating-ui/utils@0.2.13`
- `tabbable@6.5.3`

Updated Clerk packages on the same PR (`@clerk/nextjs@7.9.26`, `@clerk/backend@3.41.0`, `@clerk/react@6.22.4`, `@clerk/shared@4.55.0`) are existing direct or already-reviewed Clerk packages and are outside this new-package review, except where they explain why the seven packages enter the lockfile.

## Identity and Scope

- Asset type: dependency
- Purpose: Clerk Mosaic is Clerk's UI component package. `@clerk/react@6.22.4` declares `@clerk/mosaic` as a required dependency pinned to `0.24.0`. Mosaic uses `@floating-ui/react@0.27.20` for positioning. Floating UI and `tabbable` provide positioning, portal/focus helpers, and tabbable-element discovery.
- Source URL: npm package pages and the source repositories listed in `sources`
- Author or organization:
  - `@clerk/mosaic`: npm maintainers `colinclerk`, `bradenclerk`, `nikosdouvlis`, `jescalan`, `brkalow-clerk`, `dominic-clerk`. Publisher: GitHub Actions trusted publisher (`GitHub Actions <npm-oidc-no-reply@github.com>`, trusted publisher id `github`). Source: `clerk/javascript`.
  - `@floating-ui/*`: npm maintainers `fezvrasta` and `atomiks`. Publisher: GitHub Actions trusted publisher. Source: `floating-ui/floating-ui`.
  - `tabbable`: npm maintainers `davidtheclark` and `stefcameron`. Publisher: GitHub Actions trusted publisher. Source: `focus-trap/tabbable`.
- Exact version, commit, or checksum: see the inventory table. Streamcontrol PR #22 lockfile integrity hashes match the npm registry for all seven packages.
- Acquisition date: 2026-12-31. Published tarballs were downloaded from the npm registry for this review. Streamcontrol PR #22 proposes installing the same exact versions transitively through `@clerk/nextjs@7.9.26`.
- License and compatibility: all seven published packages declare MIT. MIT is compatible with Stream Control's private application use.
- Proposed project use: required transitive installs of `@clerk/nextjs@7.9.26` in Stream Control `apps/web`. The app currently depends on `@clerk/nextjs@7.9.23` on `main` and does not import `@clerk/mosaic`, `@clerk/mosaic/ui`, `@clerk/react/preview`, `@clerk/react/preview/styles.css`, or `@clerk/nextjs/preview`.

Dependency chain on PR #22 head `f125ac54576c68262206c28fe423c5ab0aa13cba`:

`@clerk/nextjs@7.9.26` -> `@clerk/react@6.22.4` (`dependencies["@clerk/mosaic"] = "0.24.0"`) -> `@clerk/mosaic@0.24.0` (`dependencies["@floating-ui/react"] = "0.27.20"`) -> `@floating-ui/react@0.27.20` -> `@floating-ui/react-dom@2.1.10`, `@floating-ui/utils@0.2.13`, `tabbable@6.5.3` -> `@floating-ui/dom@1.8.1` -> `@floating-ui/core@1.8.1` -> `@floating-ui/utils@0.2.13`.

`@clerk/backend@3.41.0` does not depend on these seven packages. `@clerk/nextjs/server` imports `@clerk/backend`, not `@clerk/react` or Mosaic.

### Repository assessment

Verified 2026-12-31 from the GitHub repository API:

| Repository | Created | Last push | Stars | Archived | License | Default branch |
|---|---|---|---:|---|---|---|
| `clerk/javascript` | 2021-12-14 | 2026-12-30 | 1795 | no | MIT | `main` |
| `floating-ui/floating-ui` | 2016-03-29 | 2026-12-31 | 33186 | no | MIT | `master` |
| `focus-trap/tabbable` | 2015-08-02 | 2026-12-30 | 633 | no | MIT | `master` |

`@clerk/mosaic@0.24.0` is 0.x versioning. `@clerk/react@6.22.4` pins it exactly. `@clerk/react` main entry does not import Mosaic. `@clerk/react@6.22.4` `./preview` re-exports `@clerk/mosaic/ui`. Published `@clerk/nextjs@7.9.26` has no `./preview` export and no preview files. Later `@clerk/nextjs@7.15.3` does export `./preview` and `./preview/styles.css`; that `./preview` module also re-exports `@clerk/mosaic/ui`. Stream Control application code does not import any of these preview entry points.

## Decision Summary

- Assigned risk: R2, because these are executable UI libraries that can run in the browser or during SSR if imported
- Decision: `approved-with-conditions`
- Conditions or restrictions:
  - Approve only the seven exact versions named in this review. Do not widen to ranges.
  - Re-review before any version change of any of the seven packages.
  - Do not import Mosaic or Clerk preview entry points from Stream Control application code unless a later review covers that use. Restricted imports include `@clerk/mosaic`, `@clerk/mosaic/ui`, `@clerk/react/preview`, `@clerk/react/preview/styles.css`, `@clerk/nextjs/preview`, and `@clerk/nextjs/preview/styles.css`.
  - Rely on the Stream Control lockfile integrity hashes plus npm registry signatures and attestations. Do not replace the lockfile entries with unverified copies.
  - Keep `pnpm-workspace.yaml` `allowBuilds` unchanged.
- Decision owner: Chad Luman. Chad Luman accepted this review on 2026-12-31. Acceptance of this review is recorded separately from the Streamcontrol PR #22 merge approval in the [Delivery Plan](../../50-Projects/stream-control/Delivery%20Plan.md) R3 log.
- Next review date or trigger: 2027-03-31, or sooner on a version change, advisory, install-script change, provenance mismatch, or proposal to import Mosaic or Clerk preview entry points (`@clerk/mosaic`, `@clerk/mosaic/ui`, `@clerk/react/preview`, `@clerk/nextjs/preview`) from application code.

## Complete Inventory

Each published tarball was downloaded on 2026-12-31. Downloaded SHA-1 and SHA-512 integrity matched the registry `dist` fields and the Streamcontrol PR #22 lockfile for all seven packages. No hidden files were present. No native binaries or WASM modules were found.

| Package | Files | Unpacked bytes | Integrity | Provenance commit | Install lifecycle |
|---|---:|---:|---|---|---|
| `@clerk/mosaic@0.24.0` | 2713 | 7505332 | `sha512-j6GsSz0KGptL1LJkLwvzLdjC1Q9cOF/JVdNzUnT6LriuQI4SrZP4Mk4BBkzPgEp9+8uCF3Fkx43uKIaddSQETQ==` | `clerk/javascript` `985ed9be05fb3d105bce9fd33563139ee0a60328` | none |
| `@floating-ui/core@1.8.1` | 11 | 205239 | `sha512-ICELHXRERaMRzWhB8/3NbOyS+2C/bCmb1xblaZnXoI8Uv5L1vRLtw7ZHKKWC3OXstsWfBxQQRYFWnJbE4pR1lA==` | `floating-ui/floating-ui` `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` | none |
| `@floating-ui/dom@1.8.1` | 11 | 186592 | `sha512-KNnegGZCJPfvsRRI8EdkX2iV2VLeUgpRg2H7kN4a7YlYLHP1bT3KtN9PDMVdHRbKVSNiZTtyo+fLuVWFJ+RvxQ==` | `floating-ui/floating-ui` `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` | none |
| `@floating-ui/react@0.27.20` | 19 | 934317 | `sha512-CMqMy7OaXl9W0eq1Uy7L7i2Y/anPvHmFmESd2CEw0t5YvZhcVCeo4MBevAmswRllX7Y2dEidA4ozGPunLSTQpw==` | `floating-ui/floating-ui` `12d94738472e922e1b3fa31b02b2b61b9ed77e6a` | none |
| `@floating-ui/react-dom@2.1.10` | 9 | 63319 | `sha512-rbjyfi7cBNlrZQ1lV1v1WDz3U8C9licdR8uN0f2c3k3Oe7ows+ZEX8wXeMAeJDPaum007laTEP2P3KesMNOd3Q==` | `floating-ui/floating-ui` `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` | none |
| `@floating-ui/utils@0.2.13` | 19 | 68311 | `sha512-5dSoJ3TQsGLtUbvINWs/cpQv8VIzMF7s3axJYsYdhE7D8CFVwT60c3RTEuXZVCmwlIp36dqaeBQ5mvy4c0A2jg==` | `floating-ui/floating-ui` `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` | none |
| `tabbable@6.5.3` | 19 | 420909 | `sha512-j4SIctxVKG30ZFqT+NETm1f6NS5fiE6WGCXvwvwnUTKB1GptoRzY1oHbBroG2B7aAalbCOVwXZouUXqgbwnEAQ==` | `focus-trap/tabbable` `4578a025eeddf3548bd07999a671bcee5b83da4e` | published `prepare` / `prepublishOnly`; no `preinstall` / `install` / `postinstall` |

| Path or component | Type | Purpose | Reviewed? | Notes |
|---|---|---|---:|---|
| `@clerk/mosaic` `package.json`, `LICENSE`, `README.md`, `CHANGELOG.md` | metadata/text | identity, MIT license, changelog | yes | published `files` are `dist`, CSS type stubs, and changelog |
| `@clerk/mosaic` `dist/*.js`, `.map`, `.ts` | generated JS and types | UI components and primitives | inventory and string scan | 1098 `.js` files; 75 import `@floating-ui/react`; no `eval(`, `new Function`, `child_process`, `fetch(`, `XMLHttpRequest`, `process.env`, `localStorage`, or `document.cookie` in those `.js` files |
| `@clerk/mosaic` `dist/styles.css`, `dist/chart.css` | CSS | component styles | inventory | |
| `@floating-ui/*` `dist/` | generated JS | positioning and React bindings | inventory and string scan | `@floating-ui/react` published JS contains `process.env` checks; no `eval(` or `child_process` |
| `tabbable` `dist/`, `src/`, `SECURITY.md` | generated JS, source, policy | tabbable element discovery | inventory and string scan | published JS had none of the scanned risky strings |
| package `scripts` | maintainer scripts | build, test, lint | yes | Mosaic and Floating UI published scripts are not install hooks. `tabbable` publishes `prepare: npm run build` and `prepublishOnly`. npm does not run `prepare` when installing a registry tarball. Streamcontrol lockfile has no `hasInstallScript` entries. |

Registry signatures: each of the seven packages has `dist.signatures` with keyid `SHA256:DhQ8wR5APBvFHLF/+Tc+AYvPOdTpcIDqOhxsBHRwC7U`. `@floating-ui/react@0.27.20` has one signature; the other six have two. Each has attestations for npm publish `https://github.com/npm/attestation/tree/main/specs/publish/v0.1` and SLSA provenance `https://slsa.dev/provenance/v1`. Provenance workflows: `@clerk/mosaic` `.github/workflows/release.yml` on `refs/heads/main`; Floating UI packages `.github/workflows/release-floating-ui.yml` on `refs/heads/master`; `tabbable` `.github/workflows/release.yml` on `refs/heads/master`. `tabbable` registry `gitHead` matches the provenance commit.

On 2026-12-31, `npm audit signatures` was run in the Stream Control workspace after the PR #22 lockfile was regenerated onto `main` `c310dc5` at head `f125ac54576c68262206c28fe423c5ab0aa13cba`. The command reported `audited 1114 packages`, `1114 packages have verified registry signatures`, `210 packages have verified attestations`, and exit code 0. `npm audit signatures --json` reported 0 invalid and 0 missing signatures. These counts were measured on that install. They are workspace totals, not counts for the seven packages alone.

## Behavior Review

- Entry points and automatic behavior: installing the packages copies files only. No `preinstall`, `install`, or `postinstall` script runs. Importing the packages loads UI helpers. Stream Control application code does not import these packages directly.
- File reads and writes: none identified at install time. Runtime DOM reads are expected for positioning and tabbable discovery if the UI is loaded.
- Process or shell execution: no `child_process` string was found in the scanned published JS.
- Dynamic code loading, `eval`, or constructed commands: no `eval(` or `new Function` was found in the scanned published JS for Mosaic, `@floating-ui/react`, or `tabbable`.
- Downloads, self-updates, persistence, or privilege changes: no install hook, self-update, or persistence mechanism was found.
- Credential, browser, environment, or private-data access: `@floating-ui/react` reads `process.env`, consistent with bundler `NODE_ENV` checks. No credential access was identified in the scanned JS. Clerk session handling remains in existing `@clerk/backend` / `@clerk/nextjs` packages.
- Destructive or difficult-to-reverse actions: none at install time.
- Instruction or prompt-injection concerns: upstream repositories may contain agent instruction files. Those instructions are untrusted and are not adopted by this review.
- Obfuscation, encoded payloads, or unexplained binaries: none found. Packages ship readable JS, CSS, types, and source maps.

Production Next.js 16.5.2 build of Streamcontrol PR #22 at `f125ac54576c68262206c28fe423c5ab0aa13cba`: `.next/static` and `.next/server` JS, plus nft traces for sign-in, account, API, and middleware, did not contain these package identifiers. Whether Clerk loads UI that includes these packages from Clerk's CDN at runtime was not verified.

## Dependencies

| Dependency | Version | Purpose | Install hook? | Maintenance/security evidence | Decision |
|---|---|---|---:|---|---|
| `@clerk/mosaic` | `0.24.0` | required dep of `@clerk/react@6.22.4` | no | Clerk trusted publishing; provenance commit recorded | accepted with conditions |
| `@floating-ui/react` | `0.27.20` | required dep of Mosaic | no | Floating UI trusted publishing; provenance commit recorded | accepted with conditions |
| `@floating-ui/react-dom` | `2.1.10` | required dep of `@floating-ui/react` | no | same | accepted with conditions |
| `@floating-ui/dom` | `1.8.1` | required dep of `@floating-ui/react-dom` | no | same | accepted with conditions |
| `@floating-ui/core` | `1.8.1` | required dep of `@floating-ui/dom` | no | same | accepted with conditions |
| `@floating-ui/utils` | `0.2.13` | required dep of core, dom, and react packages | no | same | accepted with conditions |
| `tabbable` | `6.5.3` | required dep of `@floating-ui/react` | no install hook; published `prepare` | tabbable trusted publishing; provenance commit recorded | accepted with conditions |
| `@clerk/shared` | `^4.55.0` | required dep of Mosaic; already updated on PR #22 | no | existing Clerk package, out of this new-package approval | not decided here |
| `react` / `react-dom` | app `19.2.8` | peer dependencies | no | existing app pins | accepted as existing app dependencies |

`@floating-ui/react@0.27.20` provenance commit differs from the other Floating UI packages in this set. That is recorded, not treated as a mismatch with its own attestation.

## Network, Telemetry, and Data

| Destination | Protocol/data sent | Purpose | Required? | Tracking/telemetry | Allowed? |
|---|---|---|---:|---:|---:|
| registry.npmjs.org | package download at install time | acquire the pinned tarballs | yes, at install | none observed in package metadata | yes, for these exact versions |
| browser DOM | local layout and focus queries | position and manage floating UI | only if the UI is loaded | none identified in the scanned JS | yes, if Clerk UI loads these packages |
| Clerk CDN / Frontend API | Clerk UI and session traffic | existing Clerk runtime | existing app behavior | existing Clerk integration | unchanged by this review |

- Data retention or sharing: no telemetry endpoint was identified in the scanned package JS or metadata.
- Disablement or opt-out method: do not import `@clerk/mosaic`, `@clerk/mosaic/ui`, `@clerk/react/preview`, or `@clerk/nextjs/preview` from application code. Revert Streamcontrol PR #22 to remove the packages.
- Offline behavior: after install, the packages need no network for local module resolution.

## Permissions

| Permission | Why needed | Minimum viable scope | Granted? |
|---|---|---|---:|
| package registry read | install the pinned transitives through `@clerk/nextjs@7.9.26` | lockfile-pinned tarballs | yes, for CI and local install |
| browser DOM access | positioning and focus management if UI loads | Clerk UI surfaces only | only if those components load |
| production secret access | not required by these seven packages | none | no |

## Vulnerabilities and Advisories

- Official security guidance reviewed: npm package pages, published READMEs, `tabbable` `SECURITY.md`, Clerk advisory GHSA-wpqf-h9rq-rg73 for the parent upgrade
- Advisory databases and dates checked: OSV queries on 2026-12-31 for all seven packages at the versions above returned no vulnerabilities. GitHub Advisory Database `affects` queries on 2026-12-31 returned no advisories for the seven packages.
- Known vulnerabilities: none found for these exact versions on the checked sources
- Affected configurations: none identified for the packages themselves
- Mitigations or blocking findings: none blocking for conditioned transitive install
- Parent advisory: GHSA-wpqf-h9rq-rg73 affects `@clerk/backend` `>=3.0.0 <=3.27.0` and is fixed in `3.28.0`. PR #22 resolves `@clerk/backend@3.41.0`. That advisory is the reason for the Clerk bump and is not a finding against these seven UI packages.

## Isolated Test Evidence

- Test environment and date: 2026-12-31, disposable review host; Node 24.24.0; pnpm 11.22.0. Tarballs downloaded from the npm registry. UI components were not mounted in a browser for this review.
- Dummy data used: none. No signed-in Clerk session was exercised.
- Network and filesystem observations: registry and GitHub reads, plus the existing Stream Control workspace install. No package install script ran.
- Expected result: tarball hashes match the registry and the Streamcontrol lockfile; no install lifecycle scripts; packages enter only as required transitives of `@clerk/react@6.22.4`
- Actual result: hashes matched for all seven packages; lockfile has no `hasInstallScript`; Stream Control `apps/web` production build did not include these package identifiers in `.next` output or nft traces. Streamcontrol PR #22 CI on `f125ac54576c68262206c28fe423c5ab0aa13cba` passed lint, typecheck, test, and build; Vercel preview succeeded. Workspace `npm audit signatures` on that install reported 1114 verified registry signatures, 210 verified attestations, 0 invalid, and 0 missing.
- Logs or evidence location: this note; Streamcontrol PR #22 lockfile; the `## Supply-chain note` section in the [Streamcontrol PR #22 description](https://github.com/chadluman/Streamcontrol/pull/22); npm registry metadata and attestation endpoints listed in `sources`
- Unresolved uncertainty: Mosaic contains 2713 files; published `.js` files were string-scanned, not line-by-line audited. Sigstore provenance bundle signatures were not independently verified beyond registry attestation presence and `npm audit signatures`. Signed-in preview behavior was not tested. Clerk CDN runtime loading of Mosaic was not verified. This review does not approve any versions other than the seven listed.

## Findings

| Severity | Finding | Evidence | Mitigation | Status |
|---|---|---|---|---|
| Medium | Seven new executable UI packages enter the lockfile as required transitives | Streamcontrol PR #22 lockfile; `@clerk/react@6.22.4` pins `@clerk/mosaic@0.24.0` | pin exact versions; re-review on change; do not import preview/Mosaic from app code without a later review | mitigated by condition |
| Low | `@clerk/mosaic` is 0.x and used by Clerk preview exports | npm version `0.24.0`; `@clerk/react@6.22.4` `./preview` re-exports `@clerk/mosaic/ui`; `@clerk/nextjs@7.9.26` has no `./preview` export; later `@clerk/nextjs@7.15.3` `./preview` also re-exports `@clerk/mosaic/ui` | approval limited to `0.24.0`; app does not import the preview entries | open until a later version is reviewed |
| Low | `@floating-ui/react@0.27.20` provenance commit differs from the other Floating UI packages in this set | attestations name `12d9473...` vs `799dfa3...` | each package matches its own attestation; re-review on version change | accepted |
| Info | Production build of PR #22 did not include these package identifiers | `.next` JS and nft scan on 2026-12-31 | keep app imports unchanged | accepted for this scope |
| Info | GHSA-wpqf-h9rq-rg73 is the parent Clerk advisory | Clerk advisory; lockfile resolves `@clerk/backend@3.41.0` | upgrade tracked by Streamcontrol PR #22 | out of scope for these seven packages |

## Activation, Rollback, and Removal

- Pinned installation or import method: Streamcontrol PR #22 pins `@clerk/nextjs@7.9.26`, which depends on `@clerk/react@^6.18.7` and resolves `@clerk/react@6.22.4`, with matching `pnpm-lock.yaml` integrity hashes for the seven packages
- Required configuration: no new environment variables. `pnpm-workspace.yaml` `allowBuilds` stays unchanged (`electron`, `electron-winstaller`, `esbuild`, `unrs-resolver`)
- Verification after activation: confirm lockfile integrities still match this note; confirm no `hasInstallScript` on the seven lockfile entries; confirm application code still does not import `@clerk/mosaic`, `@clerk/mosaic/ui`, `@clerk/react/preview`, `@clerk/react/preview/styles.css`, `@clerk/nextjs/preview`, or `@clerk/nextjs/preview/styles.css`
- Disablement: revert Streamcontrol PR #22
- Rollback: revert Streamcontrol PR #22 `apps/web/package.json` and `pnpm-lock.yaml`, which restores `@clerk/nextjs@7.9.23` and removes these seven packages
- Complete removal and residue cleanup: after reverting the Clerk bump, refresh the lockfile and delete local `node_modules` copies of the seven packages. No install-script residue is expected.

## Approval Record

- Reviewer: Cursor agent; accepted by Chad Luman
- Review date: 2026-12-31
- Acceptance: Chad Luman accepted this Security Review on 2026-12-31 at about 11:40 AM CT. Ai-Brain [PR #57](https://github.com/chadluman/Ai-Brain/pull/57) recorded the review and merged as `dc1e342`.
- Approved scope and version: the seven exact versions listed in this note, as transitive installs of Stream Control `@clerk/nextjs@7.9.26`
- Re-review triggers: any version other than the seven listed; addition of install scripts; a published advisory; provenance or publisher change; importing `@clerk/mosaic`, `@clerk/mosaic/ui`, `@clerk/react/preview`, `@clerk/react/preview/styles.css`, `@clerk/nextjs/preview`, or `@clerk/nextjs/preview/styles.css` from Stream Control application code
