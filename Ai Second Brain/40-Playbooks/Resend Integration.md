---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-18
review_by: 2027-03-18
risk: R3
tags: [playbook, backend, email, notifications, security]
sources:
  - https://resend.com/pricing
  - https://resend.com/changelog/trufflehog-secrets-revocation-program
  - https://resend.com/changelog/identity-check-protection
---

# Resend Integration

## Scope and Fit

This playbook covers Resend for transactional email — auth, billing, and alert emails — with React Email templates, on a Next.js stack. It is the concrete email choice in the catalog; the vault's email-deliverability-operations skill covers deliverability generically.

Use Resend when the app needs transactional email with a clean Next.js developer experience. Do not use this playbook for marketing campaigns at scale. The 2026-11-02 secondary research described no drag-and-drop campaign builder; that point was not re-verified against the vendor on 2026-12-18.

Vendor pricing checked 2026-12-18 lists inbound emails on the plan comparison and includes 3 inboxes on Free, Pro, and Scale ([resend.com/pricing](https://resend.com/pricing)). The same page states that every plan includes 3 inboxes and that each received email counts toward the transactional quota. Inbound email handling is outside this transactional-outbound playbook unless it is separately planned and security-reviewed.

## Trust Boundary

```text
server (Route Handler or Server Action) -> Resend API (key) -> recipient
untrusted client -> application authentication + authorization -> server only
```

The API key is a server secret. Email sending from the client is a spam and abuse hole, not a shortcut.

## Prerequisites and Approval Boundaries

- Apply the vault's email-deliverability-operations skill for domain authentication, bounce handling, and reputation.
- Accept an ADR covering which emails the app sends, from which domain, with what templates, and with what volume and burst policy (see cost shape below).
- Security-review the exact SDK version, template rendering, and unsubscribe and bounce handling before use.
- Domain verification, production sending, API key creation or rotation, and any change to a billing or auth email template are R3.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `RESEND_API_KEY` | Server secret only | Resend API authentication |
| `RESEND_FROM_DOMAIN` | Server config | Verified sending domain |
| `RESEND_FROM_ADDRESS` | Server config | From address on the verified domain |

Verify the sending domain's DNS: SPF, DKIM, and DMARC. An unverified or misconfigured domain is a deliverability and spoofing risk, not a minor setup detail.

## Integration Rules

- Send only from Route Handlers or Server Actions, never from the client, and only after the application's own authentication and authorization checks.
- Build templates with React Email, and keep every template's text and HTML versions in sync. A template that exists only as HTML is an accessibility and deliverability gap.
- Handle bounces, complaints, and unsubscribes explicitly, and suppress addresses that bounce repeatedly. Continuing to send to bouncing addresses damages the domain's reputation for every other email.
- Respect the Free plan's daily sending limit when planning bursts. Vendor pricing checked 2026-12-18 sets that limit at 100 sends per day on Free, and no daily limit on Pro or Scale ([resend.com/pricing](https://resend.com/pricing)). Plan bursts against the daily limit that the selected plan actually has. Recheck the current monthly quota before treating any monthly total as headroom; this playbook does not quote one.
- Log sends by template and recipient domain, without logging email bodies that contain personal data the app does not need to retain.
- Treat a live API key as revocable the moment it leaks, and keep a tested rotation path. See Account and API key security below.
- Do not use Resend for multi-channel notifications (email plus SMS plus push plus in-app) with preferences and digests. That is Novu's job in the catalog, and only once multi-channel complexity actually exists — Resend alone suffices for email-only.

### Account and API key security

Two vendor controls are current as of the pages checked on 2026-12-18. The behavior below is what Resend documents. The rotation and MFA steps are what this playbook requires in response.

**Automatic live-key revocation.** Verified from [TruffleHog Secrets Revocation](https://resend.com/changelog/trufflehog-secrets-revocation-program) (published 2026-11-04). That note states Resend became a GitHub secret scanning partner in July 2026, and that a Resend key exposed on public GitHub is revoked automatically. GitHub's program, as described there, covers public GitHub repositories and npm. The same note announces Resend as a launch partner in the TruffleHog Secrets Revocation Program. TruffleHog's additional scan locations listed there are Docker Hub images, Hugging Face datasets, PyPI and npm packages, GitLab repositories, Android apps, Firefox add-ons, and new pushes to GitHub. A key that still works is revoked as soon as the report arrives, and Resend emails admins with a link to where the key was found. The protection is on by default for every Resend account.

A leaked key becomes a production email outage as soon as automatic revocation lands. Maintain a tested key-rotation procedure, and alert on Resend 401 or other authentication errors. Revocation can remove the live key before a person rotates it by hand.

**Identity Check Protection.** Verified from [Identity Check Protection](https://resend.com/changelog/identity-check-protection) (published 2026-12-04). It is enabled for every Resend account. On an unrecognized browser, Resend requires step-up verification before creating an API key, approving an OAuth app, adding or disabling MFA, generating recovery codes, or inviting a team member. With MFA on, the step-up is the authenticator code. With MFA off, it is a 6-digit code emailed to the account, expiring in 10 minutes. After a successful check, that browser is remembered for 10 days.

Enable MFA on every admin account so the step-up is an authenticator code. The emailed 6-digit code is the path Resend uses when MFA is off.

## Cost Shape

Vendor-verified from [resend.com/pricing](https://resend.com/pricing), checked 2026-12-18. These figures are the rows present on that page's comparison tables and add-on descriptions.

| Item | Free | Pro | Scale |
|---|---|---|---|
| Daily sending limit | 100 | No limit | No limit |
| Custom domains | 3 | 10 | 1,000 |
| Data retention | 30 days | 30 days | 30 days |
| Inboxes included | 3 | 3 | 3 |

Scale add-ons listed on the same page: Dedicated IPs at $30 per month, available to customers sending more than 3,000 emails per day, and Single Sign-On at $150 per month. Enterprise retention, domains, and inboxes are described as flexible or contract-specific; do not treat the Free/Pro/Scale rows as Enterprise limits.

Recheck current monthly dollar amounts and monthly sending quotas on [resend.com/pricing](https://resend.com/pricing) before budgeting. Those tiers were not in the comparison tables fetched on 2026-12-18, so this playbook does not quote them. Earlier secondary claims of a single Free custom domain, and of specific monthly prices and monthly send quotas, are withdrawn.

## Verification

Before production use, verify in an isolated project: a send from a verified domain arrives with correct SPF, DKIM, and DMARC alignment; a template renders correctly in text and HTML; a bounce is recorded and the address suppressed; a client-side send attempt is rejected; and a burst above the selected plan's daily limit is handled gracefully rather than silently dropped.

Also verify the account controls:

- A key-rotation procedure has been run in a non-production environment: create a replacement key, move each environment to it, revoke the old key, and confirm sends succeed on the new key and fail on the old one.
- Authentication failures from Resend, including HTTP 401, alert a person who can rotate the key. Page an automatic revocation as an email outage.
- Every admin account has MFA enabled. On an unrecognized browser, creating an API key, approving an OAuth app, changing MFA, generating recovery codes, or inviting a member requires the Identity Check step-up (authenticator code when MFA is on).

## Rollback and Recovery

If Resend sending breaks, pause non-critical emails and surface the failure to the affected flow (for example, a password reset that cannot be sent must say so, not pretend it succeeded). If the API key is exposed, assume Resend may already have revoked it. Rotate to a prepared replacement key, update every environment, confirm the new key sends, and re-verify the domain configuration. Alarm on a production 401 immediately. The replacement key should already be prepared before that alarm.

## Re-Review Triggers

- Pricing, daily sending limit, custom-domain allowance, inbox allowance, retention, Dedicated IP or SSO add-ons, or monthly quota
- Secret-scanning partners, automatic API-key revocation, or the set of places a leaked key is revoked
- Identity Check step-up rules, MFA requirements, or admin-invite controls
- A decision to handle inbound email or marketing broadcasts inside this playbook
