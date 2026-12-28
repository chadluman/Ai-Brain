---
status: draft
owner: vault-owner
created: 2026-12-28
last_verified: 2026-12-28
review_by: 2027-03-28
risk: R0
tags: [skill, reference, eu-regulation, data-act, cloud-switching, portability, connected-products]
sources:
  - https://eur-lex.europa.eu/eli/reg/2023/2854/oj
  - https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32026H2394
  - https://www.consilium.europa.eu/en/press/press-releases/2026/10/21/digital-rulebook-council-agrees-position-to-simplify-data-protection-privacy-and-cyber-reporting-rules/
---

# EU Data Act Scoping

Verified 2026-12-28 against the Official Journal text of Regulation (EU) 2023/2854 (retrieved from the EU Publications Office). This is engineering scoping, not legal advice. Whether a service is a "data processing service", a product is a "connected product", or a party is a "data holder" are classification questions for a qualified reviewer.

Use this note with [EU Product Regulation Readiness](../SKILL.md) when a product is a hosted or cloud service offered to customers in the EU, or is software tied to a connected device. For user-facing personal-data export, see [User Data Export Design](../../user-data-export-design/SKILL.md); the Data Act covers personal and non-personal data and is separate from the GDPR portability right.

## What the Data Act is and when it applies

- Regulation (EU) 2023/2854 on harmonised rules on fair access to and use of data. It applies from 12 September 2025 (Article 50).
- Two parts matter most for app teams:
  - **Connected products and related services** (Chapter II): making product data and related service data accessible to the user.
  - **Switching between data processing services** (Chapter VI): cloud and hosted-service switching, porting, and exit.
- It applies to providers of data processing services, irrespective of where they are established, that provide such services to customers in the Union, and to manufacturers of connected products placed on the EU market and providers of related services (Article 1(3)).
- It is without prejudice to data protection law (Article 1(5)).

## Definitions that decide scope (Article 2)

- **Data processing service**: a digital service provided to a customer that enables ubiquitous, on-demand network access to a shared pool of configurable, scalable, and elastic computing resources that can be rapidly provisioned and released with minimal management effort or provider interaction (Article 2(8)). This is the cloud-style definition; whether a particular SaaS product fits is a classification question.
- **Connected product**: an item that obtains, generates, or collects data about its use or environment and can communicate product data, and whose primary function is not storing, processing, or transmitting data for others (Article 2(5)).
- **Related service**: a digital service, including software, connected with the product so that its absence would prevent the product from performing one or more functions, or later connected to add, update, or adapt functions (Article 2(6)). A companion mobile app for a device can fall here.

## Cloud and hosted-service switching (Chapter VI)

- Providers must remove pre-commercial, commercial, technical, contractual, and organizational obstacles to switching to another provider of the same service type or to on-premises ICT infrastructure, including porting exportable data and digital assets after a free-tier offering (Article 23).
- The contract must be written and available before signing, and must include at least (Article 25(2)):
  - a right to switch or port to on-premises infrastructure without undue delay and no later than a mandatory maximum transitional period of 30 calendar days after a notice period;
  - provider support for the customer's exit strategy;
  - a maximum notice period of no more than two months;
  - an exhaustive list of portable data and digital assets, at minimum all exportable data, and of exempt internal data where trade-secret risk exists;
  - a minimum data-retrieval period of at least 30 calendar days after the transitional period ends;
  - full erasure of exportable data and customer digital assets after the retrieval period, once switching completed successfully;
  - any switching charges allowed under Article 29.
- **Switching charges**: from 12 January 2027, providers must not impose switching charges. From 11 January 2024 to 12 January 2027, only reduced charges not exceeding directly linked costs are allowed (Article 29(1)-(3)). Providers must inform prospective customers of standard fees, early-termination penalties, and reduced switching charges, and publish that information where applicable (Article 29(4)-(6)).
- **Technical aspects**: infrastructure-only (IaaS-type) providers take reasonable measures to facilitate functional equivalence after switching. Other data processing services make open interfaces available free of charge to customers and destination providers, with enough information to build portability and interoperability software (Article 30(1)-(2)).
- **Exceptions**: some obligations do not apply to services mostly custom-built for one customer and not offered at broad commercial scale; Chapter VI does not apply to non-production test and evaluation versions offered for a limited time. Providers must tell prospective customers which obligations do not apply (Article 31).

Engineering implications (inference, not legal text): keep customer data and digital assets exportable in documented, commonly used formats; document the export scope; avoid exit fees in EU customer contracts from 2027-01-12; and plan deletion after the retrieval window consistently with [Data Retention and Deletion Operations](../../data-retention-deletion-operations/SKILL.md).

## Connected products and related services (Chapter II)

- Connected products and related services must be designed so that product data and related service data, with the metadata needed to interpret them, are by default easily, securely, and freely accessible to the user in a comprehensive, structured, commonly used, machine-readable format, and where relevant and technically feasible directly accessible (Article 3(1)).
- Before a sale, rental, or lease, the seller provides information such as the type, format, and estimated volume of product data, whether data is generated continuously, where it is stored, and how the user can access, retrieve, or erase it (Article 3(2)). Related-service providers have a similar pre-contract duty (Article 3(3)).
- The Article 3(1) design obligation applies to connected products and related services placed on the market after 12 September 2026 (Article 50).

## Pending changes to watch

- Commission Recommendation (EU) 2026/2394 of 29 October 2026 covers non-binding model contractual terms on data access and use and non-binding standard contractual clauses for cloud computing contracts. It was not reviewed in detail in this pass.
- The Digital Omnibus proposal of November 2025 would merge provisions of the Data Governance Act, the Open Data Directive, and the Free Flow of Non-Personal Data Regulation into a restructured Data Act. On 2026-10-21 the Council agreed its negotiating position; it is not adopted law. Re-check before relying on Data Act scope.

## Evidence boundaries

- Article references are from the Official Journal text. Check EUR-Lex for later amendments.
- National enforcement and penalty rules (Article 40 leaves penalties to Member States) were not reviewed.
