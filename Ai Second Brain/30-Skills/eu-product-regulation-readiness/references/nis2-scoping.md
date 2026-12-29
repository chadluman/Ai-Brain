---
status: draft
owner: vault-owner
created: 2026-12-28
last_verified: 2026-12-28
review_by: 2027-03-28
risk: R0
tags: [skill, reference, eu-regulation, nis2, cybersecurity, incident-reporting, cloud]
sources:
  - https://eur-lex.europa.eu/eli/dir/2022/2555/oj
  - https://digital-strategy.ec.europa.eu/en/library/proposal-directive-regards-simplification-measures-and-alignment-cybersecurity-act
  - https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2026%2F0012%28COD%29
---

# NIS2 Directive Scoping

Verified 2026-12-28 against the Official Journal text of Directive (EU) 2022/2555 (retrieved from the EU Publications Office). This is engineering scoping, not legal advice. NIS2 is a directive, so the binding rules for an organization are the national transposition laws of the relevant Member State; those were not reviewed in this pass.

Use this note with [EU Product Regulation Readiness](../SKILL.md) when an organization operates a cloud, hosting, CDN, managed, marketplace, search, or social-networking service offered in the EU, or when a customer asks whether NIS2 applies. Product cybersecurity duties for products with digital elements belong to the Cyber Resilience Act, covered in the skill itself.

## What NIS2 is

- Directive (EU) 2022/2555 on measures for a high common level of cybersecurity across the Union. Member States had to transpose it by 17 October 2024 and apply the measures from 18 October 2024 (Article 41).
- It sets cybersecurity risk-management and incident-reporting duties for "essential" and "important" entities in listed sectors.

## Who can be in scope

- Generally, public or private entities of a type listed in Annex I or II that qualify as medium-sized or larger under Recommendation 2003/361/EC and provide services or carry out activities in the Union (Article 2(1)). Some entities are covered regardless of size (Article 2(2)-(4)).
- Annex I "digital infrastructure" includes cloud computing service providers, data centre service providers, content delivery network providers, DNS service providers, TLD name registries, and trust service providers. Annex I "ICT service management (business-to-business)" includes managed service providers and managed security service providers.
- Annex II "digital providers" includes providers of online marketplaces, online search engines, and social networking services platforms.
- A typical SaaS or mobile-app business is not automatically in scope. Record the entity type, size, and Member State, and route the classification to a qualified reviewer.

Definitions (Article 6): a cloud computing service enables on-demand administration and broad remote access to a scalable and elastic pool of shareable computing resources; a managed service provider provides services related to installation, management, operation, or maintenance of ICT products, networks, infrastructure, or applications.

## Jurisdiction

- Cloud computing, data centre, CDN, managed service, managed security service, online marketplace, search engine, and social networking providers fall under the jurisdiction of the Member State of their main establishment in the Union (Article 26(1)(b)). A non-EU entity offering such services in the Union designates a representative in the Union (Article 26(3) and recital 116).

## Duties if in scope

- **Governance**: management bodies approve the cybersecurity risk-management measures, oversee implementation, and can be held liable for infringements; management body members must follow training (Article 20).
- **Risk-management measures** (Article 21(2)), proportionate to risk, size, and impact, including at least:
  - risk analysis and information system security policies
  - incident handling
  - business continuity, such as backup management, disaster recovery, and crisis management
  - supply chain security, including relationships with direct suppliers and service providers
  - security in acquisition, development, and maintenance, including vulnerability handling and disclosure
  - policies to assess effectiveness of measures
  - basic cyber hygiene and training
  - cryptography and, where appropriate, encryption policies
  - human resources security, access control, and asset management
  - multi-factor or continuous authentication and secured communications, where appropriate
- **Incident reporting** for significant incidents (Article 23(4)):
  - early warning within 24 hours of becoming aware
  - incident notification within 72 hours of becoming aware, with an initial assessment and, where available, indicators of compromise
  - intermediate report on request
  - final report no later than one month after the incident notification
- Route operational evidence to [Incident Response](../../incident-response/SKILL.md), [Backup and Disaster Recovery](../../backup-disaster-recovery/SKILL.md), [Vulnerability Management Operations](../../vulnerability-management-operations/SKILL.md), and [Software Supply Chain Review](../../software-supply-chain-review/SKILL.md). SOC 2 evidence may overlap but does not establish NIS2 compliance.

## Pending changes to watch

- The Commission proposed targeted NIS2 amendments on 2026-01-20 (COM(2026) 13), including simpler jurisdictional rules. The European Parliament procedure file 2026/0012(COD) showed the stage "Awaiting committee decision" when checked on 2026-12-28. This is a proposal, not adopted law.
- The Digital Omnibus proposal on data, privacy, and cybersecurity includes incident-reporting changes; the Council agreed its position on 2026-10-21, and it is not adopted law.

## Evidence boundaries

- National transposition laws, registration duties, and supervisory practice differ by Member State and were not reviewed.
- Whether a service is "cloud computing" or "managed" for NIS2 purposes is a classification judgment.
