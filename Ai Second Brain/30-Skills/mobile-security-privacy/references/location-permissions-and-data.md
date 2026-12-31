---
status: draft
owner: vault-owner
created: 2026-12-29
last_verified: 2026-12-29
review_by: 2027-01-27
risk: R0
tags: [skill, reference, mobile, web, location, privacy]
sources:
  - https://support.google.com/googleplay/android-developer/answer/17033915?hl=en
  - https://support.google.com/googleplay/android-developer/answer/9799150?hl=en
  - https://developer.android.com/develop/sensors-and-location/location/permissions
  - https://developer.apple.com/documentation/corelocation/requesting-authorization-to-use-location-services
  - https://www.w3.org/TR/geolocation/
---

# Location Permissions and Location Data

Verified 2026-12-29 against public official documentation. Use with [Mobile Security and Privacy](../SKILL.md) when a web or mobile feature collects a device's location. Store policies are engineering scoping inputs, not legal advice; privacy and location laws, and children's requirements, need qualified review.

## Choose the Minimum Scope

Prefer the first option that supports the user-visible feature:

1. Let the user enter a city, postal code, or address manually.
2. Use approximate location once.
3. Use precise location for a single user action.
4. Use foreground location while the feature is active.
5. Use background location only when the feature cannot work otherwise.

This ordering is a design recommendation based on the platform guidance below. Keep unrelated features usable when the user denies or revokes access, and provide a manual fallback.

## Android and Google Play

- Google Play's [Minimum Scope: Foreground Location Access and the Location Button](https://support.google.com/googleplay/android-developer/answer/17033915?hl=en) was announced 2026-04-15. Its timeline lists December 2026 for availability of the precise-location declaration, and compliance is mandatory from **2027-01-27**; Play Console offers 60-day self-extensions.
- Use approximate location (`ACCESS_COARSE_LOCATION`) unless the feature strictly needs precision. Local weather, nearby stores, and marketplaces often work with approximate location.
- Apps targeting Android 17 (API level 37) or higher must use the Android location button for one-time needs that require precise location, such as sharing a current location, tagging content, or filling an address. It grants precise location for one session. If precise location is only needed through the button, declare `ACCESS_FINE_LOCATION` with `android:usesPermissionFlags="onlyForLocationButton"`.
- Apps requesting precise location with `ACCESS_FINE_LOCATION` must complete a Play Console declaration explaining why approximate location or the location button is insufficient. Ongoing precise access is for core, persistent features such as navigation or fitness tracking.
- Location permissions may not be requested solely for advertising or analytics, and device location may never be sold.
- [Android: Request location permissions](https://developer.android.com/develop/sensors-and-location/location/permissions) (updated 2026-12-24 UTC) says the app should still work if the user grants only approximate location. Android 10 (API level 29) and later require `ACCESS_BACKGROUND_LOCATION` for background access. A user-started feature that continues outside the app, such as navigation, can use a foreground service of type `location` with a persistent notification. Check which location permissions merged SDKs add.
- Google Play's [background location guidance](https://support.google.com/googleplay/android-developer/answer/9799150?hl=en) limits background location to core functionality with significant user benefit. It requires Play Console approval, a permissions declaration covering one feature, a short video showing the feature, disclosure, and runtime prompt, a prominent in-app disclosure immediately before the runtime prompt, and a privacy policy in the app and on the store listing. Resubmit the declaration if the background-location feature changes. Play also reviews builds on active test tracks. An approved foreground service must continue a user-initiated action and stop when that action completes; if it is equivalent to background location, background requirements apply.

## Apple

[Apple: Requesting authorization to use location services](https://developer.apple.com/documentation/corelocation/requesting-authorization-to-use-location-services) describes two Core Location authorization levels:

- Prefer **When in Use** for privacy and battery life. With background location updates enabled, a When in Use app can continue receiving updates while location services are active, but the system does not relaunch it after termination to deliver new updates.
- Request **Always** only when the app must respond to location changes automatically or be relaunched for events such as region monitoring. An app that already has When in Use can make only one later request to upgrade to Always.
- Ask when the user engages the location feature, not at launch. Before requesting, include `NSLocationWhenInUseUsageDescription`, plus `NSLocationAlwaysAndWhenInUseUsageDescription` for Always access (`NSLocationUsageDescription` applies to macOS only). The request fails if required keys are missing.
- Observe authorization changes, because users can change access in system settings at any time, and disable location behavior when access is denied or restricted.

## Web

The [W3C Geolocation specification](https://www.w3.org/TR/geolocation/) (Candidate Recommendation Draft, 2026-12-23) defines browser location access. [MDN: Geolocation API](https://developer.mozilla.org/en-US/docs/Web/API/Geolocation_API) documents the implementation behavior:

- The API is available only in secure contexts and asks the user for permission. Use `getCurrentPosition()` for a single reading and stop `watchPosition()` with `clearWatch()` when tracking ends.
- The Permissions Policy `geolocation` directive defaults to `self`. Give third-party frames access only deliberately, through both the response header and the iframe's `allow="geolocation"` attribute.
- Permission lifetime varies by browser. Use the Permissions API to check `granted`, `denied`, or `prompt`, and handle errors.
- MDN notes that the standard API may be unavailable in China; consider target regions and a fallback.

For pages embedded in a native app, also check [WebView Hybrid Integration](../../webview-hybrid-integration/SKILL.md). Restrict headers with [Browser Security Policy](../../browser-security-policy/SKILL.md).

## Storage, Sharing, and Verification

The following are recommended engineering controls, not quoted platform requirements:

- Record each location flow in the permission and SDK register: purpose, precision, duration, recipients, retention, and deletion. Avoid storing location history unless the feature needs it.
- Keep coordinates out of logs, analytics, crash reports, and URLs unless explicitly required. Authorize server access to shared location per user and tenant, and make live sharing easy to stop. Client-reported location is untrusted input; do not use it as the sole authorization or safety control.
- Apply retention and deletion through [Data Retention and Deletion Operations](../../data-retention-deletion-operations/SKILL.md), and use [Mobile Performance and Energy Quality](../../mobile-performance-energy-quality/SKILL.md) to judge update frequency and battery impact. For minors, use [Age Assurance and Minor Protection](../../age-assurance-minor-protection/SKILL.md).
- Test with simulated locations before using real data: approximate access, precise access, denial, revocation while running, disabled location services, timeouts, ending a foreground task, background access only if declared, logout, and deletion. Inspect the release build's merged Android manifest or Apple information property list and compare it with store declarations.
- Treat collection of real users' location, store declarations, and publishing as R3 actions requiring explicit authorization.

For displaying maps or converting addresses to coordinates, read [Maps and Geocoding Integration](../../third-party-service-evaluation/references/maps-and-geocoding.md).

## Sources and Boundaries

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| Minimum Scope: Foreground Location Access and the Location Button | Google Play Console Help | Living page; mandatory 2027-01-27 | Android foreground location and declarations |
| Understanding location in the background permissions | Google Play Console Help | Living page | Android background location approval |
| Request location permissions | Android Developers | Updated 2026-12-24 UTC | Android permission implementation |
| Requesting authorization to use location services | Apple Developer Documentation | Living page | Apple authorization levels and purpose strings |
| Geolocation | W3C | Candidate Recommendation Draft 2026-12-23 | Web standard; not a final Recommendation |
| Geolocation API | MDN Web Docs, Mozilla | Living page; Creative Commons license | Browser implementation details |

No separate reuse license was recorded for the Apple, Google, or W3C pages; this note only summarizes and links to them. Re-check before 2027-01-27 and whenever location permissions, target SDK, or store policies change. This reference has not been exercised in a project.
