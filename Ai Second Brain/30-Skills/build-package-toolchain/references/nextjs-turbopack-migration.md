---
status: draft
owner: vault-owner
created: 2026-12-30
last_verified: 2026-12-30
review_by: 2027-02-15
risk: R0
tags: [skill, reference, nextjs, turbopack, webpack, build-toolchain]
sources:
  - https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack
  - https://nextjs.org/docs/app/guides/migrating/turbopack
---


# Next.js Webpack to Turbopack Migration

Verified 2026-12-30 against Next.js maintainer documentation. Use with [Build and Package Toolchain](../SKILL.md) when creating, upgrading, or auditing a Next.js build that depends on webpack.

## Support and timing

- The [Next.js announcement](https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack) (Turbopack Team, 2026-12-16) says Next.js 17, planned for early 2027, will make Turbopack the only bundler in Next.js and remove webpack support.
- Next.js 16 LTS will receive critical bug fixes and security updates for at least 18 months after Next.js 17 ships, through late 2028. From Next.js 16.5, teams can use custom versions of webpack with Next.js, so teams remaining on 16 LTS can continue taking newer webpack releases during that window.
- Turbopack has been the default for `next dev` and `next build` since Next.js 16. The [migration guide](https://nextjs.org/docs/app/guides/migrating/turbopack) applies to Next.js 16 and later, for both App Router and Pages Router; some options need a newer 16.x release.
- Any migration or upgrade must still use a patched release. See the advisory currency in [Frontend Framework Evidence](../../frontend-framework-selection/references/framework-evidence.md).

## Choose a path

| Situation | Recommended path |
|---|---|
| No custom webpack configuration | Next.js says upgrading to 16.5 and removing `--webpack` from scripts is usually sufficient. Still verify other entry points listed below. |
| Custom loaders, aliases, or plugins | Migrate on Next.js 16 before moving to Next.js 17, as a separate change where practical. |
| A required plugin or loader has no replacement | Stay temporarily on a patched Next.js 16 LTS release, record the blocker, owner, and exit date, and re-check compatibility. |

This announcement concerns bundling inside Next.js. It does not, by itself, deprecate webpack used by other tools or standalone projects.

## Inventory and mapping

1. Find `--webpack` in `package.json`, CI, deployment commands, and auxiliary scripts such as bundle analysis or asset generation. Check custom servers: programmatic `next({ dev, webpack })` can select webpack independently of CLI flags.
2. Read the `webpack()` callback in the Next.js config and every helper or wrapper that adds or changes it. Record conditions on `dev`, `isServer`, and `nextRuntime`, then record a baseline development and production run before editing.
3. Map configuration using the official guide:
   - Alias: `resolve.alias` becomes `turbopack.resolveAlias`, or `paths` in `tsconfig.json` / `jsconfig.json` for local source. Bare Turbopack alias keys match exact specifiers only; add subpath patterns where needed and test them.
   - Extensions: `turbopack.resolveExtensions` replaces the default list; retain every needed extension in priority order.
   - Browser fallbacks: move Node.js-only dependencies to server-only code where possible. Do not stub a Node.js module unconditionally if server code still needs it.
   - Loaders: most webpack loaders run through `turbopack.rules`. Scope each rule narrowly; Next.js says webpack loaders cost considerably more per file in Turbopack. Keep custom TypeScript transformers unless the built-in compiler is shown to be equivalent.
   - Plugins: Turbopack does not support the webpack plugin API. Use built-in features, updated integrations, pre-build generation, or post-build scripts. A separate webpack build for auxiliary artifacts is a hybrid toolchain, not native Turbopack plugin support. `compiler.runAfterProductionCompile` runs before type checking and static page generation finish; use a post-build script when the task needs those outputs.
   - Defined constants: `compiler.define` and `compiler.defineServer` take literal values, unlike webpack `DefinePlugin`, which takes source expressions. Carrying over `JSON.stringify(...)` silently double-quotes strings. Use `compiler.defineServer` for values meant only for server and edge bundles, and check that client output contains no secrets.
4. Treat every new or upgraded loader, integration, and agent skill as an unreviewed executable asset until it passes the repository safety gate. The announcement mentions a vendor bundle-analysis agent skill; this note does not approve it.

## Verification and rollback

A passing build does not prove runtime parity. Before removing old tooling:

- Confirm `(Turbopack)` appears in both `next dev` and `next build` logs, and check custom servers and auxiliary scripts.
- Compare rendered HTML, hydration, computed CSS, binary and image assets, and served asset URLs including `basePath` and `assetPrefix`. Test ESM and CommonJS consumers where both are used.
- Edit source files, loader configuration, and helpers during development to confirm updates propagate.
- Keep the previous configuration, pinned dependencies, and lockfile recoverable until release verification passes. Remove obsolete webpack-only dependencies only after that.

Performance and adoption figures in the announcement are Next.js's own measurements; measure the project itself before claiming a gain. Re-check when Next.js 17 is released or the support policy changes.

## Sources

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Deprecating webpack support as Next.js moves to Turbopack](https://nextjs.org/blog/deprecating-webpack-support-as-nextjs-moves-to-turbopack) | Next.js | 2026-12-16 | Removal timeline, support window |
| [Migrating from webpack to Turbopack](https://nextjs.org/docs/app/guides/migrating/turbopack) | Next.js | Living documentation for Next.js 16 and later | Inventory, configuration mapping, verification |

Verified 2026-12-30 through direct reads of the public pages. No separate reuse license was recorded; this note summarizes and links only.
