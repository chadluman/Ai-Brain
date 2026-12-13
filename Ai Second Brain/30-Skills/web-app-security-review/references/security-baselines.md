# Web Security Baselines

Verified 2026-10-21; OWASP Top 10:2025 entry verified 2026-12-13. Recheck the stable versions and advisories before each material review.

## Source Roles

- [OWASP ASVS](https://asvs.owasp.org/) provides a testable set of technical security requirements for web applications and services. Version 5.0.0 was the stable release verified on 2026-10-21 and was published 2025-05-30.
- [ASVS downloads](https://asvs.owasp.org/downloads/) links the stable version, fixed release files, and canonical GitHub branches. Use the stable release rather than the changing default branch.
- [OWASP ASVS GitHub](https://github.com/OWASP/ASVS) is the canonical source repository. Its default branch can contain in-progress work.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) provides practical topic guidance. Its [ASVS index](https://cheatsheetseries.owasp.org/IndexASVS) maps cheat sheets to ASVS 5.0.x sections.
- [OWASP Top 10:2025](https://owasp.org/Top10/2025/) is the current edition (the eighth) of OWASP's awareness document for web application risk. The [introduction](https://owasp.org/Top10/2025/0x00_2025-Introduction/) lists the ten categories and the changes from 2021: Security Misconfiguration moved from #5 to #2; Software Supply Chain Failures (A03) widens A06:2021 Vulnerable and Outdated Components to dependencies, build systems, and distribution; SSRF folded into A01 Broken Access Control; A07 and A09 were renamed (Authentication Failures; Security Logging and Alerting Failures); and A10 Mishandling of Exceptional Conditions is new (24 CWEs covering improper error handling, logic errors, and failing open). OWASP picked eight categories from contributed data (over 2.8 million applications, 589 CWEs analyzed) and two from a community survey, and caps each category at 40 CWEs.
- [NIST SSDF 1.1, SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final) supplies high-level practices for preparing the organization, protecting software, producing well-secured software, and responding to vulnerabilities across the SDLC.
- [CISA Secure by Design](https://www.cisa.gov/securebydesign) supplies product-level secure-by-design and secure-by-default principles.

## Application Rules

- The Top 10 ranks risk categories for awareness and prioritization. It has no testable requirements, so map each finding to an ASVS 5.0.0 requirement and a CWE, and record the Top 10 edition beside the category (for example `A03:2025`), because category numbers and names change between editions.
- ASVS is the technical verification spine; choose and document applicable requirements rather than citing the whole standard vaguely.
- Cheat sheets explain implementation topics but do not replace a threat model or verification.
- NIST SSDF addresses lifecycle and organizational practice; it does not replace detailed application controls.
- CISA principles inform ownership and safe defaults; they are not a line-by-line test plan.
- Include the ASVS version in requirement identifiers because identifiers can change between releases.

