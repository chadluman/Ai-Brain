---
name: frontend-observability-rum
description: Design or review browser observability and real-user monitoring (RUM) covering Core Web Vitals field telemetry, JS error capture and error boundaries, secure source-map upload, client-to-server trace propagation, PII scrubbing, and release health. Use when instrumenting production web apps; do not collect user telemetry or expose source maps without privacy and access review.
---

# Frontend Observability and RUM

## Outcome

Produce a privacy-safe browser observability architecture that measures real-user Core Web Vitals, captures actionable JavaScript and framework errors with private symbolicated stack traces, correlates critical client requests to backend traces, and tracks release health without degrading page performance or leaking personal data.

Read [frontend observability evidence](references/frontend-observability-rum-evidence.md) before choosing browser tracing SDKs, source-map pipelines, or sampling rates. Use [Observability and SLO Design](../observability-slo-design/SKILL.md) for SLOs, error budgets, and backend telemetry standards, and [Web Performance Plan](../web-performance-plan/SKILL.md) for performance budgets and diagnostic workflows.

## Required Inputs

- critical user journeys, supported browsers/devices, and frontend framework/bundler
- target Core Web Vitals budgets (LCP, INP, CLS at p75 across mobile and desktop) and release-health criteria
- privacy, consent, data-residency, and PII-redaction obligations (including URL query params, form inputs, and session replay rules)
- backend tracing standard (W3C Trace Context `traceparent`) and CORS origins
- CI/CD release pipeline, artifact versioning, and source-map storage/access policy
- telemetry volume budget, sampling limits, and on-call ownership

## Safety and Permission Constraints

- Default to no unnecessary telemetry, session replay, or PII collection: scrub authorization headers, cookies, tokens, emails, form values, and sensitive query parameters client-side (`beforeSend` or equivalent) and server-side before storage.
- Never publish unauthenticated public `.map` files on production CDNs unless source code is intentionally open source; upload source maps privately to the error-tracking backend in CI and strip or restrict public map serving.
- Treat RUM SDKs, OpenTelemetry browser packages, and telemetry SaaS endpoints as untrusted R2/R3 assets requiring version pinning, CSP `connect-src` allowlisting, payload-size review, privacy/consent review, and security review.
- Local instrumentation and staging checks are R0/R2. Enabling production telemetry collection, configuring SaaS ingest keys/auth tokens, changing CORS headers for trace propagation, or enabling session replay in production is R3 and requires explicit authorization and a documented opt-out/rollback path.

## Workflow

1. Instrument Core Web Vitals field telemetry: collect LCP, INP, and CLS (plus diagnostic attribution such as TTFB, FCP, and interaction target/route) using `web-vitals` or an equivalent standards-based collector, segmented by route template, device class, and release version, evaluated at p75.
2. Capture JavaScript and framework errors with boundaries: install global `error` and `unhandledrejection` handlers plus framework error boundaries (such as React Error Boundaries) that render recoverable fallback UI and tag errors with release, route, and anonymized context.
3. Build a private source-map upload pipeline: generate source maps with unique release/debug IDs during CI builds, upload them over authenticated CI channels to the error tracker, and verify that public production assets do not expose raw `.map` files unless intentionally public.
4. Correlate client requests to backend traces selectively: propagate W3C Trace Context (`traceparent`) headers only to first-party or explicitly allowlisted API origins (with strict CORS `Access-Control-Allow-Headers`), noting that OpenTelemetry browser auto-instrumentation remains experimental and should be scoped narrowly and verified under load.
5. Enforce PII scrubbing and sampling controls: strip sensitive URL parameters, headers, and user inputs before export, drop noisy third-party script or browser-extension errors, apply head/rate sampling to stay within budget, and keep telemetry transmission non-blocking (`sendBeacon` / `keepalive`).
6. Track release health and regressions: associate all RUM metrics and errors with immutable release identifiers, monitor crash-free session rate and p75 Web Vitals per release, and feed regressions into release rollback or pause decisions.
7. Verify before production rollout: confirm telemetry bundle overhead, CSP compatibility, zero leaked secrets/PII in captured payloads, symbolicated stack traces from a test error, trace correlation in backend traces, and graceful no-op behavior when telemetry endpoints are blocked or unreachable.

## Completion

Deliver the RUM signal inventory, Core Web Vitals field-reporting schema, error-boundary and symbolication pipeline, trace-propagation and CORS allowlist, PII-scrubbing and sampling policy, release-health alerts, verification evidence, and unresolved risks.
