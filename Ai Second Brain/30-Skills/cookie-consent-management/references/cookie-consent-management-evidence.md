---
status: draft
owner: vault-owner
created: 2026-12-24
last_verified: 2026-12-24
review_by: 2027-03-24
risk: R0
tags: [skill, reference, cookies, consent, cmp, evidence]
sources:
  - https://www.edpb.europa.eu/documents/task-force-report/report-of-the-work-undertaken-by-the-cookie-banner-taskforce_en
  - https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies
  - https://developers.google.com/tag-platform/security/guides/consent
  - https://www.w3.org/TR/gpc/
  - https://privacy.ca.gov/businesses/quick-guides/responding-to-oops/
---

# Cookie Consent Management — Evidence

Verified 2026-12-24. Regulatory notes are engineering scoping inputs, **not legal advice**.

## Verified Primary Sources

- **EDPB Cookie Banner Taskforce Report (Adopted Jan 17, 2023; published Jan 18, 2023):** [EDPB Taskforce Report](https://www.edpb.europa.eu/documents/task-force-report/report-of-the-work-undertaken-by-the-cookie-banner-taskforce_en)
  - Establishes harmonized EU supervisory expectations against common dark patterns: missing "Reject All" button on the first layer, pre-ticked boxes, deceptive link/button contrast or colors, misleading "legitimate interest" toggles for non-essential cookies, inaccurate "strictly necessary" classifications, and missing easy withdrawal icons/links.
- **UK ICO Guidance on Storage and Access Technologies (Finalized April 29, 2026):** [ICO Guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies)
  - Finalized following consultations on PECR updates and the UK Data (Use and Access) Act, covering cookies and similar storage/access technologies, "a simple means of objecting," and multi-purpose storage technologies.
- **Google Developers — Consent Mode v2:** [Set up consent mode on websites](https://developers.google.com/tag-platform/security/guides/consent)
  - Documents default consent states and dynamic updates across `ad_storage`, `analytics_storage`, `ad_user_data`, and `ad_personalization`, including setting defaults before tags fire and updating upon user interaction.
- **W3C Global Privacy Control (GPC) Specification (W3C Working Draft, Sept 24, 2026):** [W3C GPC](https://www.w3.org/TR/gpc/)
  - Defines the HTTP header (`Sec-GPC: 1`) and DOM property (`navigator.globalPrivacyControl`) signaling a user's preference not to have personal data sold or shared.
- **California Privacy Protection Agency / privacy.ca.gov — OOPS:** [Responding to opt-out preference signals](https://privacy.ca.gov/businesses/quick-guides/responding-to-oops/) and [CPPA OOPS rulemaking (Dec 4, 2026)](https://cppa.ca.gov/regulations/oops.html)
  - Confirms California businesses must treat valid opt-out preference signals (including GPC) as a valid opt-out of sale/sharing without requiring extra friction.

## Review Questions

- In a fresh browser profile before any click, are zero non-essential cookies set and zero third-party analytics/ad requests fired?
- Is "Reject All" visually and structurally equal to "Accept All" on layer 1, with no pre-ticked non-essential toggles?
- When `Sec-GPC: 1` / `navigator.globalPrivacyControl === true` is present, are sale/sharing trackers suppressed automatically?
- Can a keyboard-only or screen-reader user operate the banner, read the policy links, and later withdraw consent from the footer?
