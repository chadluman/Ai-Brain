---
name: mobile-release-operations
description: Plan and review iOS and Android signing, store accounts, build identity, test tracks, review materials, staged rollout, crash monitoring, rollback, policy, privacy, and update continuity. Use after a mobile stack is selected and before distributing any build.
---

# Mobile Release Operations

## Outcome

Create a reproducible, least-privilege mobile release path that protects long-lived signing and account identity, tests the actual release artifact, satisfies current store requirements, stages exposure, and preserves the ability to update or recover the app.

## Required Inputs

- platforms, distribution channels, app identifiers, regions, audience, and release owner
- developer organization, legal entity, store accounts, roles, billing, tax, and recovery contacts
- signing model, certificates, keys, profiles, secrets, CI, and artifact provenance
- supported OS and devices, permissions, privacy declarations, content, commerce, and age needs
- test cohorts, review credentials, rollout stages, health signals, support, and incident plan

## Safety and Permission Constraints

- Treat signing keys, store ownership, bundle or package identifiers, and application transfer as long-lived critical assets. Store no private keys or secret values in the vault.
- Use organization-owned accounts, phishing-resistant MFA where available, role separation, protected recovery, audited CI, and the minimum store permissions.
- Verify current Apple and Google requirements immediately before every submission; policies, declarations, SDK deadlines, commerce, privacy, and regional rules change.
- Android apps distributed outside Google Play (own website, alternative stores, enterprise partners) need Android developer verification: a verified developer identity plus package-name registration tied to the signing key, in Play Console or the Android Developer Console. It has been enforced since 2026-09-30 for installs from participating stores in Brazil, Indonesia, Singapore, and Thailand, and Google announced on 2026-11-19 that the global rollout begins in January 2027 with the same seven distributors, then gradually expands over several months to all installation sources on certified Android devices (verified 2026-12-29; [Android Developers' Blog](https://developer.android.com/blog/posts/android-developer-verification-2027)). Before that rollout, Google Play developers should check registration status in Play Console, including for apps distributed outside Play. Treat identity submission and package registration as R3 account actions and the signing key as the proof of ownership; see [Mobile Release Evidence](references/mobile-release-evidence.md).
- Store account creation, agreement acceptance, payment, signing-key change, production upload, review submission, public release, transfer, or app deletion is R3 and requires immediate authorization and verified recovery.
- Test the signed release artifact and production-like backend, not only a debug build. Do not expose real user data to testers without an approved plan.

## Workflow

1. Inventory organization ownership, account roles, identifiers, signing assets, environments, service endpoints, entitlements, permissions, and third-party SDK declarations.
2. Define signing and key custody for each channel, including creation, CI access, backup or provider custody, rotation or reset, compromise response, and update continuity.
3. Pin the build environment and produce a traceable versioned release artifact with source revision, dependency lock, configuration identity, symbols, checksums, and SBOM where useful.
4. Review current store policy, privacy and data declarations, permissions, commerce, content rating, age, export, region, accessibility, screenshots, metadata, support, and account-deletion requirements.
5. Test install, upgrade from supported versions, fresh state, migration, offline behavior, denied permissions, deep links, notifications, background work, account recovery, deletion, and uninstall or reinstall on representative devices.
6. Use internal and closed tracks first. Provide reviewers complete access instructions and safe test accounts without hidden production privilege.
7. Predefine staged exposure, crash and hang thresholds, backend compatibility, support coverage, pause, halt, and remediation. Store rollback often means stopping rollout and shipping a corrected version, not instant binary reversal.
8. Submit only with authorization, monitor review communications, preserve the submitted artifact and metadata, then verify listing, install, sign-in, purchase if used, links, and production service health after release.
9. Protect update continuity, monitor policy and SDK deadlines, rehearse compromised upload credentials, maintain reviewer and support contacts, and retire old backend contracts only after supported app adoption allows it.

## 2026 Store-Policy Points for Release Operations

- Plan for Apple rejecting roughly one in four submissions (2025 figures): keep a rejection-response round in the schedule and never treat first submission as the release date.
- New Google Play personal accounts need a closed test with at least 12 testers for 14 days before production access; schedule that window before the first public release.
- Google Play requires new apps and updates to target API level 36 (Wear OS and Automotive OS: 35; Android TV and XR: 34) from 31 August 2026; the optional extension to 1 November 2026 has passed. Confirm the target SDK in the release artifact before submission. Verified 2026-12-10 on the [Android Developers target API page](https://developer.android.com/google/play/requirements/target-sdk).
- Apple requires Xcode 26 or later with an iOS 26-generation SDK for App Store Connect uploads since 28 April 2026, and since 9 September 2026 iOS and iPadOS uploads must target iOS 13 or later. Verified 2026-12-10 on Apple's [Upcoming Requirements](https://developer.apple.com/news/upcoming-requirements/). The App Review Guidelines page showed "Last Updated: October 16, 2026" on the same date.
- Starting April 2027 (Apple gives no exact day), App Store Connect uploads of iOS and iPadOS apps and games must be built with the iOS & iPadOS 27 SDK or later and target iOS 15 or later; tvOS, visionOS, and watchOS apps must use their respective 27 SDKs or later. Verified 2026-12-29 on Apple's [Submitting page](https://developer.apple.com/app-store/submitting/). Schedule the Xcode 27 CI upgrade, third-party SDK compatibility checks, and regression tests well before April, and confirm whether raising the minimum OS removes support for existing users. See [App Store Policy Evidence](../app-store-policy-readiness/references/app-store-policy-evidence.md).
- Apps that bill through Google Play must also keep the Play Billing Library on a supported version: version 7 and lower no longer ship new apps or updates after 31 August 2026 (extension to 1 November 2026 has passed), and version 8 is supported until 31 August 2027. See [Mobile In-App Purchase Design](../mobile-in-app-purchase-design/SKILL.md).
- Re-verify every figure above against the official store pages immediately before submission; see [App Store Policy Readiness](../app-store-policy-readiness/SKILL.md).

## Required Output

- account, role, identifier, signing, recovery, and ownership inventory
- reproducible build and artifact-provenance record
- current platform-policy and declaration checklist with verification dates
- device, upgrade, permission, integration, accessibility, and failure test evidence
- test-track, review, staged-rollout, monitoring, pause, and remediation plan
- support, incident, backend-compatibility, key-compromise, and continuity runbooks

## Completion Gate

Do not call a mobile release ready until account recovery and signing continuity are verified, the exact signed artifact passes representative upgrade and critical-journey tests, current declarations match observed behavior, and staged rollout has accountable stop and remediation paths.

## Conditional Reference

Read [Mobile Release Evidence](references/mobile-release-evidence.md) when preparing Apple or Google signing, review, test tracks, or staged distribution.
