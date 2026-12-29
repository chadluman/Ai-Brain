# Mobile Release Evidence

Verified: 2026-10-21; Apple and Google deadline items re-verified 2026-12-10 (see [App Store Policy Evidence](../../app-store-policy-readiness/references/app-store-policy-evidence.md))

## Platform Sources

- [Apple App Review](https://developer.apple.com/app-store/review/) routes to current preparation, submission, common issues, agreements, and review criteria.
- [Apple App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) are the current platform-owner criteria for safety, performance, business, design, and legal review. They can change and must be checked at submission time.
- [Android app signing](https://developer.android.com/studio/publish/app-signing) explains mandatory signing, Play App Signing, the distinction between app-signing and upload keys, update continuity, compromise handling, and multi-store considerations.
- [Google Play test tracks](https://support.google.com/googleplay/android-developer/answer/9845334) describes internal, closed, and open testing and current account-specific prerequisites.
- [Android publishing](https://developer.android.com/studio/publish) covers release configuration, signing, release-artifact testing, and distribution options.

## Decision Boundaries

- Platform-owner guidance is authoritative for its store but not proof that a product is safe, accessible, lawful, or appropriate in every region.
- Store review can be delayed or rejected, and an approved build can still fail in production. Plan schedule and operations without assuming review timing or quality assurance.
- Mobile clients update slowly. Backend and data contracts may need compatibility across multiple released versions and offline devices.
- A staged rollout limits exposure but does not provide an instant downgrade for devices that installed a bad version. Keep server-side mitigation and a corrected-build path.

## Android Developer Verification (verified 2026-12-12; 2027 rollout added 2026-12-29)

- [Android developer verification guide](https://developer.android.com/developer-verification/guides): every app installed on a certified Android device must be registered by a verified developer. Enforcement started 2026-09-30 in Brazil, Indonesia, Singapore, and Thailand for installs from Google Play, Galaxy Store, HONOR App Market, OPPO App Market, Palm Store, V-Appstore, and Xiaomi GetApps. Google says it will extend this globally to all apps on certified devices in 2027 and add more third-party stores. The steps are a developer account (existing Play Console, or the Android Developer Console for apps only outside Play), identity verification (organizations also verify their website through Google Search Console), and package-name registration that proves ownership with an APK signed by the app's key. The guide lists three paths: full distribution (identity verified), limited distribution (no ID, up to 50 devices), and unregistered apps that users can install only after enabling the advanced flow.
- [Android developer verification FAQ](https://developer.android.com/developer-verification/guides/faq) (entries dated 2025-09 to 2026-11): it applies to certified devices running Android 8 (API level 26) or later, delivered through Google Play services. Apps installed from non-participating stores or by direct sideloading were not yet blocked in the first phase. ADB installs for development keep working. Apps using Play App Signing are registered automatically. Apps from an organization's managed store on managed devices are exempt. The Android Developer Console full-distribution account has a US$25 fee. The advanced flow is a one-time setup with a one-day waiting period, then device authentication.
- [Android Help: Learn about Android developer verification](https://support.google.com/android/answer/17065026?hl=en): AOSP and non-certified devices are exempt. Verification is done by the `com.google.android.verifier` system service.

- [Android Developers' Blog: Expanding Android developer verification in 2027](https://developer.android.com/blog/posts/android-developer-verification-2027), published 2026-11-19 by Matthew Forsythe, Director of Product Management for Android App Safety (verified 2026-12-29): the global rollout begins in January 2027 with Google Play, Galaxy Store, Honor, Oppo, Xiaomi, Transsion, and Vivo. It then gradually expands to all countries and all installation sources on certified devices over several months. No exact start day or country-by-country schedule is given.
- The same post tells Google Play developers to check package registration status in Play Console and register any unregistered apps, including those they distribute outside Play. Developers who distribute only outside Play use the Android Developer Console. Open-source registry publishers and app distributors have separate registration guides. Student and hobbyist limited distribution accounts share with up to 50 authorized devices. For teams with many apps, Google offers the Android Developer ID Status API and Android Developer Console API to automate registration in CI; review any such integration and its credentials before use, and keep registration itself behind R3 authorization.

### Decision effects

- The signing key now also proves who owns the app for installs outside Play. Losing it, or signing with an unregistered key, can block installs on certified devices, not just updates. Back it up and record custody per the signing workflow above.
- Complete verification and registration before the January 2027 start of the global rollout for any off-Play channel (website APK, alternative store, partner distribution, beta builds sent outside Play testing tracks). Prepare the organization's identity documents and verified website in advance.
- Google sets the rollout and has revised the details several times (FAQ entries were updated as recently as 2026-11-10). Re-check the guide before each release that relies on off-Play distribution.
