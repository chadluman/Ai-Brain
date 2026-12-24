---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-24
review_by: 2027-03-24
risk: R3
tags: [playbook, livestream, obs, websocket, desktop, security]
sources:
  - https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md
  - https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.json
  - https://github.com/obsproject/obs-studio/releases/tag/32.2.2
---

# OBS WebSocket Integration

## Scope and Fit

This playbook covers controlling a local OBS Studio instance from a desktop app or local bridge using obs-websocket (protocol `5.x.x`), which is built into OBS Studio 28 and later. It is StreamControl's control plane: scene, source, filter, audio, stream, and recording control, plus events for scene changes.

Use obs-websocket when the control surface runs on the streamer's machine, or talks to a local bridge on that machine. Do not use it as a cloud-to-OBS protocol, and do not expose it directly to web clients.

Protocol opcodes, authentication handshake, close codes, event-subscription bitmasks, and core request identifiers below were verified on 2026-12-24 directly against `obsproject/obs-websocket` `docs/generated/protocol.md` and `protocol.json`. Latest OBS Studio release observed on 2026-12-24 is `32.2.2` (published 2026-08-14; updates NVIDIA SDK to v13 requiring driver `570+`, and drops macOS 12 due to a Qt update — macOS 12 stays on `32.1.2`). Note that the `obs-websocket` server source is licensed GPL v2 or later; connecting over localhost WebSocket does not link server code, but account for license boundaries before bundling any server component.

## Trust Boundary

```text
streamer (local) -> desktop app or local bridge -> obs-websocket (localhost:4455, password)
web client -> SaaS backend -> NEVER directly to obs-websocket
```

Any holder of the obs-websocket password controls OBS: scenes, sources, stream start and stop, and recording. There is no built-in multi-user permission model. A leaked password is a full-control leak, not a read-only leak.

## Prerequisites and Approval Boundaries

- Apply the vault's streaming-platform-adapter-design and livestream-overlay-transport-design skills for transport, deduplication, and overlay separation.
- Accept an ADR covering the local bridge design, reconnect and queueing behaviour, scene-change debouncing, and the remote-access plan (VPN or TLS tunnel only, if remote access is needed at all).
- Security-review the exact websocket client library, bridge code, and any tunnel or VPN configuration before use.
- Enabling the websocket server, setting or rotating its password, and any remote-access configuration are R3. Production stream control, stream start and stop, and recording control are R3 in a live context.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `OBS_WEBSOCKET_HOST` | Local config only | Usually `localhost`; never a public host in the default design |
| `OBS_WEBSOCKET_PORT` | Local config only | Default 4455 |
| `OBS_WEBSOCKET_PASSWORD` | Local secret, never in client code or logs | Authentication for the websocket server |
| `OBS_BRIDGE_TOKEN` | Local secret, if the bridge exposes an API | Authentication between the desktop app and the local bridge, distinct from the OBS password |

In OBS: Tools → WebSocket Server Settings → Enable, set the port and password, and use Show Connect Info to confirm.

### Protocol v5.x Handshake and OpCodes

- **Subprotocols** (`Sec-WebSocket-Protocol`): `obswebsocket.json` (JSON text frames, default) or `obswebsocket.msgpack` (MsgPack binary frames).
- **Base envelope:** `{ "op": number, "d": object }`.
- **OpCodes:** Hello (`0`), Identify (`1`), Identified (`2`), Reidentify (`3`), Event (`5`), Request (`6`), RequestResponse (`7`), RequestBatch (`8`), RequestBatchResponse (`9`).
- **SHA-256 authentication handshake:**
  1. Server sends `Hello` (`op: 0`) containing `obsStudioVersion`, `obsWebSocketVersion`, `rpcVersion`, and optional `authentication: { challenge, salt }`.
  2. If `authentication` is present: `base64_secret = base64(sha256(password + salt))`, then `authentication = base64(sha256(base64_secret + challenge))`.
  3. Client responds with `Identify` (`op: 1`) containing `rpcVersion`, optional `authentication`, and `eventSubscriptions`.
  4. Server replies with `Identified` (`op: 2`) containing `negotiatedRpcVersion`, or closes with `WebSocketCloseCode::AuthenticationFailed` (`4009`) or `UnsupportedRpcVersion` (`4010`). Other key close codes: `NotIdentified` (`4007`), `AlreadyIdentified` (`4008`), `SessionInvalidated` (`4011`), `UnsupportedFeature` (`4012`).

## Integration Rules

- Proxy every web-client request through the desktop app or local bridge. The browser never connects to port 4455.
- Own reconnect, backoff, and queueing in the bridge or app code. A websocket client library does not supply a product-grade reconnect policy on its own.
- Debounce scene changes. Do not call OBS on every UI render.
- Use the requests the product actually needs first: `GetVersion`, `SetCurrentProgramScene`, `SetInputMute`, `GetStreamStatus`, `TriggerHotkeyByName`, `CreateInput`, `StartStream`, and `StopStream` (all verified in `protocol.json` at `rpcVersion: 1`, added in `v5.0.0`). Add further requests only with a reviewed need.
- Always pass an explicit `eventSubscriptions` bitmask in `Identify`. **Omitting it defaults to `EventSubscription::All`** (every non-high-volume category). Core category bits: `None` (`0`), `General` (`1<<0`), `Config` (`1<<1`), `Scenes` (`1<<2`), `Inputs` (`1<<3`), `Transitions` (`1<<4`), `Filters` (`1<<5`), `Outputs` (`1<<6`), `SceneItems` (`1<<7`), `MediaInputs` (`1<<8`), `Vendors` (`1<<9`), `Ui` (`1<<10`), `Canvases` (`1<<11`). High-volume opt-in events are never included in `All`: `InputVolumeMeters` (`1<<16`), `InputActiveStateChanged` (`1<<17`), `InputShowStateChanged` (`1<<18`), `SceneItemTransformChanged` (`1<<19`).
- Handle the version 4 versus 5 protocol break and `rpcVersion` negotiation explicitly: check `Hello.d.rpcVersion`, handle close code `4010` (`UnsupportedRpcVersion`), and verify feature availability via `GetVersion`.
- Log scene changes and stream state transitions without logging the password, tokens, or scene contents that are private to the streamer.

## Verification

Before any live use, verify in an isolated OBS instance: connect with the password, read version and stream status, change program scene, mute and unmute an input, receive a scene-change event, survive a disconnect and reconnect, and confirm that a wrong password is rejected with close code `4009`. Test the bridge's behaviour when OBS is not running: it must report unavailable, not queue an unbounded backlog of scene changes.

## Rollback and Recovery

If the bridge misbehaves live, stop the bridge, not OBS. The streamer's OBS remains usable by hand. Rotate the websocket password if it was ever exposed in logs, screenshots, or a shared configuration, and re-verify the local-only binding after any network change.
