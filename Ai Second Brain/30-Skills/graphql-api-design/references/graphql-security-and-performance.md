---
status: draft
owner: vault-owner
created: 2026-12-26
last_verified: 2026-12-26
review_by: 2027-03-26
risk: R0
tags:
  - backend
  - api
  - graphql
  - security
  - performance
sources:
  - https://spec.graphql.org/September2026/
  - https://www.graphql.org/blog/2026-11-13-september-2026-graphql-spec/
  - https://http-spec.graphql.org/September2026/
  - https://graphql.org/blog/2026-11-12-announcing-the-graphql-over-http-spec/
  - https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html
---

# GraphQL Security, Standards, and Performance Reference

Verified 2026-12-26 against primary specification and OWASP sources. Re-verify implementation library versions and defaults before selecting packages (R2).

## Current Specifications (verified 2026-12-26)

| Specification | Current Release | Date | Notes |
|---|---|---|---|
| [GraphQL Specification](https://spec.graphql.org/September2026/) | September 2026 Edition | 2026-11-12 | Annual cadence following September 2025; published under OWFa 1.0 ([announcement](https://www.graphql.org/blog/2026-11-13-september-2026-graphql-spec/)). |
| [GraphQL over HTTP Specification](https://http-spec.graphql.org/September2026/) | September 2026 Edition | 2026-11-12 | First official release alongside the core spec; standardizes HTTP methods, content types, and client-server interoperability ([announcement](https://graphql.org/blog/2026-11-12-announcing-the-graphql-over-http-spec/)). |

Ecosystem initiatives noted in the 2026-11-13 GraphQL TSC announcement (non-normative / evolving; verify maturity before adopting):

- **GraphQL Auxiliary Proposals (GAPs):** optional community building blocks on top of core GraphQL.
- **Federation Working Group:** vendor-neutral schema composition effort.
- **GraphQL OpenTelemetry Working Group:** proposed OpenTelemetry semantic conventions for GraphQL (open for review as of Nov 2026).

## OWASP GraphQL Controls Checklist

Mapped from the [OWASP GraphQL Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html) (verified 2026-12-26):

### Input Validation & Injection Prevention

- Use strongly typed GraphQL schemas, explicit scalar validation (formats, lengths, ranges), and server-side allowlists for enums/filters.
- Never interpolate GraphQL arguments into SQL, shell commands, URLs, or template engines—use parameterized queries and typed service methods.
- Restrict request body size at the HTTP proxy/server layer before parsing.

### DoS Prevention & Resource Bounds

| Control | Why | Practical Gate |
|---|---|---|
| Query depth limiting | Stops deeply nested circular traversals (e.g., `user { friends { friends { ... } } }`) | Set the lowest max depth your real client operations need; test deeply nested malicious queries. |
| Query amount / pagination limits | Prevents requesting 100,000 rows in one list field | Require bounded `first`/`last` max caps (e.g., 50–100) and reject unbounded list arguments. |
| Query cost / complexity analysis | Catches shallow-but-expensive queries combining high fan-out fields | Assign static/dynamic costs to list multipliers and expensive resolvers; reject over-budget queries before execution. |
| Timeouts & concurrency caps | Bounds slow resolvers and upstream stalls | Enforce per-request execution timeouts, DB statement timeouts, and cancellation propagation. |
| Rate limiting | Mitigates abuse and credential stuffing | Apply per-IP / per-actor rate limits plus cost-based throttling (do not rely on raw HTTP request count alone). |
| Server-side batching & caching | Eliminates N+1 query storms | Scope DataLoader/batch caches strictly to a single request + actor/tenant context. |
| Trusted / persisted operations | Removes arbitrary query surface for first-party apps | Register operation hashes at build time; reject unknown documents in production when all clients are controlled. |

### Batching Attacks

Attackers can bypass naive HTTP rate limits by sending either:

1. **Aliased duplicate fields** in a single document (e.g., `a1: login(...) a2: login(...) ...`) — defeat with alias limits, cost analysis, and auth-endpoint rate limiting per attempt.
2. **Array-batched HTTP operations** (`[{ query: ... }, { query: ... }]`) — disable batching unless required, or enforce strict batch count caps and charge rate-limit cost per operation rather than per HTTP request.

### Access Control

- **General data access:** Apply authentication and least-privilege authorization inside domain/service code called by every resolver, not only at the HTTP middleware or top-level `Query`/`Mutation` field.
- **Nested graph traversal:** Verify access along every edge (e.g., `Organization.members` and `User.orders` must re-check tenant/ownership, not trust that the parent was readable).
- **Mutations:** Validate authorization, state preconditions, and idempotency keys where retries can duplicate side effects.

### Secure Configuration

- **Introspection & GraphiQL/Sandbox:** Disable interactive explorers in production. Disable introspection for private/internal APIs unless explicitly required; remember disabling introspection is defense-in-depth, not access control (attackers still guess fields and read error suggestions).
- **Excessive error messages:** Disable stack traces, framework debug info, raw database errors, and field-suggestion leakage (`Did you mean ...?`) in production. Log full diagnostic context server-side with a correlation ID.

## Performance & Evolution Checklist

- **Relay cursor connections** (`edges { node cursor } pageInfo { hasNextPage endCursor }`) handle concurrent inserts/deletes more reliably than offset pagination.
- **Error-bubbling awareness:** In GraphQL, throwing inside a non-null field nulls the enclosing nullable parent (potentially wiping out a whole list or page). Use nullable result fields or explicit typed error unions for partial/expected failures.
- **Observability:** Track operation name (allowlisted/normalized), resolver latency percentiles, cost score, and error class. Do not log raw query strings or variables containing PII, tokens, or passwords.
- **Compatibility:** Run automated schema diffing in CI to catch removed fields, newly required arguments, narrowed return types, and enum removals before release.

## Related Vault Notes

- [API Contract Design](../../api-contract-design/SKILL.md) — protocol selection across HTTP/REST, GraphQL, and events
- [gRPC and Protobuf Service Design](../../grpc-protobuf-service-design/SKILL.md) — typed internal/streaming RPC alternative
- [API Abuse and Resource Controls](../../api-abuse-resource-controls/SKILL.md) — cross-protocol rate limiting and quota controls
- [Authorization and Tenancy Design](../../authorization-tenancy-design/SKILL.md) — object- and tenant-level access control
