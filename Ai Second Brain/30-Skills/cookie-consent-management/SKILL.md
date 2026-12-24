---
name: cookie-consent-management
description: "Use when designing, implementing, or auditing web cookie banners and consent preference centers: prior opt-in blocking, Reject All parity, Google Consent Mode v2, Global Privacy Control (GPC), and consent logging."
---

# Cookie Consent Management

## Outcome

Produce a compliant, accessible, verifiable cookie banner and preference-center design that blocks non-essential storage and tracking until affirmative consent, honors browser opt-out signals automatically, avoids dark patterns, and logs consent state without over-collecting PII.

**Not legal advice:** Consent posture varies by jurisdiction (EU/EEA ePrivacy + GDPR, UK PECR, California CCPA/CPRA, and other US states). Publishing or changing consent behavior on live traffic is an **R3** change requiring owner and legal sign-off.

Read [cookie consent management evidence](references/cookie-consent-management-evidence.md) before selecting a CMP, configuring Consent Mode, or designing banner UI. Pair with [third-party-script-governance](../third-party-script-governance/SKILL.md) for script inventory/blocking and [privacy-data-governance](../privacy-data-governance/SKILL.md) for data governance.

## Inputs

Identify operating jurisdictions, every cookie / `localStorage` / `indexedDB` / pixel / SDK in use (grouped by purpose), whether any non-essential tracking exists at all, Google tag / ad-platform dependencies, authentication state, and CMP build-vs-buy constraints.

## Workflow

1. **Determine whether a banner is needed:** Audit all client storage and network trackers first. If the site uses **only strictly necessary / essential storage** (session auth, CSRF tokens, shopping cart, load-balancer affinity, security/rate-limiting, or storing the user's own consent preference) and zero non-essential analytics, advertising, or cross-site trackers, a consent banner may not be required—document this in the privacy/cookie notice rather than adding unnecessary friction.
2. **Enforce strict prior opt-in (ePrivacy / GDPR / UK PECR):**
   - Load **zero** non-essential cookies, storage writes, pixels, or third-party tracking requests before affirmative consent (default-deny).
   - Provide **equal-prominence Reject All and Accept All controls** on the first layer—same visual weight, size, contrast, and click depth. Never use pre-ticked boxes, deceptive color nudges, hidden reject links, or coercive cookie walls without a valid lawful basis.
3. **Configure Google Consent Mode v2 (when using Google tags):**
   - Set default consent states **before** any Google tag loads: `ad_storage: 'denied'`, `analytics_storage: 'denied'`, `ad_user_data: 'denied'`, and `ad_personalization: 'denied'` for opt-in regions.
   - Call `gtag('consent', 'update', ...)` only after the user submits explicit choices (or via a certified CMP integration) and verify in browser DevTools that no unauthorized cookies or ad-personalization signals fire while denied.
4. **Honor Global Privacy Control (GPC) automatically:**
   - Detect both the HTTP request header (`Sec-GPC: 1`) on the server and `navigator.globalPrivacyControl === true` on the client.
   - Automatically opt the user out of sale/sharing and non-essential targeted advertising **without** forcing extra banner clicks, and surface a clear status indicator (e.g., "Opt-Out Preference Signal Honored") in the preference center.
5. **Design the preference center & easy withdrawal:**
   - Group non-essential purposes clearly (e.g., Strictly Necessary [always active], Analytics, Functional/Personalization, Advertising/Marketing) with plain-language descriptions and vendor/cookie details.
   - Provide a persistent, easy-to-find footer link (e.g., "Cookie Settings" or "Your Privacy Choices") so withdrawing or changing consent is as easy as granting it.
6. **Implement privacy-preserving verifiable consent logging:**
   - Record **consent timestamp (UTC), banner/policy version, region/jurisdiction mode, granular category choices, and GPC status** keyed to a random pseudonymous consent ID (and user ID only when authenticated). Avoid storing raw IP addresses or unnecessary PII in consent logs.
7. **Ensure accessible, non-disruptive banner UX:**
   - Render as a keyboard-operable region or non-trapping dialog with an accessible name (`aria-label` / `aria-labelledby`), visible focus indicators, logical tab order, WCAG 2.2 AA contrast, and no obstruction of the privacy/cookie policy links. Pair with [web-accessibility-review](../web-accessibility-review/SKILL.md).
8. **Verify in a clean browser profile:**
   - Inspect DevTools Network, Application -> Cookies / Local Storage, and console on first load (before any click), after "Reject All", after "Accept All", after withdrawal, and with `Sec-GPC: 1` enabled. Confirm zero pre-consent leakage.

## Safety Boundaries

- **R3 Gate:** Deploying or changing consent logic, CMP scripts, or tag-manager triggers on production traffic requires explicit owner approval, clean-profile network verification, and legal counsel review for target jurisdictions.
- Never allow tag managers or marketing scripts to bypass consent gates; review any third-party CMP under [third-party-script-governance](../third-party-script-governance/SKILL.md) and [browser-storage-data-safety](../browser-storage-data-safety/SKILL.md).
- Never treat Consent Mode "cookieless pings" as exempt from ePrivacy/GDPR review—confirm with counsel whether basic mode (tags fully blocked until consent) or advanced mode is permitted in your jurisdictions.

## Completion

Deliver the storage & tracker inventory by category, layer-1 banner & preference-center spec, Consent Mode v2 & GPC implementation contract, consent-logging schema, accessibility check, clean-profile verification evidence, evidence dates, and R3 sign-off checklist.
