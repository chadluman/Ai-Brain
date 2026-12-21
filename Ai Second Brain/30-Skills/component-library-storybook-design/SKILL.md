---
name: component-library-storybook-design
description: Design, build, document, test, and govern a shared UI component library with Storybook, including composable component APIs, design tokens and theming, living documentation, per-component accessibility and visual regression testing, semantic versioning and package publishing, deprecation migrations, and cross-team adoption. Use after design-system-selection when implementing or maintaining a shared component library.
---

# Component Library and Storybook Design

## Outcome

Deliver a maintainable, accessible, versioned UI component library backed by Storybook living documentation, automated accessibility and visual regression checks, and a predictable release and migration process that consuming teams can adopt safely.

## Required Inputs

- design-system layer decisions from [Design System Selection](../design-system-selection/Design%20System%20Selection.md) (headless primitives, styling approach, framework targets)
- target consumers: single app vs multi-app monorepo vs externally published npm package(s)
- accessibility baseline (e.g., WCAG 2.2 AA) and theming requirements (light, dark, high-contrast, brand themes)
- browser/framework version support matrix and bundle-size/tree-shaking constraints
- release cadence, ownership model (centralized vs federated), and visual-testing CI budget

## Safety and Permission Constraints

- Do not build a custom component library when a single app needs only local components; premature packaging creates maintenance drag without reuse payoff.
- Never ship custom interactive widgets (dialogs, comboboxes, menus, tabs, tooltips) that break keyboard navigation, focus management, or ARIA semantics; prefer audited headless primitives when available and verify every interactive component against [Web Accessibility Review](../web-accessibility-review/Web%20Accessibility%20Review.md).
- Treat Storybook addons, visual-testing SaaS integrations, and package-publishing tooling as third-party dependencies requiring exact-version review.
- Publishing packages to npm or private registries, uploading visual snapshots to external SaaS services, and deprecating/removing public component APIs affecting live apps are R2/R3 actions requiring explicit authorization, changelog review, and verification that no internal secrets or proprietary data leak into Storybook static builds.

## Workflow

1. **Define library scope and package boundaries:** Separate foundational design tokens, core UI primitives, and product-specific composite components. Enforce clean entrypoints, explicit `peerDependencies` (e.g., React), ESM/CJS exports, TypeScript declarations, and tree-shaking (`sideEffects: false` where accurate).
2. **Design composable, predictable component APIs:** Favor composition (slots/children, compound components, native HTML prop forwarding, ref forwarding) over bloated boolean-prop explosions. Keep naming, event handlers, controlled/uncontrolled state patterns, and error/disabled states consistent across every primitive.
3. **Model design tokens and theming cleanly:** Organize tokens in layers (primitive palette -> semantic role tokens -> component tokens) exposed via CSS custom properties so light, dark, high-contrast, and brand themes switch without duplicating component logic or breaking contrast ratios.
4. **Author Storybook stories as living specs and edge-case catalogs:** Write stories covering default states, all variants, loading/empty/error states, long/RTL/truncated text, keyboard focus states, and dark/high-contrast themes. Keep stories deterministic (mock clocks, network calls, and random IDs) so snapshots never flake.
5. **Automate per-component accessibility and interaction checks:** Pair Storybook interaction tests with automated axe accessibility assertions on every story, then supplement with manual keyboard and screen-reader checks for complex interactive patterns.
6. **Add visual regression testing with disciplined baselines:** Capture visual snapshots of Storybook stories in CI (using Storybook visual testing, Playwright screenshots, or an approved visual-diff service). Pin fonts, viewport widths, and animations disabled during capture so diffs reflect real UI regressions rather than rendering jitter.
7. **Govern versioning, releases, and breaking-change migrations:** Follow Semantic Versioning 2.0.0 strictly (major for breaking prop/token/visual contract changes, minor for backward-compatible additions, patch for fixes). Automate changelogs and release notes (e.g., Changesets). For breaking changes, ship deprecation warnings, migration guides, and codemods where feasible before removal.
8. **Support cross-team adoption and contribution:** Document contribution criteria (when a component belongs in the shared library vs local app code), RFC/design-review gates, and support/ownership expectations so the library neither stalls nor turns into a dumping ground.

## Stopping Conditions

- Stop if the proposed component library has only one consumer and no near-term multi-app reuse or strict design-governance need.
- Stop before publishing a package version (R3) if TypeScript types, tree-shaking, accessibility checks, visual diffs, or SemVer bump classification have not been verified.
- Stop if Storybook static builds expose internal API endpoints, proprietary fixtures, or credentials intended to stay private.

## Required Outputs and Evidence

- Component library architecture & package-boundary spec (tokens, primitives, exports, peerDependencies)
- Component API conventions and token/theming hierarchy (light/dark/high-contrast)
- Storybook story coverage matrix (states, edge cases, interaction tests, a11y checks, visual baselines)
- Semantic Versioning, release automation, deprecation policy, and contribution/governance guide

## References

- [Component Library and Storybook Design Evidence](references/component-library-storybook-design-evidence.md)
- [Design System Selection](../design-system-selection/Design%20System%20Selection.md)
- [Web Accessibility Review](../web-accessibility-review/Web%20Accessibility%20Review.md)
- [Frontend Testing Practice](../frontend-testing-practice/Frontend%20Testing%20Practice.md)
