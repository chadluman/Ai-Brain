---
name: web-performance-plan
description: Define, measure, diagnose, and maintain user-centered web performance for important journeys. Use for performance budgets, Core Web Vitals work, release gates, or regressions; do not use a single Lighthouse score as proof of real-user performance.
---

# Web Performance Plan

## Outcome

Produce a measurable performance plan tied to real users, critical journeys, representative conditions, release budgets, diagnostic evidence, and ongoing ownership.

Read [metrics and evidence](references/metrics-and-evidence.md) before fixing thresholds or selecting measurement methods.

## Establish the Measurement Model

- Identify critical journeys, page types, user populations, geographies, devices, browsers, networks, cache states, authenticated states, and traffic patterns.
- Set budgets for user outcomes and limiting resources, not only one aggregate score.
- Use current Core Web Vitals as common field indicators: LCP for loading, INP for responsiveness, and CLS for visual stability.
- Segment field results across mobile and desktop and use the 75th percentile for Core Web Vitals evaluation.

Use field data to understand actual experience. Use reproducible lab tests to diagnose and prevent regressions. When field data is unavailable, label lab-based conclusions and plan how representative field evidence will be collected.

Measure field performance over a 28-day rolling window, the window used by the Chrome User Experience Report, so that a single good or bad day does not move the verdict. INP has replaced FID as the responsiveness indicator; do not set FID budgets for new work, and retire FID thresholds in existing plans when they come up for review.

## Diagnose Before Optimizing

- LCP: break down server response, resource discovery, resource transfer, and render delay.
- INP: identify the responsible interaction and separate input delay, callback processing, and presentation delay.
- CLS: identify unexpected shifts and the elements, late resources, fonts, or DOM changes causing them.
- Use TTFB, FCP, long tasks, resource timing, JavaScript execution, network payload, memory, and server traces as diagnostics when relevant.
- Inspect complete user flows and post-load states, not only cold navigation to a landing page.

Prioritize changes by user impact, affected traffic, confidence, engineering cost, and risk. Avoid optimizations that damage accessibility, security, correctness, maintainability, or essential product behavior.

## Budgets and Verification

For each budget record the metric, journey, segment, threshold, percentile, test or field method, environment, owner, and release consequence. Include variance and repeated runs for lab measurements.

Use these as starting defaults to confirm per journey, measured in the field at the 75th percentile over a 28-day window:

- LCP under 2.5 seconds
- INP under 200 milliseconds
- CLS under 0.1

Treat them as budgets to defend, not guarantees: confirm the thresholds and the window against the project's own field data, and record any journey where a different threshold is justified.

If real-user monitoring or analytics is proposed, perform privacy, consent, data-minimization, retention, telemetry, and dependency review before adding a library or endpoint.

## Perceived Responsiveness

Core Web Vitals remain the measurement basis. Use these interaction-feedback heuristics from the Doherty Threshold (see [UX Psychology Principles](../ux-psychology-principles/SKILL.md)) when planning loading and response states:

- Aim for visible feedback to user actions within about 400 ms, even when the underlying work takes longer.
- When content takes longer, show skeleton screens or low-resolution image placeholders that reserve space, which also helps avoid layout shift.
- Progress indicators make waits feel more tolerable; for waits beyond about 10 seconds, add an estimate of remaining time and a description of the current step.
- Optimistic UI can confirm reversible actions immediately, but it must reconcile clearly and visibly if the action later fails.
- Do not make automatic changes so fast that users miss them, and do not add artificial delay to imply thoroughness in a misleading way.

## React Compiler (React and React Native)

For React or React Native apps with measured responsiveness problems caused by unnecessary re-renders, consider React Compiler before adding manual memoization. Verified 2026-12-27:

- React Compiler 1.0 was released as stable on 2025-10-07. It is a build-time tool that memoizes components, hooks, and values automatically, and it works on React and React Native. It works best with React 19 and also supports React 17 and 18. npm `latest` for `babel-plugin-react-compiler` was `1.0.0` on 2026-12-27.
- Diagnose first. Confirm with profiling that re-rendering, not network, data loading, or bundle size, drives the INP or interaction problem. It optimizes re-render work; it is not a loading or bundle-size optimization, so do not expect it to fix LCP.
- Components or hooks that break the Rules of React are skipped, not broken: the compiler leaves them unoptimized and compiles the rest. Compiler diagnostics surface through `eslint-plugin-react-hooks` (`recommended` / `recommended-latest`), which can be run before adopting the compiler.
- Adopt incrementally in existing apps: directory-based Babel `overrides`, opt-in `compilationMode: 'annotation'` with the `"use memo"` directive, `"use no memo"` to exclude code, or runtime gating. Compare field or lab interaction metrics before and after on representative journeys.
- Keep existing manual `memo`, `useMemo`, and `useCallback` until compiled output is verified; the lint rule `preserve-manual-memoization` flags cases where the compiler cannot preserve existing manual memoization.
- The compiler and its build-tool integration are executable build dependencies: pin exact versions and review them under the R2 rules before enabling. Setup differs by toolchain (Babel, Vite, Next.js, React Router, Expo/Metro, Rspack); follow the official installation guide for the project's toolchain, and place the compiler first in the Babel plugin pipeline.

Sources: [React Compiler v1.0](https://react.dev/blog/2025/10/07/react-compiler-1) (2025-10-07), [Introduction](https://react.dev/learn/react-compiler/introduction), [Installation](https://react.dev/learn/react-compiler/installation), [Incremental Adoption](https://react.dev/learn/react-compiler/incremental-adoption), [eslint-plugin-react-hooks](https://react.dev/reference/eslint-plugin-react-hooks), and the npm registry for `babel-plugin-react-compiler`.

## Completion

Deliver the baseline, budgets, field/lab distinction, bottleneck evidence, prioritized actions, regression gates, monitoring plan, data limitations, and re-evaluation triggers. A Lighthouse score may support diagnosis but must not be the sole performance acceptance criterion.

