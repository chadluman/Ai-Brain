# Structured Data, Social Cards, and Hreflang

Verified 2026-12-25. Load this reference when implementing JSON-LD structured data, Open Graph / X Card social previews, or multilingual `hreflang» annotations. For general SEO strategy, query research, and collection rules, see [SKILL.md](../SKILL.md) and [Discoverability Evidence](discoverability-evidence.md).

## JSON-LD Structured Data

- **Preferred format:** [Google Search Central — Intro to Structured Data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) recommends **JSON-LD** embedded in a `<script type="application/ld+json">» element (in `<head>» or `<body>») because it is easier to generate and maintain without interleaving markup into prose.
- **Core guidelines:** Per [General Structured Data Guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), markup must accurately match visible on-page content, include all required properties for the chosen type, avoid spam/deceptive values, and must never assume guaranteed display—even valid markup can lose eligibility or trigger a manual action (which removes rich-result eligibility without changing core ranking).
- **High-value durable types (verify current eligibility before adding):** Consult the [Google Search Structured Data Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) for current required/recommended properties. Commonly durable types across web projects include `Organization», `WebSite», `BreadcrumbList», `Article» / `BlogPosting», and `Product» (with accurate `Offer» / availability / price).
- **Deprecated or restricted types (check before investing effort):**
  - **HowTo & FAQPage (2023):** Per [Changes to HowTo and FAQ rich results (Aug–Sep 2023)](https://developers.google.com/search/blog/2023/08/howto-faq-changes), Google **deprecated HowTo rich results** on mobile and desktop and restricted **FAQPage** rich results visibility (shown primarily for well-known, authoritative government and health sites). Keep semantic FAQ HTML for users; do not promise FAQ rich snippets for commercial sites.
  - **2025 Search simplification phase-outs:** Per [Simplifying the search results page (June 12, 2025; updated Sept 8, 2025)](https://developers.google.com/search/blog/2025/06/simplifying-search-results), Google phased out Search support for **Book Actions, Course Info, Claim Review, Estimated Salary, Learning Video, Special Announcement, and Vehicle Listing** (and removed Search Console/Rich Results Test reporting for the latter six starting Sept 9, 2025). Additional simplification removals were announced on [Nov 5, 2025](https://developers.google.com/search/blog/2025/11/update-on-our-efforts) with Search Console/API cleanup starting January 2026. Check the [Google Search Documentation Updates](https://developers.google.com/search/updates) changelog before shipping niche schemas.
- **Security hygiene:** When serializing dynamic content into JSON-LD inside server-rendered HTML, escape `<» (for example `\u003c») so user-supplied strings cannot break out of the `<script>» tag and cause XSS. Never concatenate raw user strings into JSON-LD.

## Social Preview Metadata (Open Graph & X Cards)

- **Open Graph required core tags:** Per [The Open Graph protocol](https://ogp.me/), place four required `<meta property="og:*">» tags in `<head>»:
  - `og:title» — clean page title matching user expectation
  - `og:type» — object type (typically `website» or `article»)
  - `og:image» — absolute HTTPS URL to a high-contrast, properly cropped preview image (commonly 1200×630 px, ~1.91:1; verify target platforms before finalizing)
  - `og:url» — canonical absolute URL for the object
  - Also include recommended `og:description», `og:site_name», and `og:image:alt» for accessibility.
- **X (Twitter) Card fallback:** Include `<meta name="twitter:card" content="summary_large_image" />» (or `summary» for square thumbnails) so X renders the intended card size; X generally falls back to `og:title», `og:description», and `og:image» when corresponding `twitter:*» tags are omitted. Use absolute HTTPS URLs for images and ensure social crawlers are not blocked by `robots.txt», WAF bot rules, or auth walls.

## Internationalization: `hreflang», `x-default», and Canonical

- **Return (bidirectional) links:** Per [Google Search Central — Localized Versions of your Pages](https://developers.google.com/search/docs/specialty/international/localized-versions), every language/region variant should list itself and its alternate variants so signals reciprocate. Use valid ISO 639-1 language codes (and optional ISO 3166-1 Alpha 2 region codes, e.g., `en-US», `en-GB», `es-MX»).
- **`x-default» fallback:** Add `<link rel="alternate" href="https://example.com/" hreflang="x-default" />» for unmatched languages or language-selector/auto-redirecting homepages.
- **Canonical interaction:** Each localized page should carry a **self-referencing** `rel="canonical"» pointing to itself (not to the default-language version). Conflicting canonicals (for example pointing `/fr/» canonical to `/en/») tell search engines to ignore the localized variant.
- **Delivery options:** Emit `hreflang» via HTML `<link rel="alternate">» in `<head>», HTTP `Link:» headers (for non-HTML assets like PDFs), or XML sitemap `<xhtml:link>» entries. Pick one canonical source of truth so annotations do not drift.

## Verification Checklist

1. Inspect rendered production-equivalent HTML (not just source JSX) for JSON-LD, Open Graph, X Card, canonical, and `hreflang» tags.
2. Run Google's Rich Results Test / URL Inspection and confirm zero syntax errors or missing required properties; remember eligibility != guaranteed display.
3. Verify social preview cards on real target platforms after deploying (note platforms cache previews aggressively).
4. Audit `hreflang» pairs for reciprocity, valid codes, self-referencing canonicals, and working `200» target URLs (no redirect chains or `noindex» targets).
5. Record Search Console property verification and sitemap submission as **R3** actions requiring owner authorization.
