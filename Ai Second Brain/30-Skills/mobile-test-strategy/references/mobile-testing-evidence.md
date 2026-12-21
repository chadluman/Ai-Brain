# Mobile Testing Evidence

Verified: 2026-10-22; Apple and Android UI-test currency and cross-platform end-to-end framework currency verified 2026-12-17

## Official Platform Sources

- [Apple Xcode testing](https://developer.apple.com/documentation/xcode/testing) describes combining isolated unit tests, integration tests, UI automation, test plans, coverage, performance measurement, and device management.
- [Apple: Adding tests to an Xcode project](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project) now says Swift Testing covers unit and integration tests and UI tests written with `XCUIAutomation` (`@Test` functions marked `@MainActor`, with Record UI Test support). XCTest still covers unit, integration, UI, and performance tests, and performance measurement (`measure`) remains XCTest-only. Both frameworks can coexist in one test bundle, so migrate gradually. Xcode runs UI tests serially and relaunches the runner after a failed UI operation, which re-runs global side effects. (Correction, 2026-12-17: the earlier summary said UI tests required XCTest.)
- Toolchain currency, verified 2026-12-17: the latest Xcode release listed in [Apple's developer releases feed](https://developer.apple.com/news/releases/) is Xcode 27.3 (27C47), released 2026-12-14. Pin the Xcode and simulator runtime versions in CI and record them with test evidence.
- [Apple: Organizing tests into test plans](https://developer.apple.com/documentation/xcode/organizing-tests-to-improve-feedback) supports different suites, configurations, diagnostics, localizations, and cadences without forcing every test into every run.
- [Android testing fundamentals](https://developer.android.com/training/testing/fundamentals) distinguishes host-side local tests from tests instrumented on physical or emulated devices and notes that test size does not map perfectly to execution location.
- [Android: Write automated tests with UI Automator](https://developer.android.com/training/testing/other-components/ui-automator) documents the UI Automator 2.4 Kotlin DSL (`uiAutomator` scope, `onElement` predicates with built-in waits, `waitForStable`, multi-window access, screenshots). It tests from outside the app process, so it can exercise minified release builds and system UI. Google says this API is still under development, so pin the version. [Compose testing](https://developer.android.com/develop/ui/compose/testing) relies on semantics and idle synchronization; the Android-skill install command embedded on that page was not followed or approved.
- [Android testing strategies](https://developer.android.com/training/testing/fundamentals/strategies) recommends many fast, focused tests and fewer broad, high-fidelity tests. Embedded installation instructions for Android agent skills were not followed or approved.
- [Google Play pre-launch reports](https://support.google.com/googleplay/android-developer/answer/9842757) describes automated device crawling and custom tests after artifact upload, including the need for dedicated test credentials rather than official accounts.
- [Google Play: Understanding pre-launch reports](https://support.google.com/googleplay/android-developer/answer/9844487) documents stability, compatibility, performance, accessibility, screenshot, and device evidence while explicitly stating that the report cannot guarantee issue discovery.

## Cross-Platform End-to-End Frameworks (Candidates, Not Approvals)

Verified 2026-12-17 from each project's canonical repository and the npm registry. These are third-party executable assets: each needs exact-version security review, an isolated device or emulator, and dummy data before use. Versions are snapshots.

| Framework | Fit | Currency and license | Review flags |
|---|---|---|---|
| [Maestro](https://github.com/mobile-dev-inc/Maestro) | Black-box flows in YAML through the platform accessibility layer; native, React Native, Flutter, hybrid, and web apps | CLI `cli-2.14.0` (2026-12-14), Apache-2.0, needs Java 17+ | The documented install is a downloaded shell script, which makes it R2. Analytics are on by default until `MAESTRO_CLI_NO_ANALYTICS` is set ([environment variables](https://docs.maestro.dev/maestro-cli/environment-variables)). The CLI ships an MCP server (`maestro mcp`) that lets an agent drive a live device, so apply [Agent Tool Safety](../../agent-tool-safety/SKILL.md) before connecting it. Maestro Cloud uploads binaries and artifacts, which needs data-flow review. |
| [Detox](https://github.com/wix/Detox) | Gray-box end-to-end tests for React Native apps | npm `latest` 20.51.4 (2026-06-16), MIT; 21.0 exists only as alpha and release-candidate builds | The README lists official compatibility only for React Native 0.77 to 0.84, while npm `react-native@latest` was 0.89.1 on 2026-12-15. Verify against the project's exact React Native and Expo SDK versions in a proof of concept before choosing it. |
| [Appium](https://github.com/appium/appium) | WebDriver-protocol automation across platforms through separately installed drivers | `appium@4.1.0` (2026-12-09), Apache-2.0; requires Node `^22.22.2`, `^24.15.0`, or `>=26` | Major version 4 is recent. Drivers and plugins are separate executable packages, each needing its own review and pinning. |

Prefer the platform frameworks (XCUIAutomation with Swift Testing or XCTest, Espresso, Compose testing, UI Automator) when one platform's critical flows can be covered there. Add a cross-platform framework only when shared flows or a team skill constraint justify the extra runtime, dependency, and data-flow surface.

## Decision Boundaries

- Platform documentation supplies supported mechanisms, not a universal suite shape or device count. Product risks and actual users determine coverage.
- Code coverage measures executed code, not assertion quality, missing requirements, realistic state, or user outcomes.
- Crawlers and generated exploration are supplementary. Authentication, custom rendering, hardware, complex state, and uncommon journeys can remain unreachable.
- UI automation is valuable for a small set of critical flows but tends to be slower and more environment-sensitive than focused tests. Diagnose failures before adding retries.
- Store pre-launch and beta results contain external-provider data flows and never replace local, physical-device, accessibility, security, and recovery testing.
