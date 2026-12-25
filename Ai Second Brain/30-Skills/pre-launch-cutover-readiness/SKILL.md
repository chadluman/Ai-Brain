---
name: pre-launch-cutover-readiness
description: "Use when launching or relaunching a public website to coordinate the final go-live cutover: DNS TTL, 301 redirects, noindex flip, live keys, legal/consent checks, rollback drill, and smoke tests."
---

# Pre-Launch Cutover Readiness

## Outcome

Execute a predictable, reversible website launch or relaunch cutover with zero silent indexing blocks, broken legacy URLs, leftover test-mode credentials, unverified backups, or missing monitoring alerts.

This skill is the unified go-live checklist across specialized vault skills—it links rather than duplicates their rules: [Domain, DNS, and TLS Operations](../domain-dns-tls-operations/SKILL.md), [Release Engineering Operations](../release-engineering-operations/SKILL.md), [Web Discoverability and SEO](../web-discoverability-seo/SKILL.md), [Browser Security Policy](../browser-security-policy/SKILL.md), [Legal Policy Pages Design](../legal-policy-pages-design/SKILL.md), [Cookie Consent Management](../cookie-consent-management/SKILL.md), [Backup and Disaster Recovery](../backup-disaster-recovery/SKILL.md), and [Observability and SLO Design](../observability-slo-design/SKILL.md). Read [Pre-Launch Cutover Evidence](references/pre-launch-cutover-evidence.md) for primary-source migration guidance.

## Required Inputs

- Launch type: greenfield launch vs. relaunch/redesign vs. domain/URL migration
- Target cutover window, timezone, named go/no-go decision owner, rollback owner, and communication channel
- Canonical production hostname(s), legacy hostnames/URLs, hosting/CDN provider, DNS provider, and SSL/TLS strategy
- External integrations switching from sandbox to live (payments, email, SMS, OAuth callbacks, webhooks, analytics, search consoles)
- Evidence from prior quality gates: CI/type/lint/test green, accessibility review, security review, and performance baseline

## Phased Cutover Workflow

### T-7 to T-2 Days (Preparation)
1. **Inventory and map every legacy URL (relaunch/migration):** Export current indexed, linked, and top-traffic URLs from Search Console, analytics, and server logs. Build a 1:1 `301»/`308» redirect map to the closest equivalent new URL—never blanket-redirect unrelated pages to the homepage—and test for zero redirect chains or loops.
2. **Lower DNS TTL safely:** Reduce TTL on affected `A»/`AAAA»/`CNAME» records (for example to 300 seconds) well ahead of the window (at least 1–2× the previous TTL) so cutover and rollback propagate quickly.
3. **Freeze non-critical changes and stage backups:** Take a verified pre-cutover snapshot of database and object storage, confirm restore steps, and record the exact rollback target (previous deployment SHA/image + DNS record values + DB migration reversibility).
4. **Dry-run in production-equivalent staging:** Validate critical user journeys (signup, login, checkout, forms, 404 page), mobile layout, keyboard/screen-reader paths, security headers (HSTS/CSP), and webhook endpoints under HTTPS.

### T-24 Hours (Go / No-Go Gate)
5. **Verify environment and live-mode separation:** Confirm production environment variables contain live keys—never test/sandbox payment, email, or OAuth credentials—and confirm no secrets exist in client bundles or public repos ([Secrets and Config Management](../secrets-config-management/SKILL.md)). Update OAuth redirect URIs, CORS allowlists, and webhook signing secrets for the production domain.
6. **Check indexing, metadata, and sharing controls:** Confirm staging protections (`X-Robots-Tag: noindex», `<meta name="robots" content="noindex">», Basic Auth, `Disallow: /») are queued to flip to production rules at cutover, while keeping admin/private/API paths protected by real auth (not `robots.txt»). Confirm `sitemap.xml», self-referencing canonicals, Open Graph/X Card tags, favicons, and web manifest point to the canonical production origin.
7. **Verify legal, privacy, and consent readiness:** Confirm live `/privacy», `/terms», contact/support routes, and cookie banner work in a clean browser profile (prior opt-in blocking, Reject All parity, GPC handling). Confirm auto-renewal/pricing disclosures match live billing.
8. **Arm observability and uptime alerts:** Confirm error tracking, RUM/Web Vitals, structured logs, synthetic uptime monitors, TLS expiry alerts, and on-call routing are active before traffic arrives.
9. **Conduct formal Go / No-Go sign-off:** Record explicit R3 approval from the owner before flipping DNS, cutting over traffic, switching payment modes, or running irreversible DB migrations.

### Cutover Window (Execution)
10. **Execute in documented order:** Run backward-compatible DB migrations first -> deploy production app -> verify origin health directly -> switch DNS/CDN routing -> keep old origin serving valid responses/redirects until propagation completes -> verify `sitemap.xml» and `robots.txt» on the live domain.
11. **Verify TLS and canonical redirects:** Confirm valid certificate chain, `http://» -> `https://» single-hop redirect, `www» <-> apex canonical single-hop redirect, and clean `404» status (not soft-404 `200») for nonexistent routes.

### T+1 Hour (Post-Cutover Smoke Tests)
12. **Run real-path smoke tests in a clean session:** Load homepage, key landing pages, `/privacy», `/terms», `robots.txt», and `sitemap.xml»; submit one safe test form/email flow; check a social-card preview; inspect live console/network errors and server 4xx/5xx rates; verify a small real or controlled canary transaction only if explicitly authorized (R3).
13. **Trigger rollback criteria immediately if breached:** Define stop thresholds before cutover (for example sustained 5xx spike, broken login/checkout, redirect loop, leaked staging/secret data, or failing TLS). Revert DNS/app deployment to the recorded target and communicate status transparently.

### T+24 Hours to T+7 Days (Stabilization)
14. **Monitor search, logs, and conversions:** Submit the updated `sitemap.xml» in Search Console / Bing Webmaster Tools (use Change of Address only for domain moves), monitor crawl errors, 404 spikes, Core Web Vitals, payment/email delivery logs, and conversion funnels daily for week 1.
15. **Restore DNS TTL and retire staging assets:** After stability is confirmed, raise DNS TTL back to its steady-state value, remove temporary cutover flags, keep legacy `301» redirects in place for at least 1 year (Google recommends keeping redirects as long as feasible), and archive cutover evidence in the project folder.

## Guardrails

- **Every production cutover is R3:** DNS changes, live-mode payment/email flips, production deployments, public announcements, and search-console submissions require explicit owner authorization immediately before execution plus a verified rollback plan.
- **Never test payments blindly:** Use provider test modes before cutover; execute live canary charges/refunds only with explicit authorization and clean audit records.
- **Never rely on `robots.txt» for security:** Private admin panels, staging previews, and sensitive endpoints must require authentication.

## Completion

Deliver the signed Go/No-Go checklist, 301 redirect map with test results, rollback target record (previous SHA, DNS values, snapshot ID), live env-var checklist (names only—never values), clean-session smoke-test evidence (HTTP status, headers, TLS, console, legal/consent, forms, OG tags), Search Console submission status, and post-launch monitoring schedule.
