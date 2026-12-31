---
status: draft
owner: Chad Luman
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R2
tags: [catalog, security-review, dependency, clerk, stream-control]
sources:
  - https://registry.npmjs.org/@clerk/mosaic/0.24.0
  - https://registry.npmjs.org/@floating-ui/core/1.8.1
  - https://registry.npmjs.org/@floating-ui/dom/1.8.1
  - https://registry.npmjs.org/@floating-ui/react/0.27.20
  - https://registry.npmjs.org/@floating-ui/react-dom/2.1.10
  - https://registry.npmjs.org/@floating-ui/utils/0.2.13
  - https://registry.npmjs.org/tabbable/6.5.3
  - https://registry.npmjs.org/-/npm/v1/attestations/@clerk%2fmosaic@0.24.0
  - https://github.com/clerk/javascript
  - https://github.com/floating-ui/floating-ui
  - https://github.com/focus-trap/tabbable
  - https://api.osv.dev/v1/query
  - https://github.com/chadluman/Streamcontrol/pull/22
---

# Security Review — Clerk Mosaic, Floating UI, and tabbable transitive packages

This note covers seven **new** transitive packages introduced by Streamcontrol [PR #22](https://github.com/chadluman/Streamcontrol/pull/22):

- `@clerk/mosaic@0.24.0`
- `@floating-ui/core@1.8.1`
- `@floating-ui/dom@1.8.1`
- `@floating-ui/react@0.27.20`
- `@floating-ui/react-dom@2.1.10`
- `@floating-ui/utils@0.2.13`
- `tabbable@6.5.3`

Context only, not reviewed here: PR #22 also updates existing Clerk packages `@clerk/nextjs` `7.9.23` -> `7.9.26`, `@clerk/backend` `3.26.5` -> `3.41.0`, `@clerk/shared` `4.43.1` -> `4.55.0`, and `@clerk/react` `6.18.4` -> `6.22.4`. Streamcontrol PR #22 and PR #20 both change `pnpm-lock.yaml`; that merge conflict is out of scope.

## Identity and Scope

- Asset type: dependency
- Purpose: Clerk Mosaic UI primitives and their Floating UI / tabbable positioning and focus helpers, pulled in as required dependencies of `@clerk/react@6.22.4`
- Source URL: npm package pages listed in `sources`, plus https://github.com/clerk/javascript, https://github.com/floating-ui/floating-ui, and https://github.com/focus-trap/tabbable
- Author or organization: Clerk for `@clerk/mosaic`; Floating UI maintainers `fezvrasta` and `atomiks` for the five `@floating-ui/*` packages; `davidtheclark` and `stefcameron` for `tabbable`
- Exact version, commit, or checksum: exact versions above. Integrities match Streamcontrol PR #22 `pnpm-lock.yaml` and the downloaded tarballs. Provenance commits are recorded per package below.
- Acquisition date: 2026-12-31, published tarballs downloaded from the npm registry for this review. Streamcontrol PR #22 proposes installing the same exact versions.
- License and compatibility: all seven published packages are MIT. MIT is compatible with Stream Control's private application use.
- Proposed project use: transitive required installs of Stream Control `apps/web` after `@clerk/nextjs` `7.9.26`. Stream Control source imports `@clerk/nextjs`, `@clerk/nextjs/server`, `SignIn`, `SignUp`, `UserButton`, and `ClerkProvider`. It does not import `@clerk/react/preview`, `@clerk/mosaic`, `@floating-ui/*`, or `tabbable`.

### Why each package comes in

Verified 2026-12-31 from published `package.json` files and the PR #22 lockfile. All seven are required `dependencies`, not optional.

| Package | Direct dependent | Required? | Client vs server |
|---|---|---:|---|
| `@clerk/mosaic@0.24.0` | `@clerk/react@6.22.4` `dependencies["@clerk/mosaic"] = "0.24.0"` | yes | Client UI library. `@clerk/react` main entry does not import mosaic. Only `@clerk/react/preview` re-exports `@clerk/mosaic/ui`. `@clerk/nextjs@7.9.26` published files contain no mosaic strings. `@clerk/backend@3.41.0` does not depend on mosaic. |
| `@floating-ui/react@0.27.20` | `@clerk/mosaic@0.24.0` `dependencies["@floating-ui/react"] = "0.27.20"` | yes | Client UI; React peer `>=17.0.0` |
| `@floating-ui/react-dom@2.1.10` | `@floating-ui/react@0.27.20` | yes | Client UI; React peer `>=16.8.0` |
| `@floating-ui/dom@1.8.1` | `@floating-ui/react-dom@2.1.10` | yes | Browser DOM positioning helpers |
| `@floating-ui/core@1.8.1` | `@floating-ui/dom@1.8.1` | yes | Positioning engine used by the DOM package |
| `@floating-ui/utils@0.2.13` | `@floating-ui/core@1.8.1`, `@floating-ui/dom@1.8.1`, and `@floating-ui/react@0.27.20` | yes | Shared utilities |
| `tabbable@6.5.3` | `@floating-ui/react@0.27.20` `dependencies["tabbable"] = "^6.0.0"` | yes | Browser focus/tab-order helper |

`@clerk/nextjs@7.9.26` depends on `@clerk/react@^6.18.7`, which resolves to `6.22.4` in this lockfile. Server entry `@clerk/nextjs/server` is the path Stream Control `proxy.ts` uses. Whether Clerk loads hosted UI that includes mosaic from Clerk's CDN at runtime was not verified. A Stream Control production bundle rebuild was not repeated in this review.

### Publisher, signatures, and provenance

All seven versions were published by GitHub Actions trusted publishing (`GitHub Actions <npm-oidc-no-reply@github.com>`, trusted publisher id `github`). Each has npm publish attestation `https://github.com/npm/attestation/tree/main/specs/publish/v0.1` and SLSA provenance `https://slsa.dev/provenance/v1`. Registry signature keyid for every package: `SHA256:DhQ8wR5APBvFHLF/+Tc+AYvPOdTpcIDqOhxsBHRwC7U`.

| Package | Maintainers | Signature count | Provenance repository / workflow / ref / commit |
|---|---|---:|---|
| `@clerk/mosaic@0.24.0` | colinclerk, bradenclerk, nikosdouvlis, jescalan, brkalow-clerk, dominic-clerk | 2 | `https://github.com/clerk/javascript`, `.github/workflows/release.yml`, `refs/heads/main`, `985ed9be05fb3d105bce9fd33563139ee0a60328` |
| `@floating-ui/core@1.8.1` | fezvrasta, atomiks | 2 | `https://github.com/floating-ui/floating-ui`, `.github/workflows/release-floating-ui.yml`, `refs/heads/master`, `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` |
| `@floating-ui/dom@1.8.1` | fezvrasta, atomiks | 2 | same as core, commit `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` |
| `@floating-ui/react@0.27.20` | fezvrasta, atomiks | 1 | same repo and workflow, commit `12d94738472e922e1b3fa31b02b2b61b9ed77e6a` |
| `@floating-ui/react-dom@2.1.10` | fezvrasta, atomiks | 2 | same as core, commit `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` |
| `@floating-ui/utils@0.2.13` | fezvrasta, atomiks | 2 | same as core, commit `799dfa3c01a50f6e777ea5bf543e5d9865f4cc9c` |
| `tabbable@6.5.3` | davidtheclark, stefcameron | 2 | `https://github.com/focus-trap/tabbable`, `.github/workflows/release.yml`, `refs/heads/master`, `4578a025eeddf3548bd07999a671bcee5b83da4e`. Registry `gitHead` matches that commit. |

`@clerk/mosaic@0.24.0` provenance matches `@clerk/react@6.22.4` and `@clerk/backend@3.41.0`: same repository, workflow, commit, and Actions run `https://github.com/clerk/javascript/actions/runs/50347224850/attempts/1`. `@clerk/nextjs@7.9.26` was published earlier from the same workflow at commit `2f092db9678b25079a40bdbca933fd8783cb68b4`. `@floating-ui/react@0.27.20` was published on 2026-07-11 from an earlier floating-ui commit than the December 2026 core/dom/react-dom/utils releases.

A disposable `npm install --ignore-scripts` of the seven packages resolved 15 packages including React peers and `@clerk/shared`. `npm audit signatures` reported verified registry signatures for 15 packages and verified attestations for 13 packages.

### Repository health

Verified 2026-12-31 from the GitHub repository API:

- `clerk/javascript`: created 2021-12-14; last push 2026-12-30; 1795 stars; 506 forks; 229 open issues; MIT; not archived. No `SECURITY.md` at the repository root or `.github/SECURITY.md`.
- `floating-ui/floating-ui`: created 2016-03-29; last push 2026-12-31; 33186 stars; 1802 forks; 60 open issues; MIT; not archived. No `SECURITY.md` at the repository root.
- `focus-trap/tabbable`: created 2015-08-02; last push 2026-12-30; 633 stars; 62 forks; 8 open issues; MIT; not archived. Root `SECURITY.md` is present and says only the latest published version is supported.

## Decision Summary

- Assigned risk: R2, because installing these packages adds executable client UI and DOM helper code to the Stream Control dependency tree
- Decision: `approved-with-conditions`
- Conditions or restrictions:
  - Approve only the exact versions listed in this review. Do not widen to a range.
  - Re-review before any version change of any of the seven packages.
  - Do not add a direct import of `@clerk/mosaic`, `@clerk/react/preview`, `@floating-ui/*`, or `tabbable` unless a later review covers that use.
  - Rely on the Stream Control lockfile integrity hashes plus npm registry signatures and attestations.
  - Do not treat `tabbable`'s `prepare` / `prepublishOnly` scripts as install hooks for registry tarball installs. Do not install `tabbable` from a git URL without a separate review.
- Decision owner: Chad Luman. This draft does not itself approve merging Streamcontrol PR #22.
- Next review date or trigger: 2027-03-31, or sooner on a version change, advisory, install-script change, provenance mismatch, or proposal to import mosaic preview UI directly.

## Complete Inventory

Each published tarball was downloaded on 2026-12-31. Downloaded SHA-1 and SHA-512 integrity matched the registry `dist` fields. No hidden files were present.

| Path or component | Type | Purpose | Reviewed? | Notes |
|---|---|---|---:|---|
| `@clerk/mosaic@0.24.0` | JS/CSS package | Clerk Mosaic UI | yes, inventory and string scan | 2713 files, unpacked 7505332 bytes; integrity `sha512-j6GsSz0KGptL1LJkLwvzLdjC1Q9cOF/JVdNzUnT6LriuQI4SrZP4Mk4BBkzPgEp9+8uCF3Fkx43uKIaddSQETQ==`; shasum `494fb4d661d57f918c3d0304b4b1cf2d68ae5577` |
| `@floating-ui/core@1.8.1` | JS package | positioning engine | yes | 11 files, unpacked 205239 bytes; integrity `sha512-ICELHXRERaMRzWhB8/3NbOyS+2C/bCmb1xblaZnXoI8Uv5L1vRLtw7ZHKKWC3OXstsWfBxQQRYFWnJbE4pR1lA==` |
| `@floating-ui/dom@1.8.1` | JS package | DOM positioning | yes | 11 files, unpacked 186592 bytes; integrity `sha512-KNnegGZCJPfvsRRI8EdkX2iV2VLeUgpRg2H7kN4a7YlYLHP1bT3KtN9PDMVdHRbKVSNiZTtyo+fLuVWFJ+RvxQ==` |
| `@floating-ui/react@0.27.20` | JS package | React bindings | yes | 19 files, unpacked 934317 bytes; integrity `sha512-CMqMy7OaXl9W0eq1Uy7L7i2Y/anPvHmFmESd2CEw0t5YvZhcVCeo4MBevAmswRllX7Y2dEidA4ozGPunLSTQpw==` |
| `@floating-ui/react-dom@2.1.10` | JS package | React DOM bindings | yes | 9 files, unpacked 63319 bytes; integrity `sha512-rbjyfi7cBNlrZQ1lV1v1WDz3U8C9licdR8uN0f2c3k3Oe7ows+ZEX8wXeMAeJDPaum007laTEP2P3KesMNOd3Q==` |
| `@floating-ui/utils@0.2.13` | JS package | shared utilities | yes | 19 files, unpacked 68311 bytes; integrity `sha512-5dSoJ3TQsGLtUbvINWs/cpQv8VIzMF7s3axJYsYdhE7D8CFVwT60c3RTEuXZVCmwlIp36dqaeBQ5mvy4c0A2jg==` |
| `tabbable@6.5.3` | JS package | tab-order helper | yes | 19 files, unpacked 420909 bytes; integrity `sha512-j4SIctxVKG30ZFqT+NETm1f6NS5fiE6WGCXvwvwnUTKB1GptoRzY1oHbBroG2B7aAalbCOVwXZouUXqgbwnEAQ==`; includes `src/` and prebuilt `dist/` |

Install scripts:

- Mosaic and the five Floating UI packages publish maintainer `scripts` such as `build`, `test`, and `lint`. Those are not `preinstall` / `install` / `postinstall` / `prepare`.
- `tabbable@6.5.3` publishes `prepare`: `npm run build` and `prepublishOnly`: `npm run test && npm run build`. It has no `preinstall` / `install` / `postinstall`.
- Streamcontrol PR #22 `pnpm-lock.yaml` has no `hasInstallScript` entries. `pnpm-workspace.yaml` `allowBuilds` is unchanged from `main`.
- Confirmed on 2026-12-31: `npm install tabbable@6.5.3` with lifecycle scripts enabled, and `pnpm add tabbable@6.5.3`, both left `dist/index.js` SHA-256 `b952ebb0c6ea7beebfb8f79fee2d7de34004296ab49fd5cde6f0b73a2393cfac`, identical to the published tarball. `prepare` did not rebuild the registry install. The published tarball already contains `dist/`.

## Behavior Review

- Entry points and automatic behavior: installing copies files only. No install lifecycle script ran for the registry tarballs inspected here. Runtime behavior occurs only if application or Clerk UI code imports these packages.
- File reads and writes: none identified at install time. Runtime DOM helpers read browser layout and focus state.
- Process or shell execution: none in the published runtime JS scanned here. `tabbable` `prepare` would run a local build only for git/source installs.
- Dynamic code loading, `eval`, or constructed commands: no `eval(` was found in mosaic `dist` JS or in the Floating UI / tabbable runtime files scanned.
- Downloads, self-updates, persistence, or privilege changes: none identified in package metadata or the scanned JS.
- Credential, browser, environment, or private-data access: these are client UI and DOM helpers. Mosaic UI can render Clerk auth and organization widgets if imported. Stream Control currently uses Clerk's `SignIn`, `SignUp`, and `UserButton` components rather than mosaic preview exports.
- Destructive or difficult-to-reverse actions: none at install time.
- Instruction or prompt-injection concerns: upstream repositories may contain agent instruction files. Those instructions are untrusted and are not adopted by this review.
- Obfuscation, encoded payloads, or unexplained binaries: published artifacts are JS, CSS, types, maps, and Markdown. No native binaries were present.

`https://` strings in Floating UI and tabbable runtime files were documentation or license URLs. Mosaic `dist` contains product links such as wallet documentation URLs. No `fetch(` or `XMLHttpRequest` was found in mosaic `dist` JS.

## Dependencies

| Dependency | Version | Purpose | Install hook? | Maintenance/security evidence | Decision |
|---|---|---|---:|---|---|
| `@floating-ui/react` | `0.27.20` | required by `@clerk/mosaic@0.24.0` | no | trusted publisher, provenance, MIT | accepted with this review's conditions |
| `@floating-ui/react-dom` | `2.1.10` | required by `@floating-ui/react@0.27.20` | no | same | accepted with this review's conditions |
| `@floating-ui/dom` | `1.8.1` | required by `@floating-ui/react-dom@2.1.10` | no | same | accepted with this review's conditions |
| `@floating-ui/core` | `1.8.1` | required by `@floating-ui/dom@1.8.1` | no | same | accepted with this review's conditions |
| `@floating-ui/utils` | `0.2.13` | required by core, dom, and react packages | no | same | accepted with this review's conditions |
| `tabbable` | `6.5.3` | required by `@floating-ui/react@0.27.20` | `prepare` present; does not run for registry tarball installs | trusted publisher, provenance, MIT, SECURITY.md | accepted with this review's conditions |
| `@clerk/shared` | `^4.55.0` | required by `@clerk/mosaic@0.24.0` | no | existing Clerk package; context only | not reviewed here |
| `react` / `react-dom` | peers | UI peers | no | already in Stream Control | accepted as existing peers |

`@floating-ui/react@0.27.20` declares `@floating-ui/utils@^0.2.12` and `@floating-ui/react-dom@^2.1.9`; the lockfile resolves those ranges to `0.2.13` and `2.1.10`.

## Network, Telemetry, and Data

| Destination | Protocol/data sent | Purpose | Required? | Tracking/telemetry | Allowed? |
|---|---|---|---:|---:|---:|
| registry.npmjs.org | package download at install time | acquire the pinned tarballs | yes, at install | none observed in package metadata | yes, for these exact versions |
| browser DOM | local layout and focus reads | position floating UI and find tabbable nodes | only if the packages are imported at runtime | none identified in the scanned JS | yes, as transitive Clerk UI support |
| Clerk hosted UI / CDN | unverified | Clerk may load hosted UI at runtime | unknown | not inspected | unverified |

- Data retention or sharing: no telemetry endpoint was identified in the seven packages' metadata or scanned runtime JS.
- Disablement or opt-out method: do not import mosaic preview UI. Removing the packages requires reverting the Clerk bump.
- Offline behavior: after install, the packages need no network for local module loading.

## Permissions

| Permission | Why needed | Minimum viable scope | Granted? |
|---|---|---|---:|
| package registry read | install the seven pinned versions through `@clerk/nextjs@7.9.26` | lockfile-pinned tarballs | yes, for CI and local install |
| browser DOM read | Floating UI and tabbable runtime | pages that load Clerk UI | yes, if those modules load |
| install-script execution | none required for registry tarballs | none | no |
| production secret access | not required by these seven packages | none | no |

## Vulnerabilities and Advisories

- Official security guidance reviewed: npm package pages, published licenses, tabbable `SECURITY.md`, GitHub repository advisory listings
- Advisory databases and dates checked: OSV queries on 2026-12-31 for all seven packages at the reviewed versions returned no vulnerabilities. GitHub Advisory Database `affects` queries on 2026-12-31 returned no advisories for the seven packages. `floating-ui/floating-ui` and `focus-trap/tabbable` repository security-advisories listings returned empty lists. `clerk/javascript` repository advisories on 2026-12-31 listed Clerk SDK advisories, including `GHSA-wpqf-h9rq-rg73` for `@clerk/backend`; none of those listings named mosaic, Floating UI, or tabbable.
- Known vulnerabilities: none found for these exact seven versions on the checked sources
- Affected configurations: none identified for these packages
- Mitigations or blocking findings: none blocking for the conditioned transitive use
- Note: PR #22 exists to move `@clerk/backend` to `>=3.28.0` for `GHSA-wpqf-h9rq-rg73`. That Clerk advisory is context for the parent bump and is not a finding against the seven packages reviewed here.

## Isolated Test Evidence

- Test environment and date: 2026-12-31, disposable review host; Node 24.24.0; npm 10.9.9; pnpm 10.33.4 for the tabbable install check. Stream Control workspace install was not repeated.
- Dummy data used: none
- Network and filesystem observations: registry and GitHub reads; disposable npm/pnpm installs of the reviewed packages. No Stream Control production build was run.
- Expected result: tarball hashes match the registry and the Streamcontrol lockfile; no install scripts run for registry installs; `@clerk/react` main entry does not import mosaic; OSV/GHSA report no advisories for the seven packages
- Actual result: hashes matched; mosaic and Floating UI packages have no install lifecycle scripts; tabbable `prepare` did not rebuild the registry install; `@clerk/react@6.22.4` main `dist/index.mjs` and `dist/index.cjs` contain no mosaic strings; `@clerk/react/preview` re-exports `@clerk/mosaic/ui`; Stream Control source uses `@clerk/nextjs` UI components and `@clerk/nextjs/server`; OSV and GHSA returned no advisories for the seven packages
- Logs or evidence location: this note; Streamcontrol PR #22 lockfile; npm registry metadata and attestation endpoints listed in `sources`
- Unresolved uncertainty: Stream Control production `.next` bundles and nft traces were not rebuilt in this review. Whether Clerk loads mosaic through hosted CDN UI is unverified. `npm audit signatures` was run on a disposable install of the seven packages, not on the Stream Control workspace. Two of the 15 resolved packages in that disposable install lacked attestations; those extras were React peers and mosaic's `@clerk/shared` tree, which are outside this seven-package approval. npm organization membership lists were not checked.

## Findings

| Severity | Finding | Evidence | Mitigation | Status |
|---|---|---|---|---|
| Medium | Seven new executable UI/DOM packages enter the lockfile through `@clerk/react@6.22.4` | published dependency graph and PR #22 lockfile | pin exact versions; re-review on change; do not import mosaic preview directly | mitigated by condition |
| Low | `tabbable@6.5.3` publishes `prepare` and `prepublishOnly` | published `package.json` | registry tarball installs did not rebuild; do not install from git without review | mitigated by condition |
| Low | `@floating-ui/react@0.27.20` has one registry signature and an older provenance commit than the other Floating UI packages | registry `dist.signatures` and SLSA provenance | still trusted-published with provenance; pin `0.27.20` | accepted for this version |
| Info | Stream Control does not import mosaic, Floating UI, or tabbable directly | `apps/web` source on PR #22 head `d157bb5e366e8b6be6840798717b09d56fc7ccde` | keep imports on `@clerk/nextjs` public entry points | accepted for this scope |
| Info | Clerk CDN/runtime loading of mosaic UI was not verified | no production bundle rebuild in this review | treat bundle inclusion as unverified | open |
| Info | PR #22 and PR #20 conflict in `pnpm-lock.yaml` | both PRs edit the lockfile | out of scope | open, unrelated merge conflict |

## Activation, Rollback, and Removal

- Pinned installation or import method: Streamcontrol PR #22 pins `@clerk/nextjs@7.9.26`, which resolves the seven packages at the versions in this review, with matching `pnpm-lock.yaml` integrity hashes
- Required configuration: none beyond the existing Clerk environment variable names. `pnpm-workspace.yaml` `allowBuilds` stays unchanged
- Verification after activation: confirm lockfile integrities still match this note; confirm no `hasInstallScript` on the seven lockfile entries; confirm app source still does not import mosaic preview
- Disablement: revert the Clerk bump
- Rollback: revert Streamcontrol PR #22 `apps/web/package.json` and `pnpm-lock.yaml`
- Complete removal and residue cleanup: after reverting, refresh the lockfile and delete local `node_modules` copies of the seven packages. No install-script residue is expected from the registry tarball installs

## Approval Record

- Reviewer: Cursor agent, draft for vault-owner review
- Review date: 2026-12-31
- Approved scope and version: the seven packages and exact versions named in this review, as transitive installs of Stream Control `@clerk/nextjs@7.9.26`, pending Chad Luman's acceptance
- Re-review triggers: any version other than the reviewed versions; addition of install lifecycle scripts that run on registry installs; a published advisory; provenance or publisher change; direct import of `@clerk/mosaic` or `@clerk/react/preview`; installing `tabbable` from git
