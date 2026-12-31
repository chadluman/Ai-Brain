---
name: app-store-policy-readiness
description: "Use when preparing an Apple App Store or Google Play app for submission or policy-sensitive releases: metadata, privacy, accounts, payments, content, SDKs, target APIs, and reviewer access."
---

# App Store Policy Readiness

## Outcome

Produce a dated, product-specific store-readiness matrix that connects current official rules to application behavior, evidence, ownership, and release gates without treating prior approval as permanent compliance.

## Required Inputs

- target stores, platforms, storefronts, countries, user ages, and release date
- product journeys, accounts, user-generated content, communication, AI, health, finance, children, regulated features, and physical or digital goods
- data inventory, third-party SDKs, permissions, tracking, privacy policy, retention, export, and deletion behavior
- payment, subscription, entitlement, advertising, promotions, and external-link behavior
- minimum and target OS or SDK, build toolchain, signing, encryption, device requirements, and distribution tracks
- listing text, screenshots, previews, ratings, accessibility claims, support contacts, review access, and backend dependencies

## Safety and Permission Constraints

- Store rules, deadlines, regional programs, and legal obligations change. Verify official live sources for the exact store, region, product, and submission date; do not rely on this skill or a previous approval as legal advice.
- Do not create developer accounts, accept agreements, enter tax or banking data, upload builds, invite testers, provide credentials, submit declarations, or publish without explicit authorization at the consequential step.
- Never store production, reviewer, signing, banking, tax, or account secret values in the vault. Use a secret manager and a least-privilege, monitored demo environment.
- Declarations must describe the actual application and every included SDK. Do not hide collection, manipulate consent, misstate accessibility, disguise payments, or create temporary review-only behavior.
- Store approval is not proof of security, privacy, accessibility, legal compliance, reliability, or honest product behavior.

## Workflow

1. Freeze the release candidate, store, storefronts, intended submission date, app and account identifiers, build toolchain, target SDK, and feature set.
2. Build a policy applicability map across safety, completeness, content, accounts, user-generated content, payments, subscriptions, advertising, privacy, permissions, children, regulated domains, AI, and external services.
3. Trace every data type and SDK from collection through use, sharing, retention, deletion, and user control. Reconcile application behavior, privacy policy, Apple privacy details, Google Data safety, permission prompts, and account deletion.
4. Verify current toolchain, target API or OS, binary, signing, encryption, device-capability, architecture, and upload deadlines from official sources.
5. Compare the complete purchase and entitlement journey with current store rules by product type and region. Record enrolled alternative programs and conditions rather than assuming an exception.
6. Audit listing metadata, screenshots, previews, ratings, accessibility claims, support and policy URLs, pricing, localized disclosures, and release notes against the actual build.
7. Prepare reviewer access using a least-privilege synthetic account or approved demo mode, stable backend, seeded non-sensitive state, test instructions, and support ownership. Keep secret values outside the vault.
8. Run on-device functional, accessibility, privacy, security, performance, and failure checks. Treat automated pre-launch or store review as additional evidence only.
9. Record every rule with source URL, verification date, evidence, owner, status, exception, and remediation. Stop submission on material contradictions or missing declarations.
10. Define monitoring for policy notices, SDK changes, target deadlines, broken backends, stale metadata, privacy drift, removed features, and continuing support after release.

## 2026 Policy Snapshot (verify against official sources before submission)

Store rules move faster than this skill. Re-check every figure below on the official Apple and Google pages for the exact submission date; the Safety constraints above already require this, and the figures here are orientation, not authority.

- Apple rejects roughly one in four submissions (2025 figures). Plan review time and a rejection-response round into the release schedule rather than treating first submission as the release date.
- New Google Play personal developer accounts must run a closed test with at least 12 testers for 14 days before applying for production access. Budget that test window into the first-release plan.
- Google Play requires new apps and updates to target Android 16 (API level 36) or higher from 31 August 2026 (Wear OS and Automotive OS apps: API level 35; Android TV and XR apps: API level 34). Existing apps must target API level 35 or higher to stay available to new users on newer Android versions. The optional extension ran to 1 November 2026 and has now passed. Verified 2026-12-10 on the [Android Developers target API page](https://developer.android.com/google/play/requirements/target-sdk); confirm the target SDK in the build before submission.
- Apple requires apps uploaded to App Store Connect to be built with Xcode 26 or later using the iOS 26, iPadOS 26, tvOS 26, visionOS 26, or watchOS 26 SDK, in effect since 28 April 2026. Since 9 September 2026, iOS and iPadOS uploads must also target iOS 13 or later. Verified 2026-12-10 on Apple's [Upcoming Requirements](https://developer.apple.com/news/upcoming-requirements/).
- Apple's App Review Guidelines page showed "Last Updated: October 16, 2026" when checked on 2026-12-10. The guidelines page is the authority; confirm the current version at submission.
- Apple replaced its age-rating system in 2026. Responses to the updated age-rating questions were due by 31 January 2026 to avoid interrupting app-update submissions, and ratings now follow the new system on iOS 26 and later. Check App Store Connect for the current questions before submission.
- From April 2027, Apple requires App Store Connect uploads to use the 27 SDKs or later, and iOS and iPadOS apps must target iOS 15 or later; details and source disagreement are in [App Store Policy Evidence](references/app-store-policy-evidence.md).
- Google Play's minimum-scope foreground location policy becomes mandatory on 2027-01-27. Apps collecting device location should use [Location Permissions and Location Data](../mobile-security-privacy/references/location-permissions-and-data.md).
- Other Google Play requirements take effect from 2027-01-27 through 2027-08-25, including contacts and call-log permissions, memory and DEX optimization from 2027-02-15, and sign-in restoration from April 2027; see [Google Play 2027 Policy and Quality Deadlines](references/google-play-2027-deadlines.md) (verified 2026-12-30).
- Google Play developers should confirm that every package, including those distributed outside Play, is registered for Android developer verification before the global rollout begins in January 2027; see [Mobile Release Evidence](../mobile-release-operations/references/mobile-release-evidence.md).
- Apps distributed in the EU need DSA trader status verified in App Store Connect; Apple removes apps without it from the EU storefront.
- Billing, payment, and external-purchase rules are in [Mobile In-App Purchase Design](../mobile-in-app-purchase-design/SKILL.md); load it whenever the product sells digital goods or subscriptions.

## Required Output

- dated store, region, product, and release applicability matrix
- feature, data, SDK, permission, payment, and account evidence map
- toolchain, target platform, signing, encryption, and upload requirement check
- listing, rating, accessibility, privacy, support, and reviewer-access checklist
- gaps, owners, remediation, exceptions, and submission stop conditions
- post-release policy monitoring and re-review triggers

## Completion Gate

Do not call the release store-ready until the exact candidate matches its declarations and listing, current target and toolchain requirements are met, reviewer access uses safe synthetic state, payment and deletion paths are testable, every material policy has dated evidence and an owner, and consequential submission remains explicitly authorized.

## Conditional Reference

Read [App Store Policy Evidence](references/app-store-policy-evidence.md) when establishing current Apple or Google submission, privacy, testing, target-platform, and review boundaries.

Read [Health and Fitness Data](../mobile-security-privacy/references/health-and-fitness-data.md) before submitting an app that accesses health or fitness data.
