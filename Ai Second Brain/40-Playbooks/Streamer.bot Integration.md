---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-24
review_by: 2027-03-24
risk: R3
tags: [playbook, livestream, streamer-bot, automation, desktop, obs]
sources:
  - https://docs.streamer.bot/api/websocket/guide/configuration
  - https://docs.streamer.bot/api/websocket/guide/client
  - https://docs.streamer.bot/api/websocket/requests
  - https://docs.streamer.bot/changelogs/v1.0.7
  - https://registry.npmjs.org/@streamerbot/client/latest
---

# Streamer.bot Integration

## Scope and Fit

This playbook covers bridging to Streamer.bot, a free, Windows-first local automation app, so StreamControl can trigger automations a streamer already owns instead of rebuilding them. Streamer.bot connects to a broadcaster (Twitch, YouTube, Kick) and to OBS WebSocket v5, and runs Actions (ordered sub-actions) in response to Triggers (chat commands, channel points, follows, subscriptions, and others), with C# sub-actions for custom logic.

Use Streamer.bot as a local automation bridge. Do not use it as the SaaS backend: action logic lives on the streamer's PC, not in the cloud, so state must be synced to StreamControl through its WebSocket API, not assumed to be shared.

**Version currency (verified 2026-12-24):** Streamer.bot `v1.0.5+` (hotfix `v1.0.7` released 2026-08-06) removed the legacy Twitch IRC connection and moved remaining events onto EventSub, and tightened variable-name parsing (spaces are no longer allowed in variable names). Latest `@streamerbot/client` on npm is `2.0.2` (MIT). Note that Streamer.bot's official `/api/websocket/authentication` page is marked "Documentation Needed" as of 2026-12-24, so verify the auth handshake directly against the installed version before relying on it.

## Trust Boundary

```text
streamer PC -> Streamer.bot -> OBS (localhost:4455) + broadcaster platforms
StreamControl (desktop or local bridge) -> Streamer.bot WebSocket (127.0.0.1:8080/) -> DoAction / Subscribe
web client -> SaaS backend -> NEVER directly to Streamer.bot
```

Streamer.bot's WebSocket server is local-only in this design. Setting `Address` to `0.0.0.0` exposes it to all network interfaces; remote exposure needs the same VPN or TLS tunnel discipline as obs-websocket and is not the default.

## Prerequisites and Approval Boundaries

- Apply the OBS WebSocket Integration playbook for the OBS side, and the vault's streaming-platform-adapter-design skill for event normalization.
- Accept an ADR covering which Streamer.bot actions StreamControl may trigger, which events it subscribes to, authentication enforcement, and what happens when Streamer.bot is not running.
- Security-review the exact client library (`@streamerbot/client`), action ids, and any C# sub-actions before use.
- Enabling/reconfiguring Streamer.bot's WebSocket server, and triggering actions that change scenes, sources, or stream state, are R3 in a live context.

## Configuration Inventory

In Streamer.bot: `Servers/Clients > WebSocket Server`. Official defaults (verified 2026-12-24): `Auto Start: true`, `Address: 127.0.0.1`, `Port: 8080`, `Endpoint: /`, **`Authentication: false`**, **`Enforce: false`**.

> **Security caveat:** Because `Auto Start` is `true` and `Authentication` is `false` by default, the server starts unauthenticated on localhost. Furthermore, **enabling `Authentication` alone only protects privileged requests (such as `SendMessage`)** — you must **also enable `Enforce`** so all clients must authenticate via `Authenticate` before sending any request.

| Name | Exposure | Purpose |
|---|---|---|
| `STREAMERBOT_HOST` | Local config only | Default `127.0.0.1` (never `0.0.0.0` in the default design) |
| `STREAMERBOT_PORT` | Local config only | Default `8080` |
| `STREAMERBOT_ENDPOINT` | Local config only | Default `/` |
| `STREAMERBOT_PASSWORD` | Local secret, never in client code or logs | Required when `Authentication` (and recommended `Enforce`) is enabled |
| `STREAMERBOT_ACTION_IDS` | Local config, reviewed list | The only actions StreamControl may trigger, by id or name |

Use the `@streamerbot/client` library (auto-subscribes via `.on()`) or direct JSON WebSocket requests (`{ "request": "<request>", "id": "<id>" }` returning `{ "status": "ok" | "error", "id": "<request-id>" }`): subscribe explicitly with `Subscribe`, execute actions with `DoAction`, and list actions with `GetActions`.

## Integration Rules

- Require `Authentication: true` and `Enforce: true` whenever other local processes or users share the machine, and never bind `0.0.0.0` without a reviewed VPN/TLS boundary.
- Subscribe only to the events the product consumes. Events are not sent unless subscribed, and Streamer.bot's docs explicitly warn against the `*` wildcard in production because it generates high event volume.
- Trigger actions by reviewed id or name only. Do not let an untrusted client name an arbitrary action.
- Treat Streamer.bot as the owner of its actions. StreamControl triggers and observes; it does not edit a streamer's action logic from the cloud.
- Handle the not-running case clearly: if Streamer.bot is not running, report automation as unavailable, and do not silently fall back to a different automation path that the streamer did not choose.
- Reconcile state on reconnect: after a disconnect, re-subscribe, re-list actions, and re-sync the state StreamControl displays, rather than trusting a stale copy.
- Do not duplicate alerts. If Streamer.bot already fires an alert for an event, StreamControl must not fire a second alert for the same event. The same rule applies to StreamElements and Streamlabs alert boxes in the catalog.

## Verification

Before any live use, verify in an isolated setup: connect to a local Streamer.bot instance (with `Authentication` + `Enforce` enabled if used), confirm unauthenticated requests are rejected, list actions, subscribe to one event, trigger one reviewed action and observe its effect in OBS, disconnect and reconnect with state re-synced, and confirm that Streamer.bot not running is reported as unavailable rather than silently ignored.

## Rollback and Recovery

If the bridge misbehaves live, stop triggering actions and let Streamer.bot's own triggers continue. The streamer's automations remain usable by hand. Remove any action from the reviewed trigger list if it ever produces an unwanted live effect, and re-verify before re-adding it.
