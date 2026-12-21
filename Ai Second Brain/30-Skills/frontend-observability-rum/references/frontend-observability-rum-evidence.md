# Frontend Observability and RUM Evidence

Verified 2026-12-21 from W3C, web.dev, OpenTelemetry, and Sentry official documentation. Vendor tools (such as Sentry) are primary sources for their own SDK behavior and examples to evaluate alongside alternatives.

## Verified Facts (2026-12-21)

- [web.dev — Web Vitals](https://web.dev/articles/vitals) defines Core Web Vitals thresholds evaluated at the 75th percentile of page loads segmented across mobile and desktop: Good LCP <= 2.5 s, Good INP <= 200 ms, and Good CLS <= 0.1.
- [web.dev — Best Practices for Measuring Web Vitals in the Field](https://web.dev/articles/vitals-field-measurement-best-practices) documents field-telemetry pitfalls and practices, including using the `web-vitals` library, capturing page visibility/bfcache transitions, sending beacons reliably on page hide, and avoiding bias from sampling or missing page-lifecycle events.
- [W3C Trace Context Recommendation](https://www.w3.org/TR/trace-context/) defines the interoperable `traceparent` and `tracestate` HTTP headers for propagating distributed trace context across service boundaries.
- [OpenTelemetry JavaScript — Browser Getting Started](https://opentelemetry.io/docs/languages/js/getting-started/browser/) explicitly carries a warning that **"Client instrumentation for the browser is experimental and mostly unspecified"** and requires explicit CORS allowlisting when propagating trace headers to cross-origin APIs.
- [Sentry Browser JavaScript Documentation](https://docs.sentry.io/platforms/javascript/), [Sentry Source Maps](https://docs.sentry.io/platforms/javascript/sourcemaps/), and [Sentry Scrubbing Sensitive Data](https://docs.sentry.io/platforms/javascript/data-management/sensitive-data/) document capturing browser errors and releases, uploading source maps in CI for readable stack traces without serving maps publicly, and scrubbing sensitive data client-side (e.g., `beforeSend`) and server-side.

## Design Recommendations and Tradeoffs

- **Experimental status of OpenTelemetry browser SDK:** Because OpenTelemetry browser instrumentation is still experimental and mostly unspecified, treat it as an opt-in, narrowly scoped correlation layer (e.g., propagating W3C `traceparent` on first-party API fetches) rather than assuming stable, zero-maintenance auto-instrumentation across all browser APIs.
- **Source-map security vs. debuggability:** Uploading source maps privately during CI (using hidden source maps or deleting `.map` files from the public bundle after upload) preserves full stack-trace readability without exposing proprietary source code on public CDNs.
- **Performance overhead and ad-blocker resilience:** Keep RUM SDK payloads minimal, load non-critical instrumentation asynchronously, use non-blocking transport (`navigator.sendBeacon` / `fetch(..., { keepalive: true })`), and ensure telemetry failures or blocked endpoints never break user interactions.
- **Privacy and consent:** Treat RUM payloads as potentially containing personal data (IP addresses, URLs, user agents, error messages). Enforce URL parameter stripping and PII scrubbing by default, and align collection and any session replay with applicable privacy and consent rules.
- **Boundary:** This evidence covers browser RUM and observability patterns only; adopting any telemetry SaaS or SDK requires R2/R3 privacy, security, CSP, and cost review.
