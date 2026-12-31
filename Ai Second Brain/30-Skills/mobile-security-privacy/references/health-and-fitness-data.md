---
status: draft
owner: vault-owner
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R0
tags: [skill, reference, mobile, health, privacy]
sources:
  - https://developer.apple.com/documentation/healthkit/protecting-user-privacy
  - https://developer.apple.com/documentation/bundleresources/information-property-list/nshealthshareusagedescription
  - https://developer.apple.com/app-store/review/guidelines/
  - https://support.google.com/googleplay/android-developer/answer/12991134?hl=en
  - https://developer.android.com/health-and-fitness/health-connect/read-data
  - https://developer.android.com/health-and-fitness/health-connect/sync-data
  - https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html
---

# Health and Fitness Data

Verified 2026-12-31 against public official documentation. Use with [Mobile Security and Privacy](../SKILL.md) when an app reads, writes, stores, or shares health or fitness data, including through Apple HealthKit or Android Health Connect. This is engineering scoping, not legal or medical advice. Health, medical, and regulated features require qualified review.

## Scope Before Requesting Access

- List each user-facing feature, the exact data types it reads or writes, where copies go (device, backups, backend, analytics, crash reports, AI providers), and how long they are retained. Offer manual entry where it can satisfy the feature without platform health access (engineering recommendation).
- [Google Play](https://support.google.com/googleplay/android-developer/answer/12991134?hl=en) limits health permissions to approved use cases that clearly benefit the user, such as fitness and wellness, medical care, approved research, and health-integrated games. Only request the data types a specific user-facing feature needs. Reproductive health, substance use, clinical vitals, and self-reported symptoms receive heightened scrutiny.
- Apps doing diagnosis, treatment recommendations, or clinical monitoring may be software as a medical device and subject to regulation such as FDA or EU CE marking/MDR requirements. Google places responsibility for identifying applicable laws in every distribution region on the developer.

## Apple HealthKit

- Users grant read and write access separately per data type. An app is not told when the user denies read access; it sees no data of that type. Include the required usage descriptions, such as `NSHealthShareUsageDescription` for reading, before requesting authorization; Apple states the app crashes if required usage descriptions are missing. See [Protecting user privacy](https://developer.apple.com/documentation/healthkit/protecting-user-privacy) and [NSHealthShareUsageDescription](https://developer.apple.com/documentation/bundleresources/information-property-list/nshealthshareusagedescription).
- HealthKit data is encrypted when the device is locked, so background reads may fail. Writes can still occur while locked; HealthKit caches them until the device is unlocked.
- Use HealthKit only for clear health or fitness purposes. Do not use its data for advertising or sell it. Disclosure to a third party requires express user permission, and that third party must also provide a health or fitness service to the user. Sharing for medical research requires consent. Provide a privacy policy.
- [App Store Review Guidelines 5.1.3](https://developer.apple.com/app-store/review/guidelines/) prohibit using or disclosing covered health data for advertising, marketing, or other data mining beyond improving health management or permitted health research. Apps must not write false or inaccurate data into HealthKit and must not store personal health information in iCloud.

## Android Health Connect and Google Play

The [Google Play health permissions guidance](https://support.google.com/googleplay/android-developer/answer/12991134?hl=en) also applies to Wear OS apps.

- From Android 16, granular health permissions begin replacing `BODY_SENSORS` for direct sensor access; check the current Android migration guidance for the target SDK.
- Declare each required permission in Play Console with a specific justification tied to a user-facing feature. Background and historical reads have separate permissions.
- Encrypt health data at rest and in transit, use strong access controls, and publish a privacy policy covering collection, use, storage, sharing, retention, deletion, and security.
- Do not sell or transfer the data to advertising platforms or data brokers, use it for advertising, or use it to determine credit, insurance eligibility, employment suitability, or lending. Do not share it with third parties or display it publicly without explicit informed consent.
- Do not use these permissions in headless apps, in applications where failure could reasonably lead to serious harm, or to connect to apps, services, or features that solely target children.

Apple's guideline describes a narrow case in which an entity may use a person's health data to give that person a direct benefit, such as a reduced insurance premium, without sharing with a third party. Google prohibits using data from Android health permissions to determine insurance eligibility. Do not reuse one platform's data-use design on the other without checking both policies.

### Reading and Syncing

From Android's [Read raw data](https://developer.android.com/health-and-fitness/health-connect/read-data) and [Synchronize data](https://developer.android.com/health-and-fitness/health-connect/sync-data):

- Background reads need an extra permission. Keep the app working with whatever permissions the user granted.
- By default, an app can read data from up to 30 days before any permission was first granted. Older reads require the historical-data permission. Deleting the app revokes permissions; reinstalling starts a new default window.
- Use aggregation for cumulative values such as steps to avoid double counting across sources. Since the June 2026 Health Connect update, on-device steps are attributed to a device-specific synthetic package name scoped per application, while older data retains `android`. Do not hardcode the synthetic name.
- When writing, use stable client record IDs and increasing client record versions to update records instead of creating duplicates. Store the Health Connect IDs returned on insertion if the app also reads changes, because deletion changes provide only those IDs.
- Use changes tokens for incremental sync and propagate deletions. An unused changes token expires within 30 days; implement recovery by rereading and deduplicating. Handle unavailable services and I/O errors, and retry with backoff where appropriate.

## Regulatory Scoping

[HHS](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html) states that HIPAA Rules apply to covered entities (certain health care providers, health plans, and health care clearinghouses) and their business associates. When a covered entity engages a business associate, a written arrangement is required. Being outside HIPAA does not remove the Apple and Google store-policy restrictions above. Google also requires developers to identify and comply with other applicable laws in every region where the app is distributed.

## Implementation and Verification Recommendations

The following are engineering recommendations derived from the requirements above:

- Treat an empty Apple read result as unavailable data, not as proof that the user has no health record, and do not infer that permission was denied.
- Review every analytics, advertising, crash-reporting, and AI integration before sending it any health data or derived values. Do not send health data to an external AI service without explicit, informed user consent and a review against both platforms' sharing rules.
- Bind synchronized copies to the correct account, clear local copies on logout or account switch, and apply [Data Retention and Deletion Operations](../../data-retention-deletion-operations/SKILL.md). Explain separately what disconnecting a health source, deleting app data, and deleting records in the platform health store each remove.
- Test in an isolated environment with synthetic records: full access, partial grants, denied access, revocation, locked-device background reads, data older than 30 days, reinstallation, duplicate records from multiple sources, repeated writes, deletions, expired sync tokens, logout, and account switch.
- Compare the release build's permissions and privacy declarations with actual behavior. Changing store declarations, publishing, or processing real users' health data is R3 and requires explicit authorization.

## Sources and Boundaries

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Protecting user privacy](https://developer.apple.com/documentation/healthkit/protecting-user-privacy) | Apple Developer Documentation | Living page | HealthKit permissions and use restrictions |
| [NSHealthShareUsageDescription](https://developer.apple.com/documentation/bundleresources/information-property-list/nshealthshareusagedescription) | Apple Developer Documentation | Living page | HealthKit read purpose string |
| [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | Apple | Last updated 2026-10-16 | Section 5.1.3 health and health research |
| [Android Health Permissions: Guidance and FAQs](https://support.google.com/googleplay/android-developer/answer/12991134?hl=en) | Google Play Console Help | Living page | Approved and prohibited Android health data uses |
| [Read raw data](https://developer.android.com/health-and-fitness/health-connect/read-data) | Android Developers | Updated 2026-12-23 UTC | Health Connect read limits and step attribution |
| [Synchronize data](https://developer.android.com/health-and-fitness/health-connect/sync-data) | Android Developers | Updated 2026-12-23 UTC | Health Connect writes, changes, and deletion sync |
| [Covered Entities and Business Associates](https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html) | U.S. Department of Health and Human Services | Content last reviewed 2024-08-21 | HIPAA applicability |

Reuse licenses were not recorded for these pages; this note only summarizes and links to them. Clinical health records, US state consumer health laws, and GDPR details were not reviewed here. Re-check when the target OS, Health Connect library, or store policies change. This reference has not been exercised in a project.
