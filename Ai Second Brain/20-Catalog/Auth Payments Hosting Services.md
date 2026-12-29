---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-26
review_by: 2027-03-22
risk: R3
tags: [catalog, auth, payments, hosting, managed-service]
sources:
  - https://clerk.com/docs/nextjs/getting-started/quickstart
  - https://auth0.com/pricing
  - https://docs.stripe.com/payments/checkout/build-subscriptions
  - https://stripe.com/managed-payments/pricing
  - https://www.paddle.com/pricing
  - https://docs.lemonsqueezy.com/migration/faq
  - https://vercel.com/kb/guide/how-to-add-vercel-environment-variables
  - https://www.netlify.com/pricing/
  - https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/
  - https://developers.cloudflare.com/workers/platform/pricing/
  - https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/
---

# Auth, Payments, and Hosting Services

## Scope

This is a curated, project-selection shortlist, like [Backend and Database Services](Backend%20and%20Database%20Services.md). It compares materially different service shapes for the three decisions most web products make first: who signs users in, who takes their money, and where the app runs. It is not a claim that these shortlisted services cover every valid option. Re-run [Identity and Auth Selection](../30-Skills/identity-auth-selection/SKILL.md), [Payments and Ledger Design](../30-Skills/payments-ledger-design/SKILL.md), [Hosting and Runtime Selection](../30-Skills/hosting-runtime-selection/SKILL.md), and [Third-Party Service Evaluation](../30-Skills/third-party-service-evaluation/Third-Party%20Service%20Evaluation.md) when a project's requirements point elsewhere.

No provider or executable dependency is approved by this note. Pricing, lifecycle, and framework-routing claims below were refreshed on 2026-12-22 directly against the linked vendor pages and Dec 2026 refreshed playbooks ([Clerk](../40-Playbooks/Clerk%20Integration.md), [Stripe](../40-Playbooks/Stripe%20Integration.md), [Vercel](../40-Playbooks/Vercel%20Integration.md)); vendors change prices, meters, and plan terms often, so pricing, quotas, regions, support, product maturity, API behavior, and security features must be rechecked from the vendor's own pricing and documentation pages for the exact plan and region before an ADR is accepted. Do not quote a price from this note to a customer or a budget without that recheck.

## Decide the Service Shape First

| Decision | Shape | What it supplies | What the application still owns |
|---|---|---|---|
| Auth | Hosted identity | Sign-in, sessions, and user management as a service, with SDKs and prebuilt UI | Authorization policy, tenant checks, session validation on every server call, and the migration path for users |
| Auth | Platform-bundled auth | Sign-in bundled with a database or backend platform | The same authorization policy, plus the platform's project lifecycle and limits |
| Payments | Payment processor | Card processing, checkout, and subscription billing; you are the seller | Tax registration and filing (unless a separate tax tool is added), refunds, disputes, and the ledger that turns payments into entitlements |
| Payments | Merchant of record | The provider is the seller, collects and remits tax, and handles disputes, for a higher percentage | Product pricing that absorbs that percentage, customer-relationship control, and the migration path for subscribers |
| Hosting | Framework-native platform | Git-based deploys, preview environments, CDN, and serverless functions tuned for one framework | Environment scoping, secret handling, usage budgets, and the exit path for data and routing |
| Hosting | Edge runtime | Code running close to users on a platform runtime, with no egress charge | Runtime compatibility, adapter support for the chosen framework, and CPU-per-request limits |

Do not choose a hosted auth service expecting it to enforce your authorization rules. Do not choose a payment provider expecting it to decide what a user is entitled to. Do not expose a secret key, service-role key, or webhook secret to a client or a public repository.

## Auth Shortlist

| Service | Shape and counting unit | Strong fit | Decisive limitations and risks | Security boundary | Portability and cost shape |
|---|---|---|---|---|---|
| [Clerk](../40-Playbooks/Clerk%20Integration.md) | Hosted identity; bills monthly retained users (MRU) — a user who returns 24 or more hours after signing up, so sign-up-and-bounce users do not count | Next.js and React products that want prebuilt sign-in UI, organizations, and a fast path to production | MRU overage is steep at scale; enterprise SSO connections beyond the first included connection are a per-connection monthly charge; dev and prod instances must stay separate; new apps from 2026-12-04 use RSA-3072 signing keys (existing apps can opt in per instance as of 2026-12-15) | Publishable key is client-safe; the secret key is server-only; always validate the session on the server, never trust a client claim; review social-connection email controls | Users can be exported and migrated, but session, organization, and webhook behavior need separate work. Cost grows with retained users, not sign-ups |
| Auth0 | Hosted identity (Okta); Free tier verified 2026-12-22 ([auth0.com/pricing](https://auth0.com/pricing)) up to 25,000 MAU (1 custom domain, 5 Organizations, 1 Enterprise Connection, Basic Attack Protection); paid Essentials/Professional tiers scale by MAU buckets | Products with enterprise SSO, complex Actions/rules, or a need for a mature, long-running identity platform | Paid tiers climb in discrete MAU buckets, so a small user-count increase can jump the bill; self-serve pricing ends at high volumes and becomes an enterprise quote; some B2B capabilities require B2B tier upgrades | Secret and management credentials are server-only; production and development tenants must be separate; MFA and attack protection belong on the production tier, not the free tier alone | Portable in the sense that it speaks standard OIDC, OAuth 2, and SAML, but Actions, rules, and tenant configuration are migration work. Cost grows in tier steps with MAU |
| [Better Auth](../40-Playbooks/Better%20Auth%20Integration.md) | Self-hosted TypeScript library (MIT; `v1.7.32` verified 2026-12-26); no per-MAU vendor charge, you pay for DB/KV/email infra | TypeScript/Next.js teams wanting database-owned users/sessions, ORM adapters, and zero vendor lock-in | You own schema migrations, transactional email, distributed rate-limit storage, secret rotation, and security patching; less turnkey for enterprise SAML/SCIM than hosted IdPs | `BETTER_AUTH_SECRET`/`BETTER_AUTH_SECRETS` stay server-only; never disable CSRF/Origin checks; validate sessions server-side on every request | Users and accounts live in your own DB (`scrypt` password hashes by default); sessions do not migrate across auth providers |
| Supabase Auth | Platform-bundled auth; bills MAU, bundled with a Supabase project | Products already building on Supabase Postgres, where auth, database, storage, and realtime live in one project | Auth follows the Supabase project lifecycle, including free-project pausing; SAML is metered; switching databases later means switching auth too, or running a separate auth service | Client key is only safe with least-privilege grants and tested row-level security on every exposed object; service-role access bypasses those policies | Core user data is portable, but auth configuration, storage, and realtime behavior are not. Cost is bundled with the database and other platform usage, which can hide the auth line item |

## Payments Shortlist

| Service | Shape and who is the seller | Strong fit | Decisive limitations and risks | Security boundary | Portability and cost shape |
|---|---|---|---|---|---|
| [Stripe](../40-Playbooks/Stripe%20Integration.md) | Processor (you are the seller), plus optional **Stripe Managed Payments** merchant of record for digital goods | Subscription SaaS with Checkout, Billing subscriptions, and Customer Portal; Managed Payments when you want Stripe to act as MoR | Standard processor leaves tax registration/filing to you unless Stripe Tax or Managed Payments is added; pin API versions (on `2026-09-30.endive`+, `payment_method_types` is removed from Checkout Sessions); Managed Payments excludes PayPal | Secret key and webhook secret are server-only; verify every webhook signature; use idempotency keys; never unlock an entitlement from a client-side success page | Customers, prices, and subscriptions can be exported, but your ledger is the source of truth for entitlements. Standard processing is 2.9% + $0.30 domestic US cards; **Managed Payments** adds a 3.5% MoR fee on top (verified 2026-12-22, [stripe.com/managed-payments/pricing](https://stripe.com/managed-payments/pricing)) |
| Paddle | Merchant of record; Paddle is the seller | Global B2B SaaS that wants sales tax, VAT, and GST handled by the provider, with one published all-in rate | The all-in percentage is higher than a processor's rate and grows with revenue; Paddle's name appears on the buyer's statement; subscriber migration is a sales-led process, not a self-serve export | API credentials are server-only; webhook verification and your own entitlement ledger still apply; the provider handles tax, not your authorization rules | Subscribers live in Paddle, so a move away needs a migration plan for payment methods and billing cycles. Published pay-as-you-go rate verified 2026-12-22 ([paddle.com/pricing](https://www.paddle.com/pricing)): **5% + $0.50 per Checkout transaction**, no monthly fee |
| Lemon Squeezy **(winding down — deprecated for new projects)** | Merchant of record; **firm shutdown 2027-03-31 (no extensions)** | **Do not select for new products.** Existing stores only, during migration | Verified 2026-12-22 ([wind-down FAQs](https://docs.lemonsqueezy.com/migration/faq)): every active store must migrate to Stripe Managed Payments or another provider by **2027-03-31** (start by mid-January 2027). Guided migration to Stripe Managed Payments is open, but **Managed Payments does not support PayPal** (PayPal subscribers must repurchase on a supported method) | Same webhook, credential, and ledger discipline during migration; preserve reconciliation records before closing the store | Migrate out now: eligible migrating Lemon Squeezy merchants receive a **promotional 1.5% Managed Payments fee through 2027-12-01** (standard is 3.5% + processing) vs Lemon Squeezy's 5% + $0.50 + surcharges |

## Hosting Shortlist

| Service | Shape and billing unit | Strong fit | Decisive limitations and risks | Security boundary | Portability and cost shape |
|---|---|---|---|---|---|
| [Vercel](../40-Playbooks/Vercel%20Integration.md) | Framework-native platform for Next.js; bills per developer seat plus metered usage | Next.js SaaS products that want preview deployments for every pull request and native framework behavior | Hobby is for personal, non-commercial use only, so a commercial product needs Pro; Pro is priced per developer seat; usage meters cover bandwidth, functions, builds, and image optimization; plan for Vercel's Cron Jobs to Schedules migration (playbook rechecked 2026-12-19) | Environment variables are scoped per environment; secret variables are write-only; changes apply only to the next deployment; `NEXT_PUBLIC_` values are inlined at build time; Turborepo caches must include read env vars; ECDSA P-384 is default TLS | A Next.js app is portable in principle, but framework-specific features, edge configuration, and integrations are migration work. Cost is seats plus usage, with a spend control that pauses deployments at a budget |
| Netlify | Git-based platform; credit-based pricing for new accounts since 2025-09-04 ([docs](https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/)) | Static and Jamstack sites, and small teams that want a flat Pro price with unlimited members | Switching from a legacy plan to credit-based billing is **irreversible**; deploys, bandwidth, and compute share one credit pool; free plan pauses sites at its cap | Same environment-scoping discipline as Vercel; preview and production variables must be separated; auto-recharge, if left on, removes the hard cap | Static output is portable; functions, forms, identity, and edge configuration are not. Verified 2026-12-22 ([netlify.com/pricing](https://www.netlify.com/pricing/)): Free $0/forever, Personal **$9/mo**, Pro **$20/mo** (unlimited members) plus credit packs |
| Cloudflare Workers and Pages | Edge runtime; bills requests and CPU time, with no egress charge (Pages Functions billed as Workers) | Static sites and edge APIs at scale, where bandwidth cost dominates and the app fits an edge runtime | The Workers runtime is not full Node.js (compatibility flags may be needed). Verified 2026-12-22 ([Next.js guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/)): Cloudflare now recommends **`vinext`** (beta) as the default path for Next.js on Workers, with OpenNext available for existing apps; start new projects on Workers rather than Pages | Same environment and secret discipline; Worker bindings replace direct DB credentials; a free-plan overage returns an error until reset; a Workers spending limit blocks new invocations after included usage and can interrupt every Worker on the account | Static assets are highly portable; Worker code, bindings, and storage (KV, D1, R2) are platform-specific. Verified 2026-12-22 ([pricing](https://developers.cloudflare.com/workers/platform/pricing/)): Workers Paid starts at **$5/mo** per account plus metered requests and CPU, with **zero egress** |

## Selection Rules

- Compare auth by the counting unit at your expected retained or active user count, not by the free tier alone. A generous free tier that counts a different population is not a cheaper plan.
- Compare payments by who is the seller and who files tax, not by the headline percentage alone. A merchant of record's higher percentage buys tax handling; a processor's lower percentage leaves tax with you.
- Compare hosting by commercial-use status, team seat model, and runtime fit, not by the free tier alone. A free plan that forbids commercial use, pauses at a hard cap, or needs an adapter for your framework is not a production plan.
- In every case, keep your own ledger for payments, your own authorization checks for auth, and your own usage budget and exit plan for hosting. The provider's dashboard is not a substitute for any of them.
