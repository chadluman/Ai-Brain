---
status: draft
owner: vault-owner
created: 2026-12-16
last_verified: 2026-12-16
review_by: 2027-03-16
risk: R3
tags: [playbook, mobile, react-native, expo, eas, release, ota-updates, security]
sources:
  - https://docs.expo.dev/versions/latest/
  - https://expo.dev/changelog/sdk-58
  - https://expo.dev/changelog
  - https://docs.expo.dev/eas/environment-variables/
  - https://docs.expo.dev/app-signing/app-credentials/
  - https://docs.expo.dev/submit/ios/
  - https://docs.expo.dev/submit/android/
  - https://docs.expo.dev/eas-update/faq/
  - https://docs.expo.dev/eas-update/runtime-versions/
  - https://docs.expo.dev/eas-update/code-signing/
  - https://docs.expo.dev/get-started/expo-go/
  - https://developer.apple.com/app-store/review/guidelines/
  - https://support.google.com/googleplay/android-developer/answer/9888379
  - https://www.npmjs.com/package/expo
  - https://www.npmjs.com/package/eas-cli
---

# Expo Build, Submit, and Update Integration

## Scope and Fit

This playbook covers shipping a React Native app built with the Expo framework through Expo's hosted services: cloud builds and signing credentials, store submission, environment variables, and over-the-air (OTA) JavaScript updates. Expo's documentation now calls these Expo Services (Expo Build, Expo Submit, Expo Update, Expo Workflows). The CLI is still `eas` (`eas-cli`) and the configuration file is still `eas.json`, so older "EAS Build" or "EAS Update" material refers to the same services.

Use it after [Mobile Stack Selection](../30-Skills/mobile-stack-selection/SKILL.md) has chosen React Native with Expo. Use [Mobile Release Operations](../30-Skills/mobile-release-operations/SKILL.md) for the provider-neutral release method and [App Store Policy Readiness](../30-Skills/app-store-policy-readiness/SKILL.md) for store policy. This playbook holds only the Expo-specific steps.

Do not use it when the app is native Swift/Kotlin, Flutter, or Kotlin Multiplatform, or when the team has decided to build and sign entirely in its own CI (Xcode, Gradle, fastlane) without Expo-hosted credentials. In that case, use only the Expo framework sections and the OTA rules if `expo-updates` is used against a self-hosted update server.

## Current Versions (verified 2026-12-16)

| Item | Current state | Source |
|---|---|---|
| Stable Expo SDK | SDK 58 (announced 2026-10-15; npm `expo@latest` is 58.1.3). Built for iOS 27, React Native 0.88, React 19.3.0 | SDK reference, SDK 58 changelog, npm |
| Prerelease | npm `expo@next` is 59.0.2 (published 2026-12-15). Prerelease only; not a production baseline | npm |
| Supported SDKs in the reference table | 58, 57, 56. SDK 58 and 57 need Node.js 22.13.x or later; SDK 56 needs 20.19.x | SDK reference |
| Platform floors (SDK 58) | Android 7+, `compileSdkVersion` 37, `targetSdkVersion` 36; iOS 16.4+, Xcode 26.4+ | SDK reference |
| Release cadence | Three SDK releases a year, each pinned to one React Native version | SDK reference |
| EAS CLI | npm `eas-cli@latest` is 28.4.1 (published 2026-12-15); engines `^20.18.3 \|\| >=22.0.0` | npm |
| Expo Go | Expo's docs describe Expo Go as a learning playground, not for production-grade projects; use a development build for real apps. The changelog (2026-09-03) says login is now required to run projects in Expo Go | Expo Go guide, Expo changelog |

SDK 58 migration traps worth checking before an upgrade: iOS 27 requires the UIKit scene-based life cycle, so custom `AppDelegate.swift` code needs the scene migration; on iOS 27 `requireFullScreen` no longer opts out of resizing and `ScreenOrientation.lockAsync` may have no effect while the app is resizable; `AppMetrics` is deprecated in favor of `Observe`. Store minimum SDK and API-level rules are set by Apple and Google, not Expo; check them in [Mobile Release Operations](../30-Skills/mobile-release-operations/SKILL.md) before choosing an SDK.

## Trust Boundary

```text
developer / CI (EXPO_TOKEN) -> eas build -> Expo build runner (env vars by environment, signing credentials) -> signed .aab / .ipa
signed binary -> eas submit (Google service account key / App Store Connect API key) -> Play Console / App Store Connect -> store review -> users
developer / CI -> eas update (JS bundle + assets, optional code signature) -> Expo Update CDN -> expo-updates in installed builds with matching runtimeVersion + channel
```

Three secrets carry most of the risk: the Expo account or `EXPO_TOKEN` (can build, submit, and publish OTA updates to every user), the store credentials (upload keystore, Apple distribution certificate, App Store Connect API key, Google service account key), and the OTA code-signing private key if used. Anything bundled into the app, including `EXPO_PUBLIC_*` values, is public.

## Prerequisites and Approval Boundaries

- Accept an ADR covering Expo-hosted versus self-managed signing credentials, Expo-hosted versus self-hosted updates, the runtime-version policy, channel and branch layout, who can publish OTA updates to production, and cost (Expo plan, build minutes, update MAUs; quote nothing from this note).
- Security-review the exact `eas-cli` version, the Expo SDK and every native module and config plugin, and any Expo Workflows image before use ([Software Supply Chain Review](../30-Skills/software-supply-chain-review/SKILL.md)). Pin `eas-cli` with `cli.version` in `eas.json` so local and CI builds use the reviewed range.
- R3, each needing explicit authorization at the time: creating or deleting Expo projects or store apps, generating, uploading, downloading, or revoking signing credentials or API keys, submitting to TestFlight or a Play track, releasing to production, publishing or rolling back an OTA update on a production channel, and changing production environment variables.
- Apply [Secrets and Configuration Management](../30-Skills/secrets-config-management/SKILL.md), [CI/CD and Release Design](../30-Skills/ci-cd-release-design/SKILL.md), and [Mobile Security and Privacy](../30-Skills/mobile-security-privacy/SKILL.md) for the surrounding decisions.

## Configuration Inventory

| Name | Where it lives | Purpose |
|---|---|---|
| `EXPO_TOKEN` | CI secret store only | Non-interactive auth for `eas build`, `eas submit`, `eas update` in CI. Scope it to a robot or least-privileged account; rotate on staff change |
| `EXPO_PUBLIC_*` | Expo environment variables, visibility `plaintext` or `sensitive` | Public client configuration inlined into the bundle. Never a secret |
| Build-only secrets (for example `NPM_TOKEN`) | Expo environment variables, visibility `secret` | Read only on Expo servers; not readable on the website or CLI. Does not protect values embedded in the app |
| File variables (for example `google-services.json`) | Expo environment variables, file type | Supplied to build jobs as a file path |
| Android upload keystore | Expo-managed credentials, or a local `credentials.json` kept out of Git | Signs `.aab`. Use Play App Signing so a lost upload key can be reset |
| Apple distribution certificate, provisioning profiles, APNs key | Expo-managed credentials or your own | Build-time signing (certificate max 3 per account; profiles expire after 12 months) and push (APNs key max 2 per account; revoking breaks push for every app using it) |
| App Store Connect API key (`ascApiKeyPath`, `ascApiKeyId`, `ascApiKeyIssuerId`) | Expo credentials or CI secret file | Non-interactive iOS submission. Prefer a team key; an individual key works only for submit and metadata |
| Google service account key (`serviceAccountKeyPath`) | Expo credentials or CI secret file | Non-interactive Play submission. Grant only the Play Console permissions it needs |
| OTA code-signing private key | KMS or password manager, never the repo | Signs updates locally; the certificate (public) is committed and embedded in builds |

Environment variables come in three default environments, `development`, `preview`, and `production`; custom names need a higher plan. Select them with `"environment"` in each `eas.json` build profile and with the required `--environment` flag on `eas update`. A build or update that uses the wrong environment ships the wrong API base URL or keys to users.

## Setup

1. Create the app with `create-expo-app` and keep native folders generated (Continuous Native Generation) unless the ADR says otherwise. Use `npx expo install` so native module versions match the SDK.
2. Install the reviewed `eas-cli`, run `eas login`, and `eas build:configure` to create `eas.json` with `development`, `preview`, and `production` profiles. Set `cli.version` and each profile's `environment`.
3. Create environment variables with `eas env:set ... --environment <env> --visibility <plaintext|sensitive|secret>`. Pull only development values locally with `eas env:pull --environment development`; do not pull production values to a laptop.
4. Use a development build (`eas build --profile development`) for day-to-day work once any native module outside Expo Go is added.
5. Production builds: `eas build --platform all --profile production`. Android produces an `.aab`; an `.apk` profile cannot be submitted to Play.
6. Submission (R3): `eas submit --platform ios|android --profile production`. iOS builds land in TestFlight after processing and still need App Review submission in App Store Connect. On Android the first `eas submit` creates an internal-testing release; set `releaseStatus: draft` to upload without rolling out. In CI, `--non-interactive` fails unless a key is already assigned or a key path is set.

## OTA Updates: Rules That Prevent Incidents

- **OTA can change only JavaScript, styling, and assets.** Native code or native dependency changes, permission changes, and Expo SDK upgrades need a new binary through the stores.
- **Store policy still applies to every update.** Apple guideline 2.5.2 (guidelines updated 2026-10-16) forbids downloading code that introduces or changes features or functionality. Google Play forbids self-updating outside Play and downloading native executable code, allows interpreted code such as JavaScript, but says run-time-loaded interpreted code must not allow policy violations. Expo's own FAQ says updates must follow store guidelines and that behavior changes usually need review. Use OTA for fixes and content, and ship feature changes through review.
- **Runtime version is the compatibility contract.** Prefer the `fingerprint` policy, which changes the runtime version whenever anything that may affect native code changes. `appVersion` works only if every native change bumps the app version; a manual value works only with discipline. An update with the right runtime version but missing native code can crash, and `expo-updates` may then roll back.
- **Stage every production update.** Publish to a preview build on the same runtime first, then use rollouts to a small percentage, watch the update's error and crash rates, and cancel or republish the previous update if needed. Republishing is a new update, like a revert commit, not a deletion.
- **Sign updates when the threat model includes a compromised CDN, account, or token.** End-to-end code signing (Production or Enterprise plans as checked) verifies a signature against the certificate embedded in the build. Keep the private key outside the repo, use a certificate validity that matches release cadence (Expo uses 1 year for internal apps), and treat key rotation or removal as a new runtime version. Builds with an expired certificate stop applying new updates.
- **Limit who can publish.** Anyone with production publish rights can change code running on every user's device within minutes. Treat `eas update --channel production` as a production deploy with the same review and approval as a store release.
- Classic Updates (`expo publish`) are deprecated and cannot publish new updates. Migrate to Expo Update or a self-hosted update server.

## Local, Preview, and Production

- **Local:** development build plus `development` variables. No production secrets on developer machines.
- **Preview:** internal-distribution builds or TestFlight/internal-testing tracks on the `preview` environment and a `preview` update channel, pointed at preview backends, test payment modes, and test push credentials.
- **Production:** `production` environment, `production` channel, production backends. Production OTA publishing and store releases happen only from the reviewed branch through CI with recorded approval.

## Verification

- `eas build` for each profile uses the intended environment; production values appear only in production builds and `EXPO_PUBLIC_*` values contain nothing secret (inspect the bundle).
- A signed `.aab`/`.ipa` from the production profile installs and runs against a production-like backend before submission.
- An OTA update published to the preview channel reaches only preview builds with the matching runtime version, and a deliberately native-incompatible change produces a new runtime version under the chosen policy.
- If code signing is enabled, an unsigned or wrongly signed update is rejected by a signed build.
- A rollout can be cancelled and the previous update republished, and installs return to the prior bundle.
- CI submission runs non-interactively with assigned keys, and revoking `EXPO_TOKEN` stops CI access.

## Operations, Cost, and Exit

Monitor build failures, submission errors, update adoption, update crash and error rates per channel, and native crashes (Expo Observe reports JavaScript errors and native crashes; or use [Sentry Integration](Sentry%20Integration.md)). Alert on a crash-rate jump after an update and on any production publish outside the approved pipeline.

Recheck Expo plan pricing, build-minute and concurrency limits, update monthly-active-user billing (one MAU is one install that downloads at least one update in the billing cycle), and plan-gated features before accepting the ADR.

For exit: download Expo-managed credentials (`eas credentials`, `credentials.json`) and store them in the approved secret store; keep Play App Signing so upload keys can be reset; plan a self-hosted update server or ship a binary without `expo-updates`, using a new runtime version; and remember that deleting credentials from Expo does not revoke them at Apple or Google.

## Re-Review Triggers

- New Expo SDK release or SDK deprecation, React Native version change, or `eas-cli` major version
- Apple App Review Guidelines 2.5.2 or Google Play Device and Network Abuse policy change
- Store minimum SDK, Xcode, or target-API requirement change
- Expo plan, pricing, environment-variable visibility, credential, or code-signing change
- Any OTA incident, credential exposure, or unauthorized production publish
