---
status: draft
owner: vault-owner
created: 2026-12-27
last_verified: 2026-12-27
review_by: 2027-03-27
risk: R0
tags: [skill, reference, accessibility, european-accessibility-act, en-301-549, wcag]
sources:
  - https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L0882
  - https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en
  - https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf
  - https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en
---

# European Accessibility Act Scoping

Verified 2026-12-27. This is engineering scoping, not legal advice. Whether the Act applies to a specific product, service, or organization, and what a national law requires, are questions for a qualified reviewer. National transposition measures were not reviewed in this pass.

Use this note with [Web Accessibility Review](../SKILL.md) when a web or mobile product is offered to consumers in the EU, and with [EU Product Regulation Readiness](../../eu-product-regulation-readiness/SKILL.md) for wider EU product-regulation triage.

## What the Act is

- Directive (EU) 2019/882 on the accessibility requirements for products and services. It harmonizes accessibility requirements across Member States. Member States had to transpose it by June 2022 (European Commission EAA page).
- It applies to covered products placed on the market, and covered services provided to consumers, after 28 June 2025 (Article 2).

## Scope relevant to web and mobile apps

Covered services provided to consumers (Article 2(2)) include:

- electronic communications services
- services providing access to audiovisual media services
- websites, mobile apps, e-tickets, and travel information of air, bus, rail, and waterborne passenger transport services (with narrower rules for urban, suburban, and regional transport)
- consumer banking services
- e-books and dedicated software
- **e-commerce services**, defined (Article 3(30)) as services provided at a distance, through websites and mobile device-based services, by electronic means and at the individual request of a consumer with a view to concluding a consumer contract

Covered products include consumer computers and their operating systems, smartphones, payment terminals and other self-service terminals, e-readers, and consumer terminal equipment for electronic communications and audiovisual media services (Article 2(1)).

Scoping questions for a project:

1. Is the service offered to **consumers** in the EU? The services scope is framed around consumers.
2. Is the journey aimed at concluding a consumer contract (for example browsing, ordering, paying), or is it one of the other listed services?
3. Is the organization a microenterprise providing services? See exemptions below.
4. Which Member State rules apply to the provider and its customers? Check national transposition with a qualified reviewer.

A business-to-business-only product, a purely informational site with no consumer contract, or a service outside the listed categories may fall outside the services scope, but do not conclude that without qualified review. Accessibility remains good engineering practice regardless of legal scope.

## Content exclusions

Article 2(4) excludes certain website and mobile-app content: pre-recorded time-based media published before 28 June 2025; office file formats published before 28 June 2025; online maps and mapping services, if essential information is provided in an accessible digital way for maps intended for navigation; third-party content that is not funded or developed by, or under the control of, the operator; and archives that contain only content not updated or edited after 28 June 2025.

## Requirements that affect design and engineering

- **Annex I, Section III** (all covered services): websites, including related online applications, and mobile device-based services, including mobile apps, must be made accessible in a consistent and adequate way by being perceivable, operable, understandable, and robust. Information about how the service works and its accessibility must be perceivable through more than one sensory channel, understandable, and available in text formats usable by assistive technology, with adequate font size, contrast, and adjustable spacing, and non-text content needs an alternative presentation. Support services, where available, must give accessibility and assistive-technology compatibility information in accessible ways.
- **Annex I, Section IV, e-commerce:** provide information about the accessibility of the products and services being sold when the responsible economic operator provides it; make identification, security, and payment functionality accessible (perceivable, operable, understandable, robust) when delivered as part of the service.
- **Annex I, Section IV, consumer banking:** identification methods, electronic signatures, security, and payment services must be perceivable, operable, understandable, and robust, and information must not exceed level B2 of the Common European Framework of Reference for Languages.
- **Service provider duties (Article 13):** providers must design and provide services in line with the requirements, publish information explaining how the service meets them (Annex V) in accessible written and oral formats and keep it while the service operates, keep procedures so the service stays conformant, take corrective measures for non-conformity and inform the competent national authorities, and cooperate with authorities on request.

## Exemptions and limits

- **Microenterprises providing services** are exempt from the service accessibility requirements in Article 4(3) and from obligations relating to compliance with those requirements (Article 4(5)). A microenterprise employs fewer than 10 people and has annual turnover or balance-sheet total not exceeding EUR 2 million (Article 3(23)). Member States must provide guidance and tools to help microenterprises apply the rules.
- **Fundamental alteration and disproportionate burden (Article 14):** requirements apply only to the extent compliance does not fundamentally alter the product or service and does not impose a disproportionate burden. The operator must assess and document this and keep results for five years. Service providers relying on disproportionate burden must renew the assessment when the service changes, when authorities request it, and at least every five years. Operators that receive outside funding intended to improve accessibility cannot rely on disproportionate burden.
- **Transitional measures (Article 32):** Member States provide a transitional period ending on 28 June 2030 during which service providers may continue providing services using products lawfully used for similar services before that date. Service contracts agreed before 28 June 2025 may continue unchanged until they expire, but no longer than five years from that date. These provisions concern products used to provide services and existing contracts; do not treat 2030 as a general grace period for websites or apps without qualified review.

## Standards: EN 301 549

- EN 301 549 is the European standard "Accessibility requirements for ICT products and services". Harmonised standards are voluntary, but compliance with a cited harmonised standard gives a presumption of conformity with the corresponding requirements.
- **EN 301 549 V4.1.1 (2026-09)** was published by ETSI/CEN/CENELEC. Its foreword says it was prepared under standardisation request C(2022) 6456 final for Directive (EU) 2019/882, aligns clauses 9, 10, and 11 with WCAG 2.2, and adds Annex ZB mapping requirements to the Directive. It also says the presumption of conformity applies once the document is cited in the Official Journal of the European Union.
- **Citation status:** AccessibleEU (European Commission initiative, 2026-09-07) reported that V4.1.1 was not yet cited and that EN 301 549 V3.2.1 (2021-03), based on WCAG 2.1 Level AA, remained the reference. A secondary tracker (Usable Access, updated 2026-12-23) reported that no harmonised standard had yet been cited under Directive (EU) 2019/882 and that ETSI's target for citation was 22 January 2027. The Official Journal was not checked directly in this pass. Recheck before making any presumption-of-conformity statement.
- **Planning implication:** the vault's WCAG 2.2 Level AA planning baseline already matches the direction of V4.1.1. Keep WCAG 2.2 AA as the engineering target, record which EN 301 549 version a conformance statement relies on, and do not claim presumption of conformity unless the cited version is confirmed.

## Sources

- [Directive (EU) 2019/882, EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L0882) — text retrieved 2026-12-27 through the EU Publications Office (`publications.europa.eu/resource/celex/32019L0882`) because EUR-Lex returned an empty response to the fetch. Articles 2, 3, 4, 14, and 32 and Annex I Sections III and IV as summarized above.
- [European Commission: European Accessibility Act](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en) — covered products and services; transposition by June 2022.
- [EN 301 549 V4.1.1 (2026-09)](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/04.01.01_60/en_301549v040101p.pdf) and [EN 301 549 V3.2.1 (2021-03)](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/03.02.01_60/en_301549v030201p.pdf) — standard text and foreword.
- [AccessibleEU: The European accessibility standard EN 301 549 has been updated (2026-09-07)](https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en) — V4.1.1 adopts WCAG 2.2; not yet the legal reference at publication.
- [Usable Access: Has EN 301 549 been cited for the European Accessibility Act?](https://usableaccess.io/en-301-549-eaa-citation-status.html) — secondary tracker, updated 2026-12-23; used only for citation status.
