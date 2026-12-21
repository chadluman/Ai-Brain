---
name: frontend-testing-practice
description: Implement and maintain practical frontend automated tests using Vitest or Jest with React Testing Library, Mock Service Worker (MSW), Playwright end-to-end tests, automated axe accessibility assertions, visual regression checks, and CI sharding with trace/artifact capture. Use when writing or hardening frontend test suites; use test-strategy-design first for overall test-pyramid allocation.
---

# Frontend Testing Practice

## Outcome

Build a fast, low-flake, user-centric frontend test suite spanning unit/component tests, network-boundary mocks, browser end-to-end journeys, automated accessibility assertions, visual regression basics, and reproducible CI execution with diagnostic artifacts.

## Required Inputs

- overall test allocation and critical user journeys from [Test Strategy Design](../test-strategy-design/Test%20Strategy%20Design.md)
- frontend framework, build toolchain (e.g., Vite, Next.js), and runtime environments (jsdom/happy-dom vs real browser)
- API contracts and auth/session boundaries to mock in component tests vs exercise in E2E
- accessibility baseline (e.g., WCAG 2.2 AA) and target browser matrix (Chromium, Firefox, WebKit)
- CI runner constraints (parallelism, sharding budget, artifact retention)

## Safety and Permission Constraints

- Never run E2E suites or destructive browser tests against production environments or live customer data. Use isolated ephemeral or staging environments with disposable test accounts and dummy data; running against live/shared environments is an R3 action requiring explicit authorization.
- Never commit test account passwords, session cookies, API tokens, or Playwright `storageState` auth files to Git. Inject test credentials via CI secrets and gitignore generated auth states, traces, and screenshots.
- Treat test runners, browser binaries, MSW, axe plugins, and visual-diff SaaS tools as third-party dependencies requiring exact-version review.
- Do not weaken assertions, add arbitrary `sleep`/`waitForTimeout` delays to mask races, or silence failing tests to force green CI; fix the underlying synchronization or test-isolation defect.

## Workflow

1. **Match test layer to risk without duplicating coverage:** Keep pure logic (formatters, reducers, validation schemas) in fast unit tests; verify UI behavior, state transitions, and error/loading states in component tests; reserve browser E2E tests for critical multi-page user journeys, auth flows, routing, and real-browser layout/integration behavior.
2. **Write user-centric component tests (Vitest/Jest + React Testing Library):** Query elements by accessible roles, labels, and visible text (`getByRole`, `getByLabelText`, `getByText`) rather than CSS classes, internal component state, or private props. Use `userEvent` over raw `fireEvent` so keyboard and pointer semantics match real users, and avoid brittle full-DOM snapshot tests.
3. **Mock network boundaries cleanly with MSW:** Intercept HTTP/GraphQL requests at the network boundary using Mock Service Worker (MSW) with default happy-path handlers and per-test `server.use(...)` overrides for 4xx/5xx, timeout, and empty-state scenarios. Reset handlers after every test (`server.resetHandlers()`) and fail on unhandled requests so unexpected network calls surface immediately.
4. **Build resilient Playwright E2E tests:** Use role- and label-based locators with Playwright's auto-waiting assertions (`expect(locator).toBeVisible()`) instead of manual sleeps or brittle XPath/CSS selectors. Isolate state per test (fresh browser context, seeded test data, independent accounts) so tests run safely in parallel and in any order.
5. **Embed automated accessibility assertions:** Run automated axe checks in component tests and Playwright E2E pages (`@axe-core/playwright`) to catch missing labels, contrast failures, duplicate IDs, and invalid ARIA early. Track known exceptions explicitly with owners and pair automation with manual keyboard/screen-reader checks via [Web Accessibility Review](../web-accessibility-review/Web%20Accessibility%20Review.md).
6. **Add targeted visual regression checks:** Capture deterministic visual snapshots only on stabilized surfaces (e.g., core component stories or key landing/checkout layouts) with fixed viewports, masked dynamic timestamps/avatars, and disabled animations.
7. **Configure CI sharding, flake control, and diagnostic artifacts:** Run unit/component tests on every PR; shard Playwright suites across CI workers when runtime exceeds target feedback budgets. Enable trace capture (`trace: "on-first-retry"`), failure screenshots, and HTML reports as CI artifacts so flakes and failures are debugged from evidence rather than guesswork.

## Stopping Conditions

- Stop if proposed E2E tests target production URLs, real payment gateways, or real user accounts without an isolated sandbox and explicit R3 authorization.
- Stop if test auth fixtures (`storageState`, tokens, cookies) are staged for Git commit.
- Stop and investigate root cause when a test requires arbitrary sleeps or retries > 1 to pass consistently.

## Required Outputs and Evidence

- Frontend test architecture table mapping unit, component (Vitest/Jest + RTL + MSW), E2E (Playwright), accessibility (axe), and visual checks to triggers (local, PR, nightly)
- Network-mocking and test-data isolation strategy (MSW handler lifecycle + E2E state isolation)
- CI pipeline config summary: browser matrix, sharding plan, retry policy, and trace/screenshot artifact retention
- Executed verification evidence (commands run and pass/fail counts) before claiming coverage is active

## References

- [Frontend Testing Practice Evidence](references/frontend-testing-practice-evidence.md)
- [Test Strategy Design](../test-strategy-design/Test%20Strategy%20Design.md)
- [Web Accessibility Review](../web-accessibility-review/Web%20Accessibility%20Review.md)
- [Component Library and Storybook Design](../component-library-storybook-design/Component%20Library%20and%20Storybook%20Design.md)
- [CI-CD and Release Design](../ci-cd-release-design/CI-CD%20and%20Release%20Design.md)
