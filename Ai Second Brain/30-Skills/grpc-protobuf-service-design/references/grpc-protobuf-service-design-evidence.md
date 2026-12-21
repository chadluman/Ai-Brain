---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags:
  - skills
  - references
  - grpc
  - protobuf
sources:
  - https://grpc.io/docs/what-is-grpc/core-concepts/
  - https://grpc.io/docs/guides/status-codes/
  - https://grpc.io/docs/guides/deadlines/
  - https://grpc.io/docs/guides/health-checking/
  - https://protobuf.dev/best-practices/dos-donts/
  - https://protobuf.dev/editions/overview/
  - https://connectrpc.com/docs/introduction/
---

# gRPC and Protobuf Service Design Evidence

Verified: 2026-12-21

## Verified Primary Sources

- [gRPC Core Concepts](https://grpc.io/docs/what-is-grpc/core-concepts/) defines the four gRPC service method types (unary, server streaming, client streaming, bidirectional streaming), Protocol Buffers as the default IDL, HTTP/2 transport, deadlines/timeouts, metadata, and channels.
- [gRPC Status Codes](https://grpc.io/docs/guides/status-codes/) specifies the canonical gRPC status codes used across all language implementations for consistent client/server error signaling.
- [gRPC Deadlines](https://grpc.io/docs/guides/deadlines/) documents client-specified deadlines, server-side deadline checking, and deadline propagation across chained RPC calls to prevent wasted work.
- [gRPC Health Checking](https://grpc.io/docs/guides/health-checking/) documents the standard `grpc.health.v1` health service supporting unary `Check` (for centralized monitoring and load balancing) and streaming `Watch` (for client-side health checks), noting that service implementations remain responsible for updating serving status.
- [Protocol Buffers Best Practices (Dos and Don'ts)](https://protobuf.dev/best-practices/dos-donts/) establishes core wire-compatibility rules: clients and servers are never updated simultaneously, never reuse tag numbers, `reserved` deleted field numbers/names and deleted enum numbers/names, put new enum aliases last during migration, and avoid changing field types.
- [Protocol Buffers Editions Overview](https://protobuf.dev/editions/overview/) documents Protobuf Editions as the feature-based evolution succeeding hardcoded `proto2`/`proto3` behaviors; as verified on 2026-12-21, the latest released edition is **Edition 2024**.
- [Connect Documentation — Introduction](https://connectrpc.com/docs/introduction/) documents Connect as a Protobuf-based RPC library family supporting gRPC, gRPC-Web, and the Connect protocol over standard HTTP libraries for browser and gRPC-compatible services.

## Design Recommendations vs. Verified Facts

- **Verified facts:** The four gRPC RPC types, canonical status codes, `grpc.health.v1` `Check`/`Watch` modes, Protobuf tag/enum reservation rules, Protobuf Edition 2024 release status, and Connect's tri-protocol support (gRPC, gRPC-Web, Connect) are directly verified in the official docs above.
- **Engineering recommendations:** Preferring unary RPCs by default, dedicating per-RPC request/response messages, enforcing CI breaking-change checks, and choosing between gRPC-Web, Connect, or HTTP/JSON transcoding based on browser/proxy constraints are established design recommendations rather than protocol mandates.

## Interpretation Boundaries and Safety Notes

- All sources above are R0 reference documentation. Adopting any specific `protoc` compiler, code-generation plugin, Buf/linter CLI, or gRPC/Connect runtime library requires exact-version R2 dependency and supply-chain review.
- Enabling gRPC server reflection, exposing public ingress, or modifying production TLS/mTLS and load-balancer configuration are R3 operational actions requiring explicit user approval.
