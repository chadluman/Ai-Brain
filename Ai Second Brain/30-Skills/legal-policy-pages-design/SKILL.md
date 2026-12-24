---
name: legal-policy-pages-design
description: "Use when designing, building, or auditing public Privacy Policy and Terms of Service pages: GDPR Art. 13-14 disclosures, CCPA/CPRA Notice at Collection, clickwrap assent, auto-renewal, and policy-to-telemetry parity."
---

# Legal Policy Pages Design

## Outcome

Produce an engineering and product specification for public Privacy Policy and Terms of Service (Terms of Use) pages that accurately match actual product data flows, capture enforceable user assent, remain accessible without authentication, and clearly mark legal review gates.

**Not legal advice:** Publishing or materially revising legal policies is an **R3** action and requires review and sign-off by qualified legal counsel before release.

Read [legal policy pages evidence](references/legal-policy-pages-design-evidence.md) before drafting disclosures, assent flows, or regulatory checklists.

## Inputs

Identify target jurisdictions (EU/EEA, UK, California and other US states, global), user types (consumers, B2B, minors/children), actual data inventory and third-party processors/SDKs, tracking/analytics/advertising posture, monetization and subscription/auto-renewal terms, user-generated content (UGC) capabilities, and legal counsel contact.

## Privacy Policy / Notice Requirements

1. **Map disclosures to real system behavior:** Synchronize policy text with the live data inventory, cookies/trackers, third-party processors, retention schedules, and export/deletion flows. Never publish generic boilerplate that contradicts actual telemetry or vendor integrations. Pair with [privacy-data-governance](../privacy-data-governance/SKILL.md), [data-retention-deletion-operations](../data-retention-deletion-operations/SKILL.md), and [user-data-export-design](../user-data-export-design/SKILL.md).
2. **EU/EEA & UK (GDPR Articles 13–14):** Include controller identity and contact details (plus DPO/representative where required), processing purposes and lawful bases, legitimate interests where relied upon, recipient categories, international transfer safeguards, retention periods or criteria, data subject rights (access, rectification, erasure, restriction, portability, objection, consent withdrawal), supervisory authority complaint rights, and automated decision-making disclosures when applicable.
3. **California (CCPA/CPRA) & US state notices:** Provide a **Notice at Collection** at or before personal information collection, categories of personal information and sensitive personal information collected/disclosed/sold/shared, retention criteria, consumer rights and request submission methods, a clear **"Do Not Sell or Share My Personal Information"** mechanism where applicable, and explicit acknowledgment of how **Global Privacy Control (GPC)** / opt-out preference signals are honored.
4. **Children's privacy boundary:** State minimum age rules, parental consent or age-gating behavior, and no-collection boundaries for minors; route age checks and protections through [age-assurance-minor-protection](../age-assurance-minor-protection/SKILL.md).
5. **Versioning & material changes:** Display an explicit **Effective Date**, **Last Updated** date, and version identifier; retain archived prior versions and define user-notification triggers (email/in-app notice and re-consent where required) before material changes take effect.

## Terms of Service / Terms of Use Requirements

1. **Enforceable clickwrap assent (never browsewrap):** Require affirmative **clickwrap** acceptance (an unchecked checkbox or explicit "I agree to the Terms of Service and acknowledge the Privacy Policy" action with direct, legible links) at sign-up and before material policy updates. Log **user ID, timestamp (UTC), policy type, exact version/hash, and acceptance surface** in an append-only audit record. Avoid passive "by using this site you agree" browsewrap.
2. **Acceptable use & account termination:** Define prohibited conduct, suspension/termination rights, notice/appeal paths where applicable, and what happens to user data and paid entitlements upon termination.
3. **Subscriptions, auto-renewal & cancellation:** Clearly disclose recurring price, billing cadence, trial-to-paid conversion terms, and a straightforward cancellation method before purchase. Align billing UI and copy with [monetization-model-design](../monetization-model-design/SKILL.md) and [subscription-entitlement-design](../subscription-entitlement-design/SKILL.md). Note that US federal enforcement continues under ROSCA and Section 5 of the FTC Act alongside state auto-renewal laws (see evidence note for 2026 Negative Option Rule status).
4. **UGC, IP & takedown boundaries:** For products accepting user content, include content licensing scope, moderation/enforcement rules, and DMCA / copyright / illegal-content reporting contacts; pair operational workflows with [content-moderation-operations](../content-moderation-operations/SKILL.md).
5. **Counsel-drafted legal clauses:** Reserve placeholders for limitation of liability, warranty disclaimers, indemnification, governing law, dispute resolution/arbitration, and class-action waiver language—never fabricate or copy binding legal clauses without counsel sign-off.

## Engineering, URL & Accessibility Contract

- Host at predictable, unauthenticated, crawlable, print-friendly public URLs (e.g., `/privacy`, `/terms`, and `/cookies` if separate) linked from the global footer, sign-up/checkout screens, and mobile app store listings.
- Meet WCAG 2.2 AA readability and navigation: semantic headings (`<h1>`–`<h3>`), table of contents for long notices, sufficient color contrast, keyboard navigation, and plain-language summaries layered above detailed legal text. Pair with [web-accessibility-review](../web-accessibility-review/SKILL.md).
- Store policy documents in version control with a clear change log so engineering, product, and legal review diffs together before any R3 publication.

## Safety Boundaries

- **R3 Gate:** Publishing, replacing, or materially changing a Privacy Policy, Terms of Service, or assent flow is **R3**—require explicit owner authorization and qualified legal counsel review before shipping.
- Never silently backdate policy versions, hide material changes, or log unnecessary sensitive PII in assent audit records.
- Do not add third-party policy-generator embeds or scripts without reviewing them under [third-party-script-governance](../third-party-script-governance/SKILL.md).

## Completion

Deliver the jurisdiction & product scope, data-flow-to-disclosure parity matrix, clickwrap assent & audit-logging design, versioning/change-notification plan, accessible URL/IA spec, open counsel review questions, evidence dates, and R3 sign-off checklist.
