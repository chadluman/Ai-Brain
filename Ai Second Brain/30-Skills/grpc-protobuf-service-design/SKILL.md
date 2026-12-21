---
name: grpc-protobuf-service-design
description: Design production gRPC and Protocol Buffers services, covering schema evolution, streaming RPCs, deadlines, status codes, versioning, health checks, and browser/proxy access. Use when building or reviewing gRPC/Protobuf APIs; use API Contract Design for style selection and HTTP/OpenAPI contracts.
---

# gRPC and Protobuf Service Design

## Outcome

Produce a wire-compatible, production-ready gRPC service contract and operational design: safe Protobuf schema evolution, explicit RPC patterns and deadlines, canonical error semantics, health checks, and a clear browser/proxy access boundary.

## Required Inputs

- Service boundaries, callers (internal services, mobile clients, browsers, or third-party partners), and expected traffic, payload size, and latency targets.
- Required RPC shapes (unary, server streaming, client streaming, bidirectional streaming) and whether calls traverse HTTP/1.1 proxies, CDNs, or browser clients.
- Compatibility horizon: how long older clients and servers must coexist during rollouts, rollbacks, and mobile/partner upgrade cycles.
- Authentication, transport security (TLS/mTLS), multi-tenancy, and authorization requirements.

## Workflow

1. **Confirm gRPC fit before writing `.proto` files.** Use [API Contract Design](../api-contract-design/SKILL.md) to verify that gRPC fits the callers and network path better than REST/OpenAPI, GraphQL, or tRPC. Record the Protobuf syntax target explicitly (Protobuf Editions—latest released is Edition 2024—or `proto3` where existing toolchains require it).
2. **Design Protobuf schemas for non-simultaneous upgrades.** Assume clients and servers are never deployed or rolled back at the exact same moment:
   - Never reuse a field tag number or change an existing field's wire-incompatible type.
   - Always `reserved` deleted field numbers and names, and deleted enum numbers and names, so future authors cannot recycle them.
   - Define an explicit `0`-valued `*_UNSPECIFIED` enum sentinel so unset values are distinguishable from valid business states; add new enum aliases last when migrating names.
   - Use explicit field presence where distinguishing "unset" from default zero/empty matters (e.g., partial updates via `FieldMask` or explicit presence in Editions / `optional` in `proto3`).
   - Keep request and response messages dedicated per RPC rather than reusing domain entities directly, so each RPC can evolve independently.
3. **Select the narrowest RPC type and bound streams.** Prefer unary RPCs by default. Use server, client, or bidirectional streaming only when incremental delivery, large payloads, or duplex interaction justifies connection affinity and flow-control complexity. Define backpressure, message size limits, idle timeouts, and reconnection/idempotency rules for every stream.
4. **Enforce deadlines and cancellation propagation.** Require every client call to set a deadline (not an unbounded wait) and propagate remaining deadlines and cancellations across downstream hops so abandoned requests do not exhaust server pools. Align retries and hedging with [Service Resilience Design](../service-resilience-design/SKILL.md) and restrict automatic retries to idempotent RPCs and retryable status codes.
5. **Standardize status codes, error details, and versioning.** Return canonical gRPC status codes (`INVALID_ARGUMENT`, `NOT_FOUND`, `ALREADY_EXISTS`, `PERMISSION_DENIED`, `UNAUTHENTICATED`, `FAILED_PRECONDITION`, `RESOURCE_EXHAUSTED`, `DEADLINE_EXCEEDED`, `UNAVAILABLE`, `INTERNAL`) consistently instead of encoding errors inside `OK` payloads. Use structured error details (such as `google.rpc.Status` / `ErrorInfo`) for machine-readable client handling without leaking stack traces or secrets. Version Protobuf packages (for example `company.domain.v1`) and plan breaking-change deprecation with [Deprecation and Sunset Design](../deprecation-and-sunset-design/SKILL.md).
6. **Configure health checking and L7 load balancing.** Implement the standard `grpc.health.v1.Health` service (`Check` for centralized probes/load balancers; `Watch` for client-side health checking) and update per-service serving status during startup and graceful shutdown. Account for HTTP/2 connection multiplexing: L4 load balancers pin streams to one backend connection, so use L7 HTTP/2-aware load balancing or client-side load balancing where horizontal scaling matters.
7. **Define the browser and proxy boundary.** Standard gRPC requires HTTP/2 trailers that browsers and some HTTP/1.1 intermediaries do not expose directly. When browsers or standard HTTP clients must call the service, choose deliberately between gRPC-Web (via Envoy or an in-process translator), the Connect protocol (which serves gRPC, gRPC-Web, and HTTP/JSON from one Protobuf schema), or an HTTP/JSON transcoding gateway, and document the proxy/CORS/TLS requirements.
8. **Instrument and lint contracts in CI.** Add automated Protobuf linting and breaking-change detection against the last released schema, plus per-RPC latency, status-code, deadline-exceeded, and stream-duration telemetry aligned with [Observability and SLO Design](../observability-slo-design/SKILL.md).

## Safety and Scope

- Protobuf schemas validate wire shape, not business invariants, authentication, authorization, or tenant isolation; enforce authn/authz per RPC and per stream message where context can change.
- Bound maximum inbound/outbound message sizes, concurrent streams per connection, and decompression ratios to prevent memory exhaustion.
- Never place credentials, tokens, or PII in unencrypted metadata logs, reflection endpoints, or error details; disable server reflection on untrusted public endpoints unless intentionally public.
- Code generators, `protoc` plugins, Protobuf linters, and gRPC runtime libraries are executable dependencies requiring exact-version R2 review. Exposing public gRPC endpoints, issuing client mTLS certificates, or changing production load-balancer/TLS configs are R3 actions requiring explicit approval.

## Outputs and Evidence

Deliver:

- Versioned `.proto` package layout, syntax/edition choice, and compatibility/reservation rules
- RPC matrix (type, idempotency, deadline budget, retry policy, max message size, authz rule)
- Canonical status-code and structured error-detail mapping
- Health-checking (`grpc.health.v1`), L7 load-balancing, and graceful-shutdown plan
- Browser/proxy strategy (if applicable) and CI breaking-change check plan

See [gRPC and Protobuf Service Design Evidence](references/grpc-protobuf-service-design-evidence.md) for verified primary sources and interpretation boundaries.
