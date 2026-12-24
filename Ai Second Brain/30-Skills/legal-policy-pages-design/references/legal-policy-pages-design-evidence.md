---
status: draft
owner: vault-owner
created: 2026-12-24
last_verified: 2026-12-24
review_by: 2027-03-24
risk: R0
tags: [skill, reference, legal, privacy-policy, terms-of-service, evidence]
sources:
  - https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng
  - https://cppa.ca.gov/regulations/oops.html
  - https://privacy.ca.gov/businesses/quick-guides/responding-to-oops/
  - https://www.federalregister.gov/documents/2026/02/12/2026-02866/revision-of-the-negative-option-rule-withdrawal-of-the-cars-rule-removal-of-the-non-compete-rule-to
---

# Legal Policy Pages Design — Evidence

Verified 2026-12-24. All regulatory notes are engineering scoping inputs, **not legal advice**. Recheck with qualified counsel before publishing or revising policies.

## Verified Primary Sources

- **EU GDPR (Regulation (EU) 2016/679), Articles 13 & 14** — [EUR-Lex Official Journal](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng):
  - Article 13 defines information to be provided where personal data are collected directly from the data subject (controller identity/contact, DPO where applicable, purposes and legal basis, legitimate interests, recipients, international transfers, storage period/criteria, data subject rights, right to withdraw consent, right to lodge a complaint, statutory/contractual requirement, automated decision-making).
  - Article 14 defines parallel disclosures where personal data have not been obtained directly from the data subject (adding data categories and source).
- **California Privacy Protection Agency (CPPA) & privacy.ca.gov — CCPA/CPRA Notices & Opt-Out Preference Signals (OOPS):**
  - [Responding to opt-out preference signals (privacy.ca.gov)](https://privacy.ca.gov/businesses/quick-guides/responding-to-oops/) explains California consumers' right to opt out of sale/sharing of personal information via an opt-out preference signal (OOPS) such as Global Privacy Control (GPC).
  - [CPPA Opt-out Preference Signals (OOPS) rulemaking page](https://cppa.ca.gov/regulations/oops.html) (updated Dec 4, 2026): documents proposed CCPA regulatory amendments expressly recognizing GPC as an OOPS, clarifying application to pseudonymous profiles and cookie syncing, and requiring businesses to honor opt-out signals before deploying tracking technologies used for sale/sharing.
- **US FTC Auto-Renewal / Negative Option Status (2026):**
  - [Federal Register 91 FR 6507 (2026-02-12)](https://www.federalregister.gov/documents/2026/02/12/2026-02866/revision-of-the-negative-option-rule-withdrawal-of-the-cars-rule-removal-of-the-non-compete-rule-to): FTC conformed 16 CFR Part 425 (Negative Option Rule / "Click-to-Cancel") to federal court decisions following Eighth Circuit vacatur.
  - **Engineering takeaway (inference/recommendation):** Do not cite the vacated 2024 Click-to-Cancel rule as in-force federal law, but continue implementing clear pre-purchase auto-renewal disclosures, affirmative consent, and frictionless online cancellation to satisfy **ROSCA** (15 U.S.C. § 8401 et seq.), Section 5 of the FTC Act, and state auto-renewal laws (such as California's ARL).

## Review Questions

- Does every third-party SDK, analytics provider, payment processor, and AI API in production appear accurately in the Privacy Policy and subprocessor list?
- Are Privacy Policy and Terms of Service pages reachable without login at stable URLs and readable with keyboard and screen reader?
- Does sign-up capture affirmative clickwrap acceptance and record user ID, UTC timestamp, and exact policy version?
- Has qualified legal counsel reviewed and approved the final text before R3 publication?
