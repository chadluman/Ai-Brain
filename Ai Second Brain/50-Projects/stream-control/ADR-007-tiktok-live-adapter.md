---
status: approved
owner: Chad Luman
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R0
tags: [architecture, adr, tiktok, integrations]
sources:
  - https://github.com/chadluman/Streamcontrol/issues/4
  - https://github.com/chadluman/Streamcontrol
  - https://developers.tiktok.com/docs/en/tiktok-api-scopes
  - https://developers.tiktok.com/docs/en/scopes-overview
  - https://developers.tiktok.com/docs/en/webhooks-events
  - https://developers.tiktok.com/docs/en/welcome
  - https://developers.tiktok.com/docs/en/changelog
  - https://developers.tiktok.com/docs/en/getting-started-faq
  - https://developers.tiktok.com/docs/en/app-review-guidelines
  - https://developers.tiktok.com/docs/en/our-guidelines-developer-guidelines
  - https://developers.tiktok.com/docs/en/research-api-faq
  - https://www.tiktok.com/legal/page/global/tik-tok-developer-terms-of-service/en
  - https://www.tiktok.com/legal/page/us/terms-of-service/en
  - https://github.com/zerodytrash/TikTok-Live-Connector
---

# ADR-007 — Authorized TikTok LIVE adapter

## Status

Accepted (2026-12-31, Chad Luman)

Chad Luman accepted this ADR on 2026-12-31 at about 11:17 AM CT. The chosen option is official TikTok Login Kit account linking plus a capability list, with the mock kept as a clearly labeled demo feed. Unofficial or reverse-engineered clients stay rejected.

This ADR does not authorize registering a TikTok developer app, submitting it for review, creating or storing TikTok credentials, adding the encryption key, adding production secrets, running production migrations, or merging to `main` (which auto-deploys to production). TikTok app registration, credentials, the encryption key and the production migration remain R3 owner actions and are not authorized.

## Context

[Issue #4](https://github.com/chadluman/Streamcontrol/issues/4) asks for one authorized TikTok connection that delivers real live activity into the existing normalized event pipeline, with clear connected and disconnected states. It also asks the team to research and document only legitimately available TikTok LIVE capabilities.

Current state on `main` (`b4cfd68`, read 2026-12-31):

- `packages/events/src/mock-tiktok-adapter.ts`: `MockTikTokAdapter` implements `LivePlatformAdapter` with `mode = "mock"`. `connect()` reports "TikTok simulated — Events are generated locally. No TikTok account is connected." It generates comments, likes, gifts, joins, follows and shares on a timer.
- `packages/contracts/src/platform-adapter.ts`: `LivePlatformAdapter` has `platform`, `mode: "mock" | "authorized"`, `connect`, `disconnect`, `getStatus` and `subscribe`. `AdapterStatus.state` is `connected | connecting | disconnected | error`.
- `packages/contracts/src/live-event.ts`: normalized events `stream.started`, `stream.ended`, `viewer.joined`, `viewer.followed`, `viewer.subscribed`, `viewer.shared`, `chat.comment`, `engagement.like`, `gift.received`, `goal.updated`, `automation.executed`, `system.warning`, each with `id`, `platform`, `occurredAt`, optional `sessionId`, `actor` and `rawEventId`.
- The web demo (`apps/web/src/features/demo/demo-context.tsx`) runs `MockTikTokAdapter` in the browser. The integrations catalog marks TikTok "Authorized account connection" as planned.
- `.env.example` reserves `TIKTOK_CLIENT_ID` and `TIKTOK_CLIENT_SECRET` (blank placeholders).
- The repository `AGENTS.md` forbids scraping credentials, requesting TikTok passwords, capturing session cookies, bypassing eligibility controls, reverse engineering authentication, and using "undocumented private endpoints as the core architecture". It requires keeping `MockTikTokAdapter` for development and testing.

## Decision Drivers

- Only legitimate, documented TikTok capabilities and authorization paths
- Compliance with TikTok's Terms of Service and Developer Terms, and with the repository's TikTok rules
- Keep the normalized event interface so Control Room, goals, alerts and widgets do not depend on TikTok payloads
- Honest connection states: mock data must never be shown as live
- Keep the mock adapter as a fallback for demo, development and tests
- No new secrets or external accounts without Chad

## Non-Negotiable Gates

- No unofficial, reverse-engineered or scraping-based TikTok LIVE clients
- No TikTok passwords, session cookies or stream keys collected from users
- No claim of LIVE event support that TikTok does not document
- Registering a developer app, submitting for review, and storing client secrets are owner/R3 actions
- Production migrations and merges to `main` are R3

## What TikTok officially offers today (verified 2026-12-31)

Verified facts from TikTok for Developers pages, accessed 2026-12-31:

- The [Scopes Reference](https://developers.tiktok.com/docs/en/tiktok-api-scopes) lists scopes for Login Kit/user info (`user.info.basic`, `user.info.profile`, `user.info.stats`), video (`video.list`, `video.publish`, `video.upload`, `video.manage`, `video.collab`), research, data portability, local services, music and Minis. Under the topic **LIVE**, it lists only:
  - `smb.creator_data.read`: "Allows the app to read daily statistics for partner creators within the authorized scope."
  - `smb.partner_event.write`: "Allows the app to report partner events in batches on behalf of authorized partners."
  Neither is a real-time feed of LIVE comments, gifts, likes, follows, shares or viewer counts. Both are described as partner scopes; eligibility and access requirements for them are not stated on that page and were not verified.
- The [Webhook Events](https://developers.tiktok.com/docs/en/webhooks-events) page lists `authorization.removed`, `video.upload.failed`, `video.publish.completed` and `portability.download.ready`. No LIVE event webhooks are listed.
- The [Developer Docs welcome page](https://developers.tiktok.com/docs/en/welcome) lists Login & Identity, Share to TikTok, Content Posting, Content Display, Research & Insights, TikTok GO, Mini Games and Mini Dramas. No public LIVE events product is listed.
- The [Changelog](https://developers.tiktok.com/docs/en/changelog) entries from 2023 through November 19, 2026 show no launch of a public LIVE events API.
- [Scopes Overview](https://developers.tiktok.com/docs/en/scopes-overview): scopes must be added to the app and approved, and each user must also authorize the app for those scopes.
- [Developer Guidelines](https://developers.tiktok.com/docs/en/our-guidelines-developer-guidelines): "all apps seeking to integrate with our APIs and SDKs in Live are reviewed"; "We do not provide an official review timeline or any guarantees for approval." Violations "will likely lead to immediate revocation of your integration and a permanent ban".
- [App Review FAQ](https://developers.tiktok.com/docs/en/getting-started-faq): "App review may take several days to two weeks after submission." Web apps applying for Login Kit must provide a valid redirect URI. Sandbox mode is available for development.
- [App Review Guidelines](https://developers.tiktok.com/docs/en/app-review-guidelines): requires a custom app name, description, an official website with visible Privacy Policy and Terms links, a valid redirect URI for web apps, least-privilege scopes, an explanation of each scope, and at least one demo video of the end-to-end flow. "Apps must not be for private or personal use." "Apps that are still in development or testing will not be approved."
- [Research API FAQ](https://developers.tiktok.com/docs/en/research-api-faq): "Am I a creator, advertiser, or commercial user. Am I eligible for access to the Research Tools? No." Research access is not a path for a creator tool.
- [TikTok Developer Terms of Service](https://www.tiktok.com/legal/page/global/tik-tok-developer-terms-of-service/en) (last modified Dec 26, 2025) prohibit reverse engineering the TikTok Developer Services or TikTok Services, and restrict unauthorized automated collection.
- [TikTok Terms of Service (US)](https://www.tiktok.com/legal/page/us/terms-of-service/en) prohibit users to "scrape, crawl, export or otherwise extract any data or content in any form, for any purpose, from the Platform using any automated system or software, including automated 'bots,' except as approved in writing".

Not verified: whether TikTok offers a private or partner-only LIVE events program outside the public documentation. No public documentation of one was found. TikTok API for Business pages did not render readable content to the fetch used here. If Chad has a TikTok partner contact, that is the legitimate way to ask.

## Options Considered

| Option | Evidence verified on | Key strengths | Key weaknesses | Gate result |
|---|---|---|---|---|
| A. Official TikTok Login Kit OAuth for account linking (`user.info.basic`), plus a capability record that marks LIVE events unavailable; mock stays as clearly labeled demo | 2026-12-31 | Documented, authorized path; gives a real "TikTok account connected" identity and handles `authorization.removed`; honest about LIVE events | Does not deliver real LIVE events; needs app registration and review (owner action) | pass |
| B. Official LIVE partner scopes (`smb.creator_data.read`, `smb.partner_event.write`) | 2026-12-31 | Official LIVE-topic scopes | Daily partner statistics and partner event reporting, not real-time LIVE events; partner eligibility unverified | fail for Issue #4's goal (not real-time live activity); revisit if Chad obtains partner access |
| C. TikTok Research API | 2026-12-31 | Official public-data access | Not available to commercial users; not real-time | fail |
| D. Unofficial/reverse-engineered LIVE clients (for example [TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector), which describes itself as "Unofficial, Unaffiliated with ByteDance" and "a reverse engineering project" that "reads TikTok's internal Webcast push service directly" with "No login, credentials or app registration") and hosted services built on them | 2026-12-31 | Would deliver real-time comments, gifts, likes, follows | Reverse engineering and automated extraction conflict with TikTok's Developer Terms and Terms of Service; uses undocumented private endpoints, which the repository `AGENTS.md` forbids as core architecture; can break without notice | **Rejected** (ToS and policy risk) |
| E. Keep the mock only, with no TikTok account linking | 2026-12-31 | No external dependency | No authorized connection; Issue #4 stays open | pass as interim state only |

## Evidence

See "What TikTok officially offers today" above. All sources accessed 2026-12-31.

Inference: because no documented public API delivers real-time TikTok LIVE events, Issue #4's acceptance criterion "A connected creator sees real TikTok live events" cannot be met through legitimate public APIs today. It could change if TikTok publishes such an API or grants partner access.

## Decision

Adopt **Option A**, designed so a real LIVE event source can be plugged in later without changing downstream consumers:

1. **Capability record.** Add a TikTok capability description: account linking (available after app approval), profile read (available after approval), LIVE events (unavailable through documented public APIs), outbound chat (unavailable), partner daily statistics (partner-only, unverified). The integrations UI shows these plainly.
2. **Account linking.** Server-side OAuth authorization-code flow with Login Kit, `state` checked, redirect URI registered, tokens stored server-side only, encrypted, scoped to the workspace. Handle refresh, expiry, user revocation and the `authorization.removed` webhook. This needs `TIKTOK_CLIENT_ID`/`TIKTOK_CLIENT_SECRET` (R3, Chad) and app review (owner action).
3. **Adapter behind the existing interface.** Add `TikTokAccountAdapter` (or a connection service) that reports `mode: "authorized"` and connection state. Extend `AdapterStatus` with explicit states such as `unauthorized`, `not-live` and `unavailable` only if needed, keeping existing states valid. Because no LIVE events are available, the authorized adapter does not emit `chat.comment`, `gift.received` and similar events.
4. **Event-source port.** Define an internal `TikTokLiveEventSource` interface that maps provider payloads to `LiveEvent` through `parseLiveEvent`, with deduplication by `rawEventId`. Implement it only with the mock and recorded fixtures now. A future official source implements the same interface.
5. **Mock stays as fallback, clearly separated.** Demo mode keeps `MockTikTokAdapter`. A connected workspace never shows mock events as live. Disconnecting shows an explicit disconnected state.
6. **Reject unofficial clients.** Do not add TikTok-Live-Connector, its ports, or hosted services that rely on TikTok's internal Webcast endpoints.

Scope: TikTok only (Issue #4). Twitch, Kick and YouTube adapters (Issue #5) are separate decisions.

## Consequences

### Benefits

- Stays within TikTok's terms and the repository's rules
- Creators can link a real TikTok identity once the app is approved
- The pipeline is ready for an official LIVE source if one becomes available
- Demo and live states stay clearly separated

### Costs and Tradeoffs

- Real TikTok LIVE events remain unavailable, so Issue #4 cannot be fully closed on public APIs today
- Account linking needs Chad to register and submit a TikTok app, with review taking days to weeks and no guaranteed approval
- Token storage needs encryption and a new secret

### Risks and Mitigations

| Risk | Likelihood/impact | Mitigation | Owner |
|---|---|---|---|
| Pressure to use unofficial LIVE clients to meet the acceptance criterion | Medium / High | Record rejection and ToS risk here; require a new ADR to revisit | Architect / Chad Luman |
| TikTok app review rejected (for example, site not fully developed or demo video missing) | Medium / Medium | Prepare website, privacy/terms links, redirect URI and demo video before submission | Chad Luman |
| TikTok tokens exposed | Low / High | Server-side encrypted storage; never in client bundles, overlay URLs or logs | Backend |
| Mock events mistaken for live events | Medium / Medium | Explicit mode labels and disconnected states; tests | Frontend / QA & Release |
| Token table migration collides with drift or other pending migrations | Medium / High | Reconcile drift and confirm migration numbering first | Backend |

## Cost and Operations

- Initial cost assumptions: TikTok for Developers registration has no published fee on the pages reviewed; no price was verified either way.
- Ongoing cost model: no paid service proposed.
- Operational burden: token refresh, revocation handling, webhook verification, review maintenance.
- Monitoring and cost controls: connection health per workspace; no token values in logs.

## Exit Strategy

- Portability boundary: `LivePlatformAdapter`, `LiveEvent` and the proposed `TikTokLiveEventSource` interface.
- Export or migration path: disconnect and delete stored TikTok tokens per workspace; normalized events remain platform-neutral.
- Replacement triggers: TikTok publishes an official LIVE events API, grants partner access, or changes Login Kit requirements.
- Expected switching cost: low for adding an official source behind the event-source port.

## Validation

- Proof of concept or benchmark needed: in a TikTok sandbox app (after Chad creates one), complete Login Kit linking for a test account, show connected state, revoke access and confirm the disconnected state.
- Success threshold: linking works with only approved scopes; tokens never reach the browser; revocation leads to an explicit disconnected state; demo mode remains labeled simulated.
- Result and evidence: not run; proposal only.

## Re-Evaluation

- Review date: 2027-03-31
- Triggering events: TikTok announces a LIVE events API or partner program, app review outcome, or a change in TikTok terms
- Supersedes or is superseded by: none

## Implementation Plan (small PRs, each under about 400 changed lines)

Merging any of these to `main` deploys to production, so each merge is R3 and needs Chad's OK right before merging. The risk column rates the change itself.

| # | PR | Owner | Risk | Notes |
|---|---|---|---|---|
| 1 | Docs: TikTok capability matrix (available, needs approval, unavailable, rejected unofficial clients with ToS citations) | Backend | R2 | Can start now |
| 2 | Contracts: TikTok capability types, connection status states, `TikTokLiveEventSource` interface | Backend | R2 | Keep existing adapter contract valid |
| 3 | Events: fixture-based normalizer and deduplication by `rawEventId`, tested with recorded sample payloads shaped like the normalized model (no unofficial payloads) | Backend | R2 | Mock remains |
| 4 | Backend: OAuth start/callback routes for Login Kit with `state` validation, behind a flag that stays off until credentials exist | Backend | R2 (credentials are **R3**) | Disabled in production until configured |
| 5 | Database: `tiktok_connections` table (workspace-scoped, encrypted tokens), repository, migration file, local tests | Backend | R2 (production migration and encryption key are **R3**) | Confirm migration number after drift reconciliation |
| 6 | Backend: token refresh, disconnect, and `authorization.removed` webhook handling with signature verification | Backend | R2 | |
| 7 | Frontend: Integrations page shows TikTok connection state and capability matrix; connect/disconnect controls | Frontend | R2 | |
| 8 | Frontend: Control Room and demo keep mock clearly labeled; connected workspace shows "LIVE events unavailable" rather than mock data | Frontend | R2 | |
| 9 | Chad registers a TikTok for Developers app, configures redirect URI, and submits for review | Chad | **R3 / owner action** | Review may take several days to two weeks; approval not guaranteed |
| 10 | Add `TIKTOK_CLIENT_ID`, `TIKTOK_CLIENT_SECRET` and a token encryption key to Vercel (and webhook settings) | Chad | **R3** (new secrets) | Names only recorded |
| 11 | Apply the TikTok connections migration to production Neon and enable linking | Chad / operator | **R3** | After #9 and #10 |

## Owner Decisions for Chad

Recorded 2026-12-31 at about 11:17 AM CT:

1. Accepted Option A: official TikTok Login Kit account linking plus a capability list, with the mock kept as a clearly labeled demo feed.
2. Unofficial or reverse-engineered clients stay rejected.

Still open:

3. Whether to ask TikTok, through an official partner or support channel, whether any authorized LIVE events access exists for creator tools.
4. Whether to register and submit a TikTok developer app for review (owner action), and who prepares the website, privacy/terms links and demo video. Not authorized.
5. Approve new TikTok secrets, the encryption key, the production migration and each merge to `main` right before they happen. TikTok app registration, credentials, the encryption key and the production migration remain R3 owner actions and are not authorized.

## Amendment — 2026-12-31 (Architect decision)

Account linking rule:

- A workspace has at most one active TikTok link.
- A TikTok account (`open_id`) has at most one active link per organization. Moving that account to another workspace in the same organization requires unlinking it first. A link attempt while an active link exists in that organization is rejected; it does not auto-revoke the existing link.
- The same TikTok account may be linked in different organizations. Each organization keeps its own grant and tokens. Tokens are never shared across organizations.
- Enforce with partial unique indexes on `(organization_id, tiktok_open_id)` and on `(workspace_id)`, `WHERE state in ('linked','expired')`.
- Keep revoked and unlinked rows for audit, but delete their access and refresh tokens.

TikTok's `authorization.removed` webhook means the user revoked StreamControl's whole app authorization. That revocation is per app and user, not per organization. Revoking every active connection for that `open_id` across all organizations is intended. Delete the access and refresh tokens on those revoked rows, including rows revoked by `authorization.removed`. Each organization must relink with a new grant.

This amendment does not authorize TikTok app registration, credentials, the encryption key, a production migration, or a merge to `main`.

## Links

- [Issue #4](https://github.com/chadluman/Streamcontrol/issues/4)
- [Issue #5](https://github.com/chadluman/Streamcontrol/issues/5)
- [ADR-002 — Identity and auth](ADR-002-identity-and-auth.md)
- [ADR-006 — Hosted overlay transport](ADR-006-hosted-overlay-transport.md)
- Vault skill: `30-Skills/streaming-platform-adapter-design/SKILL.md` (draft guidance)
