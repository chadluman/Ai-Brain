---
status: draft
owner: vault-owner
created: 2026-12-30
last_verified: 2026-12-30
review_by: 2027-03-30
risk: R0
tags: [skill, reference, privacy, gdpr, eu-regulation, data-protection]
sources:
  - https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng
  - https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/rules-international-data-transfers_en
  - https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package
---


# EU GDPR Engineering Scoping

Verified 2026-12-30 against the Official Journal text of Regulation (EU) 2016/679, retrieved from the EU Publications Office. This is engineering scoping, not legal advice. Use it with [Privacy and Data Governance](../SKILL.md). UK GDPR, national Member State laws, and the ePrivacy rules for cookies were not reviewed here; for cookies see [Cookie Consent Management](../../cookie-consent-management/SKILL.md).

## Scope and roles

- **Scope:** the GDPR covers automated processing of personal data and non-automated processing of data in a filing system, with exclusions such as purely personal or household activity (Article 2). It applies to processing in the context of an EU establishment, and to controllers or processors outside the EU that offer goods or services to people in the EU, whether or not payment is required, or monitor their behavior in the EU (Article 3). The Commission describes the EU data protection rules as applying across the EEA.
- **Roles:** Article 4 defines a controller as the party that determines purposes and means, and a processor as one that processes on behalf of a controller. Record the role for each data flow; the same product can have different roles in different flows. Joint controllers must transparently determine their respective responsibilities (Article 26).
- **EU representative:** a controller or processor outside the EU that falls under Article 3(2) generally designates a representative in writing. Exceptions include occasional processing that excludes large-scale special-category or criminal-offence data and is unlikely to result in risk, and public authorities or bodies (Article 27).

## Basis for each processing purpose

- Every purpose needs at least one lawful basis under Article 6(1): consent; necessity for a contract or pre-contract steps requested by the person; legal obligation; vital interests; public task; or legitimate interests not overridden by the person's interests or rights. Consent is therefore not the only basis. Do not assume one basis covers a new, incompatible purpose (Article 6(4)).
- Where consent is used, keep evidence of it, make the request distinguishable from other matters, and make withdrawal as easy as giving consent (Article 7).
- Special categories include health, genetic, and biometric data used to uniquely identify a person, and data revealing racial or ethnic origin, political opinions, religion, trade union membership, sex life, or sexual orientation. Processing is prohibited unless an Article 9(2) condition, such as explicit consent, also applies. Record both an Article 6 basis and the Article 9 condition for such a flow and obtain qualified review.
- Build privacy by design and by default: by default process only data necessary for each purpose, including amount, extent, storage period, and accessibility. Personal data should not by default be accessible to an indefinite number of people without the person's intervention (Article 25). For example, do not make a new user profile public by default without a reviewed reason.

## Design-time accountability

- **Processing records:** controllers and, where applicable, processors maintain records of processing activities. Organizations with fewer than 250 employees are exempt only to a limited extent: the exemption does not apply if processing is likely to result in risk, is not occasional, or includes special-category or criminal-offence data (Article 30).
- **Data protection impact assessment:** before processing that is likely to result in high risk, carry out a DPIA (Article 35). Consult the supervisory authority before processing where the DPIA indicates high risk in the absence of measures taken by the controller to mitigate that risk (Article 36).
- **Data protection officer:** mandatory for public authorities or bodies (except courts acting judicially), and where core activities require regular and systematic large-scale monitoring or large-scale processing of special-category or criminal-offence data (Article 37).
- **Security:** implement technical and organizational measures appropriate to risk, including, as appropriate, pseudonymization and encryption, and a process for regularly testing and evaluating their effectiveness (Article 32).

## Vendors and international transfers

- Use a written contract or other binding legal act with each processor. It must limit processing to documented instructions, cover confidentiality, security, assistance, and audits, and require deletion or return of data at the controller's choice when services end, unless law requires storage. A processor may not add a subprocessor without prior specific or general written authorization (Article 28).
- Transfers outside the EEA need a transfer mechanism. The [European Commission](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/rules-international-data-transfers_en) lists adequacy decisions, standard contractual clauses, binding corporate rules, certification mechanisms, codes of conduct, and derogations. Record the mechanism for each vendor, region, and support-access path before enabling the flow.

## Rights requests

| Right | Engineering consequence |
|---|---|
| Access (Article 15) | Provide the person's data and required information, including a copy, without adversely affecting the rights of others. |
| Rectification and erasure (Articles 16-17) | Support correction and deletion. Erasure has exceptions, for example where processing is necessary for a legal obligation or legal claims. |
| Restriction (Article 18) | Support marking data as restricted instead of always deleting it. |
| Portability (Article 20) | Return data the person provided in a structured, commonly used, machine-readable format. This right applies when processing is based on consent or contract and carried out by automated means; it is narrower than access. |
| Objection (Article 21) | On objection to direct marketing, including related profiling, stop processing for that purpose. |
| Automated decisions (Article 22) | Identify decisions based solely on automated processing that have legal or similarly significant effects; obtain review before launching them. |

- Respond without undue delay and within **one month** of receipt. The period may be extended by two further months for complexity or number of requests, but the person must be told of the extension and its reasons within the first month. If no action is taken, explain why within one month and mention complaints and judicial remedies (Article 12).
- Actions are generally free of charge (Article 12).
- Communicate rectification, erasure, or restriction to each recipient of the data unless impossible or disproportionately difficult (Article 19).
- See [User Data Export Design](../../user-data-export-design/SKILL.md), [Data Retention and Deletion Operations](../../data-retention-deletion-operations/SKILL.md), and [Legal Policy Pages Design](../../legal-policy-pages-design/SKILL.md) for implementation, retention, and privacy-notice requirements.

## Personal data breaches

- A personal data breach includes accidental or unlawful destruction, loss, alteration, unauthorized disclosure of, or access to personal data (Article 4(12)), so loss of availability can also be a breach.
- The controller notifies the competent supervisory authority without undue delay and, where feasible, within **72 hours** after becoming aware, unless the breach is unlikely to result in risk to people's rights and freedoms. A later notification must state the reasons for delay (Article 33).
- A processor notifies its controller without undue delay after becoming aware (Article 33(2)).
- Communicate to affected people without undue delay when the breach is likely to result in **high** risk, subject to the Article 34 exceptions, such as effective protective measures like encryption.
- Document every personal data breach, its effects, and remedial action, (Article 33(5)).
- Record the awareness time in the incident runbook. Sending a notice to a regulator or to users is R3; see [Incident Response](../../incident-response/SKILL.md). Other reporting regimes may run in parallel; see [NIS2 Directive Scoping](../../eu-product-regulation-readiness/references/nis2-scoping.md) and [EU Product Regulation Readiness](../../eu-product-regulation-readiness/SKILL.md).

## Pending changes to watch

The Digital Omnibus proposal (2025/0360(COD)), tabled 2025-11-19, proposes GDPR amendments, including on the definition of personal data and legitimate interests for AI training. The European Parliament's [Legislative Train](https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package) page, updated 2026-12-13, lists the status as "Tabled" and records that the Council adopted its negotiating mandate on 2026-10-21 with positions that differ from the Commission's, including keeping the current definition of personal data. Keep using the current GDPR requirements unless a qualified reviewer confirms that an amendment has been adopted and applies.

## Verification with synthetic data

Test a rights request against every store in the data map, including exports containing another person's data; consent withdrawal; a direct-marketing objection; deletion with a retained legal-hold exception; and a tabletop breach exercise that starts the 72-hour clock.

## Evidence boundaries

- Article references are to the original Official Journal text of Regulation (EU) 2016/679. Check EUR-Lex for later amendments and the consolidated version.
- National laws, supervisory-authority lists of processing requiring a DPIA, and enforcement decisions were not reviewed.

## Sources

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) | European Union, EUR-Lex / EU Publications Office | Official Journal text | Normative requirements |
| [Rules on international data transfers](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/rules-international-data-transfers_en) | European Commission | Living page | EEA scope and transfer mechanisms |
| [Digital package — Legislative Train](https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package) | European Parliament | Updated 2026-12-13 | Status of proposed amendments |

Verified 2026-12-30 through direct reads of public official pages. No specific reuse license was recorded in this pass; this note summarizes and links only.
