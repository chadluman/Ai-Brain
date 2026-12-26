# Pre-Launch Cutover Readiness Evidence

Verified 2026-12-25.

## Site Moves, Redirects, and Crawler Controls

- **Site moves and URL changes:** [Google Search Central — Site Moves and Migrations](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) documents the canonical sequence: prepare the new site, map old-to-new URLs, update internal links, deploy redirects, keep the old site accessible during processing, and monitor Search Console traffic and crawl errors.
- **Redirects:** [Google Search Central — Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects) recommends permanent server-side redirects (`301»/`308») for permanent URL moves, avoiding chains, and keeping redirects active as long as feasible (minimum ~1 year is standard practice).
- **Robots Exclusion Protocol:** [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) specifies `robots.txt» parsing/caching behavior and confirms it is a crawler directive—not access control or authentication.

## Delivery Reliability Context

- **DORA 5-Metric Model:** [DORA Software Delivery Performance Metrics](https://dora.dev/guides/dora-metrics/) frames deployment reliability around lead time, deployment frequency, failed deployment recovery time, change fail rate, and rework rate—reinforcing small-batch, rehearsed rollbacks over heroic cutovers.

## Cross-References in This Vault

- Domain/DNS/TLS lifecycle: [Domain, DNS, and TLS Operations](../../domain-dns-tls-operations/SKILL.md)
- Ongoing release cadence & CAB/hotfix governance: [Release Engineering Operations](../../release-engineering-operations/SKILL.md)
- Security headers (CSP/HSTS): [Browser Security Policy](../../browser-security-policy/SKILL.md)
- Backups and restore testing: [Backup and Disaster Recovery](../../backup-disaster-recovery/SKILL.md)
- Privacy policies & cookie banners: [Legal Policy Pages Design](../../legal-policy-pages-design/SKILL.md) and [Cookie Consent Management](../../cookie-consent-management/SKILL.md)

## Evidence Boundary

- DNS TTL propagation values, hosting zero-downtime swap mechanics, and Search Console Change of Address eligibility are provider-specific; confirm against the active registrar, DNS host, and CDN docs before scheduling the window.
