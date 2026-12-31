---
name: eu-product-regulation-readiness
description: "Use before an EU launch or adding AI features to triage Cyber Resilience Act and EU AI Act obligations, dated deadlines, CE/SBOM readiness, and routing to evidence skills. Not legal advice."
---

# EU Product Regulation Readiness

## Outcome

A dated, product-specific applicability record that says, for the Cyber Resilience Act (CRA) and the AI Act, whether each applies to the product, in which role (manufacturer, provider, deployer, importer, distributor), from which date, what evidence and operating process each obligation needs, and who owns it, so the team neither ignores a binding EU duty nor builds compliance machinery for a rule that does not apply.

This skill triages and routes. It is not legal advice and cannot decide classification; a qualified EU regulatory reviewer decides before any conformity claim, CE marking, registration, or regulator submission.

## Snapshot and re-check

Verified 2026-12-10 from EU institution and ENISA pages (see [evidence](references/eu-product-regulation-evidence.md)). Dates in this section are a snapshot; confirm each on the cited official page before relying on it.

- CRA, Regulation (EU) 2024/2847: in force 2024-12-10. Manufacturer reporting of actively exploited vulnerabilities and severe incidents applies from 2026-09-11 and covers products already on the market. Main obligations apply from 2027-12-11. Open-source software steward reporting (Article 24(3)) applies from 2027-12-11. ENISA's Single Reporting Platform has been operating since 2026-09-11. The Commission published practical CRA guidance on 2026-07-27.
- AI Act, Regulation (EU) 2024/1689 as amended by the Digital Omnibus on AI, Regulation (EU) 2026/1744 (Official Journal 2026-07-24): prohibitions and AI literacy since 2025-02-02; general-purpose AI model obligations since 2025-08-02; transparency rules (Article 50) and enforcement of the rules applying then since 2026-08-02; new prohibitions on AI generating non-consensual sexual deepfakes and child sexual abuse material, and the Article 50(2) transition deadline for systems already on the market before 2026-08-02, both on 2026-12-02; high-risk rules for stand-alone (Annex III) systems from 2027-12-02; for high-risk AI embedded in regulated products (Annex I) from 2028-08-02.

## Supporting skills

- [Software Supply Chain Review](../software-supply-chain-review/SKILL.md) — SBOM, provenance, dependency intake; the CRA expects a documented component inventory and secure-by-design handling of third-party components.
- [Vulnerability Management Operations](../vulnerability-management-operations/SKILL.md) and [Incident Response](../incident-response/SKILL.md) — the processes a 24-hour, 72-hour, and final-report duty depends on.
- [Application Threat Modeling](../application-threat-modeling/SKILL.md) and [Web Application Security Review](../web-app-security-review/SKILL.md) — risk assessment and security-requirement evidence.
- [Deprecation and Sunset Design](../deprecation-and-sunset-design/SKILL.md) — the security-update support period and end-of-support communication.
- [AI Runtime Governance](../ai-runtime-governance/SKILL.md), [LLM Guardrail Design](../llm-guardrail-design/SKILL.md), [AI Evaluation Engineering](../ai-evaluation-engineering/SKILL.md), and [AI Feature Architecture](../ai-feature-architecture/SKILL.md) — AI inventory, controls, transparency, and evaluation evidence.
- [Privacy and Data Governance](../privacy-data-governance/SKILL.md) — GDPR duties that apply alongside both acts; see [EU GDPR Engineering Scoping](../privacy-data-governance/references/eu-gdpr-engineering-scoping.md).
- [Web Accessibility Review](../web-accessibility-review/SKILL.md) — European Accessibility Act scoping and WCAG evidence.
- [Marketplace Platform Design](../marketplace-platform-design/SKILL.md) — Digital Services Act duties for intermediaries and marketplaces.
- [Digital Services Act Scoping](references/digital-services-act-scoping.md), [NIS2 Directive Scoping](references/nis2-scoping.md), and [EU Data Act Scoping](references/data-act-scoping.md) — draft scoping notes for the DSA, NIS2, and Data Act, added 2026-12-28.
- [Open Source License Review](../open-source-license-review/SKILL.md) — CRA treatment depends on whether open-source activity is commercial.

## Required Inputs

- product description, deliverable form (installed software, mobile app, firmware, hosted service, API), and whether it is made available to EU users or customers, free or paid
- the organization's role for each product: manufacturer, importer, distributor, AI provider, AI deployer
- whether the product connects to a manufacturer-run backend, API, or database that the product needs to function
- open-source components, licensing, and whether any open-source activity is commercial
- AI features: model source, what the system generates or decides, whether outputs are synthetic images, audio, video, or text shown to people, and any use in employment, education, credit, essential services, law enforcement, migration, or safety components
- existing vulnerability intake, incident, SBOM, support-period, and update practices
- the launch date and EU markets

## Safety and Permission Boundaries

- This skill is R0 guidance. Submitting a report to ENISA or a national authority, affixing CE marking, signing a declaration of conformity, registering an AI system, publishing a support-period statement, and contacting a regulator are consequential external actions (R3) and need explicit authorization and qualified review immediately before.
- Do not state in documents, marketing, contracts, or security questionnaires that a product "is CRA compliant" or "AI Act compliant" without a completed, reviewed assessment. Record "triaged on date, classification pending review" instead.
- Reports can contain exploit details, customer data, and personal data. Share them only through the official channel, with minimum data, and never paste them into a vault note or an AI chat that is not approved for them.
- Regulation texts are amended and supplemented by delegated acts, guidance, and standards. Treat summaries, including this one, as leads and cite the official text and date.

## Workflow

1. Establish scope facts: product, forms, EU availability, roles, and launch date. Where several products exist, triage each separately.
2. CRA applicability. The CRA covers products with digital elements: software or hardware, and their remote data-processing solutions, that are made available on the EU market. A mobile app that needs the manufacturer's own API or database is treated with that service as a remote data-processing solution (recital 11). Stand-alone cloud services provided as a service fall under the NIS2 Directive rather than the CRA (recital 12). Non-commercial open-source software is outside the manufacturer duties, and the commercial-or-not question depends on the activity, not only on how it was funded (recital 18). Record the basis for "in scope", "out of scope", or "needs legal review".
3. If the CRA applies, split the work by date:
   - Now (since 2026-09-11): have a working route to notify actively exploited vulnerabilities and severe incidents through the ENISA Single Reporting Platform: an early warning within 24 hours of becoming aware, a notification within 72 hours, and a final report within 14 days after a corrective measure is available (vulnerabilities) or within one month of the 72-hour notification (severe incidents). Name an owner, an on-call path, a decision rule for "actively exploited" and "severe", an account on the platform created under authorization, and a rehearsal. Reporting covers products already on the market.
   - By 2027-12-11: essential cybersecurity requirements, vulnerability handling, security-update provision, documentation, conformity assessment, and CE marking. Plan an SBOM that covers at least top-level dependencies (Annex I, Part II), a support period normally of no less than five years unless the product's lifetime is shorter (recital 60), a risk assessment, and a coordinated vulnerability disclosure policy. Check the product category: important and critical products need stronger conformity routes, possibly a notified body.
4. AI Act applicability. Inventory every AI system and model used: built, fine-tuned, or integrated through an API. Decide the role per system (provider, deployer, or both) and whether it is general-purpose AI, a prohibited practice, a high-risk use, a system with transparency duties, or minimal risk.
5. If the AI Act applies, split the work by date:
   - Now: no prohibited practice (including the ones applying from 2026-12-02); AI literacy duties as currently worded (the Digital Omnibus amended some provisions, so confirm the current text); transparency duties for systems that interact with people or generate synthetic audio, image, video, or text (Article 50); for a generative system placed on the market before 2026-08-02, the marking duty has a transition deadline of 2026-12-02. If the product integrates a general-purpose model from a vendor, record the vendor's documentation and the downstream duties that stay with the integrator.
   - By 2027-12-02 and 2028-08-02: high-risk obligations (risk management, data governance, logging, human oversight, accuracy and robustness, conformity assessment, registration) for Annex III and Annex I systems respectively. Re-check these dates; they were already moved once.
6. Route evidence to the supporting skills and assign each obligation an owner, a due date, a source citation, and a verification date. Use the [Technology ADR template](../../60-Templates/Technology%20ADR.md) for a material choice such as "treat as in scope" versus "withdraw from the EU market".
7. Put re-review triggers on the record: a delegated act or guidance, a harmonised standard, a classification change, a new AI feature, a new product form, or a reported incident.

## Stopping Conditions

Stop and obtain qualified legal or regulatory review when classification is unclear, when a high-risk or important-product category may apply, when a notification deadline is running, when a regulator or customer asks for a conformity claim, or when a source conflicts with this skill.

## Required Output

- applicability record per product and per act: scope basis, role, classification, dates, status (in scope, out of scope, needs review), reviewer, and verification date
- obligation register with owner, evidence, due date, and source
- CRA reporting runbook outline (who decides, who reports, clocks, data handling) and rehearsal result, when the CRA applies
- AI system inventory with role, risk class, transparency duties, and vendor documentation, when the AI Act applies
- open questions for qualified reviewers and the next re-check date

## Completion Gate

Do not call a product EU-ready until the applicability record is reviewed by a qualified person, every dated duty already in force has a tested process and owner, upcoming deadlines are scheduled, no public claim exceeds the reviewed evidence, and the official sources were re-checked within the review window.

## Conditional Reference

Read [EU Product Regulation Evidence](references/eu-product-regulation-evidence.md) when citing CRA or AI Act dates, reporting clocks, or scope text.

When the product stores or publicly disseminates user-supplied information, is a cloud, hosting, managed, marketplace, search, or social service, or is a hosted service or connected-device app offered in the EU, also read the matching scoping note: [Digital Services Act Scoping](references/digital-services-act-scoping.md), [NIS2 Directive Scoping](references/nis2-scoping.md), or [EU Data Act Scoping](references/data-act-scoping.md).
