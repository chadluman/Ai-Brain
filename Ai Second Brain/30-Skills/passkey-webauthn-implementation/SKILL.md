---
name: passkey-webauthn-implementation
description: Implement or review passkey (WebAuthn) registration, sign-in, autofill, upgrade, management, and native-app support for a web or mobile product. Use after identity-auth-selection has chosen passkeys, when wiring relying-party IDs, ceremonies, server verification, Android Credential Manager, iOS AuthenticationServices, or the Signal API.
---

# Passkey and WebAuthn Implementation

## Outcome

Ship passkey registration and sign-in that a maintained server library verifies, that works across the product's web origins and native apps, that coexists with existing sign-in during migration, and that keeps recovery and credential management as strong as sign-in.

This skill implements a decision. Whether passkeys are the primary authenticator, what fallback exists, and what assurance each journey needs belong to [Identity and Authentication Selection](../identity-auth-selection/SKILL.md). Recovery belongs to [Account Recovery Security](../account-recovery-security/SKILL.md); sessions created after sign-in belong to [Session and Cookie Security](../session-cookie-security/SKILL.md).

Read [Passkey and WebAuthn Evidence](references/passkey-webauthn-evidence.md) before fixing the relying-party ID, choosing options, or relying on a browser or platform feature.

## Snapshot and re-check

Dated 2026-12-10. WebAuthn Level 3 became a W3C Recommendation on 2026-08-25 and defines the JSON helpers, client capabilities, related origins, hints, and the Signal API used below. Browser and passkey-provider support for conditional create and the Signal API was taken from Chrome developer pages last updated 2025-12-22 and 2024-11-29; re-check current support before relying on either.

## Required Inputs

- identity decision record (passkeys primary or optional, fallback authenticators, assurance per journey) and the recovery design
- every web origin and native app (bundle and package identifiers, signing certificates) that must use the same credentials
- existing sign-in methods, account identifiers, and the migration population
- target browsers, operating systems, and passkey providers; shared-device, kiosk, and enterprise-managed-device needs
- accessibility, localization, support capacity, and regulatory or contractual assurance requirements

## Decisions That Are Hard to Reverse

1. **Relying-party ID.** Credentials are bound to the RP ID (a registrable domain suffix of the origin). Pick the domain that every current and planned origin and app can share, such as the bare registrable domain rather than a single subdomain. Changing it later strands existing passkeys. Use related origin requests (a `/.well-known/webauthn` list) only for genuinely separate domains, and only where target browsers support it.
2. **User handle.** `user.id` must be a random, opaque value of 1 to 64 bytes that contains no personal data (not an email or a database sequence). Keep it stable per account; registering again with the same user handle on Apple platforms replaces the existing passkey for that account.
3. **Credential record.** Store per credential: credential ID, public key, signature counter, transports, backup-eligible and backed-up flags, the RP ID used at registration, AAGUID if returned, created and last-used times, and a user-visible name. Keep many credentials per account.

## Workflow

1. Use a maintained, reviewed server library for option generation and verification. Do not hand-write CBOR, COSE, or signature checks. Adding the library is R2 and goes through [Software Supply Chain Review](../software-supply-chain-review/SKILL.md).
2. **Registration.** Generate a fresh random challenge per ceremony, bind it to the session, and expire it quickly. Request a discoverable credential (`residentKey: required` or `preferred`), set `userVerification` from the assurance decision, list existing credential IDs in `excludeCredentials`, and default attestation to `none` unless an enterprise requirement needs attestation and the privacy and maintenance cost is accepted.
3. **Server verification.** Verify, at minimum: the challenge matches and is unused, the origin is an allowed origin (including each native app origin), the RP ID hash matches, user presence and required user verification flags are set, the signature verifies with the stored public key, and the credential belongs to the account being signed in. Authenticators without a signature counter keep it constant at zero; when either the stored or new counter is non-zero and the new value does not increase, treat it as a possible clone or malfunction to investigate under the project's risk policy, not an automatic lockout.
4. **Sign-in.** Offer passkeys through form autofill (conditional mediation) on the existing username field, plus an explicit "sign in with a passkey" action. Feature-detect with `getClientCapabilities()` or `isConditionalMediationAvailable()` and keep the password or other fallback path working.
5. **Upgrade.** After a successful non-passkey sign-in, offer to create a passkey; where supported, use conditional create to add one automatically after password sign-in. Never block access on passkey creation.
6. **Management.** Give users a list of their passkeys with names, created and last-used dates, and provider where known; allow add, rename, and remove; require recent strong authentication for changes and notify the user on add or remove. Use the Signal API (`signalUnknownCredential`, `signalAllAcceptedCredentials`, `signalCurrentUserDetails`) to keep providers in sync after deletions and name changes, where supported.
7. **Native apps.** Android: use Credential Manager (Android 9 / API 28 and later) and publish Digital Asset Links linking the app to the RP domain. Apple: use AuthenticationServices with an associated domain of type `webcredentials` for the RP domain; passkeys in a `WKWebView` also require the associated domain. Verify both association files from a clean device before release; see [Mobile Deep Link Navigation](../mobile-deep-link-navigation/SKILL.md) for the shared association-file discipline.
8. **Test.** Cover each target browser and OS, synced and device-bound passkeys, cross-device (hybrid) sign-in, security keys, cancelled and timed-out ceremonies, duplicate registration, deleted server credential, renamed account, RP ID and origin mismatch, replayed challenge, account with only passkeys losing all devices, assistive technology, and rollback to the fallback method.

## Safety and Permission Boundaries

- Never log or store challenges beyond their lifetime, raw assertions, or authenticator data with personal data in analytics. Public keys are not secrets but are account-linked data.
- Do not ask for a second factor after a user-verified passkey sign-in unless the assurance decision requires it; record the reason if it does.
- Recovery must not be weaker than the passkey it replaces without an explicit, recorded risk acceptance.
- Changing the production RP ID, association files, or sign-in flow, or migrating real users, is R3: get authorization immediately before the change and keep a tested rollback to the previous sign-in path.

## Completion

Deliver the RP ID and origin decision (as an ADR when it constrains future domains), credential data model, chosen server library with review record, registration, sign-in, upgrade, and management flows, native association evidence, verification and negative test results per platform, support runbook for lost devices, monitoring of passkey adoption and failure reasons, and remaining risks.
