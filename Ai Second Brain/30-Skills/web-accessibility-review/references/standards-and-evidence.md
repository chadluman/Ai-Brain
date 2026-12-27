# Accessibility Standards and Evidence

Verified 2026-10-21; regulation dates and measurement sources verified 2026-12-13; European Accessibility Act scoping verified 2026-12-27; ARIA rules and keyboard-interface references verified 2026-12-24. Recheck before a new compliance baseline or major release.

## Source Roles

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) is the versioned W3C Recommendation used for normative web-content accessibility requirements.
- [What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/) explains the nine criteria added since WCAG 2.1 and notes that 4.1.1 Parsing was removed.
- [WAI-ARIA 1.2](https://www.w3.org/TR/wai-aria-1.2/) normatively defines accessibility roles, states, and properties.
- [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) provides patterns, keyboard interaction, accessible-name guidance, and examples.
- [APG introduction](https://www.w3.org/WAI/ARIA/apg/about/introduction/) explicitly distinguishes WCAG and ARIA as normative standards from APG as informative guidance.
- [W3C `aria-practices` repository](https://github.com/w3c/aria-practices) is the official source repository linked from the APG publication. Treat examples as illustrative, not as automatically production-ready components.
- [W3C Using ARIA](https://www.w3.org/TR/using-aria/) (W3C Discontinued Draft, 2026-02-24) retains the classic rules of ARIA (including the First Rule of ARIA: prefer native HTML elements) for historical reference while pointing authors to HTML-AAM, WAI-ARIA, and APG.
- [APG Developing a Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) documents keyboard focus management and roving `tabindex` patterns for composite widgets.

## Regulation Dates (verified 2026-12-13, not legal advice)

- [ADA.gov fact sheet on the Title II web and mobile app rule](https://www.ada.gov/resources/2024-03-08-web-rule/) says state and local governments must meet WCAG 2.1 Level AA for web content and mobile apps by 2027-04-26 (total population 50,000 or more) or 2028-04-26 (under 50,000, and special district governments).
- [Federal Register 91 FR 20902, 2026-04-20](https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web) is the interim final rule that moved those dates from 2026-04-24 and 2027-04-26. It changed no other provision and says the ongoing Title II duty applies regardless of compliance dates. DOJ says it may publish a proposed rule to reconsider the substance of the 2024 rule.
- Not verified from a primary source: a [secondary tracker](https://digitalaccessibilityindex.com/ada-title-ii-web-rule/) (checked 2026-11-27) reports that the National Federation of the Blind sued DOJ and HHS on 2026-05-21 (D. Md., No. 1:26-cv-02007) to restore the original dates, with no ruling on the merits yet. It also reports that HHS moved its Section 504 web rule dates to 2027-05-11 and 2028-05-10. Check the court docket and the Federal Register before relying on either.
- The European Accessibility Act (Directive (EU) 2019/882) has applied to covered products and consumer services since 28 June 2025. Directive-level scope, microenterprise exemption, transitional measures, and EN 301 549 V4.1.1 status were checked on 2026-12-27 in [European Accessibility Act Scoping](european-accessibility-act-scoping.md). National transposition details were not reviewed.

## Automated-Testing Evidence (verified 2026-12-13)

- [GOV.UK: testing tools on the world's least-accessible webpage](https://accessibility.blog.gov.uk/2017/02/24/what-we-found-when-we-tested-tools-on-the-worlds-least-accessible-webpage/) (2017, public authority): of 143 barriers, 29% were missed by all 10 tools. The best single tool found 37% (errors and warnings) or 41% (including manual-inspection prompts), and the lowest found 17%.
- [Deque Automated Accessibility Coverage Report](https://www.deque.com/automated-accessibility-coverage-report/) (vendor study, axe-core maintainer): 57.38% of 294,958 issues across 13,000+ pages and page states were detected by automated tests, counted by issue volume. Automated issues covered 16 of 50 WCAG 2.1 AA criteria. It is vendor evidence about its own tooling, so label it that way.
- [WebAIM Million 2026](https://webaim.org/projects/million/) (Utah State University, WAVE engine, February 2026 data, last updated 2026-03-30): 95.9% of home pages had detected WCAG 2 failures (94.8% in 2025); 56.1 errors per page; low-contrast text on 83.9% and missing image alt text on 53.1%; ARIA present on 82.7% of pages, which averaged 59.1 errors against 42 without. Only automatically detectable failures are counted, so real conformance is lower.

## Evidence Rules

- Cite the fixed WCAG 2.2 URL when a decision depends on that exact version.
- Cite the relevant success criterion, not only “WCAG compliant.”
- Separate conformance requirements from techniques and example patterns.
- Record the tested content, states, user journeys, browser/device combinations, input methods, and assistive technologies.
- An automated result can prove that a particular detectable rule passed or failed under its test conditions; it cannot establish complete conformance.

