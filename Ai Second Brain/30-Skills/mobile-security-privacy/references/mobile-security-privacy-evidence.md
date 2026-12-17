# Mobile Security and Privacy Evidence

Verified: 2026-10-21; OWASP MAS currency, store privacy declarations, and app attestation verified 2026-12-17

## Verification Baseline

- [OWASP Mobile Application Security Verification Standard](https://mas.owasp.org/MASVS/) organizes mobile controls across storage, cryptography, authentication and authorization, network communication, platform interaction, code quality, resilience, and privacy.
- [OWASP Mobile Application Security Testing Guide](https://mas.owasp.org/MASTG/) supplies technical procedures for verifying MASVS controls through applicable tests, techniques, and platform knowledge.
- Currency, verified 2026-12-17: the latest MASVS release is [v2.1.0](https://github.com/OWASP/masvs/releases/tag/v2.1.0) (2024-01-18), which added the MASVS-PRIVACY control group as an app-level privacy baseline that does not replace GDPR or other legal review. The latest MASTG release is [v2.0.0](https://github.com/OWASP/mastg/releases/tag/v2.0.0) (2026-06-30), the first stable release of the modular v2 guide with atomic tests linked to MASVS and MASWE weaknesses. Cite exact MASVS control IDs and MASTG test IDs with the release used.
- [OWASP MASTG testing tools](https://mas.owasp.org/MASTG/tools/) warns that tool output can contain false positives and false negatives, compatibility varies, and a tool does not provide a conclusive security result. Tools listed there remain untrusted executable assets until individually reviewed.

## Android Platform Evidence

- [Android security checklist](https://developer.android.com/privacy-and-security/security-tips) describes platform sandboxing, permissions, secure framework facilities, authentication considerations, and application security checks.
- [Android security best practices](https://developer.android.com/privacy-and-security/security-best-practices) covers private storage, safe inter-app sharing, URI grants, WebView risks, permissions, network security, dependency updates, and other implementation controls.
- [Android privacy guidance](https://developer.android.com/privacy-and-security/about) emphasizes data minimization, permissions, user transparency, and current platform privacy behavior.

## Apple Platform Evidence

- [Apple Platform Security: Data Protection overview](https://support.apple.com/guide/security/data-protection-overview-secf6276da8a/web) documents per-file platform encryption and data-protection classes. Automatic platform protection does not decide which data the app should store or expose.
- [Apple Platform Security: App security overview](https://support.apple.com/guide/security/app-security-overview-sec35dd877d0/web) describes code signing, sandboxing, distribution, notarization, and mediated data access as platform layers.
- [Apple Keychain Services](https://developer.apple.com/documentation/security/keychain-services) is the official developer boundary for storing passwords, keys, certificates, and other small secrets on Apple platforms. Access policy and lifecycle still require project design and testing.

## Store Privacy Declarations

Verified 2026-12-17. These are vendor primary sources for each store's own requirements; recheck them at every release.

- [Apple privacy manifest files](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files): apps and third-party SDKs record collected data types, tracking use, tracking domains, and required-reason API use in a bundled property list named `PrivacyInfo.xcprivacy`. Data-collection entries apply on all Apple platforms; required-reason entries apply on iOS, iPadOS, tvOS, visionOS, and watchOS. When `NSPrivacyTracking` is true, `NSPrivacyTrackingDomains` lists tracking domains, and requests to them fail until the user grants App Tracking Transparency permission.
- [Apple: Describing use of required reason API](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api): since 2024-05-01, App Store Connect does not accept apps that use a required-reason API without declaring an approved reason. Each executable or dynamic library that uses one needs the declaration in its own bundle's manifest; an SDK cannot rely on the app's manifest. Declared reasons limit how the API and derived data may be used, and fingerprinting is not allowed even with tracking permission. Apple updates the API and reason list over time.
- [Apple third-party SDK requirements](https://developer.apple.com/support/third-party-SDK-requirements/): a named list of commonly used SDKs must ship a privacy manifest when a new app includes one or an update adds one, and a signature when used as a binary dependency; any version and any repackaging of a listed SDK is covered. The list includes cross-platform runtimes and plugins such as `hermes`, Flutter and several Flutter plugins, Capacitor, Cordova, and many Firebase and Facebook SDK modules, so React Native, Flutter, and hybrid apps are in scope.
- [Apple: Verifying the origin of your XCFrameworks](https://developer.apple.com/documentation/xcode/verifying-the-origin-of-your-xcframeworks): Xcode records a binary XCFramework's signing identity and fails the build if a later version is unsigned, invalidly signed, or signed by a different developer. Apple warns an unexplained change can indicate tampering or a compromised build environment; confirm with the provider before accepting it.
- [Apple App Privacy Details](https://developer.apple.com/app-store/app-privacy-details/): privacy details in App Store Connect are required for new apps and updates and must include the practices of integrated third-party code. Xcode can combine SDK privacy manifests into a report that helps prepare these details, but the developer remains responsible for accuracy.
- [Google Play Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469): every app on Play closed, open, or production tracks must complete the form, even if it collects no data, including data handled by third-party SDKs and whether users can request data deletion. Apps active only on internal testing are exempt. Google states that only the developer can make the declaration and that discrepancies with app behavior can lead to enforcement. Use the [Google Play SDK Index](https://play.google.com/sdks) to find SDK providers' published Data safety guidance, then verify it against observed behavior.

## App and Device Attestation

Verified 2026-12-17. Attestation is a vendor-operated risk signal for the server, not client-side proof of safety.

- [Apple: Establishing your app's integrity](https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity): App Attest (`DCAppAttestService`) creates a Secure Enclave key per user account per device, has Apple attest it against a server challenge of at least 16 bytes, and then signs sensitive requests as assertions. Check `isSupported` and bypass gracefully when it is false, which means the server cannot require assertions from those clients; most app extension types are unsupported. Retry `serverUnavailable` with the same key. Keys survive app updates but not reinstall, device migration, or backup restore. Apple asks apps with very large daily active user counts to ramp attestation gradually.
- [Apple: Validating apps that connect to your server](https://developer.apple.com/documentation/devicecheck/validating-apps-that-connect-to-your-server): the server validates the certificate chain to Apple's App Attest root, the nonce, App ID hash, key identifier, `counter`, development versus production `aaguid`, and the validation category and bundle version extensions; then it stores the public key and receipt per user and device, keeps development and production pairs separate, and rejects assertions whose counter does not increase or whose challenge does not match. The receipt enables Apple's server-to-server fraud metric for how many keys a device has attested.
- [Google Play Integrity API overview](https://developer.android.com/google/play/integrity/overview) (page updated 2026-12-16): verdicts cover app integrity (unmodified Play-recognized binary), device integrity (`MEETS_BASIC_INTEGRITY`, `MEETS_DEVICE_INTEGRITY`, `MEETS_STRONG_INTEGRITY` tiers, with strong requiring a recent security patch on Android 13+), and account licensing, plus opt-in signals for app access risk, Play Protect, recent device activity, and device recall (beta). Standard requests use a `requestHash` content binding and low latency; classic requests use a `nonce`, cost more latency, data, and battery, and are for infrequent high-value checks. The default quota is 10,000 requests per day across all installs. Google recommends using it with other signals, collecting verdicts without enforcement first, deciding on the backend server, using tiered responses such as allow with limits or challenge instead of a binary deny, and planning backend behavior for a large-scale Play Integrity outage. Use is subject to the Play Integrity API Terms of Service, and Google publishes how the API handles data to help complete the Data safety form.
- Observation, 2026-12-17: the former SafetyNet deprecation-timeline URL now redirects to the Play Integrity overview. Do not design new work on the SafetyNet Attestation API.
- Inference: sideloaded, alternative-store, enterprise, emulator, custom-ROM, and unsupported-device users will fail or lack these verdicts. Decide per flow whether that is acceptable and give legitimate users a recovery path.

## Interpretation Boundaries

- MASVS is a requirements baseline and MASTG is testing guidance; neither certifies an application by itself.
- Root or jailbreak detection, obfuscation, attestation, and anti-tamper controls raise attacker cost but must not move server authorization or financial invariants onto the client.
- Device encryption and sandboxes reduce exposure but do not prevent leaks through backups, UI surfaces, logs, analytics, notifications, screenshots, clipboard, exported components, or compromised runtimes.
- Certificate pinning can create availability and recovery failures. Use it only when the threat model justifies it and key rotation and emergency bypass are safely designed.
- Store privacy labels and policy forms change and are declarations, not independent verification. Recheck at every release and compare them with the actual binary and traffic.

## Re-Review Triggers

- new sensitive data, permission, entitlement, SDK, WebView, deep-link route, or distribution channel
- major OS, MASVS, MASTG, privacy-policy, platform-security, or store-declaration change
- dependency advisory, breach, unexpected endpoint, runtime data mismatch, or security finding
- new fraud threat, regulatory scope, device-attestation requirement, or end-of-life event
- change to Apple's required-reason API list, listed SDKs, or privacy-details rules; change to the Play Data safety form or Play Integrity verdicts, quota, or terms
- new MASVS or MASTG release
