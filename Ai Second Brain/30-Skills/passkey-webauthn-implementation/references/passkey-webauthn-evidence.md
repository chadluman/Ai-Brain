# Passkey and WebAuthn Evidence

Verified: 2026-12-10. The W3C specification is the normative source. Google, Apple, and Android pages are primary sources for their own browsers, platforms, and passkey providers and secondary sources for general practice. Browser support statements age quickly; re-check them.

## Standard

- [Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/) — W3C Recommendation, 2026-08-25. Defines the RP ID and its relation to the origin; the user handle as an opaque value of at most 64 bytes that must not contain personally identifying information (`create()` throws `TypeError` if `user.id` is empty or longer than 64 bytes); related origin requests via a `/.well-known/webauthn` list (§5.1 validation; clients that do not support it reject a non-matching RP ID with `SecurityError`); recording the RP ID at registration so the credential can later be used across domains via related origins; JSON helpers (`parseCreationOptionsFromJSON`, `parseRequestOptionsFromJSON`, `toJSON`); `getClientCapabilities()`; conditional mediation; `hints`; backup-eligible and backup-state flags; attestation conveyance; the signature counter (authenticators that do not implement one keep it at zero; if either stored or new value is non-zero and the new value is not greater, a cloned or malfunctioning authenticator may exist); and the Signal API (`signalUnknownCredential`, `signalAllAcceptedCredentials`, `signalCurrentUserDetails`). All of these names were confirmed present in the Recommendation text on 2026-12-10.

## Server and web guidance

- [Server-side passkey authentication](https://developers.google.com/identity/passkeys/developer-guides/server-authentication) (Google, updated 2026-10-27) — the challenge must be random, unique per attempt, and stored in the user's session; verification checks RP ID and origin, the challenge, user presence and verification flags, and the signature with the stored public key; Google recommends relying on a server library rather than implementing verification from scratch (its examples use SimpleWebAuthn, which is a third-party library and still needs a project security review).
- [Sign in with a passkey through form autofill](https://web.dev/articles/passkey-form-autofill) (web.dev) — conditional UI on the existing username field so password and passkey users share one form; checklist: autofill sign-in, signal unknown credentials, prompt to create a passkey after sign-in, conditional create after password sign-in, prompt for a local passkey after cross-device sign-in, and keep provider details in sync; states a second factor after passkey sign-in adds little security value.
- [Help users adopt passkeys more seamlessly](https://developer.chrome.com/docs/identity/webauthn-conditional-create) (Chrome, updated 2025-12-22) — conditional create (automatic passkey creation) is supported by Safari on macOS, all browsers on iOS, and Chrome on desktop and Android with their default passkey providers.
- [Keep passkeys consistent with credentials on your server with the Signal API](https://developer.chrome.com/docs/identity/webauthn-signal-api) (Chrome, updated 2024-11-29) — at that date Chrome supported the Signal API on desktop and Android, Safari was "supportive but not yet implemented", and Firefox had not stated a position. Treat this as stale until re-checked.
- [passkeys.dev](https://passkeys.dev/) — FIDO Alliance and W3C community developer resource with specification and device-support references. Use as a lead and cross-check, not as the authority.

## Native platforms

- [About Credential Manager](https://developer.android.com/identity/sign-in/credential-manager) (Android, updated 2026-10-28) — the recommended Jetpack API for passkeys, passwords, federated sign-in, and digital credentials; replaces legacy Google Sign-In, One Tap, Smart Lock for Passwords, and FIDO2 APIs; WebView compatible.
- [Create a passkey](https://developer.android.com/identity/passkeys/create-passkeys) (Android, updated 2026-12-07) — prerequisites: Digital Asset Links set up and target devices running Android 9 (API level 28) or higher.
- [Supporting passkeys](https://developer.apple.com/documentation/authenticationservices/supporting-passkeys) (Apple) — passkeys use iCloud Keychain; registration and assertion requests require an associated domain with the `webcredentials` service type; AutoFill-assisted requests surface passkeys on a `username` text field; registering with the same user ID overwrites the existing passkey on the user's devices; `WKWebView` passkeys require the RP ID as an associated domain.
- [Supporting associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains) (Apple) — already in the Source Registry for deep links; the same association file carries `webcredentials`.

## Evidence boundaries

- No implementation was built or tested in this pass. Library choice, exact option defaults, and per-platform behavior must be proven in an isolated test with dummy accounts.
- Assurance-level claims (for example NIST SP 800-63B-4 classifications of synced passkeys) were not re-read for this skill; use [Identity Standards](../../identity-auth-selection/references/identity-standards.md) and the current NIST text when an assurance level is contractually required.
- Related origin request support across browsers was not verified; check before planning a multi-domain RP.
