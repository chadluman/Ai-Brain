---
status: reviewed
owner: vault-owner
created: 2026-10-31
last_verified: 2026-12-12
review_by: 2027-01-12
risk: R0
tags: [bootstrap, frontend, prerelease, skills, safety]
sources:
  - https://github.com/twbs/bootstrap/tree/c2ab624f40c4dcfdbcae9747dce265834ffb4f5d/skills
  - https://getbootstrap.com/docs/6.0/getting-started/install/
  - https://getbootstrap.com/docs/6.0/guides/migration/
  - https://getbootstrap.com/docs/6.0/getting-started/browsers-devices/
  - https://getbootstrap.com/docs/6.0/getting-started/accessibility/
  - https://blog.getbootstrap.com/2026/11/23/bootstrap-6-alpha-2/
  - https://github.com/advisories/GHSA-hhp5-vh47-5858
  - https://github.com/advisories/GHSA-pj28-6c95-2682
---

# Bootstrap 6 Prerelease Skill Boundary

This is the single local safety and execution boundary for the Bootstrap skills pinned to `twbs/bootstrap` commit `c2ab624f40c4dcfdbcae9747dce265834ffb4f5d`. The instructions describe Bootstrap `6.0.0-alpha.1`; Bootstrap's official documentation identified 6.0.x as Alpha and 5.3.x as the latest stable line when verified on 2026-10-31.

The reviewed Markdown is approved as documentation. It does not approve Bootstrap, a bundler, a compiler, a loader, an optional peer, a CDN, or any other executable dependency for a project.

## Release Currency Warning (verified 2026-12-12)

The pinned snapshot is behind the current release. Read this before following any version, install command, CDN URL, browser floor, or component instruction in the 11 skills:

- **Bootstrap `6.0.0-alpha.1` has two published security advisories.** Both are medium-severity cross-site scripting issues affecting `>= 6.0.0-alpha.1, < 6.0.0-alpha.2`: [GHSA-hhp5-vh47-5858](https://github.com/advisories/GHSA-hhp5-vh47-5858) (Datepicker data API) and [GHSA-pj28-6c95-2682](https://github.com/advisories/GHSA-pj28-6c95-2682) (Toggler plugin). Both are fixed in `6.0.0-alpha.2`, which was [released 2026-11-23](https://blog.getbootstrap.com/2026/11/23/bootstrap-6-alpha-2/). Do not install or pin `6.0.0-alpha.1`, its CDN URLs, or its SRI hashes as the skills show. Substitute a current patched release only after the exact-version review in the R2 gate below, or use the stable 5.3.x line.
- **The npm dist-tags on 2026-12-12** were `latest` = `5.3.9` (published 2026-11-11) and `next` = `6.0.0-alpha.2`. The official docs still label 6.0.x Alpha and 5.3.x Latest. The `6.0.0-alpha.2` registry record declares the peers `@floating-ui/dom ^1.8.0` (alpha.1: `^1.7.6`) and `vanilla-calendar-pro ^3.4.0`. The skills' pinned `@floating-ui/dom@1.7.6` is therefore below the new peer range.
- **Alpha 2 made breaking changes the skills do not reflect** (per the [official migration guide](https://getbootstrap.com/docs/6.0/guides/migration/)): the minimum browsers rose to Chrome and Edge 138, Firefox 147, and Safari 26 on macOS and iOS ([browser policy](https://getbootstrap.com/docs/6.0/getting-started/browsers-devices/)); flexbox grid rows use native CSS `gap`; Chip input was replaced by Combobox (multiple selections submit as repeated fields with the same name); and color opacity utilities, component tokens, Dialog/Drawer, Menu/Popover, Datepicker, and JavaScript component instances changed. Treat any skill step that touches these areas as stale until checked against the current migration guide.
- **Upstream skills have moved.** Six commits changed `twbs/bootstrap` `skills/` after the pinned commit, including the alpha 2 release preparation (`03f96cae5c9f`, 2026-11-23) and documentation updates on 2026-12-07 and 2026-12-08. Adopting them means a fresh import and security review (complete inventory, hashes, license, findings) per the [Bootstrap Skills Review](Reviews/Bootstrap%20Skills%20Review.md). This currency check did not do that.

## Select the Correct Lane

Before using a skill, establish the target's current Bootstrap major and exact version, product stage, supported browsers, accessibility obligations, package manager and lockfile, build system, customization depth, JavaScript components, Content Security Policy, and rollback path.

- Do not use the v6 instructions as a production default merely because they are newer. If the project requires a stable release, use current official stable-line guidance or record an evidence-backed prerelease decision in an ADR.
- Use `bootstrap-v4-v6-migration` only for a v4 starting point, and preserve its v4-to-v5 checkpoint before starting the v5-to-v6 skill.
- Use one setup lane that fits the existing project. Do not add Vite, Webpack, Parcel, or npm-only scaffolding when the current toolchain already has an appropriate integration path.
- Treat the examples as patterns, not permission to replace existing manifests, configs, HTML, Sass, or application code.

## R2 Dependency and Execution Gate

Installation, scaffolding, package-manager operations, builds, tests, browser downloads, migration rewrites, and CDN integration are R2. Before any such action:

1. Review the exact selected versions, package contents, maintainers, license, dependencies, install scripts, advisories, supported runtimes, and required network destinations. Pin versions and preserve the lockfile; the documentation review alone is insufficient.
2. State the files and commands that will change, preserve a clean rollback point, and run in the user-requested project with least privilege and no real credentials or private data.
3. Adapt POSIX examples such as brace expansion and `touch` to the actual shell. Never paste a command whose targets or effects have not been resolved.
4. Parcel's documented transformer auto-install is still an install. Prefer a separately reviewed and pinned transformer rather than allowing an unexpected dynamic install.
5. For CDN use, copy versioned URLs and SRI hashes from the matching official release documentation, retain `crossorigin="anonymous"`, review CSP and availability implications, and disclose that browsers will contact jsDelivr. Never guess or reuse an SRI hash across versions.

Do not publish, deploy, migrate real data, create paid resources or accounts, modify a production system, or perform destructive cleanup without the immediate R3 authorization required by the root contract.

## Change and Migration Controls

- Inventory Bootstrap imports, Sass overrides, data attributes, JavaScript APIs, custom CSS, templates, component states, browser coverage, and accessibility-critical journeys before editing.
- Separate mechanical renames from structural component rewrites. Use reviewable increments and keep the last working version recoverable.
- For v4 to v6, make Bootstrap 5 build and behave correctly before beginning the v6 stage. Do not mix the two rename waves.
- Do not silently remove jQuery when the application uses it outside Bootstrap, or replace an established build system solely to follow an example.
- Stop when the target version, expected markup, dependency approval, browser policy, or rollback path is unresolved and the answer would materially change the work.

## Completion Evidence

Report the exact Bootstrap and tooling versions selected, changed files, dependency-review decision, network destinations, commands run, and rollback path. In proportion to the change, verify:

- a clean install and reproducible build from the lockfile
- expected generated CSS and JavaScript without unintended global or bundle changes
- representative interactive components, keyboard use, visible focus, reduced motion, zoom, RTL, color modes, validation, and assistive-technology behavior
- the project's supported browsers and CSP
- migration searches for legacy patterns plus targeted regression tests
- accessibility, performance, and security outcomes separately from mere compilation success

If a required check was not run, label it pending rather than calling the integration or migration complete.

## Rollback and Re-Review

Rollback means restoring the reviewed manifest, lockfile, source, and configuration state from version control or a verified backup, then rebuilding and retesting. Do not use broad recursive deletion as a convenience. Re-review on any Bootstrap release change, upstream skill change, new dependency or CDN, security advisory, browser-floor change, failed migration, or first production use of the v6 prerelease line.
