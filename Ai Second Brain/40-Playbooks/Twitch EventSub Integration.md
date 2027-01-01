---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-24
review_by: 2027-03-24
risk: R3
tags: [playbook, livestream, twitch, eventsub, webhook, security]
sources:
  - https://dev.twitch.tv/docs/eventsub/handling-webhook-events/
  - https://dev.twitch.tv/docs/eventsub/handling-websocket-events/
  - https://dev.twitch.tv/docs/eventsub/manage-subscriptions/
  - https://dev.twitch.tv/docs/eventsub/reference/channel/
---

# Twitch EventSub Integration

## Scope and Fit

This playbook covers receiving real Twitch platform events — follows, subscriptions, cheers and bits, raids, hype trains, polls, predictions, goals, channel-point redemptions, and stream online and offline — via EventSub, for a SaaS backend or a desktop app.

Use EventSub when the product needs platform events. Do not use IRC as the event feed: follows are not delivered over IRC, and ecosystem tools (including Streamer.bot v1.0.5+) have migrated off Twitch IRC to EventSub. Do not use Kraken v5 or Webhooks v1; both are deprecated/removed.

Webhook HMAC verification, WebSocket lifecycle/close codes, `channel.follow` v2 authorization, and core subscription limits below were verified directly against `dev.twitch.tv/docs/eventsub/` on 2026-12-24. Re-check individual subscription types and app-level `max_total_cost` ceilings before scaling beyond initial integrations.

## Trust Boundary

```text
Twitch -> EventSub (webhook with HMAC signature, or WebSocket) -> SaaS backend or desktop app
SaaS backend -> verified, deduplicated, ordered event -> entitlement, alert, or overlay record
untrusted client -> application authentication + authorization -> server only
```

EventSub webhooks must be verified, deduplicated, and retried safely. An unverified webhook endpoint is an open door to forged follows, subs, and cheers.

## Prerequisites and Approval Boundaries

- Apply the vault's streaming-platform-adapter-design skill: authorized API only, narrow OAuth scopes, normalization to one internal event shape, deduplication by provider event id, and per-platform health.
- Accept an ADR covering transport choice (webhook for SaaS, WebSocket for desktop), scope list, subscription lifecycle, and retry and dedupe behaviour.
- Security-review the exact OAuth flow, token storage, HMAC verification, and webhook endpoint before use.
- OAuth authorization, token storage, webhook endpoint creation, and production subscription creation are R3.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `TWITCH_CLIENT_ID` | Public/server config | Twitch app identifier |
| `TWITCH_CLIENT_SECRET` | Server secret only | OAuth token exchange |
| `TWITCH_EVENTSUB_SECRET` | Server secret only | ASCII string, **10–100 chars** (e.g. `crypto.randomBytes(32)` hex-encoded to 64 chars); HMAC-SHA256 key |
| `TWITCH_ACCESS_TOKEN` | Server secret, per broadcaster, scoped | Helix calls and EventSub subscription management |
| `TWITCH_REFRESH_TOKEN` | Server secret, per broadcaster | Token renewal |

Request only the scopes each subscribed topic needs. For example, `channel.follow` version `2` requires `moderator:read:followers` (user token matching `moderator_user_id`, or an app token with prior authorization of that scope for `moderator_user_id`). Requesting every scope at once is scope creep and a trust cost with the broadcaster.

## Transport Choice

- **SaaS backend (Webhooks):** HTTPS callback on **port 443** with SSL.
  - Handle `Twitch-Eventsub-Message-Type` values: `notification`, `webhook_callback_verification`, and `revocation`. Normalize header names to lowercase in runtimes like JavaScript.
  - **HMAC-SHA256 verification:** Compute HMAC-SHA256 over `Twitch-Eventsub-Message-Id + Twitch-Eventsub-Message-Timestamp + raw_request_body` (exact order, raw unparsed body), prepend `sha256=`, and compare against `Twitch-Eventsub-Message-Signature` using a constant-time comparison. Return `403` (4XX) on mismatch before parsing or acting.
  - **Challenge response:** For `webhook_callback_verification`, return `200` with the raw challenge value in the body and a matching `Content-Length` header.
  - **Latency & retries:** Return `2XX` (e.g. `204`) quickly and process asynchronously; repeated slow responses or failures transition the subscription to `notification_failures_exceeded` and trigger revocation. All timestamps are RFC3339 with **nanoseconds**.
- **Desktop app with no public URL (WebSockets):** Connect to `wss://eventsub.wss.twitch.tv/ws` (optional `keepalive_timeout_seconds` whole integer `10`–`600`).
  - Outgoing-only from Twitch: sending any client message other than Pong causes Twitch to close the connection.
  - **10-second welcome window:** Subscribe using the `session.id` from `session_welcome` within 10 seconds or the connection closes with code `4003` (`Connection unused`).
  - **No replay on disconnect:** If the socket drops, reconnect and resubscribe; events missed during the outage are not replayed.
  - **Graceful `session_reconnect`:** Twitch sends a `reconnect_url` 30 seconds before closing the old edge socket. Connect to `reconnect_url` unmodified, keep the old socket open until `session_welcome` arrives on the new socket, then close the old one (close codes: `4004` reconnect grace time expired, `4005` network timeout, `4006` network error, `4007` invalid reconnect URL).
- **Helix REST** (`api.twitch.tv/helix/*`) is for queries and actions — streams, users, clips, polls, predictions, channel points, moderation, and chat send — not for the event feed itself.

## Verified Subscription Limits

- **WebSocket:** Maximum **3** WebSocket connections with enabled subscriptions per `(client_id, user_id)` token tuple (reconnecting via `reconnect_url` does not add to the count); maximum **300** enabled subscriptions per connection; `max_total_cost` is **10** across all subscriptions (disabled subscriptions do not count).
- **Visibility of disabled subscriptions in `GET /helix/eventsub/subscriptions`:** Minimum **1 minute** for WebSocket subscriptions versus minimum **10 days** for webhooks.
- **Webhooks:** Example responses report `max_total_cost: 10000`; verify your app's current cost ceiling and per-topic cost before scaling. Note that `type` and `status` query filters on `GET /helix/eventsub/subscriptions` are mutually exclusive.

## Integration Rules

- Normalize every EventSub topic to one internal event shape before it reaches alerts, overlays, or entitlements. Do not let Twitch topic shapes leak into product code.
- Deduplicate by `Twitch-Eventsub-Message-Id` (webhook) or `metadata.message_id` (WebSocket). EventSub delivery is at-least-once, so a duplicate follow must not double-fire an alert or double-count revenue.
- Make every handler idempotent and ordered where order matters (for example, a subscription before its follow, or a hype train's levels in sequence).
- Handle retries explicitly: a handler that fails must be safe to re-run, and a handler that succeeds must not be re-run as a new event.
- Track subscription status per broadcaster and per topic (`enabled`, `webhook_callback_verification_pending`, `webhook_callback_verification_failed`, `notification_failures_exceeded`, `authorization_revoked`). A silently expired or revoked subscription is a silently dead alert feed; surface it.
- Never promise parity across platforms. YouTube chat is quota-limited and offers server streaming or polling; Kick uses signed webhooks. See [YouTube and Kick Live Event Adapters](../30-Skills/streaming-platform-adapter-design/references/youtube-and-kick-live-events.md); neither platform is assumed equal to Twitch.

## Verification

Before any live use, verify in an isolated test: OAuth with the minimum scopes, one subscription per topic the product uses, a signed webhook (including bad-signature `403` rejection) or WebSocket event received and verified, a duplicate message id dropped, a failed handler retried without double-firing, and a revoked token surfaced as unhealthy rather than silently ignored.

## Rollback and Recovery

If EventSub delivery breaks, pause alert firing for the affected topics and show the outage to the streamer, rather than firing stale or duplicate alerts. Revoke and re-create subscriptions only through the reviewed flow, and rotate the EventSub secret if it was ever exposed.
