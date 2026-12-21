# Frontend Testing Practice Evidence

Verified: 2026-12-21

## Verified Primary-Source Facts

- [Vitest Getting Started Guide](https://vitest.dev/guide/) documents Vitest as a Vite-powered testing framework for unit and component testing with fast watch/CI execution.
- [React Testing Library Introduction](https://testing-library.com/docs/react-testing-library/intro/) documents React Testing Library built on top of `@testing-library/dom` to test React components through rendered DOM nodes rather than component internals.
- [Mock Service Worker (MSW) Documentation](https://mswjs.io/docs/) documents MSW as a network-interception API mocking library working across both browser and Node.js environments from a single standalone handler definition.
- [Playwright Introduction](https://playwright.dev/docs/intro) documents Playwright Test as an end-to-end testing framework bundling a test runner, assertions, browser-context isolation, parallelization, and cross-browser support across Chromium, WebKit, and Firefox locally and in CI.
- [Playwright Accessibility Testing Documentation](https://playwright.dev/docs/accessibility-testing) documents integrating automated accessibility scans (via axe-core) into Playwright tests to detect common WCAG violations automatically.

## Engineering Recommendations and Interpretation Boundaries

- **Separating verified facts from recommendations:** Vendor documentation specifies runner APIs, DOM queries, network interception, and axe integration. Prioritizing `getByRole`/`getByLabelText` over CSS selectors, failing on unhandled MSW requests, forbidding arbitrary sleeps, capping CI retries, and reserving Playwright E2E for critical journeys rather than every UI permutation are engineering recommendations for maintainability and low flake rates.
- **jsdom/happy-dom vs real browser:** Simulated DOM environments do not implement full CSS layout, media queries, focus rings, or browser networking; validate layout-dependent, focus-sensitive, or cross-browser behaviors in real browser runners (Playwright or Vitest browser mode).
- **Accessibility automation ceiling:** Automated axe scans in RTL or Playwright catch only a subset of accessibility defects; they supplement rather than replace manual keyboard and screen-reader testing.
- **Job-market context (Dec 2026):** Hands-on frontend automated testing (Vitest/Jest, Testing Library, Playwright/Cypress, a11y checks) appeared in 12/15 Frontend listings, 6/15 Full-Stack listings, and 3/3 QA Automation listings, extending the vault's strategy-level `test-strategy-design` skill into practical implementation.
