---
name: frontend-server-state-data-fetching
description: Design or review client-side server-state management and data fetching using TanStack Query, SWR, or equivalent query caches, covering query keys, cache invalidation, optimistic updates with rollback, pagination, SSR hydration, and typed API clients. Use when managing remote data in web apps; do not duplicate server data into local global stores without a justified boundary.
---

# Frontend Server State and Data Fetching

## Outcome

Produce a predictable client-side data-fetching layer with clear separation between remote server state and local UI state, structured cache keys and invalidation, safe optimistic updates with rollback, waterfall-free SSR hydration, and explicit loading, error, empty, and stale states.

Read [frontend server-state evidence](references/frontend-server-state-data-fetching-evidence.md) before configuring cache lifetimes, optimistic rollbacks, or SSR hydration boundaries. Use [Frontend State Design](../frontend-state-design/SKILL.md) for overall state ownership and persistence, and [Full Stack Server Data Design](../full-stack-server-data-design/SKILL.md) for server-side data loading and framework boundaries.

## Required Inputs

- remote API contracts (REST, GraphQL, or RPC), auth/session model, and typed client generation strategy
- freshness requirements per resource (stale tolerance, background refetching, polling, or realtime invalidation)
- mutation patterns (standard vs optimistic), concurrency, and conflict/error behavior
- list and pagination requirements (offset, cursor, or infinite scroll)
- rendering architecture (CSR, SSR, or React Server Components) and critical-journey latency targets
- multi-tenant or account-switching rules and logout cleanup requirements

## Safety and Permission Constraints

- Never treat a client query cache as an authorization boundary or source of truth for business invariants; enforce access control and validation on the server.
- Clear or isolate the entire query cache on logout, session expiry, or tenant/account switch so one user's cached responses never leak to another user or tenant.
- Do not persist sensitive server responses to `localStorage` or `IndexedDB` unless offline support is explicitly required, reviewed for privacy/retention, and cleared on logout.
- Treat query libraries, API client generators, and HTTP wrappers as untrusted R2 dependencies requiring pinned versions and security review; executing live mutations against production APIs during testing is R3 and requires explicit authorization.

## Workflow

1. Separate server state from UI state: keep remote data in a dedicated query cache (such as TanStack Query or SWR) rather than copying fetched payloads into Redux, Zustand, or React Context, and keep ephemeral UI state local or URL-addressable.
2. Define a typed API client and error normalization boundary: centralize base URLs, auth headers/cookies, abort signals, timeouts, and typed error parsing so query and mutation hooks receive consistent domain errors.
3. Design a hierarchical query-key factory: structure keys from broad domain to specific entity and parameters (for example, `['orders', tenantId, { status, page }]`) so invalidation and prefetching target exact scopes without string drift.
4. Configure freshness and retry defaults deliberately: set `staleTime`/`dedupingInterval` and garbage-collection lifetimes from data volatility, disable retries on 4xx client errors (except explicit token-refresh paths), and honor request cancellation on unmount or parameter change.
5. Implement mutations with predictable cache updates: prefer server-confirmed invalidation of affected query keys by default; when optimistic updates are justified, snapshot prior cache state, cancel in-flight refetches, roll back on error, and still invalidate on settlement.
6. Design pagination and infinite queries cleanly: prefer stable cursor pagination for mutating feeds, preserve previous-page data during transitions to avoid layout flicker, and bound in-memory pages for long infinite lists.
7. Handle all UI states explicitly: distinguish initial loading, background refetching (`isFetching` vs `isPending`), empty data, partial failure, and actionable error recovery with accessible status announcements.
8. Integrate SSR prefetch and hydration without waterfalls: create a fresh query client per server request (never a module-level singleton that leaks across users), prefetch critical queries in parallel, dehydrate safely, and verify no duplicate client fetches fire immediately on mount.

## Completion

Deliver the state-boundary map, typed API client contract, query-key factory convention, freshness/retry matrix, mutation and optimistic-rollback pattern, pagination strategy, SSR hydration and cache-isolation rules, test checklist, and unresolved risks.
