# Build Toolchain Evidence

Verified: 2026-10-21; install-time controls section added and verified 2026-12-10

## Primary Guidance

- [npm `package-lock.json` documentation](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/) describes the lockfile as an exact dependency-tree record intended for source control and reproducible team, deployment, and CI installation.
- [npm `ci` documentation](https://docs.npmjs.com/cli/v11/commands/npm-ci/) documents clean automated installation from an existing lockfile and failure when the manifest and lockfile disagree.
- [npm lifecycle-script documentation](https://docs.npmjs.com/cli/v11/using-npm/scripts/) documents hooks that can execute during install, packing, publishing, and other commands. Treat every hook as executable third-party code.
- [npm provenance guidance](https://docs.npmjs.com/generating-provenance-statements/) documents registry provenance statements for supported CI publishing. Provenance is useful evidence, not proof that a package is safe.
- [SLSA 1.2](https://slsa.dev/spec/v1.2/about) supplies a broader source and build provenance model for assessing build integrity.

## Install-Time Controls (verified 2026-12-10)

- [GitHub changelog, 2026-07-08: npm install-time security](https://github.blog/changelog/2026-07-08-npm-install-time-security-and-gat-bypass2fa-deprecation/) — npm v12 is `latest` and turns on three defaults: dependency lifecycle scripts (`preinstall`, `install`, `postinstall`) and implicit `node-gyp` builds do not run unless allowed; git dependencies, direct or transitive, are not resolved unless allowed (`--allow-git` defaults to `none`); remote URL dependencies such as https tarballs are not resolved unless allowed (`--allow-remote` defaults to `none`). The controls were available behind warnings from npm 11.16.0. Review pending scripts with `npm approve-scripts --allow-scripts-pending` and commit the resulting allowlist in `package.json`.
- [npm config reference](https://docs.npmjs.com/cli/v11/using-npm/config) — `min-release-age` (days; default null, meaning off) builds the tree only from versions published more than that many days ago and errors if none qualifies; `allow-git` accepts `all`, `none`, or `root`; the `allowScripts` field in `package.json` is the project-level script policy and supports explicit denials. A cooldown applies when a version is resolved, so `npm ci` against a lockfile that already pins a young version installs it; review the lockfile delta.
- [pnpm: Mitigating supply chain attacks](https://pnpm.io/supply-chain-security) — dependency build scripts do not run unless listed in `allowBuilds`, and `strictDepBuilds` (on by default) fails an install that finds an unlisted build script; `blockExoticSubdeps` (on by default) rejects git and tarball transitive sources; `minimumReleaseAge` (minutes) defaults to 1440 and can be raised, for example to 10080; `trustPolicy: no-downgrade` refuses a version whose publishing trust level fell compared with earlier releases.
- Cooldown settings for Yarn and other managers were not verified on an official page in this pass; check the exact manager and version.

## Interpretation Boundaries

- npm documentation is a concrete provider example. pnpm, Yarn, Bun, language-specific managers, and framework tools require their own exact-version documentation and review.
- A lockfile improves repeatability but can faithfully reproduce a malicious dependency. It does not replace source, advisory, license, or behavior review.
- A release-age cooldown narrows the window before a malicious version is detected; it does not make a malicious version safe once it ages in, and urgent security patches may need a documented bypass.
- Disabling lifecycle scripts can reduce risk but can also break packages that legitimately require them. Review and allow only the necessary hooks.
- A successful build does not prove runtime correctness, security, accessibility, browser compatibility, or deployability.
