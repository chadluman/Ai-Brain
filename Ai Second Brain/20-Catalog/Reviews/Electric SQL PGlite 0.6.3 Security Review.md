---
status: approved
owner: Chad Luman
created: 2026-12-22
last_verified: 2026-12-22
review_by: 2027-03-22
risk: R2
tags: [catalog, security-review, dependency, pglite, stream-control]
sources:
  - https://www.npmjs.com/package/@electric-sql/pglite/v/0.6.3
  - https://registry.npmjs.org/@electric-sql/pglite/0.6.3
  - https://github.com/electric-sql/pglite
  - https://pglite.dev
  - https://api.osv.dev/v1/query
  - https://github.com/chadluman/Streamcontrol/pull/17
---

# Security Review — `@electric-sql/pglite@0.6.3`

## Identity and Scope

- Asset type: dependency
- Purpose: in-process PostgreSQL for local Stream Control migration and repository tests
- Source URL: https://www.npmjs.com/package/@electric-sql/pglite and https://github.com/electric-sql/pglite
- Author or organization: Electric DB Limited; README says the package is maintained by Neon, part of Databricks
- Exact version, commit, or checksum: `@electric-sql/pglite@0.6.3`; npm shasum `4c1f7d6ca1c86cf16b5a5e47f40451494254f988`; integrity `sha512-iTCYXXUbH81ZxLZ2A79/pOSpVfPlP2lzxmWSCKTfvI6C6MoXuouHPl/PJwSPbvdq9YzJX+Vqp0SmsmykrUAYOQ==`
- Acquisition date: 2026-12-22, installed from the npm registry into Streamcontrol PR #17
- License and compatibility: package `LICENSE` is Apache License 2.0. The README also offers the PostgreSQL License for Postgres-derived changes. Apache-2.0 is compatible with Stream Control's private application use.
- Proposed project use: `@stream-control/database` **devDependency only**, imported by `packages/database/src/workspace-records.test.ts`. Not a runtime dependency of the web app, desktop app, or production database client.

## Decision Summary

- Assigned risk: R2, because installing and executing the package runs WASM Postgres and can write local files if a data directory is supplied
- Decision: `approved-with-conditions`
- Conditions or restrictions:
  - Pin exactly `0.6.3`. Do not widen to a range.
  - Keep it a devDependency. Do not import it from application runtime, API routes, or production builds.
  - Use in-memory databases only (`new PGlite()` with no filesystem path) and dummy tenant rows.
  - Do not point tests at Neon or any shared database.
  - Re-review before any runtime, browser, or persisted-data use.
- Decision owner: Chad Luman. Chad Luman accepted this review on 2026-12-21 at about 11:58 PM CT, in the same message that approved merging Ai-Brain PR #42. This review does not approve merging Streamcontrol PR #17.
- Next review date or trigger: 2027-03-22, or sooner on a version change, advisory, install-script change, or proposal to use PGlite outside tests.

## Complete Inventory

Installed package root contains `LICENSE`, `README.md`, `package.json`, and `dist/`. No hidden files were present. The published tarball and installed tree both contain 332 files. Unpacked size is about 27 MB.

| Path or component | Type | Purpose | Reviewed? | Notes |
|---|---|---|---:|---|
| `package.json` | metadata | package identity, exports, scripts | yes | no `dependencies`, `optionalDependencies`, `peerDependencies`, or `bin`; no `preinstall`/`install`/`postinstall`/`prepare` |
| `LICENSE` | text | Apache-2.0 | yes | |
| `README.md` | text | usage and project links | yes | documents optional CDN import; Stream Control does not use the CDN |
| `dist/*.js`, `dist/*.cjs`, `dist/*.d.ts`, source maps | generated JS | client library and Emscripten glue | yes, inventory and string scan | includes live, worker, filesystem, and node-postgres entry points that Stream Control tests do not import |
| `dist/pglite.wasm` | WASM binary | Postgres engine | hash recorded | SHA-256 `7bff1593788f8125cd9d1aeaef1ec7fd6f078f1f3949966d13023b900f7663e0` |
| `dist/initdb.wasm` | WASM binary | database initialization | hash recorded | SHA-256 `c2c2d7405169331202a2cdeb8cf7a5fe617c5f5b012e1f35186ae0d08b026584` |
| `dist/pglite.data` | data blob | filesystem image for the WASM build | hash recorded | SHA-256 `5585c97caed99887444d9910803384acc6a9a966d49302b61a56e6e7ed0c13bd` |
| `dist/*.tar.gz` | extension archives | optional Postgres extensions | inventory only | 39 archives present; Stream Control tests do not load extensions |
| package `scripts` | maintainer scripts | build, test, lint, format | yes | not lifecycle install hooks; npm does not run them on install |

`package.json` SHA-256: `4c2a54dc791fb7eeb66a848fc0e9181ffa1f667a19caedacbe4504311524820d`.

## Behavior Review

- Entry points and automatic behavior: importing `@electric-sql/pglite` loads the client. Instantiating `PGlite` starts the WASM engine. No install-time script runs.
- File reads and writes: default construction is in-memory. A path argument can persist to the local filesystem. Stream Control tests use the in-memory form and close the client after each test.
- Process or shell execution: no `child_process` string was found in published `.js`, `.cjs`, or Markdown files.
- Dynamic code loading, `eval`, or constructed commands: `eval(` and `fetch(` appear in the Emscripten/WASM glue (`pglite.js`, `initdb.js`, and related bundles). That is expected for this WASM packaging. The WASM binaries themselves were hashed, not decompiled.
- Downloads, self-updates, persistence, or privilege changes: no install hook or self-update script. README documents an optional jsDelivr CDN import; the reviewed Stream Control use does not load that URL.
- Credential, browser, environment, or private-data access: none required for the in-memory test use. Tests must not receive Neon, Clerk, or Stripe secrets.
- Destructive or difficult-to-reverse actions: closing an in-memory instance discards the throwaway database. A filesystem path would persist data and is outside the approved scope.
- Instruction or prompt-injection concerns: README suggests adding the upstream `pglite` agent skill and reading a packaged `AGENTS.md`. Those instructions are untrusted and are not adopted by this review. The installed 0.6.3 tree inspected here did not contain `AGENTS.md`.
- Obfuscation, encoded payloads, or unexplained binaries: WASM and extension archives are explained by the package purpose. No additional unexplained native `.node` addon was present.

## Dependencies

| Dependency | Version | Purpose | Install hook? | Maintenance/security evidence | Decision |
|---|---|---|---:|---|---|
| none declared | — | published package has zero runtime dependencies | no | npm metadata for 0.6.3 lists 0 dependencies | accepted |

DevDependencies listed in the published `package.json` are maintainer tooling and are not installed as dependencies of `@electric-sql/pglite`.

## Network, Telemetry, and Data

| Destination | Protocol/data sent | Purpose | Required? | Tracking/telemetry | Allowed? |
|---|---|---|---:|---:|---:|
| registry.npmjs.org | package download at install time | acquire the pinned tarball | yes, at install | none observed in package metadata | yes, for this exact version |
| cdn.jsdelivr.net | optional browser module load | README CDN example | no | not used by Stream Control | no |
| local WASM runtime | none required for in-memory queries | execute SQL in process | yes, at test runtime | none identified in the inspected metadata | yes, in-memory tests only |

- Data retention or sharing: in-memory test data is discarded when the client closes. No telemetry endpoint was identified in package metadata.
- Disablement or opt-out method: do not install or import the package.
- Offline behavior: after install, in-memory queries do not need the network.

README and badge URLs in package text point at GitHub, pglite.dev, and social sites. Those are documentation links, not runtime destinations for the Stream Control tests.

## Permissions

| Permission | Why needed | Minimum viable scope | Granted? |
|---|---|---|---:|
| package registry read | install `0.6.3` | lockfile-pinned tarball | yes, for CI and local install |
| local process memory and WASM execution | run throwaway Postgres in tests | Vitest process only | yes, test scope |
| local filesystem write | only if a data directory is passed | not granted for Stream Control tests | no |
| production database or secret access | not required | none | no |

## Vulnerabilities and Advisories

- Official security guidance reviewed: npm package page, package README, GitHub repository advisory listing
- Advisory databases and dates checked: OSV query for npm `@electric-sql/pglite@0.6.3` on 2026-12-22 returned no vulnerabilities; `https://api.github.com/repos/electric-sql/pglite/security-advisories` returned an empty list; Snyk package page for 0.6.3 reported no direct vulnerabilities
- Known vulnerabilities: none found for this exact version on the checked sources
- Affected configurations: none identified
- Mitigations or blocking findings: none blocking for the conditioned test-only use
- Note: `pnpm audit` on the Streamcontrol workspace reported existing advisories in unrelated packages such as `semver` through lint and desktop tooling. Those paths did not name `@electric-sql/pglite`.

## Isolated Test Evidence

- Test environment and date: 2026-12-22, Streamcontrol workspace on Node 24.24.0; GitHub Actions CI for PR #17 head `f6ae4ec`
- Dummy data used: synthetic organization, workspace, goal, and alert rows in `workspace-records.test.ts`
- Network and filesystem observations: tests construct in-memory PGlite instances; they do not set a data directory and do not use Neon
- Expected result: committed migrations apply, tenant isolation holds, and the simulated Nov 2 drift row does not prevent `0005` from applying
- Actual result: local `packages/database` tests passed, including the four PGlite cases; PR #17 CI passed
- Logs or evidence location: Streamcontrol PR #17 checks; local Vitest output for `@stream-control/database`
- Unresolved uncertainty: WASM binaries were hashed and inventoried, not reverse-engineered. npm `latest` moved to `0.6.4` on 2026-12-21; this review does not approve `0.6.4`.

## Findings

| Severity | Finding | Evidence | Mitigation | Status |
|---|---|---|---|---|
| Medium | Package ships WASM binaries and Emscripten glue that uses `eval` and `fetch` | string scan of `dist/pglite.js`, `dist/initdb.js`, and related bundles | test-only import; in-memory databases; pin `0.6.3` | mitigated by condition |
| Medium | A filesystem path would persist database files | PGlite README and constructor behavior | Stream Control tests use `new PGlite()` with no path | mitigated by condition |
| Low | README recommends an agent skill and CDN import | package README | do not install the skill or load the CDN for this project use | mitigated by condition |
| Low | Newer `0.6.4` is published | npm version history, 2026-12-21 | approval is limited to `0.6.3` | open until a separate review |
| Info | Optional Postgres extension archives are packaged | 39 `dist/*.tar.gz` files | tests do not load extensions | accepted for this scope |

## Activation, Rollback, and Removal

- Pinned installation or import method: `packages/database/package.json` devDependency `"@electric-sql/pglite": "0.6.3"` and the matching `pnpm-lock.yaml` integrity hash
- Required configuration: none beyond the existing Vitest run
- Verification after activation: `corepack pnpm --filter @stream-control/database test`
- Disablement: stop importing the package from tests
- Rollback: revert the Streamcontrol PR #17 dependency and lockfile entries
- Complete removal and residue cleanup: remove the devDependency, refresh the lockfile, and delete local `node_modules` copies. In-memory tests leave no database directory.

## Approval Record

- Reviewer: Cursor agent; accepted by Chad Luman
- Review date: 2026-12-22
- Acceptance: Chad Luman accepted this Security Review on 2026-12-21 at about 11:58 PM CT, in the same message that approved merging [Ai-Brain PR #42](https://github.com/chadluman/Ai-Brain/pull/42).
- Approved scope and version: `@electric-sql/pglite@0.6.3`, Stream Control database tests only
- Re-review triggers: any version other than `0.6.3`, addition of install scripts or runtime dependencies, a published advisory, runtime or browser use, filesystem persistence, or loading packaged extensions
