# Component Library and Storybook Design Evidence

Verified: 2026-12-21

## Verified Primary-Source Facts

- [Storybook Documentation](https://storybook.js.org/docs) documents Storybook as an open-source frontend workshop for building, testing, and documenting UI components and pages in isolation, including hard-to-reach states and edge cases without running the entire application.
- [Storybook Visual Testing Documentation](https://storybook.js.org/docs/writing-tests/visual-testing) documents visual regression testing against Storybook stories by capturing snapshots of each story and comparing them against approved baselines to detect unintended visual regressions.
- [Semantic Versioning 2.0.0](https://semver.org/) specifies the normative `MAJOR.MINOR.PATCH` version-numbering contract: increment `MAJOR` for incompatible API changes, `MINOR` for backward-compatible functionality additions, and `PATCH` for backward-compatible bug fixes.

## Engineering Recommendations and Interpretation Boundaries

- **Separating verified facts from recommendations:** Storybook docs specify isolated component workshopping and snapshot comparison workflows, and SemVer 2.0.0 specifies version-number semantics. Guidance on layered CSS-variable design tokens, compound-component APIs over boolean props, avoiding premature extraction for single-app codebases, and pairing automated axe checks with manual keyboard/screen-reader testing are engineering best-practice recommendations.
- **Visual testing determinism:** Visual snapshots are sensitive to OS font rendering, subpixel antialiasing, animations, and dynamic dates; teams must standardize the capture environment (e.g., Linux container or hosted browser runner) and freeze nondeterministic inputs to avoid alert fatigue.
- **Accessibility boundary:** Automated story-level axe checks catch common structural violations (contrast, labels, ARIA attributes) but cannot prove full WCAG 2.2 AA conformance on their own; complex interactive widgets still require manual keyboard and assistive-technology verification.
- **Job-market context (Dec 2026):** Design systems and shared component libraries appeared in 9/15 Frontend listings (Storybook explicitly in 4/15) and 5/15 Full-Stack/Web Platform listings, whereas existing vault coverage (`design-system-selection`) only addressed initial layer selection.
