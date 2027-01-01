---
status: draft
owner: vault-owner
created: 2027-01-01
last_verified: 2027-01-01
review_by: 2027-04-01
risk: R0
tags: [skill, reference, streaming, youtube, kick, api]
sources:
  - https://developers.google.com/youtube/v3/live/docs/liveChatMessages/streamList
  - https://developers.google.com/youtube/v3/live/docs/liveChatMessages/list
  - https://developers.google.com/youtube/v3/live/streaming-live-chat
  - https://developers.google.com/youtube/v3/determine_quota_cost
  - https://developers.google.com/youtube/terms/developer-policies
  - https://docs.kick.com/getting-started/generating-tokens-oauth2-flow
  - https://docs.kick.com/events/subscribe-to-events
  - https://docs.kick.com/events/event-types
  - https://docs.kick.com/events/webhook-security
---

# YouTube and Kick Live Event Adapters

Verified 2027-01-01 against public official documentation. Use when connecting authorized YouTube or Kick channels to read live chat and channel events. Follow [Streaming Platform Adapter Design](../SKILL.md) for normalization and [OAuth and OIDC Integration Security](../../oauth-oidc-integration-security/SKILL.md) for authorization. Registering apps, connecting real channels, and subscribing to live events require the account owner's authorization.

## YouTube

- **Prefer streaming for live chat.** Google documents `liveChatMessages.streamList`, a server-streaming connection, alongside the polling method `liveChatMessages.list`. The [list reference](https://developers.google.com/youtube/v3/live/docs/liveChatMessages/list) recommends streaming to reduce polling and avoid exceeding quota.
- **Find and resume the chat.** Get the chat ID from `snippet.liveChatId` of a live broadcast or `liveStreamingDetails.activeLiveChatId` of a video. According to the [stream reference](https://developers.google.com/youtube/v3/live/docs/liveChatMessages/streamList), each stream sends recent history first, and the server closes it after about 10 seconds, with a 30-second RPC deadline. Reopen it with the latest `nextPageToken` passed as `pageToken`. The response includes `offlineAt` only when the underlying livestream is already offline.
- **Polling fallback.** For `list`, wait at least `pollingIntervalMillis` before requesting the next page. `streamList` omits that field.
- **Authorization.** Public live chats can be read with an API key or OAuth 2.0. Private, members-only, and paygated chats require OAuth 2.0. Both methods accept `youtube`, `youtube.readonly`, and `youtube.force-ssl` scopes; use `https://www.googleapis.com/auth/youtube.readonly` for a read-only user connection. Keep API keys and tokens on the server.
- **Quota.** The [quota calculator](https://developers.google.com/youtube/v3/determine_quota_cost) lists 5 units for each `list` call and 5 units for each `streamList` call. The default allocation for the shared bucket is 10,000 units per day, resetting at midnight Pacific Time. Invalid requests also consume quota. Budget every stream start and reconnection across all monitored channels, monitor usage, and request a larger quota before exceeding the default.
- **Scale.** Google's [streaming guide](https://developers.google.com/youtube/v3/live/streaming-live-chat) uses gRPC and recommends a pool of gRPC channels when monitoring many chats, because HTTP/2 limits concurrent streams per connection. Any gRPC library needs an exact-version security review.
- **Retention.** The [YouTube developer policies](https://developers.google.com/youtube/terms/developer-policies) generally limit storage of authorized data, other than specifically listed categories, to the purpose of the user's consent and no longer than 30 calendar days, after which it must be deleted or refreshed. Non-authorized data may be stored temporarily for no longer than 30 calendar days. When a user requests deletion, or revokes consent through the deletion mechanism the app provides, the policy requires deletion as soon as possible and within 7 calendar days. Review section III.E.4 for the full rules before storing chat or viewer data.

## Kick

- **Authorization.** Kick's [OAuth 2.1 documentation](https://docs.kick.com/getting-started/generating-tokens-oauth2-flow) describes app access tokens from the client-credentials flow for public data, and user access tokens from the authorization-code flow. Authorization uses `https://id.kick.com/oauth/authorize` and requires an exactly matching redirect URI, `state`, scopes, and a PKCE challenge with `S256`. Exchange and refresh tokens at `https://id.kick.com/oauth/token`; the documented requests include the client secret, so perform these requests on the server.
- **Token lifecycle.** Refreshing replaces both the access token and the refresh token; save both atomically. On disconnection, remove subscriptions and use `POST /oauth/revoke`. Kick recommends `localhost` rather than `127.0.0.1` for local redirect URIs because it documents a frontend bug affecting the latter.
- **Subscriptions.** [Subscribe to Events](https://docs.kick.com/events/subscribe-to-events) documents `POST https://api.kick.com/public/v1/events/subscriptions`, requiring `events:subscribe`, with `webhook` as the documented method. A user access token identifies its own broadcaster; an app access token requires `broadcaster_user_id`, and should still be used only with that broadcaster's authorization. Kick lists a limit of 10,000 subscriptions per event type for one app, and 1,000 for `chat.message.sent` for unverified apps. List and delete subscriptions through the same endpoint.
- **Events.** The [webhook payload reference](https://docs.kick.com/events/event-types) lists version 1 of: `chat.message.sent`, `channel.followed`, `channel.subscription.new`, `channel.subscription.renewal`, `channel.subscription.gifts`, `channel.reward.redemption.updated`, `livestream.status.updated`, `livestream.metadata.updated`, `moderation.banned`, and `kicks.gifted`.
- **Signature verification.** Per [Kick webhooks](https://docs.kick.com/events/webhook-security), Kick signs with its private key, unlike Twitch's HMAC. Verify the Base64 `Kick-Event-Signature` over `Kick-Event-Message-Id`, `Kick-Event-Message-Timestamp`, and the raw request body joined by periods. Kick's Go example uses RSA PKCS #1 v1.5 with SHA-256. Fetch the public key from `https://api.kick.com/public/v1/public-key`; do not hardcode it, because Kick can rotate it at any time.
- **Deduplication and failure.** Kick describes `Kick-Event-Message-Id` as the unique message ID and idempotency key. If an app's webhook continually fails to process an event for over a day, Kick automatically unsubscribes the app from that event, and the app must resubscribe.

## Integration Recommendations

The following are engineering recommendations, not platform guarantees:

- Treat the first YouTube response as recent history. Choose whether to display it, but do not replay it as new alerts. Deduplicate YouTube messages by message ID across reconnections.
- Show separate connected, degraded, and unauthorized states. Back off after unexpected YouTube errors or quota exhaustion rather than treating every disconnect as the normal end of a stream.
- Run one consumer per active chat where possible, share the resulting normalized events internally, and stop the consumer when the stream ends or the user disconnects.
- For Kick, cache the fetched public key and refresh it at a bounded rate when verification fails, so unauthenticated requests cannot cause unlimited key fetches. Reject stale or future timestamps within a documented tolerance, and record verified message IDs durably before triggering an alert.
- Periodically compare stored Kick subscriptions with the subscriptions returned by Kick, and alert when one is missing. Resubscribe only if the broadcaster is still connected.
- Map each platform's paid events to distinct event types. Do not infer an event capability for one platform from another platform, and do not scrape pages for events the official API does not provide.

## Verification

Use synthetic payloads and isolated test accounts:

- YouTube: normal server closure resumes with the latest page token; initial history does not replay alerts; repeated messages produce one alert; `offlineAt` stops consumption; quota errors degrade visibly.
- Kick: a valid signed payload is accepted; a modified body, invalid signature, or stale timestamp is rejected; key rotation recovers; duplicate deliveries produce one alert; a removed subscription is detected.
- Both: disconnecting a channel stops ingestion, revokes access where supported, and schedules stored data for deletion under the applicable policy.

## Sources and Boundaries

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [liveChatMessages.streamList](https://developers.google.com/youtube/v3/live/docs/liveChatMessages/streamList), [liveChatMessages.list](https://developers.google.com/youtube/v3/live/docs/liveChatMessages/list) | Google | Updated 2026-12-03; CC BY 4.0 unless otherwise noted | YouTube chat transport and authorization |
| [Streaming Live Chat](https://developers.google.com/youtube/v3/live/streaming-live-chat) | Google | Updated 2026-12-04; CC BY 4.0 unless otherwise noted | gRPC connection guidance |
| [Quota Calculator](https://developers.google.com/youtube/v3/determine_quota_cost) | Google | Updated 2026-12-03 | YouTube quota costs |
| [YouTube Developer Policies](https://developers.google.com/youtube/terms/developer-policies) | Google | Updated 2026-11-06 | Storage and deletion |
| [OAuth 2.1](https://docs.kick.com/getting-started/generating-tokens-oauth2-flow), [Subscribe to Events](https://docs.kick.com/events/subscribe-to-events), [Webhook Payloads](https://docs.kick.com/events/event-types), [Webhooks](https://docs.kick.com/events/webhook-security) | Kick | Living pages, accessed 2027-01-01 | Kick authorization, subscriptions, events, and webhook security |

Kick request rate limits, token lifetimes, pricing, and data-retention terms were not verified in this pass and must be checked before implementation. No platform integration was run. Re-check when either platform changes its API, quotas, scopes, or event types.

