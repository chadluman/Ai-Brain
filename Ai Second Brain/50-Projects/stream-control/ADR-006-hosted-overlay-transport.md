---
status: approved
owner: Chad Luman
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R0
tags: [architecture, adr, overlays, realtime]
sources:
  - https://github.com/chadluman/Streamcontrol/issues/6
  - https://github.com/chadluman/Streamcontrol
  - https://vercel.com/docs/functions/limitations
  - https://vercel.com/docs/functions/streaming-functions
  - https://vercel.com/docs/functions/websockets
  - https://vercel.com/docs/functions/usage-and-pricing
  - https://neon.com/docs/realtime/overview
  - https://neon.com/pricing
  - https://neon.com/docs/connect/connection-pooling
  - https://ably.com/docs/platform/pricing/free
  - https://ably.com/pricing
  - https://pusher.com/channels/pricing/
  - https://upstash.com/docs/redis/overall/billing
  - https://upstash.com/docs/redis/features/restapi
---

# ADR-006 — Hosted overlay transport for production browser sources

## Status

Accepted (2026-12-31, Chad Luman)

Chad Luman accepted this ADR on 2026-12-31 at about 11:17 AM CT. The chosen option is the built-in Neon-backed snapshot plus short SSE from `apps/web` with a polling fallback. About 1–2 s latency is accepted. No push vendor.

This ADR does not authorize any implementation merge to `main`, production migration, new environment secret, new provider account, or paid plan. Every merge to `chadluman/Streamcontrol` `main` auto-deploys to `https://streamcontrol.studio`, which is an R3 effect and needs Chad's explicit OK right before merging.

## Context

[Issue #6](https://github.com/chadluman/Streamcontrol/issues/6) asks for overlay widgets (OBS browser sources) that work in production across multiple serverless instances, with authenticated workspace access and durable configuration. Its acceptance criteria: an overlay keeps receiving updates after a server restart and across instances, and an unauthenticated request cannot receive another workspace's overlay data.

How overlays work on `main` (`b4cfd68`, read 2026-12-31):

- `apps/web/src/lib/overlay/source-registry.ts` keeps source records in a process-global `Map` (`globalThis.__streamControlOverlayState`). Each record holds the widget snapshot, a sequence number, a 12-hour expiry and the set of SSE listeners. The registry allows at most 32 active sources.
- Tokens are HMAC-SHA256 capability tokens (`payload.signature`) carrying `sourceId`, `widgetId` and `expiresAt`. They are signed with `OVERLAY_SIGNING_SECRET`, or with a random key generated at startup when that variable is unset (`signingMode: "ephemeral"`). With an ephemeral key, tokens stop verifying after a restart even before the in-memory records are lost.
- `apps/web/src/lib/overlay/http.ts` rejects any overlay request whose hostname is not `localhost`, `127.0.0.1` or `[::1]` (`requireLocalOverlayRequest`, HTTP 403 `not-local`). Mutations also reject cross-site requests. So on `streamcontrol.studio` the overlay API is unavailable by design today.
- Issuing, updating and revoking a source (`/api/overlays/sources` POST/PUT/DELETE) is gated only by the loopback check. There is no Clerk session or workspace membership check, and records carry no `organization_id` or `creator_workspace_id`.
- `/api/overlays/stream` streams SSE from the in-memory listener set, with a 15-second heartbeat comment and an expiry timer.
- The renderer is `apps/web/src/app/overlays/source/page.tsx` with `overlay-source-client.tsx`. It opens `EventSource` on the stream route and shows connecting, live, reconnecting, closed and error states.
- `apps/overlay-renderer/README.md` says the separate renderer "remains intentionally unscaffolded" and "will be reconsidered when multi-instance hosting, persistent source state, desktop pairing, and OBS delivery require an independently deployable boundary."
- `proxy.ts` (Clerk middleware) matches only `/account`, `/app`, `/api/account`, billing checkout/portal, and sign-in/up. Overlay routes are outside it, which is correct for OBS browser sources that cannot sign in.
- `.env.example` reserves `REALTIME_URL`, but no code reads it.
- Constraints: Vercel Hobby and Neon Free. Production, Preview and Development share one Neon branch. Durable goals and alerts ([ADR-005](ADR-005-workspace-goals-and-alerts.md), Streamcontrol PR #17) were still open on 2026-12-31, and the untracked Nov 2 Neon migration drift is still unresolved.

## Decision Drivers

- Overlays survive function restarts, new deployments and requests landing on different instances
- Workspace isolation enforced on the server for every read, stream and poll, not inferred from the URL
- Durable overlay configuration (widget definition, latest render model, token state) across restarts
- Stay within free plans; no new paid service without Chad's approval
- Work within Vercel Hobby's function duration cap for long-lived connections
- Smallest complete solution; reuse Neon/Drizzle ([ADR-003](ADR-003-database-and-orm.md)) and Clerk workspace authorization ([ADR-002](ADR-002-identity-and-auth.md))
- Keep the local loopback overlay flow working for the desktop app and local OBS use
- Overlay pages hold no secrets and receive only their own source's data (vault skill `livestream-overlay-transport-design`)

## Non-Negotiable Gates

- Must run on Vercel Hobby without a paid plan upgrade, unless Chad approves the spend (R3)
- Must not put a Clerk session, platform OAuth token or provider secret in an overlay URL or page
- Must check the token-to-workspace binding on the server for every overlay request
- Must not depend on a beta service with no stability guarantee for production broadcast output, unless a fallback exists
- Must not require a long-lived database session held open by a serverless function beyond the function duration cap
- Production migrations, new production secrets, new external accounts and merges to `main` are R3 and need Chad's explicit OK

## Options Considered

| Option | Evidence verified on | Key strengths | Key weaknesses | Gate result |
|---|---|---|---|---|
| A. Neon Postgres as the durable store and change signal: overlay sources and latest snapshot in Postgres; overlay reads over short, bounded SSE windows (server checks the stored sequence about every 1–2 s and pushes when it changes) or conditional polling with `ETag`/`sequence`; client reconnects with its last sequence | 2026-12-31 | No new vendor, account or secret beyond the database already in use; state is durable by construction; any instance can serve any overlay; portable SQL | Adds database reads per connected overlay; latency of about 1–2 s (estimate); uses Neon Free compute hours and Vercel invocations | pass |
| B. Neon Realtime (live SQL queries) | 2026-12-31 | Push updates from Postgres without a second vendor; available on all Neon plans; free during beta | Beta; "transport protocol is not yet stable"; no row-level security yet; requires Postgres 18 or 19; enabling it turns on logical replication and "restarts all computes in the project, on all branches", which would hit the shared production branch; live queries may wake compute | fail (beta protocol, production restart, shared branch) — re-evaluate at GA |
| C. Postgres `LISTEN`/`NOTIFY` | 2026-12-31 | Native push inside Postgres | Needs a direct, continuous session; Neon says to use a direct connection for `LISTEN`/`NOTIFY`; a serverless function cannot hold that session past its duration cap, and every instance would need its own listener | fail (needs long-lived session) |
| D. Managed pub/sub: Ably | 2026-12-31 | Purpose-built fan-out; Free package: 500 MAU/month, 6,000,000 messages/month, 500 concurrent connections, 500 concurrent channels; Pro $29/month (1K MAUs, billed annually) | New account and API key (R3); another vendor holding event data; browser clients need short-lived tokens minted by our server; still needs durable config in Postgres | pass, but adds a vendor |
| E. Managed pub/sub: Pusher Channels | 2026-12-31 | Mature hosted channels; Sandbox free: 200k messages/day, 100 concurrent connections; Startup $49/month | New account and secret (R3); 100 concurrent connections on free tier; same durable-config need | pass, but adds a vendor |
| F. Upstash Redis pub/sub (REST `PUBLISH`, SSE `SUBSCRIBE`) | 2026-12-31 | Free tier: $0/month, 250 MB, 500K commands/month, 10 GB bandwidth, 1 database; REST works from serverless | New account and token (R3); the SSE `SUBSCRIBE` stream still runs inside a Vercel function, so it is still cut at the duration cap; pub/sub has no replay, so durable snapshot still needed; 500K commands/month is small if polling-like reads are counted as commands (inference) | pass, but adds a vendor without removing the duration problem |
| G. Separately hosted WebSocket service (always-on Node server on another host) | 2026-12-31 | True push, no duration cap | New host, deploy pipeline, monitoring and likely cost (no specific host priced this session); Vercel Functions can serve WebSockets on all plans, but those connections "close when the function reaches its maximum duration" and still need an external store to fan out across instances | pass, but most operational burden |

Vercel-native SSE is not a separate option. It is the delivery mechanism in A, B and F, and it is bounded by the duration cap in every case.

## Evidence

Verified facts (primary sources, accessed 2026-12-31):

- Vercel function maximum duration on Hobby is "300s default and maximum". Pro and Enterprise default to 300s, with an 800s maximum and a 1800s extended maximum in beta. The duration "includes time spent processing the request and sending the response, including streamed responses". [Vercel Functions Limits](https://vercel.com/docs/functions/limitations)
- "Streaming doesn't extend a function's maximum duration." [Streaming Responses from Vercel Functions](https://vercel.com/docs/functions/streaming-functions)
- Vercel WebSockets are "available on all plans". "Each connection stays on one function instance", and connections "close when the function reaches its maximum duration". Vercel recommends an external data store for state shared across instances, SSE for one-way updates, and managed realtime providers for high-volume fan-out. [Serving WebSockets with Vercel Functions](https://vercel.com/docs/functions/websockets)
- Hobby includes 4 hours Active CPU, 360 GB-hrs Provisioned Memory and 1 million invocations per month. Provisioned Memory counts "including time spent waiting for I/O" while a request is in flight. [Vercel Functions Pricing](https://vercel.com/docs/functions/usage-and-pricing)
- Neon Realtime is beta, available on all plans and "free to use during the beta". It requires Postgres 18 or 19. Enabling it "permanently changes `wal_level` to `logical` and restarts all computes in the project, on all branches". It does not yet support RLS, and "the transport protocol is not yet stable". Live queries may wake database compute, and outbound transfer counts as egress. [Neon Realtime overview](https://neon.com/docs/realtime/overview)
- Neon Free: $0/month, 100 CU-hours per project, 1 GB storage per project, 5 GB public egress per project, scale-to-zero after 5 minutes that cannot be turned off. [Neon Pricing](https://neon.com/pricing)
- Neon: "Use a direct connection for schema migrations, pg_dump, logical replication, and queries that depend on SET, LISTEN/NOTIFY, or session-level state." [Neon connection pooling](https://neon.com/docs/connect/connection-pooling)
- Ably Free package: 500 MAUs/month, 6,000,000 messages/month, 500 concurrent connections, 500 concurrent channels; exceeding limits restricts rather than cuts off. [Ably Free package](https://ably.com/docs/platform/pricing/free). Pro $29/month for 1K MAUs, billed annually. [Ably pricing](https://ably.com/pricing)
- Pusher Channels: Sandbox Free, 200k messages/day, 100 concurrent connections; Startup $49/month, 1 million messages/day, 500 connections. [Pusher Channels pricing](https://pusher.com/channels/pricing/)
- Upstash Redis Free: $0/month, 250 MB, 500K commands/month, 10 GB bandwidth, 1 database. Pay as You Go $0.20 per 100K commands. [Upstash Redis billing](https://upstash.com/docs/redis/overall/billing). The REST API offers `SUBSCRIBE` over SSE and `PUBLISH`. [Upstash REST API](https://upstash.com/docs/redis/features/restapi)

Repository facts (read-only clone of `main` `b4cfd68`, 2026-12-31): see Context.

Estimates and inferences (not measured):

- Overlay latency of about 1–2 s with a 1–2 s server-side sequence check is an estimate. It must be measured in the proof of concept.
- Database-read volume: one connected overlay checking every 2 s makes about 1,800 reads per hour. A handful of overlays running several hours a day stays far below 1 million Vercel invocations a month, but it keeps the Neon compute awake while overlays are connected, which counts against 100 CU-hours per month on Neon Free. Not measured.
- Whether the production Neon runs Postgres 18 or 19 was not checked (no database connection was made). This matters only for option B.

## Decision

Choose **Option A**: Neon Postgres holds durable overlay sources and their latest snapshot, and overlays receive updates through short, bounded SSE windows served by `apps/web`, with conditional polling as the fallback.

Design outline:

1. **Durable source records.** New table `stream_control.overlay_sources`: `id` (UUID), `organization_id`, `creator_workspace_id`, `widget_id`, `definition` and `model` (validated JSON using the existing Zod contracts), `sequence`, `token_hash` (SHA-256 of a random 256-bit token), `token_version`, `expires_at`, `revoked_at`, `created_by_user_id`, timestamps. Composite foreign key to `creator_workspaces (id, organization_id)`, following ADR-005. Store only the token hash, so a database read does not reveal usable URLs.
2. **Authenticated workspace management.** New workspace-scoped routes, for example `/api/account/workspaces/[workspaceId]/overlays`, guarded by `requireWorkspacePermission`: list and create need `workspaces.manage` (or a dedicated overlay permission if Chad prefers), update and revoke likewise, reads `workspaces.read`. Creating a source returns the browser-source URL once. Rotation issues a new token and invalidates the old hash. Revocation sets `revoked_at`.
3. **Overlay read path.** `/overlays/source?token=...` and a read endpoint hash the presented token, look up the record, and reject missing, expired, rotated or revoked tokens. The record's workspace binding decides what data is returned. The token is read-only and scoped to one source.
4. **Transport.** The SSE route sends the current snapshot immediately, then checks the stored `sequence` about every 1–2 s and pushes a `snapshot` event when it changes, with heartbeats as today. The server ends the stream cleanly after about 240 s, below Hobby's 300 s cap, and the browser's `EventSource` reconnects automatically and receives the full current snapshot again. If SSE fails repeatedly, the client falls back to conditional polling (`If-None-Match`/`sequence`, HTTP 304 when unchanged). Every reconnect or poll returns full state, so gaps cannot leave stale data on screen.
5. **Keep local mode.** The existing loopback-only in-memory transport stays for local desktop/OBS use. Hosted mode is enabled only when the database and a configured `OVERLAY_SIGNING_SECRET` or token scheme are present, and it never falls back to ephemeral signing in production.
6. **`apps/overlay-renderer`.** Keep the renderer as a route in `apps/web` (`/overlays/source`). A separate deploy would add a second Vercel project, its own environment and secrets, and cross-origin handling, without solving the multi-instance problem, which lives in shared state and transport, not in where the page is served. Revisit a separate renderer only if overlay traffic needs isolation from the dashboard, a separate domain, or a desktop-bundled renderer. Update the reserved app's README to record this decision.

Scope: hosted delivery of overlay widget snapshots for Stream Control Issue #6. It does not choose transports for Control Room live feeds, chat, or platform ingestion. It does not include the lightweight overlay editor, which Issue #6 leaves for after the transport is proven.

## Consequences

### Benefits

- Overlay state lives in Postgres, so restarts, redeployments and instance changes no longer lose sources
- No new vendor, account or paid plan; one fewer secret surface than a managed pub/sub
- Workspace authorization reuses the existing Clerk membership check
- The transport degrades to polling instead of failing

### Costs and Tradeoffs

- Update latency is about the check interval (estimate 1–2 s), slower than push
- Each connected overlay causes periodic database reads and keeps Neon compute awake while connected
- Streams reconnect about every 4 minutes; the client must resynchronize cleanly each time
- Adds a migration, which must be applied to production separately (R3)

### Risks and Mitigations

| Risk | Likelihood/impact | Mitigation | Owner |
|---|---|---|---|
| Neon Free compute hours exhausted by always-checking overlays | Medium / Medium | Measure in preview; lengthen interval when idle; stop checks for revoked/expired sources; consider push vendor only if measured usage demands it | Backend |
| Vercel Hobby invocations or provisioned memory exhausted | Low / Medium | Monitor usage; polling fallback with backoff; cap concurrent overlays per workspace | Backend |
| Overlay token leaked from a scene collection | Medium / Medium | Read-only, single-source scope; rotation and revocation; `Referrer-Policy: no-referrer`; store only hashes | Backend |
| Cross-workspace overlay data exposure | Low / High | Server-side token-hash lookup joined to workspace; negative tests for foreign tokens | Backend / QA & Release |
| Migration collides with untracked Nov 2 Neon drift or PR #17's `0005` numbering | Medium / High | Reconcile drift and confirm next migration number before writing the migration | Backend |
| Preview testing writes to the shared production Neon branch | Medium / High | Test against local throwaway databases; any preview use of the shared branch needs Chad's OK | Chad Luman |

## Cost and Operations

- Initial cost assumptions: no new service. Option A uses the existing Vercel Hobby and Neon Free plans.
- Ongoing cost model: within free allowances at small scale (estimate). Alternatives if push becomes necessary: Ably Free (500 MAU, 6M messages/month), Pusher Sandbox (200k messages/day, 100 connections), Upstash Free (500K commands/month). Paid tiers: Ably Pro $29/month, Pusher Startup $49/month, Upstash PAYG $0.20 per 100K commands. Any paid tier is R3.
- Operational burden: one migration, token rotation/revocation support, monitoring of overlay reads and errors.
- Monitoring and cost controls: log overlay stream opens, reconnects and authorization failures without tokens; watch Neon CU-hours and Vercel invocations.

## Exit Strategy

- Portability boundary: overlay source records in Postgres and the `OverlaySourceStreamEvent` contract. The renderer only depends on snapshot/closed events.
- Export or migration path: if a push transport is adopted later, keep Postgres as the source of truth and add the broker as a notification path; clients keep the same event contract.
- Replacement triggers: measured latency above the overlay budget, free-tier exhaustion, or Neon Realtime reaching GA with stable protocol and RLS.
- Expected switching cost: low while the event contract stays the same; moderate if clients must adopt a vendor SDK.

## Validation

- Proof of concept or benchmark needed: on a Vercel preview (or local production build), open the same overlay from two clients, update it through the workspace API, restart the server, and confirm both clients receive the new snapshot. Time from update to render.
- Success threshold: updates arrive after restart and on any instance; p95 update-to-render within about 3 s (proposed target, to confirm with Chad); a token from workspace A cannot read workspace B's source; revoked or rotated tokens stop receiving data within one check interval; streams end before 300 s and reconnect without visible loss.
- Result and evidence: not run; proposal only.

## Re-Evaluation

- Review date: 2027-03-31
- Triggering events: Neon Realtime GA, free-tier limits reached, Chad approving a paid realtime vendor, a move to Vercel Pro (800 s duration), or separation of Neon branches per environment
- Supersedes or is superseded by: none

## Implementation Plan (small PRs, each under about 400 changed lines)

Merging any of these to `main` deploys to production, so each merge is R3 and needs Chad's OK right before merging. The risk column rates the change itself.

| # | PR | Owner | Risk | Notes |
|---|---|---|---|---|
| 1 | Contracts: hosted overlay source schemas (workspace-scoped grant, token states, `transport: "hosted-sse" \| "poll"`), keeping `local-sse` valid | Backend | R2 | Additive types only |
| 2 | Database: `overlay_sources` Drizzle schema, repository with organization/workspace filters, migration file, local throwaway-database tests | Backend | R2 (applying the migration to production Neon is **R3**) | Confirm migration number after PR #17 and drift reconciliation |
| 3 | Backend: workspace-authorized list/create/rotate/revoke routes under `/api/account/workspaces/[workspaceId]/overlays` | Backend | R2 | Uses `requireWorkspacePermission` |
| 4 | Backend: hosted token verification by hash, snapshot read endpoint with `sequence`/`ETag`, durable update path | Backend | R2 | Negative tests for foreign, expired, revoked tokens |
| 5 | Backend: bounded SSE route for hosted mode (snapshot first, sequence checks, heartbeat, clean close around 240 s) | Backend | R2 | Local loopback mode unchanged |
| 6 | Frontend: overlay client reconnect/resync, stale indicator, polling fallback | Frontend | R2 | Works for local and hosted modes |
| 7 | Frontend: Widgets workspace issues, updates, rotates and revokes hosted browser-source URLs for signed-in workspaces; copy and lifecycle controls | Frontend | R2 | Depends on #3 |
| 8 | Docs: update `apps/overlay-renderer/README.md`, README and architecture notes to describe hosted transport and the decision to keep the renderer in `apps/web` | Frontend or Backend | R2 | |
| 9 | Production configuration: set a strong `OVERLAY_SIGNING_SECRET` (or confirm hash-only tokens need none) in Vercel production | Chad | **R3** (new/changed production secret) | Only secret names recorded |
| 10 | Apply the overlay migration to production Neon | Chad / operator | **R3** (production data change) | After drift reconciliation and backup check |
| 11 | Enable hosted overlays in production and verify on `streamcontrol.studio` | QA & Release | **R3** (production change) | After #9 and #10 |

## Owner Decisions for Chad

Recorded 2026-12-31 at about 11:17 AM CT:

1. Accepted Option A: the built-in Neon-backed snapshot plus short SSE from `apps/web` with a polling fallback. The renderer stays in `apps/web`.
2. About 1–2 s overlay latency is accepted. No push vendor.

Still open:

3. Approve each merge to `main`, the production migration, and any production secret change right before it happens.
4. Whether preview testing may touch the shared Neon branch, or must stay on local throwaway databases.

## Links

- [Issue #6](https://github.com/chadluman/Streamcontrol/issues/6)
- [ADR-002 — Identity and auth](ADR-002-identity-and-auth.md)
- [ADR-003 — Database and ORM](ADR-003-database-and-orm.md)
- [ADR-005 — Workspace-scoped durable goals and alerts](ADR-005-workspace-goals-and-alerts.md)
- [ADR-007 — Authorized TikTok LIVE adapter](ADR-007-tiktok-live-adapter.md)
- Vault skills: `30-Skills/livestream-overlay-transport-design/SKILL.md`, `30-Skills/realtime-transport-selection/SKILL.md`, `30-Skills/hosting-runtime-selection/SKILL.md` (draft guidance)
