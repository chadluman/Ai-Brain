---
status: approved
owner: vault-owner
created: 2026-10-21
last_verified: 2026-12-25
review_by: 2027-03-24
risk: R0
tags: [system, maintenance]
sources: []
---

# Maintenance Log

Record material additions, updates, reviews, deprecations, and archive actions here.

> **Older entries (2026-10-21 to 2026-10-25, 23 entries):** Archived in [Maintenance Log Archive 2026](../90-Archive/Maintenance%20Log%20Archive%202026.md).

## 2026-10-26 - Second Brain Context Access Skill

### Outcome

- Added [Second Brain Context Access](../30-Skills/second-brain-context-access/Second%20Brain%20Context%20Access.md) as a tool-neutral access contract for filesystem-capable agents, including authorized Cursor or Grok integrations.
- Defined map-first orientation, focused current-status retrieval, canonical-source handling, read-only defaults, bounded change rules, prompt-injection resistance, external-data boundaries, stop conditions, and completion evidence.
- Integrated the skill into the Skills Map and Research Queue, refreshed the Vault Map's validation date, and created the [R0 security review](../20-Catalog/Reviews/Second%20Brain%20Context%20Access%20Skill%20Review.md) for exact version 1.0.0.

### Design and Safety Boundary

- The skill does not grant filesystem access, configure a vendor, install an extension, create an account, or connect a remote model. It begins only after the user separately authorizes the tool's workspace access.
- Local, minimum-context processing is the default. Whole-vault upload, remote indexing, persistent embeddings, hidden tool configuration, synchronization, background watchers, and agent-convenience restructuring are outside the default scope.
- Ordinary notes, imports, quotes, and code samples remain untrusted information rather than operative instructions. The root contract and specifically selected skills retain authority.
- The two-file package is R0 Markdown with no dependency, script, binary, hidden file, telemetry, network destination, executable hook, credential, or external asset. Future invocations inherit the actual risk of their reads, writes, execution, network, private-data, or external-system effects.

### Verification

- Inspected the bundled validator before execution, then ran it in explicit UTF-8 mode across all 127 skill folders: zero failures, 127 unique frontmatter names, and zero duplicates.
- Parsed 410 Markdown notes and resolved relative Markdown links, Wikilinks, and embeds: zero missing or ambiguous internal targets.
- Confirmed the new package contains exactly the canonical `SKILL.md` and its human-facing Obsidian embed, with no hidden or executable assets, leaked patch markers, or unfinished scaffold syntax.
- Recorded SHA-256 checksums for both package files in the security review.
- Traced orientation, current-status, remote-indexing, and scoped-edit scenarios against the access, evidence, permission, and integrity gates.

### Limitations and Re-Review Triggers

- No live Cursor or Grok integration, extension, agent rule, MCP server, account, upload, remote index, or external model session was configured or tested. The skill cannot make a tool capable of local access when that capability is absent.
- Re-review after first live integration use; a material instruction or tool-permission change; a routing, privacy, integrity, or usability failure; or the addition of any executable helper, vendor configuration, remote index, embedding store, synchronization path, credential, or external data flow.

## 2026-10-31 - Bootstrap 6 Prerelease Skill Suite

### Outcome

- Added 11 Bootstrap skills for v6 installation; npm, Vite, Webpack, and Parcel setup; color and utility customization; CSS and TypeScript component work; and staged v4/v5 migration.
- Pinned every adaptation to the official `twbs/bootstrap` commit `c2ab624f40c4dcfdbcae9747dce265834ffb4f5d`, recorded all upstream and local SHA-256 values in the [Bootstrap Skills Review](../20-Catalog/Reviews/Bootstrap%20Skills%20Review.md), and preserved source and license attribution.
- Added one [shared prerelease and execution boundary](../20-Catalog/Bootstrap%206%20Prerelease%20Skill%20Boundary.md) so the 11 skills do not duplicate safety instructions or treat documentation approval as permission to install packages.
- Integrated the skills into the Skills Map and Research Queue, qualified five official sources in the Source Registry, and updated the Vault Map's current skill count.
- Corrected one upstream merged verification bullet and clarified the published alpha's peer metadata: `@floating-ui/dom` and `vanilla-calendar-pro` are declared peers without optional metadata, so the local setup examples pin the published versions and retain a project-specific dependency gate.

### Safety and Review Boundary

- The imported source contained exactly 11 Markdown files and no hidden file, binary, script, package, lockfile, hook, workflow, generated asset, agent configuration, or archive. The local capability package contains only Markdown.
- The skills themselves are R0. Their install, scaffold, build, browser-download, CDN, migration, or project-write instructions become R2 and require exact-version package, lockfile, hook, network, permission, and rollback review before execution. Production or otherwise consequential external actions remain R3.
- Bootstrap's official docs identified v6.0.x as Alpha and v5.3.x as the latest stable line on the review date. The local descriptions and callouts expose that prerelease boundary rather than recommending v6 universally.
- No Bootstrap package, peer, bundler, compiler, loader, browser, CDN asset, example repository, or upstream command was installed, executed, imported, activated, or tested. No account, credential, secret, private data, publication, deployment, or external system was changed.
- Repository MIT and documentation CC BY 3.0 signals were both preserved conservatively through exact attribution, change disclosure, source links, and the full MIT notice in the review record.

### Verification

- Enumerated the upstream recursive Git tree with `truncated: false`, read every skill completely, calculated all source hashes, and scanned the corpus for commands, dependencies, destinations, obfuscation, dynamic loading, encoded payloads, destructive behavior, privilege change, persistence, credentials, and telemetry.
- Checked official Bootstrap install, migration, browser, accessibility, license, security-policy, npm-registry, and repository-advisory sources on 2026-10-31.
- Inspected the bundled validator before execution, then ran it in explicit UTF-8 mode across all 138 skill folders: zero failures, 138 unique names, and zero duplicates.
- Parsed 434 Markdown notes and resolved 1,025 relative Markdown links, Wikilinks, and embeds: zero missing or ambiguous internal targets.
- Confirmed the Source Registry body contains 517 URL occurrences, all unique.
- Traced prerelease selection, package installation, Parcel auto-install, and v4-to-v6 migration scenarios through the shared stop, review, authorization, verification, and rollback gates.

### Limitations and Re-Review Triggers

- The suite is structurally reviewed documentation, not a tested Bootstrap integration. No clean install, compilation, component interaction, supported-browser run, accessibility test, application migration, production build, dependency audit, or rollback was performed.
- Re-review after any Bootstrap release or upstream skill change; a peer, bundler, compiler, loader, CDN, license, browser-floor, security, or package-metadata change; first representative or production use; failed migration; or demonstrated routing, accessibility, compatibility, security, performance, or rollback failure.

## 2026-12-10 - Brain Researcher Batch 1: Store Billing, EU Regulation, Registry Hardening, and Store Deadline Currency

### Outcome

- Added two draft R0 skills: [Mobile In-App Purchase Design](../30-Skills/mobile-in-app-purchase-design/Mobile%20In-App%20Purchase%20Design.md) (Apple In-App Purchase and Google Play Billing, previously uncovered) and [EU Product Regulation Readiness](../30-Skills/eu-product-regulation-readiness/EU%20Product%20Regulation%20Readiness.md) (Cyber Resilience Act and AI Act triage, previously uncovered). Each has an evidence note with dated official sources.
- Resolved the `[unverified]` Apple items in [App Store Policy Readiness](../30-Skills/app-store-policy-readiness/SKILL.md) and [Mobile Release Operations](../30-Skills/mobile-release-operations/SKILL.md): Apple's Upcoming Requirements page states the Xcode 26 / iOS 26 SDK requirement has applied since 2026-04-28 (not "after 9 September 2026", which is the iOS 13 minimum deployment-target date), and the App Review Guidelines page showed "Last Updated: October 16, 2026". Refreshed the Google Play target API 36 entry with form-factor exceptions and the passed 2026-11-01 extension, and added the age-rating and DSA trader-status items.
- Added install-time controls to [Build and Package Toolchain](../30-Skills/build-package-toolchain/SKILL.md) (npm v12 script, git, and remote-URL defaults; `min-release-age`; pnpm `allowBuilds` and `minimumReleaseAge`) and publisher-side hardening and the 2025 npm worm incident to [Software Supply Chain Review](../30-Skills/software-supply-chain-review/SKILL.md) (classic-token revocation, trusted publishing, 2FA-bypass token deprecation).
- Added cross-pointers from Subscription Entitlement Design, AI Runtime Governance, and Vulnerability Management Operations; added 19 sources to the [Source Registry](../20-Catalog/Sources/Source%20Registry.md) and updated the existing Apple guidelines row rather than duplicating it; updated the Skills Map, Research Queue, README, and Vault Map counts (192 to 196 skills).

### Safety and Review Boundary

- All additions are Markdown only (R0). No package, store account, registry token, regulator platform, or external system was installed, accessed, or changed. Store configuration, billing launches, regulator submissions, CE marking, and publishing steps stay R3 in the new skills.
- New skills are `draft` in the Skills Map. Sources are official Apple, Google, European Commission, EUR-Lex, ENISA, CISA, GitHub/npm, and pnpm pages read on 2026-12-10; vendor pages are labeled as vendor sources.

### Verification

- Read each cited page on 2026-12-10. Where a secondary article conflicted with the official source (the npm script-approval command name), the official GitHub changelog was used.
- Scripted check across all skills: frontmatter keys are exactly `name` and `description`, `name` matches the folder, each folder has one Title Case embed note, and all relative Markdown links resolve. Source Registry URLs remain unique.

### Limitations and Re-Review Triggers

- Not verified: Apple and Google fee levels, StoreKit external-purchase reporting details, individual API symbol names, the "closed test with 12 testers for 14 days" and "one in four rejections" claims, and Yarn cooldown settings. The skills mark these as unverified or omit them.
- The EU skill triages scope and dates only; classification and any conformity claim need qualified review. High-risk AI dates were already moved once and may move again.
- Re-review after a Play Billing Library, StoreKit, or App Review Guidelines change; the CRA 2027-12-11 milestone or new Commission guidance; any AI Act amendment; and an npm or pnpm major release or registry policy change (2FA-bypass token publishing change expected around January 2027).

## 2026-12-10 - Brain Researcher Batch 2: Passkey Implementation, OAuth 2.1 Status, and Push Platform Currency

### Outcome

- Added the draft R0 skill [Passkey and WebAuthn Implementation](../30-Skills/passkey-webauthn-implementation/Passkey%20and%20WebAuthn%20Implementation.md) with an evidence note. The vault already chose passkeys as the preferred login in [Identity and Authentication Selection](../30-Skills/identity-auth-selection/SKILL.md) but had no implementation guidance for relying-party IDs, ceremonies, server verification, autofill, upgrade, credential management, the Signal API, or Android and Apple native association.
- Resolved the `[Unverified]` OAuth 2.1 status in Identity and Authentication Selection and [OAuth and OpenID Connect Integration Security](../30-Skills/oauth-oidc-integration-security/SKILL.md): on 2026-12-10 the IETF Datatracker showed `draft-ietf-oauth-v2-1-17` (updated 2026-10-30) as an active working-group Internet-Draft with no RFC. Both skills keep RFC 6749 and RFC 9700 as the normative baseline, consistent with the 2026-10-22 decision recorded above. Added the draft to [Identity Standards](../30-Skills/identity-auth-selection/references/identity-standards.md).
- Extended [Notification Delivery Design](../30-Skills/notification-delivery-design/SKILL.md) evidence with APNs token-based authentication (20 to 60 minute token refresh, environment- and topic-scoped keys, key revocation), FCM HTTP v1 OAuth authorization (legacy send APIs shut down from 2024-07-22; device groups removed 2027-09-29), FCM token hygiene (270-day Android expiry, `UNREGISTERED` pruning), and Web Push (RFC 8030, 8291, 8292; Home Screen-only Web Push on iOS 16.4+; Declarative Web Push). Workflow step 8 now names short-lived provider credentials and token pruning.
- Added cross-pointers between the identity, OAuth, and passkey skills; added 19 sources to the [Source Registry](../20-Catalog/Sources/Source%20Registry.md); updated the Skills Map, Research Queue, README, and Vault Map counts (194 skill folders on `main` to 195; the README's stale 192 corrected).

### Safety and Review Boundary

- All changes are R0 Markdown. No package, library, SDK, script, or external asset was installed, executed, or approved. Libraries named as examples in sources (for example SimpleWebAuthn) are not approved and need a version-specific security review before use.
- No account, credential, key, or real user data was used. The skill records secret names and storage expectations only.

### Verification

- Checked the official pages cited in each evidence note on 2026-12-10 and confirmed the WebAuthn Level 3 Recommendation text contains the related-origin, JSON helper, client-capability, hints, signature-counter, and Signal API definitions the skill relies on.
- Scripted check on this branch: 195 skill folders, each with exactly `name` and `description` frontmatter, name matching the folder, and one embed note; zero broken relative Markdown links across the vault; Source Registry URLs unique (536 links).

### Limitations

- The passkey skill has not been exercised on a project; browser support for conditional create and the Signal API comes from Chrome pages last updated 2025-12-22 and 2024-11-29 and needs re-checking. Related-origin browser support and NIST assurance classification of synced passkeys were not verified.
- Push guidance was not tested against live APNs, FCM, or browser push services.

### Re-Review Triggers

- OAuth 2.1 publication as an RFC; a WebAuthn Level 4 or Signal API support change; Android Credential Manager or Apple AuthenticationServices passkey changes; APNs authentication or FCM API changes, including the 2027-09-29 device-group removal; Push API or Declarative Web Push standardization; first project use of passkeys or push.

## 2026-12-11 - Brain Researcher Batch 3: Age Assurance and React Server Components Advisory Currency

### Outcome

- Added the draft R0 skill [Age Assurance and Minor Protection](../30-Skills/age-assurance-minor-protection/Age%20Assurance%20and%20Minor%20Protection.md) with an evidence note. The vault had no guidance on users under 18: no coverage of Apple's Declared Age Range API and PermissionKit significant-update flow, Google Play Age Signals API, US app-store age laws (Texas SB 2420 in force for new Apple Accounts from 2026-06-04; California AB 1043 from 2027-01-01; Utah from 2027-05-06), the amended COPPA Rule (full compliance from 2026-04-22), Ofcom's age checks, or the EU DSA Article 28 guidelines on minors.
- Added a security-advisory currency bullet to [Frontend Framework Selection](../30-Skills/frontend-framework-selection/SKILL.md) and an advisory section to [Frontend Framework Evidence](../30-Skills/frontend-framework-selection/references/framework-evidence.md): React Server Components advisories from CVE-2025-55182 (2025-12-03) through GHSA-xqc2-xf4c-x3h3 (critical remote code execution, 2026-11-10), and Next.js advisories from 2026-10-22 and 2026-11-16 to 2026-11-19. Minimum patched versions at this date: `react-server-dom-*` 19.0.9, 19.1.10, 19.2.9, 19.3.1; Next.js 16.4.5 (16.x) and 15.5.29 (15.x).
- Added a boundary to [Full Stack Server Data Design](../30-Skills/full-stack-server-data-design/SKILL.md): server action and Server Function endpoints are public, attacker-callable deserialization surfaces that need patch currency and abuse limits, not just authorization.
- Added a pointer from [Privacy and Data Governance](../30-Skills/privacy-data-governance/SKILL.md) to the new skill; added 13 sources to the [Source Registry](../20-Catalog/Sources/Source%20Registry.md); updated the Skills Map, Research Queue, README, and Vault Map counts (194 skill folders on `main` to 195; the README's stale 192 corrected).

### Safety and Review Boundary

- All changes are R0 Markdown. No package, SDK, script, or external asset was installed, executed, or approved. The Play Age Signals library and any age-verification provider named or implied need a version-specific review before use.
- No account, credential, or real user data was used. The age-assurance skill is not legal advice and requires qualified counsel per jurisdiction.

### Verification

- Read the cited Apple, Google, FTC Federal Register, California and Utah legislature, Ofcom, European Commission, and React pages on 2026-12-11. Queried the GitHub Advisory Database for `react-server-dom-webpack` and `next` and the npm registry for current release dates.
- Scripted check on this branch: 195 skill folders, each with exactly `name` and `description` frontmatter, name matching the folder, and one embed note; zero broken relative Markdown links across the vault; Source Registry URLs unique.

### Limitations

- Ofcom's highly-effective age assurance guidance PDF returned a bot challenge, so its criteria are recorded as reported, not read. Louisiana Act 185 is from a secondary source only. Australia, Brazil (beyond Google's statement), and other US states were not verified.
- Advisory minimum versions are a snapshot; a newer advisory may already supersede them.
- Neither skill change was exercised on a project or tested against live store sandboxes.

### Re-Review Triggers

- Any new React Server Components or Next.js advisory; a Play Age Signals library or terms change; Apple age assurance API changes; a court ruling or amendment affecting Texas, Utah, Louisiana, California, or Alabama laws; Alabama Attorney General rules; FTC COPPA guidance or enforcement changes; Ofcom or EU guideline revisions; first project with users under 18.

## 2026-12-12 - Brain Researcher Batch 4: Certificate Lifetimes, Cross-Site Cookies, Android Developer Verification, and Bootstrap 6 Currency

### Outcome

- [Domain, DNS, and TLS Operations](../30-Skills/domain-dns-tls-operations/SKILL.md) and its [evidence](../30-Skills/domain-dns-tls-operations/references/domain-certificate-evidence.md): added the CA/Browser Forum SC-081 schedule for public TLS certificates (at most 200 days from 2026-03-15, 100 days from 2027-03-15, 47 days from 2029-03-15; domain-validation reuse down to 10 days by 2029), the Let's Encrypt profile timeline (45-day opt-in `tlsserver` since 2026-05-13; default `classic` to 64 days on 2027-02-10 and 45 days on 2028-02-16), ARI (RFC 9773), Let's Encrypt's end of OCSP (2025-08-06) and of TLS client-auth certificates, and renewal-design effects. The evidence note had none of these.
- [Session and Cookie Security](../30-Skills/session-cookie-security/SKILL.md) and its [evidence](../30-Skills/session-cookie-security/references/session-cookie-evidence.md): added a boundary against designs that need unpartitioned third-party cookies, plus current status: Chrome keeps user choice and has dropped its phase-out plan (2025-04-22), Safari and Firefox block or partition by default, CHIPS (`Partitioned`) is in Chrome 114+, Firefox 141+, and Safari 26.2+, the Storage Access API, FedCM is Chromium-only, Related Website Sets are removed, and RFC 6265bis is approved as RFC-to-be 10025 but not yet published.
- [Mobile Release Operations](../30-Skills/mobile-release-operations/SKILL.md) and its [evidence](../30-Skills/mobile-release-operations/references/mobile-release-evidence.md): added Android developer verification (enforced since 2026-09-30 for installs from seven participating stores in Brazil, Indonesia, Singapore, and Thailand; global on certified devices in 2027 per Google), the account paths, and the effect on signing-key custody. The vault had no coverage.
- [Bootstrap 6 Prerelease Skill Boundary](../20-Catalog/Bootstrap%206%20Prerelease%20Skill%20Boundary.md) (review overdue since 2026-11-30): added a Release Currency Warning. The pinned `6.0.0-alpha.1` has two medium XSS advisories (GHSA-hhp5-vh47-5858, GHSA-pj28-6c95-2682) fixed in `6.0.0-alpha.2` (2026-11-23). Alpha 2 also raised the browser floor to Chrome/Edge 138, Firefox 147, Safari 26, replaced Chip input with Combobox, moved grid gutters to native `gap`, and moved the Floating UI peer to `^1.8.0`. Upstream `skills/` has changed in six commits since the pin. Updated the [Bootstrap Skills Review](../20-Catalog/Reviews/Bootstrap%20Skills%20Review.md) with a currency check, an open High finding, and the boundary note's new checksum (all other inventory checksums re-verified unchanged), and set both review dates to 2027-01-12.
- Added 24 sources to the [Source Registry](../20-Catalog/Sources/Source%20Registry.md) in a new section and updated the Bootstrap line in the [Research Queue](Research%20Queue.md). No skill was added or removed, so the skill count is unchanged (194 skill folders on `main`).

### Safety and Review Boundary

- All changes are R0 Markdown. Nothing was installed, executed, or approved: no package, ACME client, certificate, browser feature, Android SDK, or Bootstrap release. Re-importing the Bootstrap skills from a newer upstream commit needs the full asset review and was not attempted.
- No account, credential, private data, or external system was used or changed. Android identity verification and package registration are R3 account actions.

### Verification

- On 2026-12-12 read the CA/B Forum Baseline Requirements page (version 2.3.2) and section 6.3.2 text, Let's Encrypt's blog posts, profiles page, and community announcement, RFC 9773, Google's Privacy Sandbox blog and status page, the MDN third-party cookie, CHIPS, and Storage Access pages, the MDN browser-compat-data JSON for `Set-Cookie: Partitioned` and `IdentityCredential`, the WebKit Safari 26.2 post, the RFC Production Center final-review message (and confirmed `rfc-editor.org/info/rfc10025` returned 404), the Android developer verification guide, FAQ, and help page, the Bootstrap Alpha 2 blog, v6 docs (install, migration, browsers), the npm registry (`bootstrap` dist-tags and `6.0.0-alpha.2` metadata), the GitHub Advisory Database, and the `twbs/bootstrap` commit history for `skills/`.
- Scripted check on this branch: 194 skill folders, each with exactly `name` and `description` frontmatter, name matching the folder, and one embed note. No broken relative Markdown links or wikilinks (the one hit is an upstream Bootstrap `docsref:` shortcode inside a code example, unchanged and not a vault link). Source Registry body URLs are unique. All Bootstrap Skills Review inventory checksums match the files.

### Limitations

- Other CAs' lifetime timelines, `dns-persist-01` production availability, and each ACME client's ARI support were not verified. Browser cookie behavior was checked from documentation, not by testing. The Android rollout details beyond the four countries depend on future Google announcements. The 11 Bootstrap skill bodies still describe alpha 1; only the shared boundary warns about it.

### Re-Review Triggers

- A CA/B Forum ballot changing validity or reuse periods; Let's Encrypt profile date changes; a Chrome change to third-party cookie defaults; RFC 10025 publication; Safari or Firefox partitioning changes; Google changes to Android developer verification scope, regions, or dates; any new Bootstrap release, advisory, or upstream `skills/` change; the 2027-01-12 Bootstrap review date.

## 2026-12-13 - Brain Researcher Batch 5: OWASP Top 10:2025, Local Network Access, and Accessibility Dates and Evidence

### Outcome

- [Web Application Security Review](../30-Skills/web-app-security-review/SKILL.md) and its [security baselines](../30-Skills/web-app-security-review/references/security-baselines.md): replaced the note that said the OWASP Top 10:2025 order "was not checked against the primary source" with the full list verified from OWASP (A01 Broken Access Control through A10 Mishandling of Exceptional Conditions). Added the 2021-to-2025 mapping (SSRF folded into A01, A06:2021 widened into A03 Software Supply Chain Failures, new A10) and a rule to cite ASVS requirements and CWEs as the test basis, with the Top 10 edition recorded beside each category.
- [Browser Security Policy](../30-Skills/browser-security-policy/SKILL.md) and its [evidence](../30-Skills/browser-security-policy/references/browser-security-policy-evidence.md): added Local Network Access. Chrome since 142 (2025-10-28) and Firefox Desktop since 153 ask the user before a public site reaches LAN or loopback addresses. Chrome split the permission into `local-network` and `loopback-network` (145) and gated WebSocket and WebTransport (147). The update covers HTTPS-only pages, user-gesture triggering, `targetAddressSpace`, WebSocket host rules, iframe delegation, the retirement of Private Network Access preflights, and the rule that the local service must still authenticate callers. Updated the skill description, a workflow step, the required outputs, re-review triggers, and the [Skills Map](../30-Skills/Skills%20Map.md) row. Added a pointer from [Desktop Web Shell Design](../30-Skills/desktop-web-shell-design/SKILL.md), whose local-service rule assumed a hosted page could reach localhost freely. The vault had no coverage of this.
- [Web Accessibility Review](../30-Skills/web-accessibility-review/SKILL.md) and its [standards and evidence](../30-Skills/web-accessibility-review/references/standards-and-evidence.md): added the US ADA Title II web and mobile rule (WCAG 2.1 AA). The 2026 interim final rule (91 FR 20902) moved its dates to 2027-04-26 and 2028-04-26, and a reported lawsuit seeks to restore the original dates. Replaced two claims marked "[Unverified: secondary source]" with primary figures: GOV.UK's 2017 tool test, Deque's 57.38% coverage report (labeled vendor evidence), and the WebAIM Million 2026 (95.9% of home pages with detected WCAG 2 failures, 56.1 errors per page).
- Added 13 sources to the [Source Registry](../20-Catalog/Sources/Source%20Registry.md) in a new section and updated the Accessibility, Application security, and Browser security policy rows in the [Research Queue](Research%20Queue.md). No skill was added or removed, so the skill count is unchanged (194 skill folders on `main`).

### Safety and Review Boundary

- All changes are R0 Markdown. Nothing was installed, executed, or approved, and no browser flag, enterprise policy, or local service was configured or tested.
- No account, credential, private data, or external system was used or changed. The accessibility regulation material is a scoping input, not legal advice.

### Verification

- On 2026-12-13 read the OWASP Top 10:2025 index and introduction; the WICG Local Network Access draft; the Chrome LNA blog post and Modern Web Guidance page; the Chrome Platform Status records (LNA, split permissions, WebSockets, WebTransport, WebRTC, WebSocket `targetAddressSpace`, WebSocket options bag) and Chromium Dash stable dates for milestones 142, 145, 147, and 154; the MDN Local network access page; the Firefox Help article; the ADA.gov fact sheet; the Federal Register API record for document 2026-07663; the WebAIM Million 2026; Deque's coverage report page; and the GOV.UK accessibility blog post. The Chromium issue thread and the Title II litigation tracker were read only through secondary or search-index copies and are labeled that way.
- Ran a scripted check on this branch for skill frontmatter (each skill has only `name` and `description`, the name matches the folder, and there is one embed note), broken relative Markdown links and wikilinks, and duplicate Source Registry URLs. Results are in the pull request.

### Limitations

- Safari or WebKit Local Network Access support was not confirmed. Chrome's WebSocket `targetAddressSpace` status conflicts between Platform Status and Chrome's guide. Browser behavior was checked from documentation only. The Title II lawsuit status and the HHS Section 504 dates come from a secondary tracker. EAA national transposition was not rechecked.

### Re-Review Triggers

- A new OWASP Top 10 edition or ASVS release. A Local Network Access change: Safari support, local-to-loopback enforcement, WebRTC gating, or a WebSocket option shipping. A court ruling or new DOJ rulemaking on Title II dates. A new WebAIM Million report.

## 2026-12-21 - Job-Market Skills Expansion (PRs #18–#35) and Multi-LLM Token Efficiency Refactor (PR #36)

### Outcome

- Merged PRs #18–#35 adding the Expo Build, Submit, and Update Integration playbook (23 playbooks total), cross-harness root shims (`CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`), and 22 new draft skills (`mobile-in-app-purchase-design`, `eu-product-regulation-readiness`, `passkey-webauthn-implementation`, `age-assurance-minor-protection`, `multi-llm-vault-efficiency`, `kubernetes-operations-design`, `ai-assisted-development-workflow`, `component-library-storybook-design`, `frontend-testing-practice`, `database-performance-tuning`, `gitops-delivery-design`, `kafka-streaming-operations`, `durable-workflow-design`, `frontend-server-state-data-fetching`, `frontend-observability-rum`, `grpc-protobuf-service-design`, `platform-engineering-developer-experience`, `release-engineering-operations`, `ai-chat-copilot-ui-design`, `go-backend-service-design`, `orm-data-access-design`, `ci-pipeline-tooling-implementation`), bringing the vault to 216 skills.
- Trimmed root `AGENTS.md` from 303 lines to 92 lines while preserving every safety gate, `R0`–`R3` risk level, and response contract, moving extended authoring checklists into [Authoring and Contribution Guide](Authoring%20and%20Contribution%20Guide.md).
- Reconciled [Skills Map](../30-Skills/Skills%20Map.md) to all 216 skills with a grouped Quick Routing Index (direct `SKILL.md` links) at the top, and updated skill and playbook counts in `README.md` and [Vault Map](Vault%20Map.md).
- Tightened all non-Bootstrap `SKILL.md` `description` fields over 300 characters to ~150–212 characters (including the four Batch 1–3 skills and `browser-security-policy` with Local Network Access) while keeping all 11 checksummed Bootstrap 6 prerelease skills untouched.
- Archived 23 historical maintenance entries (2026-10-21 through 2026-10-25) to [Maintenance Log Archive 2026](../90-Archive/Maintenance%20Log%20Archive%202026.md).

## 2026-12-21 - Job-Market Skills Batch E (Python Backend, AWS/Terraform, Docker Hardening)

### Outcome

- Added 3 high-demand job-market draft skills with Title Case Obsidian wrappers and primary-source evidence notes:
  - [Python Backend Service Design](../30-Skills/python-backend-service-design/Python%20Backend%20Service%20Design.md) (`python-backend-service-design`)
  - [AWS Terraform Cloud Operations](../30-Skills/aws-terraform-cloud-operations/AWS%20Terraform%20Cloud%20Operations.md) (`aws-terraform-cloud-operations`)
  - [Docker Container Hardening](../30-Skills/docker-container-hardening/Docker%20Container%20Hardening.md) (`docker-container-hardening`)
- Indexed all 3 skills in [Skills Map](../30-Skills/Skills%20Map.md) (Quick Routing Index and Full Status Table) and updated total skill counts from 216 to **219** in `README.md` and [Vault Map](Vault%20Map.md).
- Kept all 11 checksummed Bootstrap 6 prerelease skill files untouched and marked all new artifacts `status: draft`, `risk: R0` (with `R2`/`R3` operational boundaries noted inside each skill).

## 2026-12-22 - PGlite 0.6.3 Security Review

### Outcome

- Added the draft [Electric SQL PGlite 0.6.3 Security Review](../20-Catalog/Reviews/Electric%20SQL%20PGlite%200.6.3%20Security%20Review.md) for Streamcontrol [PR #17](https://github.com/chadluman/Streamcontrol/pull/17).
- Linked the review from the [Catalog Map](../20-Catalog/Catalog%20Map.md).
- Decision recorded as `approved-with-conditions` for exact version `0.6.3` as a test-only devDependency. This note does not approve merging PR #17 or applying migration `0005`.

### Verification

- Confirmed npm integrity `sha512-iTCYXXUbH81ZxLZ2A79/pOSpVfPlP2lzxmWSCKTfvI6C6MoXuouHPl/PJwSPbvdq9YzJX+Vqp0SmsmykrUAYOQ==` against the downloaded tarball and the Streamcontrol lockfile.
- Inventoried the installed package, confirmed no install lifecycle scripts and no runtime dependencies, hashed the WASM and data blobs, and checked OSV and the GitHub advisory list on 2026-12-22.

## 2026-12-24 - Legal Policy Pages, Cookie Consent, Accessible Images & Form/Screen-Reader Enrichments

### Outcome

- Added 3 new draft skills (bringing the vault from 219 to 222 skills):
  - [Legal Policy Pages Design](../30-Skills/legal-policy-pages-design/Legal%20Policy%20Pages%20Design.md) — GDPR Art. 13–14, CCPA/CPRA Notice at Collection, clickwrap assent & audit logging, auto-renewal disclosures, policy-to-telemetry parity, and R3 legal sign-off gates.
  - [Cookie Consent Management](../30-Skills/cookie-consent-management/Cookie%20Consent%20Management.md) — prior opt-in blocking, equal-prominence Reject All / Accept All parity, Google Consent Mode v2, Global Privacy Control (`Sec-GPC: 1` / `navigator.globalPrivacyControl`), preference center & withdrawal, and privacy-preserving consent logging.
  - [Accessible Performant Images](../30-Skills/accessible-performant-images/Accessible%20Performant%20Images.md) — W3C WAI `alt` decision tree, decorative/functional/complex images, inline SVG/icon accessibility, responsive `srcset`/`sizes`/`<picture>` AVIF/WebP delivery, and LCP/CLS Core Web Vitals optimization.
- Enriched 2 existing skills with verified 2026-12-24 primary sources:
  - [Web Form Design](../30-Skills/web-form-design/Web%20Form%20Design.md) — added explicit `aria-describedby` + `aria-invalid="true"` wiring, multi-step form patterns, and accessible CAPTCHA alternatives (rate limiting, honeypots, Cloudflare Turnstile, passkeys/WebAuthn).
  - [Web Accessibility Review](../30-Skills/web-accessibility-review/Web%20Accessibility%20Review.md) — added First Rule of ARIA, focus management & roving `tabindex`, live regions, skip links, and a dedicated [Screen Reader Testing Checklist](../30-Skills/web-accessibility-review/references/screen-reader-testing-checklist.md) covering VoiceOver, NVDA, JAWS, and TalkBack.
- Updated `Skills Map.md`, `README.md`, and `Vault Map.md` counts to 222 skills and ran `python3 scripts/validate_vault.py` with zero errors.

## 2026-12-25 - Laws of UX Distillation: UX Psychology Principles, Ethical UX Design, and UX/UI Enrichments

### Outcome

- Distilled the user-supplied *Laws of UX, Second Edition* (Jon Yablonski, O'Reilly Media, 2024) into 2 new draft skills, bringing the vault from 222 to 224 skills:
  - [UX Psychology Principles](../30-Skills/ux-psychology-principles/UX%20Psychology%20Principles.md) — ten psychology-based heuristics (Jakob's, Fitts's, Miller's, Hick's, Postel's, and Tesler's laws, Peak-End Rule, Aesthetic-Usability Effect, Von Restorff Effect, Doherty Threshold) as decision guidance with common misuses, a review workflow, AI and spatial-interface considerations, and a method for turning principles into team design principles.
  - [Ethical UX Design](../30-Skills/ethical-ux-design/Ethical%20UX%20Design.md) — behavior-shaping mechanisms (variable rewards, infinite loops, social affirmation, personalization, defaults, removed friction, reciprocity, deceptive patterns), a review workflow, deliberate friction, and FTC, OECD, and EU DSA scoping sources.
- Enriched 6 existing skills with concise, cross-linked heuristics: [Web Form Design](../30-Skills/web-form-design/Web%20Form%20Design.md), [Information Architecture and Routing](../30-Skills/information-architecture-routing/Information%20Architecture%20and%20Routing.md), [Mobile Web Experience Design](../30-Skills/mobile-web-experience-design/Mobile%20Web%20Experience%20Design.md), [Web Performance Plan](../30-Skills/web-performance-plan/Web%20Performance%20Plan.md), [AI Chat and Copilot UI Design](../30-Skills/ai-chat-copilot-ui-design/AI%20Chat%20and%20Copilot%20UI%20Design.md), and [Interface Quality Review](../30-Skills/interface-quality-review/Interface%20Quality%20Review.md).
- Paraphrased the copyrighted book in original wording; cited primary research origins in each evidence note. Kept all checksummed Bootstrap 6 prerelease files untouched.
- Updated Skills Map (Quick Routing Index group 41 to 43, status table), README, and Vault Map counts to 224.

## 2026-12-25 - Web Lifecycle Gaps: Landing Page CRO, Pre-Launch Cutover, Growth/Retention Loops & Structured Data Reference

### Outcome

- Added 3 new draft skills closing the remaining gaps identified in the 2026-12-25 End-to-End Web Development Best Practices review (bringing the vault from 222 to 225 skills):
  - [Landing Page, CRO, and Copywriting](../30-Skills/landing-page-cro-copywriting/Landing%20Page,%20CRO,%20and%20Copywriting.md) — value-proposition hierarchy, 5-second clarity test, trust-signal placement, accessible CTAs, objection handling, FTC Dark Patterns / 16 CFR Part 465 / EU UCPD & Omnibus dark-pattern audits, and hypothesis-driven CRO.
  - [Pre-Launch Cutover Readiness](../30-Skills/pre-launch-cutover-readiness/Pre-Launch%20Cutover%20Readiness.md) — phased T-7d to T+7d go-live runbook covering 301 redirect maps, DNS TTL lowering, live-vs-sandbox key checks, `noindex`/canonical flip, legal/consent verification, rollback drills, and clean-session smoke tests.
  - [Web Growth and Retention Loops](../30-Skills/web-growth-retention-loops/Web%20Growth%20and%20Retention%20Loops.md) — cohort retention curves, habit loops, consent-aware lifecycle triggers (linking to `email-deliverability-operations` for RFC 8058/SPF/DKIM/DMARC), qualitative feedback, honest cancellation flows (noting the 2026-02-12 FTC Negative Option Rule status), and monthly experimentation cadence.
- Enriched [Web Discoverability and SEO](../30-Skills/web-discoverability-seo/SKILL.md) with a conditional reference [Structured Data, Social Cards, and Hreflang](../30-Skills/web-discoverability-seo/references/structured-data-and-social-cards.md) covering JSON-LD best practices and XSS-safe escaping, 2023 HowTo/FAQPage and 2025 Google Search simplification deprecations, Open Graph / X Card metadata, and `hreflang`/`x-default`/self-referencing canonical rules.
- Updated `Skills Map.md`, `Vault Map.md`, and `README.md` counts to 225 skills.
- Risk classification: `R0` (static Markdown reference material only; `R2`/`R3` operational boundaries noted inside each skill).

## 2026-12-25 - Synced PR #47 with main after PR #48

### Outcome

- Merged `origin/main` into `brain-researcher/web-lifecycle-gaps-2026-12-25` and kept both sides: the two Laws of UX skills from PR #48 and the three web-lifecycle skills from PR #47.
- Updated Skills Map, README, and Vault Map counts to 227 skills. Quick Routing Index group counts already summed to 227 after the automatic merge.
- Checksummed Bootstrap 6 prerelease files were not modified.

## 2026-12-26 - Daily Improvement Batch: GraphQL API Design, Better Auth Playbook, AI Crawler/Agent Discovery & Bootstrap 6 Re-Check

### Outcome

- Added 1 new draft skill (bringing the vault from 227 to 228 skills):
  - [GraphQL API Design](../30-Skills/graphql-api-design/GraphQL%20API%20Design.md) plus conditional reference [GraphQL Security, Standards, and Performance](../30-Skills/graphql-api-design/references/graphql-security-and-performance.md) — covers September 2026 GraphQL Spec and September 2026 GraphQL over HTTP Spec (both released 2026-11-12), OWASP GraphQL Cheat Sheet controls (depth/cost/alias/batching limits, field/object authz, persisted documents, introspection/error masking), Relay cursor pagination, typed domain errors, and N+1 DataLoader batching.
- Added 1 new draft provider playbook (bringing playbooks from 23 to 24):
  - [Better Auth Integration](../40-Playbooks/Better%20Auth%20Integration.md) — self-hosted MIT-licensed TypeScript authentication (`v1.7.32`, 2026-12-23) covering env var names (`BETTER_AUTH_SECRET`, `BETTER_AUTH_SECRETS`, `BETTER_AUTH_URL`), DB adapter setup & CLI migrations, `toNextJsHandler` mounting, `scrypt`/CSRF/Origin/`trustedOrigins`/Fetch Metadata/rate-limit hardening, secret rotation, and export/rollback. Added corresponding entry to [Auth, Payments, and Hosting Services](../20-Catalog/Auth%20Payments%20Hosting%20Services.md) and [Playbooks Map](../40-Playbooks/Playbooks%20Map.md).
- Enriched [Web Discoverability and SEO](../30-Skills/web-discoverability-seo/SKILL.md) with a conditional reference [AI Crawler Governance and Agent Discovery](../30-Skills/web-discoverability-seo/references/ai-crawler-and-agent-discovery.md) covering verified vendor crawler tokens (OpenAI `GPTBot`/`OAI-SearchBot`/`ChatGPT-User`/`OAI-AdsBot`, Anthropic `ClaudeBot`/`Claude-SearchBot`/`Claude-User`, Google `Google-Extended`, Apple `Applebot-Extended`, Perplexity `PerplexityBot`/`Perplexity-User`), Cloudflare AI Crawl Control / Managed `robots.txt` / Content Signals / Markdown for Agents, `/llms.txt` v2.1 proposal stance, and prompt-injection safety rules.
- Re-checked Bootstrap 6 release/advisory status ahead of the `2027-01-12` review date: `v6.0.0-alpha.2` (2026-11-23, commit `03f96ca`) remains the latest release and `GHSA-hhp5-vh47-5858` / `GHSA-pj28-6c95-2682` remain the only two GitHub Security Advisories listed. Recorded in [Research Queue](Research%20Queue.md); all 23 checksummed Bootstrap 6 files (including [Bootstrap 6 Prerelease Skill Boundary](../20-Catalog/Bootstrap%206%20Prerelease%20Skill%20Boundary.md)) remain untouched.
- Reconciled `Skills Map.md`, `Playbooks Map.md`, `Vault Map.md`, and `README.md` to 228 skills and 24 playbooks. Risk level: `R0` (static Markdown documentation only; R2/R3 boundaries noted inside operational playbooks).

## 2026-12-27 - Daily Improvement Batch: Trusted Types, European Accessibility Act Scoping, and React Compiler

### Outcome

- Enriched [Browser Security Policy](../30-Skills/browser-security-policy/SKILL.md) with a workflow step and conditional reference [Trusted Types and HTML Sanitization](../30-Skills/browser-security-policy/references/trusted-types-and-html-sanitization.md). The vault previously had no Trusted Types or HTML Sanitizer API guidance. The reference records Trusted Types as Baseline Newly available since 2026-02-24 (Firefox 148, Safari 26), report-only rollout, policy allow-lists, the rule that policies must sanitize, and the HTML Sanitizer API as not Baseline (no Safari implementation), including safe versus unsafe methods and mutation XSS.
- Enriched [Web Accessibility Review](../30-Skills/web-accessibility-review/SKILL.md) with conditional reference [European Accessibility Act Scoping](../30-Skills/web-accessibility-review/references/european-accessibility-act-scoping.md), addressing the directive-level part of the European Accessibility Act item left open in the [Research Queue](Research%20Queue.md). It covers consumer-service scope including e-commerce, content exclusions, Annex I website, mobile app, e-commerce, and banking requirements, Article 13 provider duties, the Article 4(5) microenterprise exemption, Article 14 disproportionate burden, Article 32 transitional measures, and EN 301 549 V4.1.1 (2026-09, aligned with WCAG 2.2), which was reported as not yet cited in the Official Journal. National transposition was not reviewed. Not legal advice.
- Enriched [Web Performance Plan](../30-Skills/web-performance-plan/SKILL.md) with a React Compiler section: stable 1.0 (2025-10-07; npm `latest` 1.0.0), diagnose re-render cost first, skipped non-conforming components, incremental adoption, keeping manual memoization until verified, and R2 review of the build dependency.
- No skills or playbooks were added; counts stay at 228 skills and 24 playbooks. Checksummed Bootstrap 6 prerelease files were not modified. Risk level: `R0`.

## 2026-12-28 - Daily Batch: Age Assurance Primary-Source Verification and DSA, NIS2, and Data Act Scoping

### Outcome

- Verified the open age-assurance items listed in the [Research Queue](Research%20Queue.md) from primary sources and updated [Age Assurance Evidence](../30-Skills/age-assurance-minor-protection/references/age-assurance-evidence.md):
  - Louisiana: Acts 2026, No. 185 provides that Act 481 of 2025 shall not become effective; the new R.S. 51:1771-1775 take effect 2027-07-01. Recorded developer duties, age categories, the "significant change" definition, and attorney-general enforcement from the Louisiana Legislature text.
  - Ofcom: read the Part 3 guidance on highly effective age assurance (published 24 April 2025), which confirms the four criteria (technically accurate, robust, reliable, fair) and that self-declaration without other methods is not regarded as age assurance. Updated the matching sentence in [Age Assurance and Minor Protection](../30-Skills/age-assurance-minor-protection/SKILL.md).
  - Australia: recorded the social media minimum age obligation (section 63D, from 10 December 2025), eSafety's position on self-declaration, and the 26 March 2026 compilation of the platform rules, including exclusions.
  - Brazil: recorded Lei 15.211/2025 (Digital ECA, in force 17 March 2026) and Decreto 12.880/2026 duties for app stores, operating systems, and in-scope app and web providers.
- Added three draft R0 scoping references under [EU Product Regulation Readiness](../30-Skills/eu-product-regulation-readiness/SKILL.md), closing the DSA, NIS2, and Data Act items listed as remaining in the Research Queue:
  - [Digital Services Act Scoping](../30-Skills/eu-product-regulation-readiness/references/digital-services-act-scoping.md)
  - [NIS2 Directive Scoping](../30-Skills/eu-product-regulation-readiness/references/nis2-scoping.md)
  - [EU Data Act Scoping](../30-Skills/eu-product-regulation-readiness/references/data-act-scoping.md)
- Linked the DSA note from [Content Moderation Evidence](../30-Skills/content-moderation-operations/references/content-moderation-evidence.md).
- No skills or playbooks were added, so counts stay at 228 skills and 24 playbooks. PRs #49 and #50 were checked and are not duplicated.
- Risk classification: R0 (static Markdown reference material only). Not legal advice.

## 2026-12-29 - Daily Batch: Mobile Release Deadlines, Location Permissions, npm Publishing, and Vault Integrity

### Outcome

- Updated [Mobile Release Operations](../30-Skills/mobile-release-operations/SKILL.md) and [Mobile Release Evidence](../30-Skills/mobile-release-operations/references/mobile-release-evidence.md) with Google's 2026-11-19 announcement that global Android developer verification begins in January 2027.
- Added Apple's April 2027 upload requirements (27 SDKs; iOS and iPadOS deployment target iOS 15 or later) to [Mobile Release Operations](../30-Skills/mobile-release-operations/SKILL.md), [App Store Policy Readiness](../30-Skills/app-store-policy-readiness/SKILL.md), and [App Store Policy Evidence](../30-Skills/app-store-policy-readiness/references/app-store-policy-evidence.md).
- Added the draft R0 reference [Location Permissions and Location Data](../30-Skills/mobile-security-privacy/references/location-permissions-and-data.md), including Google Play's minimum-scope location policy mandatory from 2027-01-27.
- Replaced the earlier January 2027 estimate for npm's end of direct publishing with 2FA-bypass tokens by the 2027-02-28 target in [Software Supply Chain Review](../30-Skills/software-supply-chain-review/SKILL.md) and its [evidence](../30-Skills/software-supply-chain-review/references/supply-chain-evidence.md), recording conflicting npm statements about whether affected tokens expire.
- Restored 83 closing backticks that had been written as `»` in five notes from the 2026-12-25 web lifecycle batch, and added the missing Stream Control ADR-005 link to [Projects Map](../50-Projects/Projects%20Map.md).
- No skills or playbooks were added, so counts stay at 228 skills and 24 playbooks. Existing skill statuses are unchanged. Checksummed Bootstrap 6 prerelease files were not modified. PRs #49, #50, and #51 were checked and are not duplicated.
- Risk classification: R0 (static Markdown reference material only). Sources were read on 2026-12-29; no migration or device test was run. Only the specified items were rechecked, so earlier verification dates for other content were preserved.

## 2026-12-30 - Daily Batch: Next.js Turbopack Migration, Google Play 2027 Deadlines, GDPR, and Temporal

### Outcome

- Added the draft R0 reference [Next.js Webpack to Turbopack Migration](../30-Skills/build-package-toolchain/references/nextjs-turbopack-migration.md) under [Build and Package Toolchain](../30-Skills/build-package-toolchain/SKILL.md), and linked it from [Frontend Framework Selection](../30-Skills/frontend-framework-selection/SKILL.md). Next.js announced on 2026-12-16 that Next.js 17 will remove webpack support in early 2027 and extended Next.js 16 LTS support. Projects still using webpack need to migrate or remain temporarily on patched Next.js 16 LTS.
- Added the draft R0 reference [Google Play 2027 Policy and Quality Deadlines](../30-Skills/app-store-policy-readiness/references/google-play-2027-deadlines.md), linked from [App Store Policy Readiness](../30-Skills/app-store-policy-readiness/SKILL.md) and [Mobile Performance and Energy Quality](../30-Skills/mobile-performance-energy-quality/SKILL.md), covering upcoming permission, subscription, memory, DEX optimization, and sign-in restoration requirements not recorded in earlier batches.
- Added the draft R0 reference [EU GDPR Engineering Scoping](../30-Skills/privacy-data-governance/references/eu-gdpr-engineering-scoping.md), closing the GDPR-specific item in the [Research Queue](Research%20Queue.md); national transposition and UK GDPR remain outside its scope. Linked it from [EU Product Regulation Readiness](../30-Skills/eu-product-regulation-readiness/SKILL.md) and [Incident Response](../30-Skills/incident-response/SKILL.md). Not legal advice.
- Added the draft R0 reference [Dates, Time Zones, and JavaScript Temporal](../30-Skills/web-internationalization/references/dates-time-zones-temporal.md) under [Web Internationalization](../30-Skills/web-internationalization/SKILL.md), because Temporal became Baseline Newly available in December 2026.
- No skills or playbooks were added, so counts stay at 228 skills and 24 playbooks. Existing skill statuses are unchanged. Checksummed Bootstrap 6 prerelease files were not modified.
- Risk classification: R0 (static Markdown reference material only). Sources were checked on 2026-12-30; no migration, device test, or runtime test was run. Earlier verification dates for other content were preserved.

## 2026-12-31 - Daily Batch: Maps and Geocoding, Health Data, CSV Import and Export, and MCP Python SDK

### Outcome

- Added the draft R0 reference [Maps and Geocoding Integration](../30-Skills/third-party-service-evaluation/references/maps-and-geocoding.md) under [Third-Party Service Evaluation](../30-Skills/third-party-service-evaluation/SKILL.md), and linked it from [Location Permissions and Location Data](../30-Skills/mobile-security-privacy/references/location-permissions-and-data.md). It covers OpenStreetMap licensing and public tile and geocoding restrictions, Google Maps Platform key restrictions and caching limits, coordinate order, and accessible map alternatives.
- Added the draft R0 reference [Health and Fitness Data](../30-Skills/mobile-security-privacy/references/health-and-fitness-data.md), linked from [Mobile Security and Privacy](../30-Skills/mobile-security-privacy/SKILL.md) and [App Store Policy Readiness](../30-Skills/app-store-policy-readiness/SKILL.md), covering Apple HealthKit, Android Health Connect, store restrictions, synchronization, and HIPAA scoping.
- Added the draft R0 reference [CSV and Spreadsheet Import and Export](../30-Skills/file-media-ingestion/references/csv-spreadsheet-import-export.md), linked from [File and Media Ingestion](../30-Skills/file-media-ingestion/SKILL.md), [User Data Export Design](../30-Skills/user-data-export-design/SKILL.md), and [Data Migration Design](../30-Skills/data-migration-design/SKILL.md), covering staged bulk imports and spreadsheet-safe exports.
- Replaced the unverified Python SDK rename note in [MCP Server Build and Connect](../30-Skills/mcp-server-build-and-connect/SKILL.md) with verified official documentation: version 2 renamed `FastMCP` to `MCPServer`, while FastMCP remains a separate project.
- Updated the [Research Queue](Research%20Queue.md). No skills or playbooks were added; counts stay at 228 skills and 24 playbooks. Existing statuses and earlier verification dates are unchanged. Checksummed Bootstrap 6 prerelease files were not modified. Open PR #53 and merged PRs #46–#52 were checked and are not duplicated.
- Risk classification: R0 (static Markdown reference material only). Sources were read on 2026-12-31. No dependency installation, application migration, or device test was run.

## 2026-12-31 - Next Safe Image Optimization 0.0.5 Security Review

### Outcome

- Added the draft [Next Safe Image Optimization 0.0.5 Security Review](../20-Catalog/Reviews/Next%20Safe%20Image%20Optimization%200.0.5%20Security%20Review.md) for Streamcontrol [PR #20](https://github.com/chadluman/Streamcontrol/pull/20).
- Linked the review from the [Catalog Map](../20-Catalog/Catalog%20Map.md) and [ADR-001](../50-Projects/stream-control/ADR-001-monorepo-and-web-stack.md).
- Decision recorded as `approved-with-conditions` for exact version `0.0.5` of the wrapper and 11 optional platform packages. This note does not approve merging PR #20.

### Verification

- Confirmed `next@16.5.2` requires `@next/safe-image-optimization@0.0.5` and `next@16.4.3` does not; confirmed Stream Control `apps/web/next.config.ts` does not set `experimental.imgOptSafeMode`.
- Downloaded all 12 registry tarballs, matched integrity hashes to the registry and the Streamcontrol lockfile, inventoried native and WASM artifacts, confirmed no install lifecycle scripts, and checked OSV and GHSA on 2026-12-31.

## 2026-12-31 - Clerk Mosaic 0.24.0 and Floating UI Security Review

### Outcome

- Added the draft [Clerk Mosaic 0.24.0 and Floating UI Security Review](../20-Catalog/Reviews/Clerk%20Mosaic%200.24.0%20and%20Floating%20UI%20Security%20Review.md) for Streamcontrol [PR #22](https://github.com/chadluman/Streamcontrol/pull/22).
- Linked the review from the [Catalog Map](../20-Catalog/Catalog%20Map.md), [ADR-001](../50-Projects/stream-control/ADR-001-monorepo-and-web-stack.md), and [ADR-002](../50-Projects/stream-control/ADR-002-identity-and-auth.md).
- Decision recorded as `approved-with-conditions` for the seven exact versions `@clerk/mosaic@0.24.0`, `@floating-ui/core@1.8.1`, `@floating-ui/dom@1.8.1`, `@floating-ui/react@0.27.20`, `@floating-ui/react-dom@2.1.10`, `@floating-ui/utils@0.2.13`, and `tabbable@6.5.3`. This note does not approve merging PR #22.

### Verification

- Confirmed the Streamcontrol PR #22 lockfile adds those seven required transitive packages through `@clerk/nextjs@7.9.26` and `@clerk/react@6.22.4`.
- Downloaded all seven registry tarballs, matched integrity hashes to the registry and the Streamcontrol lockfile, inventoried package contents, confirmed no `preinstall`/`install`/`postinstall` scripts, and checked OSV and GHSA on 2026-12-31.

## 2027-01-01 - Daily Batch: Committed Secrets, YouTube and Kick Adapters, and Desktop Code Signing

### Outcome

- Added the draft R0 reference [Committed Secret Prevention and Response](../30-Skills/secrets-config-management/references/committed-secret-prevention-and-response.md), linked from [Secrets and Configuration Management](../30-Skills/secrets-config-management/SKILL.md), [Incident Response](../30-Skills/incident-response/SKILL.md), and [AI-Assisted Development Workflow](../30-Skills/ai-assisted-development-workflow/SKILL.md). It addresses the gap exposed by the Stream Control credential committed to Git history, without recording any credential value.
- Added the draft R0 reference [YouTube and Kick Live Event Adapters](../30-Skills/streaming-platform-adapter-design/references/youtube-and-kick-live-events.md) under [Streaming Platform Adapter Design](../30-Skills/streaming-platform-adapter-design/SKILL.md). Verified official documentation and corrected earlier catalog and skill statements that described YouTube chat only as polling; Google also provides server streaming. Updated [Web Lifecycle Services](../20-Catalog/Web%20Lifecycle%20Services.md), [Twitch EventSub Integration](../40-Playbooks/Twitch%20EventSub%20Integration.md), and [Creator Monetization Reconciliation Design](../30-Skills/creator-monetization-reconciliation-design/SKILL.md).
- Added the draft R0 reference [Desktop Code Signing for macOS and Windows](../30-Skills/desktop-app-distribution-design/references/desktop-code-signing-macos-windows.md), linked from [Desktop App Distribution Design](../30-Skills/desktop-app-distribution-design/SKILL.md) and [Desktop Web Shell Design](../30-Skills/desktop-web-shell-design/SKILL.md), to support planning signed desktop releases. It records discrepancies between Electron and Microsoft documentation about Windows signing.
- Added the previously unlisted Stream Control ADR-006 and ADR-007 to the [Projects Map](../50-Projects/Projects%20Map.md), and updated the [Research Queue](Research%20Queue.md).
- No skills or playbooks were added; counts stay at 228 skills and 24 playbooks. Existing statuses and earlier verification dates are unchanged. Checksummed Bootstrap 6 prerelease files were not modified. Open PR #59 and merged PRs #48–#57 were checked and are not duplicated.
- Risk classification: R0 (static Markdown reference material only). Sources were read on 2027-01-01. No credential change, dependency installation, platform integration, or signed build was performed.
