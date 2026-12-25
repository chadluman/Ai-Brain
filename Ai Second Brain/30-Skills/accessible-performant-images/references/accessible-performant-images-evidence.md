---
status: draft
owner: vault-owner
created: 2026-12-24
last_verified: 2026-12-24
review_by: 2027-03-24
risk: R0
tags: [skill, reference, images, accessibility, performance, evidence]
sources:
  - https://www.w3.org/WAI/tutorials/images/decision-tree/
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images
  - https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img
  - https://web.dev/articles/fetch-priority
  - https://web.dev/articles/optimize-lcp
  - https://web.dev/articles/optimize-cls
---

# Accessible and Performant Web Images — Evidence

Verified 2026-12-24.

## Verified Primary Sources

- **W3C WAI Images Tutorial — `alt` Decision Tree:** [An `alt` Decision Tree](https://www.w3.org/WAI/tutorials/images/decision-tree/)
  - Normative-aligned guidance separating informative, decorative (`alt=""`), functional (action/destination), images of text, and complex images (short `alt` + detailed description).
- **MDN Web Docs — Responsive Images & `<img>`:**
  - [Using responsive images in HTML](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images) documents `srcset` width/density descriptors, `sizes`, and `<picture>` for art direction and modern format fallbacks (AVIF, WebP).
  - [`<img>` HTML image embed element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img) documents `alt`, `width`/`height`, `loading="lazy"`, `decoding="async"`, and `fetchpriority`.
- **web.dev — Core Web Vitals (LCP, CLS, Fetch Priority):**
  - [Optimize resource loading with the Fetch Priority API](https://web.dev/articles/fetch-priority) documents `fetchpriority="high"` on LCP hero images and browser support across Chromium, Firefox, and Safari.
  - [Optimize Largest Contentful Paint](https://web.dev/articles/optimize-lcp) explains keeping LCP images discoverable in initial HTML and avoiding `loading="lazy"` on above-the-fold LCP images.
  - [Optimize Cumulative Layout Shift](https://web.dev/articles/optimize-cls) recommends explicit `width` and `height` attributes or CSS `aspect-ratio` on images to reserve layout space before load.

## Review Questions

- Does every `<img>` have an intentional `alt` attribute (purpose-driven text for informative/functional, `alt=""` for decorative, never omitted)?
- Do icon-only buttons name the button itself while hiding decorative `<svg aria-hidden="true">` elements?
- Does the LCP hero image avoid `loading="lazy"`, include `fetchpriority="high"`, and have explicit dimensions so CLS remains near zero?
- Are responsive `srcset`/`sizes` and AVIF/WebP delivery active so mobile viewports do not download oversized assets?
