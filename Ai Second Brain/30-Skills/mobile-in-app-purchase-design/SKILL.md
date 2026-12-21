---
name: mobile-in-app-purchase-design
description: Design digital-goods and subscription billing for iOS and Android apps with Apple In-App Purchase (StoreKit 2, App Store Server API and Notifications V2) and Google Play Billing, including server-side verification, entitlement sync, restore, refunds, and the current external-purchase and billing-choice rules by storefront. Use when a mobile app sells digital content, features, or subscriptions; for web-only billing use Payments and Ledger Design.
---

# Mobile In-App Purchase Design

## Outcome

A store-billing design in which every digital purchase made through Apple or Google is verified on the server, recorded once in the product's own entitlement record, restorable on a new device, reversible on refund, and reconciled against store data, with the store rules that apply to each storefront written down and dated instead of assumed.

## Snapshot and re-check

Verified 2026-12-10 from official Apple and Google pages (see [evidence](references/mobile-in-app-purchase-evidence.md)). Versions, deadlines, fees, and regional programs change; re-check them for the exact submission date.

- Apple: StoreKit 2 is the current Swift API (signed JWS transactions, `Transaction.currentEntitlements`, `Transaction.updates`); the original StoreKit API is listed as deprecated for new work. App Store Server Notifications V1 is deprecated; implement V2.
- Google: Play Billing Library 9.2.1 was released 2026-12-08. Versions 7 and lower are past their 2026-08-31 deadline (extension ended 2026-11-01); version 8 is supported to 2027-08-31 and version 9 to 2028-08-31. Billing Choice APIs need version 9.1 or higher.
- Store rules differ by storefront. The App Review Guidelines (last updated 2026-10-16 when checked) allow buttons and links to other purchase methods in the United States storefront without an entitlement, and elsewhere only through approved StoreKit External Purchase Link Entitlements. Google Play's billing choice program was available from 2026-06-30 in the EEA and UK and from 2026-09-30 in Australia and Japan; the United States has its own existing programs.

## Supporting skills

- [Subscription Entitlement Design](../subscription-entitlement-design/SKILL.md) — the entitlement record, lifecycle transitions, idempotent ordered events, and reconciliation this skill feeds. Apple and Google events are the "provider events" there.
- [Payments and Ledger Design](../payments-ledger-design/SKILL.md) and [Billing Reconciliation Operations](../billing-reconciliation-operations/SKILL.md) — money movement and reconciliation when the product also bills outside the stores.
- [Monetization Model Design](../monetization-model-design/SKILL.md) — decides whether the model suits store billing and which channels it may use.
- [App Store Policy Readiness](../app-store-policy-readiness/SKILL.md) and [Mobile Release Operations](../mobile-release-operations/SKILL.md) — submission, declarations, toolchain deadlines, and staged release.
- [Webhook Integration Design](../webhook-integration-design/SKILL.md) — receiving Apple server notifications and Google real-time developer notifications safely.
- [Tax and Invoicing Readiness](../tax-invoicing-readiness/SKILL.md) — the store is usually the seller of record for in-store sales; confirm that per storefront rather than assuming it.
- [User Account Lifecycle](../user-account-lifecycle/SKILL.md) — account deletion and linking purchases to accounts.

## Required Inputs

- product types sold (consumable, non-consumable, auto-renewable subscription, other) and what each unlocks
- platforms, minimum OS versions, storefronts and countries, and whether the same account is used on web, iOS, and Android
- the product's own entitlement record and account model, or the plan to create them
- whether any purchase path outside the stores is planned (web checkout, external link, alternative billing) and for which regions
- server runtime, secret store, and how store credentials will be held
- refund, trial, offer, family-sharing, grace-period, and win-back policy

## Safety and Permission Boundaries

- This skill is R0 guidance. Creating or editing store products or prices, accepting agreements, entering tax or banking data, enabling notifications against production, enrolling in an external-purchase or billing-choice program, and shipping a billing change are R3 and need explicit authorization at that step.
- Never place App Store Connect API keys, in-app purchase keys, Google service-account credentials, or signing keys in the app, repository, vault, logs, or chat. Record only the secret name, owner, and storage location. See [Secrets and Configuration Management](../secrets-config-management/SKILL.md).
- The app is untrusted. Never grant a lasting entitlement from a client claim, a local receipt check alone, or a purchase-flow "success" callback; verify on the server against Apple or Google, then write the entitlement.
- Test with the store sandboxes, Xcode StoreKit testing, and Play test tracks and license testers, using synthetic accounts. Do not charge a real card or use real user accounts to test.
- Store rules are not legal advice. Consumer-protection, tax, and regional rules (EU, UK, Japan, Brazil, Australia, United States) may require qualified review.

## Workflow

1. Decide the billing channels per storefront first. Digital features, content, and subscriptions consumed in the app generally must use the store's billing on that store unless a documented exception applies (for example reader apps, multiplatform access to content bought elsewhere, person-to-person services, or goods and services consumed outside the app). Record the guideline or policy section, the storefront, and the date for each decision. Physical goods and services use other payment providers, not store billing.
2. Define the catalogue once, store-neutral: feature names, product types, and a mapping from each store product ID to a feature set. The entitlement record names features, not store SKUs.
3. Apple client: use StoreKit 2. Load products, start purchases with `Product.purchase`, observe `Transaction.updates` from app launch so renewals, refunds, Ask to Buy, and purchases made outside the app are handled, finish transactions only after the entitlement is delivered, and provide a restore path (`AppStore.sync` and `Transaction.currentEntitlements`). Set `appAccountToken` to a per-user identifier you can map back to your account, not to personal data. Apple requires a restore mechanism for restorable purchases and says purchased in-app currencies may not expire.
4. Google client: use the current Play Billing Library. Query product details, launch the billing flow with `obfuscatedAccountId` (and a profile ID where useful), handle `PurchasesUpdatedListener`, call `queryPurchasesAsync` on launch and resume, and keep one active `BillingClient` connection. Pending purchases are not entitlements until the state is `PURCHASED`.
5. Verify on the server. Apple: validate signed transactions and renewal information, or call the App Store Server API; do not trust on-device state alone. Google: verify the purchase token with the Google Play Developer API (subscriptions and in-app purchases APIs). Match the store account identifier to your account before granting.
6. Acknowledge and consume correctly on Google Play. Acknowledge each purchase within three days or Google refunds it automatically; consume consumables only after delivery; check the acknowledgement or consumption state before repeating. Prefer doing this from the backend.
7. Receive server events. Apple: App Store Server Notifications V2 to an HTTPS endpoint, with production and sandbox opted in separately and the TEST notification used to prove the path. Google: real-time developer notifications through Cloud Pub/Sub. Verify authenticity, deduplicate by notification or transaction ID, order by event time, and respond with the success code only after the event is durably stored (see [Webhook Integration Design](../webhook-integration-design/SKILL.md)).
8. Map subscription states to access. Apple and Google both distinguish active, cancelled-but-paid, grace period, billing retry or hold, paused (Google), refunded, and expired. Decide per state what access remains and write it into the entitlement policy; do not infer access from one flag.
9. Handle refunds and revocation. Apple sends refund and revoke notifications; Google reports voided purchases and subscription state changes. Revoke or downgrade according to policy and audit the change.
10. Cross-platform accounts: one user can hold purchases from Apple, Google, and web. Keep one entitlement record per feature with a source per grant, apply a documented precedence rule, and avoid double-charging a user who already holds an active entitlement from another source. See [Subscription Entitlement Design](../subscription-entitlement-design/SKILL.md).
11. External purchase and alternative billing (only where the monetization decision calls for it). Treat each as a program with an enrolment, eligibility, reporting, fee, and customer-support duty, not as a toggle. Apple: the StoreKit External Purchase Link Entitlements and the External Purchase reporting flow, including `EXTERNAL_PURCHASE_TOKEN` notifications for unreported tokens; the United States storefront needs no entitlement for links and buttons. Google: enrolment in the billing choice program (or the existing United States and EEA programs), Play Billing Library 9.1 or higher, a user choice between Google Play Billing and the alternative, and reporting each alternative transaction with its external transaction token through the Google Play Developer API. Link destinations must be owned by the developer, must not carry personal data insecurely, and must match what the user was told. Confirm fees and reporting deadlines from the live program pages before committing.
12. Test the matrix: first purchase, restore on a second device, renewal, upgrade and downgrade, failed renewal through grace to expiry, cancellation, refund, family sharing where enabled, offer redemption, pending purchase, duplicate and out-of-order notifications, a missed notification repaired by reconciliation, and an account that is deleted while subscribed.
13. Reconcile on a schedule against the App Store Server API and the Google Play Developer API, and alert on every mismatch between store state and the entitlement record.
14. Monitor Play Billing Library deprecation dates, StoreKit and Server API changes, and the guideline and policy pages, and schedule an upgrade before each deadline.

## Stopping Conditions

Stop and ask when the product sells digital goods through a channel the stores do not permit for that storefront, when entitlement would be granted from unverified data, when store credentials would leave the secret store, or when a region or program condition cannot be confirmed from an official page.

## Required Output

- storefront-by-storefront billing channel decision with rule citations and dates
- store-neutral catalogue and product-ID-to-feature mapping
- client, server verification, and notification design for each store, with idempotency and ordering rules
- subscription-state-to-access policy and refund or revocation policy
- cross-platform entitlement precedence rule
- test matrix with sandbox evidence, reconciliation plan, and deadline watch list

## Completion Gate

Do not call billing ready until a purchase verified only on the server grants access, restore works on a clean device, refund and expiry revoke access, duplicate and out-of-order events are harmless, reconciliation reports a seeded mismatch, store rules are cited per storefront with dates, and no secret appears in the client, repository, or logs.

## Conditional Reference

Read [Mobile In-App Purchase Evidence](references/mobile-in-app-purchase-evidence.md) when citing Apple or Google billing, external-purchase, or deprecation facts.
