# Privacy Evidence

Verified: 2026-10-21. Privacy Framework 1.1 status re-checked 2026-12-14. The other bullets were not re-fetched on that date.

## Standards and Authoritative Guidance

- [W3C Privacy Principles](https://www.w3.org/TR/privacy-principles/), a W3C Statement dated 2025-05-15, covers purpose limitation, minimization, transparency, meaningful consent and withdrawal, recognition, and accountability for web information flows.
- [NIST Privacy Framework 1.1](https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final) (CSWP 40, published 2026-12-08, accessed 2026-12-14) is final. The [NIST announcement](https://www.nist.gov/news-events/news/2026/12/nist-finalizes-update-privacy-framework-releases-version-11) describes it as a voluntary tool, aligned more closely with Cybersecurity Framework 2.0, with a new section on enabling innovation through privacy risk management. It does not by itself create a legal duty. [Privacy Framework 1.0](https://www.nist.gov/privacy-framework/privacy-framework) remains the prior version; do not cite 1.1 as still in draft.
- [FTC Privacy and Security guidance](https://www.ftc.gov/business-guidance/privacy-security) emphasizes collecting only what is needed, protecting it, and disposing of it securely. It is United States regulatory guidance, not a global compliance checklist.
- [EU General Data Protection Regulation](https://eur-lex.europa.eu/eli/reg/2016/679/oj) is the official legal text for Regulation (EU) 2016/679. Applicability and interpretation require qualified legal review.
- [OWASP User Privacy Protection Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html) supplies engineering mitigations for privacy and anonymity risks but does not establish legal compliance.

## Interpretation Boundaries

- Privacy is contextual and includes collection, inferences, recognition, manipulation, interruption, and flows toward people, not only confidentiality.
- De-identification claims require a threat model for linkage and auxiliary data. Hashing a stable identifier generally preserves linkability.
- A policy document cannot compensate for unnecessary collection or inaccessible controls. Verify actual data flows.
- Laws, regulatory interpretations, app-store rules, and vendor terms change; re-verify them for the product, users, and jurisdictions.
