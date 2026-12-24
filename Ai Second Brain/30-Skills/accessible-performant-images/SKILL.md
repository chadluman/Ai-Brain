---
name: accessible-performant-images
description: "Use when adding, reviewing, or optimizing web images: W3C WAI alt text decision tree, decorative vs functional/complex images, SVG/icon accessibility, srcset/picture AVIF/WebP delivery, and LCP/CLS Core Web Vitals."
---

# Accessible and Performant Web Images

## Outcome

Deliver web images that provide accurate text alternatives for assistive technologies, avoid layout shift (CLS), load the Largest Contentful Paint (LCP) hero image quickly, and serve appropriately sized modern formats without unnecessary bytes.

Read [accessible performant images evidence](references/accessible-performant-images-evidence.md) before authoring `alt` conventions, responsive markup, or image delivery pipelines. Pair with [web-accessibility-review](../web-accessibility-review/SKILL.md), [web-performance-plan](../web-performance-plan/SKILL.md), and [file-media-ingestion](../file-media-ingestion/SKILL.md) (for user-uploaded images).

## Inputs

Identify each image's role (hero/LCP, editorial/informative, decorative, functional link/button, complex chart/diagram, icon/SVG, user upload), target viewports and DPRs, art-direction breakpoints, CMS/CDN image transform capabilities, and Core Web Vitals budgets.

## Accessibility Workflow (`alt` Text & SVGs)

Follow the **W3C WAI `alt` Decision Tree** for every image:

1. **Informative images:** Write concise, purpose-driven `alt` text conveying the same information as the image in context. Omit redundant prefixes like "Image of" or "Photo of."
2. **Decorative images:** Use an empty attribute (`alt=""`) or CSS background images so screen readers skip them cleanly. **Never omit the `alt` attribute entirely** on `<img>`, or screen readers may announce the filename or URL.
3. **Functional images (inside `<a>` or `<button>`):** Describe the **action or destination** (e.g., `alt="Home"` or `alt="Search"`), not the visual appearance ("blue magnifying glass"). If visible adjacent text already names the action/destination, set `alt=""` on the image to prevent duplicate announcements.
4. **Complex images (charts, diagrams, infographics):** Provide a brief `alt` identifying the graphic plus a complete structured text alternative nearby (HTML data table, expandable summary, or linked long description).
5. **Images of text:** Avoid them where real styled text works. When unavoidable (e.g., logos), put the exact text in `alt`.
6. **Inline `<svg>` & icon buttons:**
   - Decorative SVGs or icons paired with visible text: add `aria-hidden="true"` and `focusable="false"`.
   - Icon-only buttons/links: name the interactive `<button>` or `<a>` via `aria-label` or visually hidden text (`.sr-only`) and mark the inner `<svg aria-hidden="true">`.
   - Standalone informative SVGs: add `role="img"` and `aria-labelledby` pointing to an inline `<title>` (or `aria-label`).

## Responsive Delivery & Core Web Vitals Workflow

1. **Prevent layout shift (CLS):** Always set explicit intrinsic `width` and `height` attributes on `<img>` (or reserve space with CSS `aspect-ratio`) so the browser reserves the exact box before download.
2. **Optimize the LCP hero image:**
   - Keep the LCP image discoverable in the initial HTML (`<img src="...">`, not hidden behind client-only JS or late CSS `background-image`).
   - Load it eagerly (**never** `loading="lazy"` on above-the-fold/LCP images) and add `fetchpriority="high"`.
3. **Defer below-the-fold images:** Use `loading="lazy"` and `decoding="async"` on off-screen images to save bandwidth and main-thread work.
4. **Responsive sizing (`srcset` + `sizes`):** Serve width descriptors (`480w`, `800w`, `1200w`, `1600w`) with an accurate `sizes` attribute so mobile devices do not download desktop-sized assets.
5. **Art direction & modern formats (`<picture>`):** Use `<picture>` with `<source type="image/avif">` and `<source type="image/webp">` (plus a fallback `<img>` in JPEG/PNG), or use `media` queries on `<source>` when cropping/aspect ratio changes across breakpoints.
6. **CDN & upload hygiene:** Prefer automated CDN resizing, format negotiation, and EXIF metadata stripping (especially GPS/location data on user uploads—see [file-media-ingestion](../file-media-ingestion/SKILL.md)).

## Safety Boundaries

- Never trust user-uploaded SVGs as raw inline HTML without strict sanitization (SVGs can execute embedded JavaScript); serve untrusted uploads from an isolated domain or rasterize them.
- Never apply `loading="lazy"` to the LCP image or strip `alt` attributes during CMS/build optimization.
- Do not add third-party image CDN proxies without reviewing data residency, caching headers, and pricing limits.

## Completion

Deliver the image role & `alt` policy, SVG/icon accessibility pattern, responsive `srcset`/`sizes`/`<picture>` template, LCP & CLS verification results (DevTools / Lighthouse / screen-reader spot check), evidence dates, and known risks.
