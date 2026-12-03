---
name: redux-state-design
description: Define Redux state with Redux Toolkit — slices, RTK Query, DevTools, middleware, normalization, and migration — and decide when Redux earns its ceremony. Use when shared client state is large, frequently changing, and needs an audit trail.
---

# Redux State Design

## Outcome

Deliver a Redux setup that earns its place: one store holding only genuine shared client state, built with Redux Toolkit, with server data handled by RTK Query (or left to a dedicated server-state tool), changes visible in an action log, and a written reason for choosing Redux over a smaller store. If the audit trail and the shared-state volume do not justify the ceremony, the outcome is a documented decision not to use Redux.

## Snapshot and re-check

Dated 2026-12-03. Every version number in this skill is a snapshot from that date; re-check before use, and treat anything dated later as newer evidence.

- Redux Toolkit 2.16.0, React-Redux 9.3.1, Redux core 5.0.1, Immer 11.2.14 bundled with RTK 2.16.0.
- Redux Thunk 3.1.0 and Reselect 5.2.0 as pinned in the official docs at the snapshot date.
- TypeScript minimum is flagged, not settled: 5.6 or newer per the RTK 2.13 release notes, against 5.4 or newer on the docs page. Check the current docs at build time rather than trusting either figure.
- RTK 3.0 was on the roadmap at the snapshot date (ESM-only, roughly six to eight months out from late 2026); re-check whether it has shipped before starting a new adoption.

## RTK is the standard

Redux Toolkit is the standard way to write Redux logic, and the legacy Redux core package is considered obsolete — it still works, but new Redux work should not be written against it. RTK exists to answer three complaints about hand-written Redux: store setup was too complicated, too many packages were needed, and there was too much boilerplate.

- `configureStore` is the store setup: it combines slice reducers, adds thunk plus development-only immutability and serializability checks, and connects DevTools. Use the callback forms for middleware and enhancers so the defaults stay in place. `combineSlices` supports lazy injection of slice reducers for code-split apps.
- `createSlice` generates action creators and action types from case reducers. Immer lets reducers use assignment-style syntax while producing immutable updates.
- `createAsyncThunk` generates pending, fulfilled, and rejected lifecycle actions around a promise callback. It does not generate reducers — the reducer logic that handles those actions is still written by hand. Its helper object includes dispatch, current state, an extra argument, request id, abort signal, and a way to reject with a value.
- `createEntityAdapter` stores a normalized collection as an id list plus a lookup object, with prebuilt create, read, update, and delete reducers and selectors. For most applications it is the recommended way to hold normalized entity collections. Upserts merge shallowly, so it works best with flat, normalized items.
- Legacy pieces are deprecated in appearance only and are not going away: `createStore` has been deprecated since Redux 4.2.0 (kept under a legacy alias), React-Redux `connect` was deprecated in version 9.3.0 in favour of the `useSelector` and `useDispatch` hooks (also kept under a legacy alias), and object-form `extraReducers` was removed in the RTK 2.0 wave in favour of the builder callback.

## RTK Query

RTK Query is an optional addon included in Redux Toolkit — no separate install — for fetching and caching server data. The official docs are explicit that data fetching and caching is a different set of concerns from state management, so treat RTK Query as the server-data half of the store, not as more client state.

- `createApi` with `fetchBaseQuery` defines endpoints; one API slice per base URL is the rule of thumb. Queries are reads, mutations are writes, and the React entry point generates hooks for each endpoint.
- Wire the API slice into the store by adding its reducer and its middleware — the middleware is what enables caching, invalidation, and polling.
- Cache tags automate refetching: queries declare the tags they provide, mutations declare the tags they invalidate. The same query with the same arguments shares one cache entry, and in-flight duplicate requests are de-duplicated.
- Polling is configured per endpoint and defaults to off. Refetch on window focus and on reconnect default to off and need listeners set up; in version 2.16 they also accept a maximum age in seconds.
- The default time unused cache data is kept is reported as 60 seconds, but that figure is secondary-sourced only — verify it on the official Cache Behavior page before citing it, and confirm the behaviour in the app rather than trusting the number.
- Mutations support optimistic updates through the query-started hook combined with a cache-patching utility, with an undo on failure; version 2.16 adds a guarded undo that only reverts if the data is unchanged.
- Endpoints can be generated from an OpenAPI description with the RTK Query code generator, keeping generated types in a file that is never hand-edited and extending them through the enhancement hook. A GraphQL code generator plugin also exists.
- No claim is made here about a built-in infinite-query API: that was not verified against current official docs in the research pass, so check the docs before assuming it exists.

## DevTools and middleware

- The DevTools browser extension records every action and the resulting state. `configureStore` connects to it automatically — including in a shipped build unless gated — so set DevTools off in production builds. Time travel works by re-running pure reducers over the recorded action log; the extension shows an action log, a state tree, and diffs.
- Gate DevTools deliberately and treat recorded sessions as sensitive: a session export contains the actions and state it recorded, so use sanitizers in development if actions or state hold secrets.
- Default middleware in development: an action-creator check, an immutability check, thunk, and a serializability check. In a shipped build only thunk plus custom middleware remain.
- `createListenerMiddleware`, available since RTK 1.8.0, is a lightweight alternative to saga-style side-effect handling — described as behaving like an effect hook, except in response to store updates. Effects receive dispatch and current state, plus helpers to wait for actions, wait for conditions, pause, fork, and unsubscribe. Prepend it before the serializability check.
- When the serializability check complains, prefer targeted ignores — specific actions, action paths, or state paths — over switching the whole check off. A blanket disable only removes a development safety net; it does not change shipped behaviour, and it hides the bug the check was pointing at.

## When Redux fits and when it does not

The official fit list is: large amounts of state needed in many places; state updated frequently; complex update logic; a medium or large codebase worked on by many people; and a need to see how state changes over time. The official decision rule, quoted from the same page, is: "don't use Redux until you have problems with vanilla React" — "If you aren't sure if you need it, you don't need it."

**Three-bucket decision rule.** Split state into three buckets first — server state, local UI state, global client state — and only the third bucket is a candidate for Redux. Server state belongs to a fetch-and-cache tool (RTK Query if already on Redux, otherwise a dedicated server-state library). Local UI state belongs to component state. If, after moving server state out, the remaining global client state is tiny, Redux is overkill — and the server-state library's own docs note that after async code is moved out, the truly global client state in most apps is usually very tiny, except in apps with a massive amount of synchronous client-only state such as a visual designer or a music production tool.

**Fits best:** large, multi-team apps with lots of shared, frequently changing client state; complex update logic spanning slices; auditability — being able to answer when a slice changed and where the data came from; undo, replay, or action-log debugging as a product requirement.

**Does not fit:** small apps; local UI state; server state handled by hand-written slices full of loading and error flags per endpoint. Do not hand-roll a server cache in Redux slices. Either use RTK Query (if already on Redux) or a dedicated server-state library (if not); keep plain slices for genuine client state only.

**Costs:** more concepts to learn and more code to write, plus indirection between dispatching an action and seeing state change — a trade-off between short-term and long-term productivity. Bundle-size figures conflict across secondary comparisons, so no single figure is quoted here: measure with the project's own bundler before using size as a decision argument.

## Alternatives

The comparison below is secondary-sourced except where marked; treat it as a starting map, not as verified fact. The decision authority is [Frontend State Design](../frontend-state-design/SKILL.md), which names the defaults: built-in framework primitives plus a server-state library and a small client store, with Redux Toolkit added only when team size and domain complexity justify its ceremony.

| Tool | Best for | Where Redux still wins | Where Redux loses |
|---|---|---|---|
| Redux Toolkit (+ RTK Query) | Large, multi-team apps; complex shared client state; auditability, middleware workflows, undo and replay; one store and one DevTools | Predictability, action log, time travel, middleware ecosystem, conventions at scale | Bundle size, boilerplate, learning curve, indirection |
| Zustand | Small to medium apps; simple global client state; prototypes | — | No built-in action log or time travel; fewer large-team conventions |
| Jotai | Many small independent pieces; derived values; fine-grained subscriptions | — | Atomic mental model; harder whole-app coordination; no action history |
| TanStack Query / SWR | Server state only — official TanStack docs, not secondary | — (different category) | Not a client-state manager at all |
| React Context | Low-frequency shared values; zero added bundle | — | Naive use re-renders all consumers; no selectors, no DevTools history |
| MobX | Rich domain models; minimal ceremony | Explicit, replayable, auditable history | Implicit reactivity is harder to trace and debug at scale |

Choice rule, secondary-sourced: a new app without Redux should use a dedicated server-state library plus a small store if needed; an app already on Redux Toolkit should use RTK Query, keeping one store, one DevTools, and one set of conventions. RTK Query invalidation is tag-based; TanStack Query invalidation is query-key based.

## Capabilities and limitations

**Capabilities:** a single source of truth; predictable, auditable updates; an action log with time-travel debugging; middleware-driven side effects through thunks and listener middleware; serializable state that enables persistence and server-side hydration from preloaded state; normalized entity collections; and an RTK Query server cache living in the same store and DevTools.

**Selectors and normalization.** Each selector should return only the smallest slice a component needs, or the component re-renders unnecessarily; use memoized selectors for derived data. Normalize collections with `createEntityAdapter`. Nested or denormalized state duplicates records and slows lookups.

**Non-serializable values are an anti-pattern.** Dates, class instances, maps and sets, functions, and promises must not enter state or actions; the development serializability check warns about them. Store ISO strings and plain objects instead.

**DevTools gating.** Gate DevTools off in shipped builds and sanitize secrets out of recorded actions and state in development, as covered above.

**Server-side rendering.** A module-level singleton store leaks across server-side requests — a fresh store per request is needed. This is secondary-sourced, and no official Redux page on Next.js App Router or Server Components guidance was located in the research pass, so verify the current framework guidance before designing server rendering around Redux.

**Persistence.** The persistence library redux-persist is effectively unmaintained — last release version 6.0.0 in 2019, no commits since 2021 — per the official docs, which name redux-remember as an actively maintained alternative. Never persist RTK Query API slices: restoring the cache leaves phantom subscriptions from components that no longer exist.

**Undo and redo.** Undo and redo are enabled by the action-log architecture, not built in: no undo reducer ships with Redux, so a past-states history or inverse actions must be implemented. Do not plan a feature around a built-in undo API that does not exist.

**Anti-patterns:**

- Storing non-serializable values in state or actions.
- Duplicating server data in hand-written slices instead of using a cache.
- Putting everything in Redux — local UI state, form state, and URL state do not belong in the store.
- Nested or denormalized state.
- Mutating state outside Immer.
- Persisting the RTK Query cache.
- Disabling the development checks instead of fixing the bug they caught.

**Testing.** Reducers are pure functions of state and action and are easy to test in isolation. Detailed test-workflow guidance was not verified against the official testing docs in the research pass, so do not treat this skill as the testing authority — see [Test Strategy Design](../test-strategy-design/SKILL.md).

## Migration

**Legacy hand-written Redux to Redux Toolkit.** Incremental; old and new code coexist. Work in this order:

1. Replace `createStore` with `configureStore` first — existing reducers keep working.
2. Convert one slice at a time with `createSlice`.
3. Move data fetching to RTK Query or `createAsyncThunk`.
4. Adopt other RTK APIs as needed — listener middleware, entity adapter.
5. Convert `connect` to the `useSelector` and `useDispatch` hooks one component at a time.

**Codemods — narrow scope.** The RTK codemod package converts deprecated object syntax to builder-callback syntax only. It does not convert hand-written Redux to `createSlice` — that conversion is manual, one slice at a time. Do not plan a migration around a codemod doing work it does not do.

**Redux to lighter tools.** No official guide was found. The recommended manual path is: move server data out first — this alone often shrinks the store dramatically — then extract one slice at a time, keeping the Redux store running alongside until the last slice is gone. Never run two global stores permanently. Do not migrate away if the product needs undo, replay, or the action audit trail, or if the app is large, multi-team, and stable.

**Version upgrades are a separate move.** The RTK 2.0 and Redux 5.0 upgrade is distinct from the legacy-to-RTK move: it removes deprecated object syntax, requires callback forms for `configureStore` middleware and enhancers, and adds `combineSlices` with lazy-loaded slice reducers.

## Validation exercises

1. Build a small RTK slice plus an RTK Query endpoint set for an owned feature, then build the same feature with a small store and compare the action log, the debugging experience, and the code volume. Record which one earned its ceremony for that feature.
2. Run the legacy-to-RTK migration order on an owned legacy slice: `configureStore` first, then one slice per pull request, with tests passing at each step.
3. Reproduce a state bug using only the DevTools action log and time travel, and note whether the log alone identified the faulty action.
4. Confirm the cache-retention behaviour of an owned RTK Query endpoint in the running app instead of relying on the secondary-sourced 60-second figure.
5. Build a staging build and confirm DevTools is gated off and no secrets appear in recorded actions or state.

## Build checklist

- [ ] State split into the three buckets first; only the third bucket is in Redux.
- [ ] Store created with `configureStore`, callback forms for middleware and enhancers.
- [ ] Slices created with `createSlice`; collections normalized with `createEntityAdapter`.
- [ ] Server data in RTK Query (or a dedicated server-state library), not in hand-written slices with loading flags.
- [ ] Selectors return the smallest slice needed; derived data uses memoized selectors.
- [ ] No non-serializable values in state or actions; development checks satisfied with targeted ignores only.
- [ ] DevTools gated off in shipped builds; secrets sanitized from recorded sessions in development.
- [ ] RTK Query API slices excluded from any persistence.
- [ ] Listener middleware prepended before the serializability check, where used.
- [ ] Migration order followed where legacy code exists; codemods used only for the object-to-builder conversion.
- [ ] Versions re-checked against the snapshot date; TypeScript minimum confirmed against current docs.
- [ ] Validation exercises run and recorded before the skill is treated as validated.

## Supporting skills

- [Frontend State Design](../frontend-state-design/SKILL.md) — the decision authority. Split state by kind there first; this skill covers only the Redux branch of that decision.
- [API Contract Design](../api-contract-design/SKILL.md) — when RTK Query endpoints are generated from an OpenAPI contract, the contract is the source of truth for the generated types.
- [Cache and Consistency Design](../cache-consistency-design/SKILL.md) — for cache keys, freshness, invalidation, and stampede behaviour around the RTK Query server cache.
- [Test Strategy Design](../test-strategy-design/SKILL.md) — for mapping reducer, integration, and end-to-end test evidence around the store.
- [Web Application Security Review](../web-app-security-review/SKILL.md) — for reviewing what the store and recorded DevTools sessions hold, and what must never be persisted or logged.

## State

Draft pending representative validation.
