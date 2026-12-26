# Web Growth and Retention Loops Evidence

Verified 2026-12-25. Regulatory notes are engineering scoping inputs, **not legal advice**. Confirm privacy, marketing-consent, and subscription-cancellation obligations with qualified counsel.

## Lifecycle Email & Unsubscribe Requirements

- **FTC CAN-SPAM Act Compliance Guide:** [CAN-SPAM Act: A Compliance Guide for Business](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) (implementing 16 CFR Part 316) covers commercial email obligations: accurate header/subject lines, physical postal address, conspicuous opt-out mechanism, and timely honoring of opt-outs.
- **RFC 8058 One-Click Unsubscribe:** [RFC 8058 (January 2017)](https://www.rfc-editor.org/info/rfc8058/) standardizes `List-Unsubscribe» and `List-Unsubscribe-Post» headers for one-click opt-out without login walls.
- **Gmail Email Sender Guidelines:** [Gmail Help — Email sender guidelines](https://support.google.com/mail/answer/81126?hl=en) requires SPF or DKIM for all senders and spam rates below 0.3% in Postmaster Tools; for bulk senders (5,000+ messages/day to Gmail accounts), requires SPF + DKIM + DMARC alignment, one-click unsubscribe, and a visible unsubscribe link in marketing/subscribed messages. Full transport/DNS setup lives in [Email Deliverability Operations](../../email-deliverability-operations/SKILL.md).

## Subscription Cancellation & Privacy

- **US FTC Auto-Renewal / Negative Option Status (2026):** As documented in [Federal Register 91 FR 6507 (2026-02-12)](https://www.federalregister.gov/documents/2026/02/12/2026-02866/revision-of-the-negative-option-rule-withdrawal-of-the-cars-rule-removal-of-the-non-compete-rule-to), the FTC conformed 16 CFR Part 425 following judicial vacatur of the 2024 Click-to-Cancel rule. Continue implementing clear disclosures, affirmative consent, and frictionless online cancellation to satisfy ROSCA, FTC Act Section 5, and state auto-renewal laws (see [Legal Policy Pages Design Evidence](../../legal-policy-pages-design/references/legal-policy-pages-design-evidence.md)).
- **GDPR Consent & Data Minimization:** [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) requires a valid lawful basis for lifecycle marketing/profiling and transparent data-subject controls including withdrawal of consent and erasure/export.

## Evidence Boundary

- Benchmark retention percentages vary sharply by product category, B2B vs. B2C, and usage frequency. Measure against your own historical cohorts rather than copying generic industry averages.
- Re-review trigger: mailbox-provider bulk-sender threshold changes, new US state ARL rules, or ePrivacy Regulation updates.
