# Third-Party Script Evidence

Verified: 2026-10-22; opt-out preference signal section verified 2026-12-16

## Current Standards and Guidance

- [OWASP Third Party JavaScript Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html) treats supplier scripts as same-page privilege and change-control risks, including arbitrary execution and sensitive-data leakage. It recommends inventory, controlled hosting or collection, sandboxing, integrity, and governance; a tag-manager data layer is not a sandbox.
- [OWASP Web Frontend Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Web_Frontend_Security_Cheat_Sheet.html) covers client-side injection, third-party origin trust, secure communication, sensitive data, and dependency controls. It is defensive guidance, not proof that a selected integration is safe.
- [HTML Standard: scripting](https://html.spec.whatwg.org/multipage/scripting.html) is the living normative definition for classic scripts, modules, import maps, integrity metadata, cross-origin behavior, and referrer policy. Browser support and exact semantics still require target testing.
- [Subresource Integrity](https://www.w3.org/TR/SRI/) defines integrity metadata for fetched resources. [SRI Level 2](https://www.w3.org/TR/sri-2/) is a Working Draft dated 2026-03-20, so draft features are not a stable production baseline.

## Decision Implications

- Prefer eliminating a third-party script over accumulating compensating controls. If code runs in the application origin, design as though it can read and change everything exposed to ordinary page script.
- Integrity metadata helps only when the expected bytes are known and the delivery path supports it; it does not constrain an approved script's behavior, downstream calls, or data access.
- Dynamic tag containers are release systems. They need exact access roles, change review, environment promotion, audit, emergency disablement, and the same privacy and security gates as application deployment.
- Sandboxed cross-origin frames can reduce DOM reach, but permissions, navigation, messaging, storage, identity, accessibility, and data transfer remain explicit contracts.

## Opt-Out Preference Signals (verified 2026-12-16)

- [Global Privacy Control (GPC)](https://www.w3.org/TR/gpc/) is a W3C Working Draft (Privacy Working Group, 2026-09-24). It defines the `Sec-GPC: 1` request header and the `navigator.globalPrivacyControl` property, plus an optional `/.well-known/gpc.json` support resource. It is a draft, so check browser behavior on the target matrix, but the legal duty below does not wait for a W3C Recommendation.
- Under the CCPA, businesses must already treat an opt-out preference signal, including GPC, as a valid request to opt out of sale or sharing ([CalPrivacy Notice of Proposed Rulemaking, 2026-12-04](https://cppa.ca.gov/regulations/pdf/nopa_oops.pdf)).
- The [California Opt Me Out Act (AB 566, Civil Code 1798.136)](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB566) becomes operative 2027-01-01. Every business that develops or maintains a browser must include an easy-to-find, consumer-configurable setting that sends an opt-out preference signal and must explain it publicly. CalPrivacy says this covers desktop and mobile browsers ([CalPrivacy, 2026-01-15](https://privacy.ca.gov/2026/01/californias-opt-me-out-act-your-privacy-just-got-easier/)). The setting need not be on by default, but a site should expect more signals from 2027.
- CalPrivacy's [proposed OOPS regulations](https://www.cppa.ca.gov/regulations/oops.html) (noticed 2026-12-04; public hearing 2027-01-20) would name GPC expressly, cover pseudonymous profiles, cookie syncing, and browser features, and give an example that a business must check for a received signal **before** setting cookies or other tracking used for sale or sharing. These are proposed, not final; the agency describes them as clarifying existing duties.
- Other US states have their own universal opt-out mechanism rules. This note does not list them; check the applicable state law with qualified review ([Privacy and Data Governance](../../privacy-data-governance/SKILL.md)).

Decision implications for third-party code:

- Read the signal server-side from `Sec-GPC` and client-side from `navigator.globalPrivacyControl` before any tag that sells or shares data loads, sets a cookie, or syncs an identifier. A consent platform that loads first and reacts afterward can leak the first page view.
- Map the signal to the same opt-out state as the site's own "Do Not Sell or Share" control, apply it at least to the browser or device, decide with qualified review how it applies to a known, signed-in account, and test that downstream vendor calls stop.
- Include signal-on and signal-off runs in the consent test matrix (workflow step 9), and record which vendors receive the opt-out downstream.
- This is not legal advice. Whether a given flow is a "sale" or "sharing" is a legal determination for qualified review.
