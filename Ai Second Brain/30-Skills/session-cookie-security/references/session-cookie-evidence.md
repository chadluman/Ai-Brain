# Session and Cookie Evidence

Verified: 2026-10-21; cross-site cookie and cookie-standard status re-verified 2026-12-12

## Standards and Security Guidance

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) covers identifier properties, cookie attributes, lifecycle, renewal, expiration, logout, detection, and attack response.
- [RFC 6265: HTTP State Management Mechanism](https://www.rfc-editor.org/rfc/rfc6265.html) defines baseline cookie syntax and user-agent behavior. Modern browser attributes and defaults also require current browser and platform verification.
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700.html) updates the OAuth threat model, requires or recommends modern redirect, PKCE, CSRF, token, and sender constraints, and deprecates insecure patterns.
- [RFC 10017: OAuth 2.0 for Browser-Based Applications](https://www.rfc-editor.org/rfc/rfc10017.html) is current IETF guidance for browser application architectures and explicitly analyzes malicious JavaScript and token exposure.

## Decision Boundaries

- `Secure`, `HttpOnly`, and `SameSite` each address different threats; none makes a session safe alone.
- Browser storage gives origin scripts access. A compromised same-origin script can often act as the user even when an `HttpOnly` cookie prevents direct token extraction.
- A backend-for-frontend can reduce token exposure to browser JavaScript but creates a stateful security boundary that requires CSRF, session, scaling, and availability controls.
- OAuth authorizes access; identity claims and local application authorization still require issuer, audience, nonce, session, tenant, and policy validation.

## Cross-Site Cookie Status (verified 2026-12-12)

- [Google: Next steps for Privacy Sandbox and tracking protections in Chrome](https://privacysandbox.google.com/blog/privacy-sandbox-next-steps) (2025-04-22): Chrome is keeping its current user choice for third-party cookies and will not add a standalone prompt. Chrome Incognito blocks third-party cookies by default. The earlier plan to phase out third-party cookies in Chrome is no longer the stated direction.
- [Privacy Sandbox feature status](https://privacysandbox.google.com/overview/status) (updated 2026-11-20): Chrome still supports CHIPS (Chrome 114+), the Storage Access API (Chrome 119+, including the Storage Access header), FedCM, bounce-tracking mitigations, and storage partitioning. Related Website Sets and `requestStorageAccessFor()`, Topics, Protected Audience, Attribution Reporting, Shared Storage, and Fenced Frames are deprecated and removed. Do not design around any of them.
- [MDN: Third-party cookies](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies): Firefox's default Enhanced Tracking Protection gives third-party cookies a separate jar per top-level site (Total Cookie Protection), and Safari's Intelligent Tracking Prevention blocks them by default. In Safari, per-frame access to unpartitioned cookies is only available through the Storage Access API.
- [MDN: CHIPS (partitioned cookies)](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Third-party_cookies/Partitioned_cookies), [MDN browser-compat-data for `Set-Cookie: Partitioned`](https://github.com/mdn/browser-compat-data/blob/main/http/headers/Set-Cookie.json), and [WebKit Features for Safari 26.2](https://webkit.org/blog/17640/webkit-features-for-safari-26-2/): the `Partitioned` attribute is supported in Chrome 114+, Firefox 141+, and Safari 26.2+. Safari first shipped it in 18.4, then removed it in 18.5. MDN marks CHIPS Baseline (newly available) since December 2025. A partitioned cookie needs `Secure`, and the embedding site cannot share it with other top-level sites.
- [MDN: Storage Access API](https://developer.mozilla.org/en-US/docs/Web/API/Storage_Access_API): `requestStorageAccess()` needs a user gesture, and prompting differs by browser. Chrome also needs `SameSite=None; Secure` on cookies meant to be used through it.
- RFC 6265bis (`draft-ietf-httpbis-rfc6265bis`, which defines `SameSite` and cookie prefixes) was approved and assigned RFC 10025. [Final Review started 2026-07-10](https://mailarchive.ietf.org/arch/msg/auth48archive/zQJTH70UaMWi4xOmOEJCA_-7IVA/), and `https://www.rfc-editor.org/info/rfc10025` returned 404 on 2026-12-12, so it is not yet published. Until it is, cite the current [Internet-Draft](https://httpwg.org/http-extensions/draft-ietf-httpbis-rfc6265bis.html) and browser documentation for `SameSite` defaults and prefixes, and treat RFC 6265 as the baseline only.

### Decision effects

- An app embedded on other sites (support chat, payments, comments, SSO in an iframe) should assume no unpartitioned cookies. Use top-level redirects or popups for sign-in, `Partitioned` cookies for per-embedder state, and the Storage Access API only after a user action.
- `SameSite` defaults differ (Chrome treats an unset attribute as `Lax`; Firefox and Safari do not), so set `SameSite` explicitly on every cookie and test each supported browser.
- FedCM ships only in Chromium browsers at this date (Chrome 108+ and Edge; not Firefox or Safari per [MDN browser-compat-data](https://github.com/mdn/browser-compat-data/blob/main/api/IdentityCredential.json)). It cannot replace third-party-cookie login flows across browsers.
