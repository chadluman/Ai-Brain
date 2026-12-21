# Frontend Server State and Data Fetching Evidence

Verified 2026-12-21 from official TanStack Query and SWR documentation. Both libraries are cited as primary sources for their own APIs and caching semantics; choose a library only when framework server-data primitives do not cover client caching, invalidation, or mutation needs.

## Verified Facts (2026-12-21)

- [TanStack Query React Overview](https://tanstack.com/query/latest/docs/framework/react/overview) frames server state as distinct from client UI state because it is persisted remotely, asynchronous, shared, and potentially out of date without client awareness; TanStack Query manages fetching, caching, synchronization, and background updates.
- [TanStack Query — Query Invalidation](https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation) documents marking cached queries stale by hierarchical key prefix via `queryClient.invalidateQueries` and triggering background refetches for active queries.
- [TanStack Query — Optimistic Updates](https://tanstack.com/query/latest/docs/framework/react/guides/optimistic-updates) documents two patterns: updating UI from mutation variables directly (simpler, no cache rollback needed) or updating the cache in `onMutate` with `cancelQueries`, previous-value snapshot, rollback in `onError`, and invalidation in `onSettled`.
- [TanStack Query — Advanced Server Rendering](https://tanstack.com/query/latest/docs/framework/react/guides/advanced-ssr) documents per-request `QueryClient` creation on the server (to prevent cross-request data leakage), prefetching, dehydration/hydration boundaries, and setting a non-zero `staleTime` to avoid immediate redundant refetches on the client.
- [SWR Getting Started](https://swr.vercel.app/docs/getting-started) documents the stale-while-revalidate caching strategy using a key and `fetcher` function with request deduplication and revalidation.
- [SWR Mutation & Revalidation](https://swr.vercel.app/docs/mutation) documents `mutate` and `useSWRMutation` for remote mutations, cache revalidation, and optimistic UI updates with automatic rollback on failure (`rollbackOnError`).

## Design Recommendations and Tradeoffs

- **TanStack Query vs. SWR vs. framework primitives:** Use framework-native server data loading (such as React Server Components or route loaders) for read-mostly, server-rendered views without rich client cache coordination. Choose TanStack Query when you need structured mutation lifecycles, complex query-key invalidation, infinite queries, and devtools; choose SWR when you want a smaller footprint centered on key-based stale-while-revalidate reads.
- **Per-request SSR isolation:** Creating a shared module-level `QueryClient` in a Node/edge SSR process leaks authenticated user data between concurrent requests. Always instantiate per request on the server and clear client caches on logout or tenant switch.
- **Optimistic UI restraint:** Only apply optimistic cache updates to low-risk, high-frequency interactions (such as toggles or likes) where rollback UX is clear; for financial, permission, or complex multi-entity mutations, wait for server confirmation and show an explicit pending state.
- **Boundary:** This evidence covers client server-state patterns only; adopting a specific library version or code generator requires an R2 dependency review.
