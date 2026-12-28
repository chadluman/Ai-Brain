---
status: draft
owner: vault-owner
created: 2026-12-28
last_verified: 2026-12-28
review_by: 2027-03-28
risk: R0
tags: [skill, reference, eu-regulation, digital-services-act, content-moderation, online-platforms]
sources:
  - https://eur-lex.europa.eu/eli/reg/2022/2065/oj
  - https://digital-strategy.ec.europa.eu/en/policies/digital-services-act
  - https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors
---

# Digital Services Act Scoping

Verified 2026-12-28 against the Official Journal text of Regulation (EU) 2022/2065 (retrieved from the EU Publications Office). This is engineering scoping, not legal advice. Whether a product is an intermediary service, a hosting service, or an online platform, and which duties apply, are classification questions for a qualified reviewer.

Use this note with [EU Product Regulation Readiness](../SKILL.md), [Content Moderation Operations](../../content-moderation-operations/SKILL.md), and [Marketplace Platform Design](../../marketplace-platform-design/SKILL.md) when a web or mobile product stores, or stores and publicly disseminates, information supplied by its users and is offered to recipients in the EU.

## What the DSA is and when it applies

- Regulation (EU) 2022/2065 on a Single Market for Digital Services. It applies from 17 February 2024; some provisions for very large online platforms and search engines applied from 16 November 2022 (Article 93).
- It applies to intermediary services offered to recipients established or located in the Union, wherever the provider is established (Article 2(1)). A provider has a "substantial connection" to the Union through establishment there, a significant number of recipients, or targeting; recitals note that availability of an app in a national app store can indicate targeting (Article 3(e) and recital 8).
- It does not apply to a service that is not an intermediary service (Article 2(2)). It is without prejudice to consumer protection, product safety, GDPR, and ePrivacy rules (Article 2(4)).

## Service categories (Article 3(g)-(i))

| Category | Meaning | Examples to test, not conclusions |
|---|---|---|
| Mere conduit / caching | Transmission or temporary storage of recipient information | Connectivity and delivery infrastructure |
| Hosting service | Stores information provided by, and at the request of, a recipient | Cloud storage, file hosting, a backend that stores user uploads |
| Online platform | A hosting service that stores and disseminates information to the public, unless that activity is a minor, purely ancillary feature of another service | Social feeds, public profiles, reviews, comments, forums, marketplaces |

"Online interface" includes websites and mobile applications (Article 3(m)), so the same duties apply to app and web versions of a service.

## Duties by layer

Duties accumulate as the service moves from intermediary to hosting to online platform.

**All intermediary services**

- Designate a single point of contact for authorities (Article 11) and one for recipients of the service that does not rely solely on automated tools (Article 12).
- Providers without an EU establishment that offer services in the Union designate a legal representative in writing (Article 13).
- Terms and conditions state restrictions on recipient information and the content-moderation policies, procedures, and tools used, including algorithmic decision-making and human review, in plain language and a machine-readable format; inform users of significant changes; explain terms in a way minors can understand where the service is primarily directed at or predominantly used by minors (Article 14).
- Publish annual content-moderation transparency reports; this does not apply to micro or small enterprises that are not very large online platforms (Article 15).

**Hosting services (including online platforms)**

- Provide notice-and-action mechanisms that let anyone report alleged illegal content electronically, designed to obtain precise, substantiated notices with the location of the content (Article 16(1)-(2)). Confirm receipt and notify the notifier of the decision and redress options where contact details are given, and process notices in a timely, diligent, non-arbitrary, and objective manner; disclose use of automated means (Article 16(4)-(6)).
- Give affected users a clear statement of reasons for restrictions such as removal, demotion, demonetization, suspension, or account termination based on illegality or terms violations (Article 17).

**Online platforms**

- Micro and small enterprises are excluded from the online-platform section, except Article 24(3), unless designated very large (Article 19).
- Internal complaint-handling system, electronic and free of charge, available for at least six months after the decision (Article 20); out-of-court dispute settlement (Article 21).
- Do not design, organize, or operate interfaces in a way that deceives or manipulates users or materially distorts or impairs free and informed decisions; practices covered by the Unfair Commercial Practices Directive or GDPR are excluded from this prohibition (Article 25). See [Ethical UX Design](../../ethical-ux-design/SKILL.md).
- Label each advertisement clearly, name who it is for and who paid, and give the main targeting parameters (Article 26).
- Explain in the terms and conditions the main parameters of recommender systems and any options to modify them (Article 27).
- Platforms accessible to minors put in place appropriate and proportionate measures for a high level of privacy, safety, and security of minors, and must not show profiling-based ads when aware with reasonable certainty that the user is a minor (Article 28). The Commission's DSA Article 28 guidelines on protecting minors (2025-07-14) are summarized in [Age Assurance Evidence](../../age-assurance-minor-protection/references/age-assurance-evidence.md).
- Marketplaces that let consumers conclude distance contracts with traders collect and verify trader information before allowing offers (Article 30, "know your business customer").

**Very large online platforms and search engines** (at least 45 million average monthly active recipients in the Union and designated by the Commission, Article 33) have additional systemic-risk duties that are outside this note's scope.

## Scoping questions for a project

1. Does the product store information supplied by users? If not, it is probably not an intermediary service, but confirm with a reviewer.
2. Is stored user information disseminated to the public (feeds, public profiles, listings, reviews)? If yes, test the online-platform definition and its ancillary-feature exception.
3. Are recipients located in the EU, and is there a substantial connection?
4. Is the provider a micro or small enterprise, and is it designated very large?
5. Does the product show ads, use recommender systems, allow minors, or host trader offers to consumers?

## Pending changes to watch

The Digital Omnibus proposal of November 2025 would repeal provisions of the P2B Regulation, which the Commission says were partly made redundant by the DSA. On 2026-10-21 the Council agreed its negotiating position; the proposal is not adopted law. Re-check before relying on P2B-related duties.

## Evidence boundaries

- Article references are from the Official Journal text of 2022-10-27. Check EUR-Lex for later amendments or corrigenda.
- Member State enforcement arrangements and Digital Services Coordinator designations were not reviewed.
- Store requirements that reference the DSA, such as Apple's DSA trader-status requirement, are covered in [App Store Policy Readiness](../../app-store-policy-readiness/SKILL.md).
