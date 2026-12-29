---
name: graphql-api-design
description: "Use when designing, hardening, or reviewing a GraphQL API: schema contracts, Relay pagination, typed errors, field-level authorization, N+1 batching, persisted queries, query cost limits, and GraphQL over HTTP."
---

# GraphQL API Design

## Outcome

Produce an evolvable, bounded, and securely authorized GraphQL API where clients request only needed fields without exposing the backend to unbounded queries, missing object-level authorization, or brittle schema changes.

Use [API Contract Design](../api-contract-design/SKILL.md) first to confirm GraphQL fits better than HTTP/REST, gRPC, or events. Read [GraphQL security and performance](references/graphql-security-and-performance.md) before finalizing limits, HTTP transport compliance, authorization rules, or federation tradeoffs.

## When To Use

- Designing a new GraphQL schema, resolver layer, or GraphQL-over-HTTP endpoint.
- Hardening an existing GraphQL service against DoS, batching, introspection leaks, or broken object/field-level authorization.
- Fixing N+1 database queries, pagination bugs, or breaking schema evolution across multiple clients.
- Deciding whether schema federation/composition is warranted over a single modular schema.

## Inputs

Confirm client types (first-party web/mobile, third-party public API, service-to-service), data graph complexity, latency/throughput targets, caching needs, auth/tenancy model, mutation/idempotency invariants, realtime requirements, and client release cadence.

## Core Engineering Rules

1. **Choose GraphQL for graph-shaped needs, not fashion:** Prefer plain HTTP/JSON when endpoints are resource-oriented, heavily CDN-cached, or file-heavy. Add GraphQL only when multiple clients genuinely benefit from flexible field selection or unified aggregation.
2. **Design schema-first around domain capabilities:** Model nouns, nullability, and invariants explicitly—do not mirror raw database tables. Use non-null (`!`) intentionally (remember a non-null field error bubbles up and nulls its parent). Prefer Relay cursor connections (`edges { node cursor } pageInfo`) for unbounded lists and require bounded `first`/`last` caps.
3. **Evolve additively and deprecate cleanly:** Add fields/arguments instead of mutating types or meanings. Mark retiring fields with `@deprecated(reason: ...)`, track real field usage, and remove only after the compatibility window closes.
4. **Return typed domain errors for expected failures:** Model predictable business failures (validation, conflict, quota, state transition) as union/interface payload errors alongside nullable result fields. Reserve top-level `errors` for unexpected runtime, auth, or validation failures, and mask internal stack traces, SQL, and hostnames in production.
5. **Authorize in domain/service logic, never only at the edge:** Validate authentication once, then enforce object-, tenant-, and field-level authorization inside shared service or resolver-backed domain methods for every query, mutation, subscription, and nested edge. Deny by default. Never assume hiding a field from introspection secures it.
6. **Prevent N+1 queries with request-scoped batching:** Never issue per-row database or RPC calls inside nested field resolvers. Use per-request batching/memoization (e.g., DataLoader pattern) scoped to the authenticated actor/tenant so cached objects never leak across requests or users.
7. **Bound execution cost before running resolvers:** Enforce query validation, strict max depth, breadth/alias caps, array/pagination caps, request timeouts, batch-operation limits (or disable arbitrary query batching), and complexity/cost analysis. For first-party clients, prefer allowlisted persisted documents (trusted operations) over arbitrary runtime queries.
8. **Harden HTTP transport and dev tooling:** Follow the [GraphQL over HTTP specification](https://http-spec.graphql.org/September2026/) for methods, content types, and status semantics. Disable interactive explorers (GraphiQL/Sandbox) and public introspection in production unless the API is intentionally public and rate-limited. Guard GET mutations out completely and protect cookie-authenticated endpoints against CSRF.
9. **Treat federation as an organizational decision:** Keep a single schema until independent teams genuinely need separate deployables. When adopting composition/federation, clarify entity ownership, sub-graph auth boundaries, latency budgets, and router failure modes before splitting.

## Workflow

1. Confirm GraphQL beats simpler alternatives using [API Contract Design](../api-contract-design/SKILL.md).
2. Draft the SDL covering core journeys, nullability, cursor pagination limits, input types, and typed error payloads.
3. Define authorization matrix per root operation, nested edge, and sensitive field (cross-check [Authorization and Tenancy Design](../authorization-tenancy-design/SKILL.md)).
4. Plan batching/DataLoader boundaries and SQL/service access paths to avoid N+1 and cross-tenant cache bleed.
5. Configure defense-in-depth limits (depth, cost, aliases, batching, timeouts, payload size, persisted documents, introspection/error masking).
6. Plan schema CI checks (breaking-change diff, lint, deprecated-field tracking) and contract/negative-authorization tests.
7. Instrument per-operation and per-resolver latency/error metrics (never raw query variables or secrets in logs).

## Stopping Conditions & Escalation

- Stop if requirements need raw binary streaming, simple CDN-cached reads, or tight internal RPC—consider HTTP, object storage presigned URLs, or [gRPC and Protobuf Service Design](../grpc-protobuf-service-design/SKILL.md).
- Treat exposing a public unauthenticated GraphQL API or relaxing production cost/introspection limits as a deliberate risk review; changes affecting live production auth, rate limits, or public API exposure remain R3.

## Completion Evidence

- Versioned SDL with nullability, pagination caps, and typed error payloads documented.
- Authz test matrix verifying denied cross-tenant and restricted-field access (queries, mutations, nested edges).
- Verified limit tests (excessive depth, aliases, batch array, page size, timeout) and error-masking check.
- Confirmed request-scoped batching eliminates N+1 queries on representative nested lists.
- CI schema compatibility check passing; production config disables dev explorers and verbose errors.
