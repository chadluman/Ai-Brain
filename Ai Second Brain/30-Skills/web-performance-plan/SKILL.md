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

## Completion

Deliver the baseline, budgets, field/lab distinction, bottleneck evidence, prioritized actions, regression gates, monitoring plan, data limitations, and re-evaluation triggers. A Lighthouse score may support diagnosis but must not be the sole performance acceptance criterion.

