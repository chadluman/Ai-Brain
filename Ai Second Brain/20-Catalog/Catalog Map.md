---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-11-02
review_by: 2027-02-02
tags: [map, catalog]
---

# Catalog Map

Start here when you need a dated, comparable shortlist or a review of what the vault already covers, rather than a how-to skill. Skills live in `30-Skills/`; playbooks live in `40-Playbooks/`; this map covers only `20-Catalog/`.

## Shortlists

| Note | What it covers |
|---|---|
| [Backend and Database Services](Backend%20and%20Database%20Services.md) | Backend and database service shapes, with a qualified shortlist |
| [Auth Payments Hosting Services](Auth%20Payments%20Hosting%20Services.md) | Auth, payments, and hosting service shapes, with a qualified shortlist |
| [Web Lifecycle Services](Web%20Lifecycle%20Services.md) | Concrete services, libraries, extensions, and plug-ins across the full website lifecycle, with integration, capabilities, limitations, and evidence-graded cost shapes |
| [SOC 2 Readiness Services](SOC%202%20Readiness%20Services.md) | Compliance automation platforms and subservice vendor shared-responsibility boundaries for SOC 2 readiness, with evidence-graded cost shapes and caveats |

## Boundaries and References

| Note | What it covers |
|---|---|
| [Bootstrap 6 Prerelease Skill Boundary](Bootstrap%206%20Prerelease%20Skill%20Boundary.md) | What the Bootstrap 6 prerelease skills do and do not cover |
| [Design Reference Catalog](Design/Design%20Reference%20Catalog.md) | Design reference resources |

## Reviews

| Note | What it covers |
|---|---|
| [Account and Administration Interface Skills Review](Reviews/Account%20and%20Administration%20Interface%20Skills%20Review.md) | Review of account and administration interface skills |
| [Bootstrap Skills Review](Reviews/Bootstrap%20Skills%20Review.md) | Review of Bootstrap skills |
| [COITB Certified GPT Professional Teaching Skill Review](Reviews/COITB%20Certified%20GPT%20Professional%20Teaching%20Skill%20Review.md) | Review of a teaching skill |
| [Design Reference Resources Review](Reviews/Design%20Reference%20Resources%20Review.md) | Review of design reference resources |
| [Obsidian Vault Practices Skill Review](Reviews/Obsidian%20Vault%20Practices%20Skill%20Review.md) | Review of Obsidian vault practices skills |
| [Second Brain Context Access Skill Review](Reviews/Second%20Brain%20Context%20Access%20Skill%20Review.md) | Review of second-brain context access skills |
| [Senior Web Development Teaching Skills Review](Reviews/Senior%20Web%20Development%20Teaching%20Skills%20Review.md) | Review of senior web development teaching skills |
| [Electric SQL PGlite 0.6.3 Security Review](Reviews/Electric%20SQL%20PGlite%200.6.3%20Security%20Review.md) | Exact-version review of the Stream Control test-only PGlite devDependency |
| [Next Safe Image Optimization 0.0.5 Security Review](Reviews/Next%20Safe%20Image%20Optimization%200.0.5%20Security%20Review.md) | Exact-version review of the Stream Control transitive Next.js image-optimization packages |
| [Clerk Mosaic 0.24.0 and Floating UI Security Review](Reviews/Clerk%20Mosaic%200.24.0%20and%20Floating%20UI%20Security%20Review.md) | Exact-version review of the Stream Control transitive Clerk Mosaic and Floating UI packages |

## Sources

| Note | What it covers |
|---|---|
| [Source Registry](Sources/Source%20Registry.md) | The vault's source registry, with authority, boundary, and verification dates |

## How to Use This Map

- Use a shortlist to narrow a decision to two or three shapes, then re-run the matching skill before writing an ADR.
- No catalog note approves a provider or a dependency. Recheck pricing, quotas, regions, and security features from the vendor's own pages before an ADR is accepted.
- When a new shortlist is added, add its row to the Shortlists table above; when a shortlist is retired, remove its row here rather than leaving a dead link.
