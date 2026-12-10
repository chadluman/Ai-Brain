# Notification Evidence

Verified: 2026-10-21; push platform sections added and verified 2026-12-10.

## Email Standards

- [DMARC, RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html) is the May 2026 Standards Track replacement for RFC 7489. It defines domain-based authentication, policy, and alignment using SPF and DKIM results. Reporting is separated into companion RFCs 9990 and 9991.
- [DKIM, RFC 6376](https://www.rfc-editor.org/info/rfc6376/) defines domain-key signatures and lists later updates, including cryptographic algorithm guidance. Deployment must account for those updates, not only the base text.
- [SPF, RFC 7208](https://www.rfc-editor.org/rfc/rfc7208.html) defines authorization of sending hosts. SPF alone does not authenticate visible message content or replace DKIM and DMARC alignment.
- [One-Click Unsubscribe, RFC 8058](https://www.rfc-editor.org/rfc/rfc8058.html) defines a DKIM-protected mechanism for one-click list unsubscribe. Legal and provider requirements still need current jurisdiction and provider checks.

## Push Provider Evidence

- [Apple User Notifications](https://developer.apple.com/documentation/usernotifications) states that local and remote delivery is attempted but not guaranteed. The app and server need recovery paths for missed notifications.
- [Firebase message priority](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-priority) distinguishes normal and high priority and warns that high priority is for time-sensitive, user-visible work. Platform rules differ.
- [Firebase message lifespan](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan) distinguishes backend acceptance from device delivery and documents expiry and offline behavior.
- [Firebase collapsible messages](https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types) states that delivery order is not guaranteed and that newer collapsible state may replace older state.

## Push Platform Authentication and Token Hygiene (verified 2026-12-10)

- [Establishing a token-based connection to APNs](https://developer.apple.com/documentation/usernotifications/establishing-a-token-based-connection-to-apns) (Apple): token-based auth uses an ES256-signed JWT (`kid` Key ID, `iss` Team ID, `iat`) made with a `.p8` signing key. Refresh the token no more than once every 20 minutes and no less than once every 60 minutes; a token older than one hour is rejected with `ExpiredProviderToken` (403). Team-scoped keys can be restricted to Sandbox or Production (at most two per environment) and Apple recommends environment-specific keys; topic-specific keys narrow a key to chosen topics. One connection cannot carry tokens for multiple developer accounts. If a key may be compromised, revoke it, request a new one, and reopen all HTTP/2 connections. Store the `.p8` key as a secret, never in the repository or vault.
- [Sending notification requests to APNs](https://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns) (Apple): request headers, push types, priority, expiration, and collapse identifiers; read it before setting those fields.
- [Send a message using FCM HTTP v1 API](https://firebase.google.com/docs/cloud-messaging/send/v1-api) (Firebase, updated 2026-12-09): sends authorize with short-lived OAuth 2.0 access tokens from Application Default Credentials or a service account, not a static server key. The legacy HTTP and XMPP send APIs were deprecated on 2023-06-20 with shutdown starting 2024-07-22, so any integration still using `fcm.googleapis.com/fcm/send` or a `key=` server key must be migrated. Targets are tokens, topics, and conditions; device groups are deprecated and will be removed on 2027-09-29, so do not build new features on them.
- [Best practices for FCM registration token management](https://firebase.google.com/docs/cloud-messaging/manage-tokens) (Firebase, updated 2026-12-09): store each token with a timestamp and refresh it on the server periodically (Firebase suggests a job such as monthly); for Android, FCM treats a registration inactive for 270 days as expired and rejects sends to it; remove tokens on `UNREGISTERED` (404) and on `INVALID_ARGUMENT` (400) only when the payload is known to be valid. Stale tokens make delivery metrics look worse than they are.

## Web Push (verified 2026-12-10)

- [RFC 8030](https://www.rfc-editor.org/rfc/rfc8030.html) (generic event delivery using HTTP push), [RFC 8291](https://www.rfc-editor.org/rfc/rfc8291.html) (message encryption for Web Push), and [RFC 8292](https://www.rfc-editor.org/rfc/rfc8292.html) (VAPID application-server identification) are the IETF standards behind browser push. Keep the VAPID private key as a secret. RFC 8292 §4 lets a subscription be restricted to the application server's public key, so plan a key change as a client resubscription, not a silent swap.
- [W3C Push API](https://www.w3.org/TR/push-api/) was a Working Draft dated 2026-11-21 when checked; treat browser behavior as implementation-specific and test each target browser.
- [Web Push for Web Apps on iOS and iPadOS](https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/) (WebKit, 2023-02-16): Web Push on iPhone and iPad arrived with iOS and iPadOS 16.4 for web apps added to the Home Screen, not for ordinary Safari tabs.
- [Meet Declarative Web Push](https://webkit.org/blog/16535/meet-declarative-web-push/) (WebKit, 2025-03-27): Safari requires `userVisibleOnly: true` and revokes the subscription when a service worker fails to show a notification; Declarative Web Push (iOS and iPadOS 18.4, macOS 15.5 beta at announcement) lets a push message carrying `"web_push": 8030` and a `notification` with `title` and `navigate` display without a service worker, with the service worker optionally replacing it. Sending the declarative JSON shape and parsing the same shape in the service worker keeps older browsers working. Standardization was proposed to the Push API and Notifications API; check current browser support.

## Decision Boundaries

- Provider documentation establishes channel behavior, not consent, legality, deliverability, or product fitness.
- Opens and clicks can require tracking and can be inaccurate. Collect them only for a defined purpose and with appropriate disclosure and retention.
- Email authentication reduces spoofing and policy ambiguity but does not make content trustworthy or guarantee inbox placement.
- SMS and voice have country, carrier, identity, emergency, and cost rules that require a provider- and region-specific playbook before activation.
