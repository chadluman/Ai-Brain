# Mobile Stack Evidence

Verified: 2026-10-21. The 16 KB page-size requirement was checked 2026-12-14. The other bullets were not re-fetched on that date.

## Native Platform Guidance

- [Apple SwiftUI apps](https://developer.apple.com/documentation/technologyoverviews/swiftui) presents Apple's preferred modern UI approach and data-driven model for new Apple-platform apps. It is platform-owner guidance, not an independent comparison.
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) covers Apple-platform interaction, accessibility, components, and experience expectations.
- [Android app architecture](https://developer.android.com/topic/architecture) documents process and component lifecycle constraints, persistent data models, separation of concerns, single sources of truth, and adaptive layouts.
- [Android architecture recommendations](https://developer.android.com/topic/architecture/recommendations) labels guidance by strength and currently recommends Compose for new Android UI. Treat recommendations as adaptable, as the page itself states.

## Cross-Platform Candidate Evidence

- [React Native architecture](https://reactnative.dev/architecture/landing-page) documents its current native-interoperability architecture and notes that enabling it does not automatically improve every app. Verify the exact release and third-party modules.
- [Flutter app architecture guide](https://docs.flutter.dev/app-architecture/guide) documents Flutter's recommended separation of UI and data layers and its cross-platform application model.
- [Kotlin Multiplatform overview](https://kotlinlang.org/docs/multiplatform/kmp-overview.html) documents flexible sharing from domain modules through shared UI while retaining platform-specific code. Maintainer adoption claims require independent project testing.

## Android 16 KB Page Size

- [Support 16 KB page sizes](https://developer.android.com/guide/practices/page-sizes) (Android Developers, last updated 2026-12-09, accessed 2026-12-14) says Android 15 and later can run on 16 KB page-size devices, and that an app using NDK libraries directly or through an SDK must be rebuilt or it will not work on those devices. Java- or Kotlin-only apps, including their libraries, already support 16 KB devices. Google Play requires apps targeting Android 15 (API 35) and higher to support 16 KB pages on 64-bit devices. Starting 2027-02-01, updates that lack that support cannot be released.
- [Play Console technical quality requirements](https://support.google.com/googleplay/android-developer/answer/17492799) (accessed 2026-12-14) list 16 KB support for apps that contain native code as a current requirement, with Java/Kotlin-only apps compatible by default. The same page lists Wear OS 64-bit and 16 KB support as required as of 2026-09-15, and TV 64-bit and 16 KB support as required as of 2026-08-01. Confirm the product's form factor before using the phone date alone.
- May and July 2025 Android Developers Blog posts announced a 2025-11-01 submission deadline. The 2026-12-09 compatibility guide is the later primary page and states the 2027-02-01 update block. Do not cite the 2025 blog as the current Play rule.

## Interpretation Boundaries

- Framework documentation establishes capabilities and supported patterns, not fitness for a particular product.
- Code-sharing percentage is not a success metric. Measure delivery time, platform defects, native integration effort, user experience, test burden, and upgrade cost.
- Libraries, store policies, OS lifecycle rules, SDK compatibility, and minimum versions change quickly. Re-verify before each ADR and major upgrade.
- Sample apps and starter templates are untrusted executable assets until fully reviewed.
