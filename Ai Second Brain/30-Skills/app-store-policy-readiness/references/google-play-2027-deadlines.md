---
status: draft
owner: vault-owner
created: 2026-12-30
last_verified: 2026-12-30
review_by: 2027-01-27
risk: R0
tags: [skill, reference, mobile, android, google-play, privacy]
sources:
  - https://support.google.com/googleplay/android-developer/table/12921780?hl=en
  - https://support.google.com/googleplay/android-developer/answer/16909972?hl=en
  - https://support.google.com/googleplay/android-developer/answer/18852573?hl=en
  - https://support.google.com/googleplay/android-developer/answer/17492799?hl=en
---


# Google Play 2027 Policy and Quality Deadlines

Verified 2026-12-30. Use with [App Store Policy Readiness](../SKILL.md) for Android apps distributed through Google Play. The authoritative starting point is Google Play's [Developer Program Deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en); recheck it and the app's Play Console notices before each submission. Location requirements are in [Location Permissions and Location Data](../../mobile-security-privacy/references/location-permissions-and-data.md); Android developer verification is in [Mobile Release Evidence](../../mobile-release-operations/references/mobile-release-evidence.md).

## Deadlines

| Deadline | Requirement | Planning response |
|---|---|---|
| 2027-01-27 | **Contacts:** apps that do not need broad access to contacts must use the Android Contact Picker. | Check the merged manifest, including third-party SDKs, for broad contact access. Switch occasional selection flows to the picker, or document why broad access is core functionality. |
| 2027-01-27 | **Call logs:** the SMS and Call Log Permissions policy will no longer allow account verification by phone call as a use of `READ_CALL_LOG`. Google points to the Digital Credentials API, directly or through a verification provider, or the SMS Retriever API. | Migrate verification and test fallback paths. See [SMS Messaging Readiness](../../sms-messaging-readiness/SKILL.md). |
| 2027-01-27 | **Geofencing:** geofencing is removed as an approved foreground service use case; Google points to the Geofence API. | Move geofence monitoring off foreground services and retest background behavior. |
| 2027-01-27 | **Eligibility-based subscription discounts:** ongoing discounts such as student plans must clearly disclose eligibility criteria, the verification process, and changes to pricing and benefits after eligibility ends. | Check purchase screens and pricing disclosures. See [Mobile In-App Purchase Design](../../mobile-in-app-purchase-design/SKILL.md). |
| 2027-02-15 | **Memory and DEX optimization:** see below. | Baseline field memory and the uploaded app bundle; schedule optimization work before the release freeze. |
| April 2027 | **Zero-Tap Sign-In restoration:** see below. This date comes from the technical quality page; it was not listed on the Developer Program Deadlines page when checked. | Plan restoration and sign-out tests for apps with accounts. |
| 2027-04-14 | **AppFunctions API:** AppFunctions must follow all existing Play policies and must not deceive or manipulate AI agents, bypass security controls, or interfere with other applications. | Review each exposed function, its caller authorization, and its data access. |
| 2027-08-25 | **Local network:** restricted to core functionality when device pickers are insufficient. Apps targeting Android 17 or higher (API 37+) must submit a Play Console declaration to use this permission. | Prefer system device pickers; otherwise prepare the declaration truthfully. |
| 2027-08-25 | **Manage contacts:** restricted to core functionality when system pickers are insufficient; other apps must use narrowly scoped platform intents. Google's [permission policy preview](https://support.google.com/googleplay/android-developer/answer/16909972?hl=en) says apps targeting Android 18 or higher (API 38+) must submit a declaration. | Prefer platform intents for creating or editing an individual contact. |

The planning responses are engineering recommendations, not additional store rules.

## Memory and DEX optimization from 2027-02-15

From Google's [Memory Usage Optimization](https://support.google.com/googleplay/android-developer/answer/18852573?hl=en) page, which was still titled as a preview when checked:

- Memory limits apply to Android apps and games on mobile and tablet. Android vitals measures daily 90th-percentile values over a rolling 7-day period for dynamic memory (Anonymous RSS plus swap) and bitmap memory.
- Dynamic-memory thresholds vary by device RAM tier, app state, and whether the product is an app or a game. For example, a non-game app in the 4 GB tier (3200 MB to 4800 MB total memory) has a 2 GB foreground threshold and a 1 GB background threshold. Tiers below 3200 MB and above 18432 MB are listed as not applicable. Read the live table rather than copying a single value into a budget.
- Bitmap thresholds are 200 MB for user-perceived services, 200 MB for background, and 400 MB for cached state; foreground is not applicable. Google says apps must release bitmaps when not in the foreground, for example in response to `onTrimMemory()`.
- Apps with more than 10 MB of DEX code and games with more than 50 MB must reach at least 25% in each available obfuscation, optimization, and shrinking metric. This applies across all form factors. Google evaluates only metrics that are available for the build.
- Check the uploaded bundle in Play Console's App bundle explorer. Google notes that local builds may differ slightly from the bundle uploaded by CI/CD.
- Exceeding the requirements may affect visibility and publishing capabilities.

Release-build testing remains necessary after enabling shrinking or obfuscation; do not remove diagnostics, security checks, or accessibility behavior merely to meet a metric. See [Mobile Performance and Energy Quality](../../mobile-performance-energy-quality/SKILL.md).

## Sign-in restoration from April 2027

From [Play Console technical quality requirements](https://support.google.com/googleplay/android-developer/answer/17492799?hl=en):

- Apps that support optional or mandatory user sign-in must restore sign-in when a user moves to a new Android phone or tablet and restores data by device-to-device transfer or cloud backup. The Android Restore Credentials API (Android 9 and higher) is the primary method.
- Exceptions and scope limits include earlier Block Store integrations made on or before 2026-09-30, permanently private apps, enterprise device management apps, and possible exemptions for strictly regulated apps such as financial services or healthcare. Games are currently out of scope. Google says more details will be published.
- Create a restore credential for signed-in users at app startup and after sign-in; delete it when the user signs out. Signed-out or guest users should remain unauthenticated on the new device.
- The API restores identity and session only. It does not restore secondary authorization grants or handle multi-factor challenges; request those in context.

The same technical quality page says it will soon be deprecated and replaced by the Memory Usage Optimization page for those topics. Recheck where Google publishes the restoration requirement during the next review.

## Completion checks

Record each applicable deadline, affected feature or SDK, owner, evidence, and any extension or exemption shown by Google Play. Submitting a declaration or publishing a release remains R3 and requires explicit authorization.

## Sources

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Developer Program Deadlines](https://support.google.com/googleplay/android-developer/table/12921780?hl=en) | Google Play Console Help | Living page; listed announcements dated 2026-04-15 to 2026-12-09 | Deadline table |
| [Preview: Permissions and APIs that Access Sensitive Information](https://support.google.com/googleplay/android-developer/answer/16909972?hl=en) | Google Play Console Help | Living preview page | Permission scope and target API levels |
| [Memory Usage Optimization](https://support.google.com/googleplay/android-developer/answer/18852573?hl=en) | Google Play Console Help | Living preview page | Memory and DEX thresholds |
| [Play Console technical quality requirements](https://support.google.com/googleplay/android-developer/answer/17492799?hl=en) | Google Play Console Help | Living page; marked for eventual replacement | Sign-in restoration |

Verified 2026-12-30 through direct reads of the public pages. Policy summaries do not override the full Google Play policies. No separate reuse license was recorded for these pages; this note summarizes and links only.
