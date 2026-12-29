---
name: web-accessibility-review
description: "Use when planning or reviewing web accessibility and screen reader access against WCAG 2.2/ARIA: semantic HTML, ARIA rules, focus/roving tabindex, live regions, VoiceOver/NVDA/JAWS testing, and release evidence."
---

# Web Accessibility Review

## Outcome

Produce an evidence-backed accessibility plan or review that connects user impact and observable behavior to versioned W3C requirements, then defines fixes and verification.

Read [standards and evidence](references/standards-and-evidence.md) when establishing the conformance target, reviewing custom widgets, or citing requirements. Use [screen reader testing checklist](references/screen-reader-testing-checklist.md) when verifying VoiceOver, NVDA, JAWS, or TalkBack journeys.

## Establish Scope

- Identify target users, jurisdictions, product surfaces, critical journeys, supported browsers/devices, input methods, and assistive-technology expectations.
- Record the requested conformance target. If none is supplied, use WCAG 2.2 Level A and AA as a planning baseline and label that choice as an assumption, not legal advice.
- Record whether the European Accessibility Act applies to the product's markets. It has applied to covered products and consumer services since 28 June 2025, including e-commerce services offered to consumers. Treat that as a scoping input for which journeys and obligations to check, not as legal advice; use [European Accessibility Act Scoping](references/european-accessibility-act-scoping.md) for scope, exemptions, and the EN 301 549 standard status.
- For a US state or local government, or a vendor building its web content or mobile apps, record the ADA Title II rule: WCAG 2.1 Level AA, with compliance dates moved by a 2026 interim final rule to 2027-04-26 (population 50,000 or more) and 2028-04-26 (smaller entities and special districts). A lawsuit reported by a secondary source (not yet verified from the court docket) seeks to restore the original 2026 and 2027 dates, so recheck before relying on them. The duty to be accessible applies before those dates. See [standards and evidence](references/standards-and-evidence.md). Not legal advice.
- Inventory pages, components, content types, states, errors, dialogs, asynchronous updates, authentication, checkout, and other high-impact flows.

## Review Priorities

1. Use semantic HTML and built-in control behavior before adding ARIA or custom interaction.
2. Verify keyboard access, logical order, visible and unobscured focus, escape/close behavior, and absence of keyboard traps.
3. Verify names, roles, values, states, relationships, headings, landmarks, page titles, language, and status/error announcements.
4. Verify text alternatives (pair with [accessible-performant-images](../accessible-performant-images/SKILL.md)), captions/transcripts where required, form instructions, labels, validation, recovery, and authentication usability.
5. Verify contrast, non-color cues, zoom, reflow, text spacing, orientation, target size, motion, flashing, time limits, and reduced-motion behavior as applicable.
6. Exercise every critical journey and important component state, not only the initial page render.

Automated checks are useful for repeatable detectable rules but are not sufficient. Combine them with keyboard review, visual inspection at relevant zoom/reflow settings, assistive-technology testing appropriate to the support matrix, and task-based human evaluation when risk warrants it.

## Screen Reader, ARIA & Focus Rules

- **First Rule of ARIA:** Use native HTML elements (`<button>`, `<a href>`, `<dialog>`, `<nav>`, `<main>`, `<details>`, `<input>`) before adding ARIA roles or custom keyboard handlers—native controls provide built-in semantics, focusability, and screen-reader announcements.
- **Focus management & roving tabindex:** Trap focus safely inside modal dialogs (`<dialog>` / `aria-modal="true"`) and return focus to the invoking trigger on close; use **roving `tabindex`** (`0` on the active item, `-1` on siblings, arrow-key navigation) for composite widgets like menus, tablists, toolbars, and radio groups; on SPA route transitions, update `document.title` and move focus to the new view's `<h1>` or `<main tabindex="-1">` (or announce the route change).
- **Live regions:** Render the live-region container in the DOM *before* injecting text updates. Use `aria-live="polite"` or `role="status"` for non-blocking toasts, save confirmations, and async search counts; reserve `aria-live="assertive"` or `role="alert"` strictly for urgent blocking errors or session-expiry warnings.
- **Skip links:** Provide a "Skip to main content" link as the first focusable element on the page, visually revealed on keyboard focus and targeting `<main id="main-content" tabindex="-1">`.
- Run the screen-reader smoke test in [screen reader testing checklist](references/screen-reader-testing-checklist.md) on critical flows before release.

## Automated Tools and Their Limits

Treat automated-check coverage as partial, not as a conformance verdict. Published measurements differ by method: GOV.UK's 2017 test of 10 free tools on a page with 143 known barriers found the best tool caught 37-41% and 29% were missed by every tool; Deque's coverage report found axe-core rules detected 57.38% of issues by count in first-time audits, while finding automated issues for only 16 of the 50 WCAG 2.1 AA criteria. Either way, a clean automated run is not evidence that a journey is accessible. Manual keyboard, zoom and reflow, assistive-technology, and task-based testing remain required.

The WebAIM Million 2026 (February 2026 scan of the top 1,000,000 home pages with WAVE) found automatically detected WCAG 2 failures on 95.9% of home pages, up from 94.8% in 2025, an average of 56.1 errors per page (up 10.1%), and low-contrast text on 83.9% of pages. Pages with ARIA averaged 59.1 errors against 42 without. Use these as context for why reviews must cover contrast, labels, and custom ARIA widgets, and check the current report before quoting figures.

## Findings

For each issue, record:

- Affected journey, component, state, browser/device, and evidence
- User impact and affected interaction mode
- Exact WCAG 2.2 success criterion when applicable
- Severity based on impact, reach, frequency, and whether the journey is blocked
- Root cause and smallest durable fix
- Regression test and manual verification steps
- Owner and release disposition

Do not recommend ARIA solely to satisfy a checker. For custom widgets, compare behavior with the APG while remembering that APG is informative and its examples require project-specific testing.

## Completion

Report tested scope, tools and versions, manual methods, passed and failed criteria, untested areas, limitations, and residual risk. Never state that a product is accessible or legally compliant when only a partial review was performed.
