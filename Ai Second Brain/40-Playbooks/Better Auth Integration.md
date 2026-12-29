---
status: draft
owner: vault-owner
created: 2026-12-26
last_verified: 2026-12-26
review_by: 2027-03-26
risk: R3
tags: [playbook, auth, identity, better-auth, typescript, nextjs, security]
sources:
  - https://better-auth.com/docs/installation
  - https://better-auth.com/docs/integrations/next
  - https://better-auth.com/docs/reference/security
  - https://better-auth.com/docs/concepts/rate-limit
  - https://github.com/better-auth/better-auth/releases
  - https://raw.githubusercontent.com/better-auth/better-auth/main/LICENSE.md
---

# Better Auth Integration

## Scope and Fit

This playbook covers self-hosted [Better Auth](https://better-auth.com/docs/installation) in a TypeScript web application (with Next.js App Router as the reference mount path): core email/password or OAuth authentication, database-backed sessions, CSRF/origin protection, rate limiting, and secret rotation.

**Use Better Auth when:** you want MIT-licensed, self-hosted authentication stored inside your own database (SQLite, PostgreSQL, MySQL, MongoDB, or ORM adapters such as Drizzle/Prisma) without per-MAU/MRU SaaS pricing or external user-directory lock-in.

**Do not use Better Auth when:** you do not want operational ownership of auth schema migrations, email delivery, rate-limit storage, secret rotation, and security patching—or when enterprise turnkey SAML/SCIM/audit UI matters more than self-hosting (compare [Clerk Integration](Clerk%20Integration.md) or Auth0 in [Auth, Payments, and Hosting Services](../20-Catalog/Auth%20Payments%20Hosting%20Services.md)). Never treat authentication as a substitute for application authorization: Better Auth proves *who* the caller is, not *what* tenant or object they may access.

## Verified Snapshot (2026-12-26)

- **Latest release verified:** `better-auth` `v1.7.32` (released 2026-12-23, commit `5ee18a9`, [GitHub Releases](https://github.com/better-auth/better-auth/releases)). Verify exact pinned version, changelog breaking notes, and security advisories before installing (R2).
  - Note from `v1.7.32` release notes: if using Email OTP sign-in, use `signIn.emailOtp` rather than `verifyEmail`; if deleting rows with an empty `where`, use `deleteMany` instead of `adapter.delete`.
- **License:** MIT License (`better-auth/better-auth`, `LICENSE.md`).
- **Database requirement:** Requires a database for users/sessions (SQLite, PostgreSQL, MySQL, or adapters including Drizzle, Prisma, MongoDB). Stateless mode exists without a database, but most plugins require a database.
- **Bundle tip:** When using a database adapter (Drizzle, Prisma, MongoDB, or community adapter), official docs recommend importing `betterAuth` from `better-auth/minimal` to reduce bundle size.
- **Default security primitives (verify against your installed version):**
  - Password hashing: `scrypt` by default (customizable via `password: { hash, verify }`).
  - Sessions: default 7-day expiry, extended when used after `updateAge` (default 1 day); stored in DB or configured secondary storage for revocation.
  - CSRF & Origin checks: prefers non-simple requests (`application/json` or custom headers), checks `Origin` against `baseURL` + `trustedOrigins`, uses Fetch Metadata (`Sec-Fetch-Site`) for first-login/same-origin `Origin: null` edge cases, and sets `SameSite=Lax` cookies by default.
  - Production rate limit: enabled in production mode by default (100 requests / 10 seconds global window; stricter per-path rules such as `/sign-in/email` at 3 requests). Disabled in development unless `rateLimit: { enabled: true }`.

## Architecture & Data Flow

```text
Browser ──(HTTPS + cookies + Origin / Sec-Fetch-Site)──▶ /api/auth/[...all] (toNextJsHandler)
                                                                │
                                                  Better Auth instance (auth.ts)
                                                  • Origin / CSRF / Rate Limit
                                                  • Session & scrypt / OAuth PKCE
                                                                │
                                                                ▼
                                                  Your Database (Postgres / SQLite / ORM)
                                                  + optional secondary store (Redis)
```

App routes and API handlers validate the session on the server using the `auth` instance, then run application-level tenant and object authorization against your domain tables.

## Environment Variables (Names Only)

Never commit secret values or paste them into notes, chats, or PRs. Store in your host's secret manager (production/preview/dev strictly separated).

| Name | Purpose | Requirement & Storage |
|---|---|---|
| `BETTER_AUTH_SECRET` | Primary encryption/signing secret (minimum 32 high-entropy chars; e.g., `openssl rand -base64 32`) | Required, server-only secret manager; unique per environment |
| `BETTER_AUTH_SECRETS` | Versioned secret list for zero-downtime key rotation (new data includes key version; bare-hex legacy data falls back to `BETTER_AUTH_SECRET`) | Optional, server-only secret manager during/after rotation |
| `BETTER_AUTH_URL` | Canonical base URL of the app (e.g., `http://localhost:3000` locally, `https://app.example.com` in prod) | Required per environment; never leave localhost in prod `trustedOrigins` |
| `DATABASE_URL` (or adapter binding) | Database connection string for auth tables | Required for persistent/plugin setups; least-privilege DB role |

## Environments & Setup (R2 for local install; R3 for prod credentials/migrations)

1. **Pin & review dependencies (R2):** Install `better-auth` pinned in your lockfile after dependency/license/advisory review (no floating `latest` in CI).
2. **Create `auth.ts`:** Place in `src/lib/auth.ts` (or `lib/auth.ts`, `utils/auth.ts`, `app/lib/auth.ts`, or repo root). Export `auth` (named or default) configured with your database adapter (`drizzleAdapter(db, { provider: "pg" })`, Kysely/pool, Prisma, etc.).
3. **Generate & review schema migrations:**
   - Generate ORM schema or SQL migration with `npx auth@latest generate` — inspect generated SQL/indexes/constraints before applying, and prefer a pinned CLI version matching your `better-auth` release.
   - For the built-in Kysely adapter only, `npx auth@latest migrate` applies tables directly; do not run blind production migrations without backup and approval (R3).
4. **Mount the Next.js App Router handler:** Create `app/api/auth/[...all]/route.ts` exporting `export const { GET, POST } = toNextJsHandler(auth);` from `better-auth/next-js`. (For Next.js Pages Router, use `toNodeHandler` and set `bodyParser: false`.)
5. **Configure transactional email (if email verification / password reset / OTP enabled):** Wire an approved mail provider (e.g., [Resend Integration](Resend%20Integration.md)) and enforce email verification policies explicitly.

## Least-Privilege & Security Hardening

- **Never disable CSRF or Origin checks in production:** Do not set `disableCSRFCheck` or `disableOriginCheck` to work around misconfigured proxies or preview URLs. Fix `baseURL`, proxy headers, or `trustedOrigins` instead.
- **Keep `trustedOrigins` exact and environment-scoped:** List exact HTTPS production origins only. Do not leave `http://localhost:3000` in production `trustedOrigins`. Relative callback URLs must begin with a single `/` (protocol-relative `//...` and backslashes are rejected).
- **Rate limiting across serverless instances:** Because `auth.api` server-side calls bypass the built-in limiter and serverless workers have ephemeral memory, configure durable secondary storage (e.g., Redis via [Upstash Integration](Upstash%20Integration.md)) or database-backed rate-limit storage in multi-instance production. Confirm IP / trusted proxy header settings so attackers cannot spoof `X-Forwarded-For`.
- **OAuth / social login safety:** Use PKCE and state verification (default). Review account-linking rules and email-verification requirements before enabling multiple providers (cross-check [OAuth and OIDC Integration Security](../30-Skills/oauth-oidc-integration-security/SKILL.md)).
- **Cookies:** Keep `HttpOnly`, `Secure` (in HTTPS environments), and `SameSite=Lax` (default) unless a documented cross-site flow requires otherwise.
- **Secret rotation:** Use `BETTER_AUTH_SECRETS` for non-destructive rotation within the same encryption purpose (no downtime or DB migration; data lazily re-encrypts on write). Note: upgrading from shared encryption keys to purpose-specific keys invalidates pending OAuth/SAML state cookies and OAuth Proxy payloads—upgrade participating servers together and expect users to restart in-flight sign-in flows.

## Verification Checklist

- [ ] Clean install from lockfile; schema generated and reviewed for unique email constraints, indexes, and foreign keys.
- [ ] Sign-up, sign-in, session refresh, sign-out, and server-side session revocation all succeed in isolated dev/staging with synthetic accounts.
- [ ] Cross-origin POST from an untrusted `Origin` is rejected; `http://localhost` is absent from production `trustedOrigins`.
- [ ] Rate limit triggers on repeated `/sign-in/email` attempts with `rateLimit.enabled` verified in staging.
- [ ] Protected API routes reject missing/expired/revoked sessions (401) and wrong-tenant object IDs (403/404).
- [ ] Secret rotation dry-run tested in staging using `BETTER_AUTH_SECRETS` before touching production.
- [ ] Error responses and logs contain no passwords, tokens, session IDs, or `BETTER_AUTH_SECRET`.

## Monitoring & Cost Controls

- Monitor auth endpoint 4xx/5xx rates, 429 rate-limit hits, failed sign-in spikes, email-delivery bounce rates, and DB query latency on session/user tables.
- Self-hosted Better Auth avoids per-MAU vendor billing, but you pay for database connections/storage, rate-limit Redis/KV, transactional email volume, and ongoing maintenance.

## Rollback, Export, and Exit Path

- **Rollback:** Revert the app deploy and restore the previous lockfile/config. Keep database migrations additive (expand-and-contract) so an older release keeps working during rollback.
- **Secret rotation rollback:** Keep the prior secret version in `BETTER_AUTH_SECRETS` until lazy re-encryption or session TTL completes.
- **Export / exit:** Because users, accounts, and sessions live in your own database tables, migration to another provider requires exporting user records and password hashes (note `scrypt` parameter compatibility or progressive re-hash on login) plus mapping OAuth provider subject IDs. Sessions do not transfer across auth providers.

## Re-Review Triggers

- Any new minor/major `better-auth` release, security advisory, or breaking changelog item (especially cryptography, session, cookie, or CSRF behavior).
- Upgrading from shared keys to purpose-specific encryption keys.
- Adding plugins (Organizations, Passkeys, 2FA, SAML/SSO, Anonymous, Stripe/Billing) — review each plugin's extra tables, endpoints, and threat model separately.
- Changing hosting proxy/CDN topology (IP/trusted-proxy headers) or database/rate-limit storage.

## Related Vault Notes

- [Identity and Authentication Selection](../30-Skills/identity-auth-selection/SKILL.md)
- [Session and Cookie Security](../30-Skills/session-cookie-security/SKILL.md)
- [Passkey and WebAuthn Implementation](../30-Skills/passkey-webauthn-implementation/SKILL.md)
- [Account Recovery Security](../30-Skills/account-recovery-security/SKILL.md)
- [Clerk Integration](Clerk%20Integration.md) — hosted alternative
- [Managed Database Security Baseline](Managed%20Database%20Security%20Baseline.md)
