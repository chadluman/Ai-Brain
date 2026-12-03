---
name: postman-api-workflow-design
description: Use Postman to explore, save, test, mock, monitor, and share APIs — collections, environments and Vault secrets, pre-request and post-response scripts, data-driven runs, the Postman CLI and Newman, mock servers, documentation, workspaces, Flows, and OpenAPI import — and know where Postman stops: it is contract and functional evidence, not load evidence, and not a secret store.
---

# Postman API Workflow Design

## Outcome

An API explored and proven in Postman before it is coded against or shipped: requests saved in a collection, parameterised by environment, guarded by scripts that assert what matters, run on demand and in CI with a pass/fail record, mocked while the backend is still being built, documented from the same collection, and shared through a workspace without leaking a secret — with a written reason for choosing Postman over a lighter client, and a clear line where Postman evidence ends and load, security, and contract-design evidence begin.

## Snapshot and re-check

Dated 2026-12-03. Every version number, plan name, and price in this skill is a snapshot from that date; re-check on postman.com before use, and treat anything dated later as newer evidence.

- Current major version is Postman v12, launched 2026-03-01 as an AI-native rebuild (v12.34.x in Nov–Dec 2026); v11 remains supported through contract terms.
- Plans for new customers are Free, Solo, Team, and Enterprise. Prices verified on postman.com on 2026-12-03: Free $0/month, Solo $9/month billed annually, Team $19/user/month billed annually, Enterprise by contact sales (no list price). Usage-based charges exist (AI credits, Flows credits, cloud performance testing, monitoring); re-check the live pricing page before budgeting — do not quote a figure from this skill in a budget.
- Free is strictly single-user and cannot create a team; collaboration starts at Team. The lightweight API Client is what a signed-out user gets — requests only, no collections or environments.
- The Postman CLI is the current command-line runner; Newman runs v2.1-format collections only and cannot run v3 collections. Whether Newman is still actively maintained was not verified — do not assert it is deprecated.

## Supporting skills

Load only what the gap requires:

- [API Contract Design](../api-contract-design/SKILL.md) — the contract is the source of truth the collection verifies: OpenAPI 3.1, schemas, errors, idempotency, pagination, compatibility policy. Postman executes the contract; it does not define it.
- [Test Strategy Design](../test-strategy-design/SKILL.md) — places collection and Newman/CLI evidence in the wider portfolio (contract/integration layer, entry/exit criteria, flake budget, release gates), so a green collection run is not mistaken for a complete test strategy.
- [External API Integration](../external-api-integration/SKILL.md) — the adapter and its sandbox/controlled-failure cases are what manual Postman probing informs and then hands off to; also the source of the secret-handling and retry/idempotency rules to follow while exploring.
- [OAuth and OpenID Connect Integration Security](../oauth-oidc-integration-security/SKILL.md) — Postman auth configuration (authorization code + PKCE, token storage and refresh, callback URLs) must follow these protocol rules; no real tokens in shared collections, examples, or logs.
- [API Abuse and Resource Controls](../api-abuse-resource-controls/SKILL.md) — collection runs, monitors, and mock-server traffic are client traffic: respect `429` / `Retry-After` / RateLimit feedback, stay inside quotas, and never use Postman to load-test or hammer a rate-limited endpoint.
- [Load Testing Design](../load-testing-design/SKILL.md) — the boundary guardrail: a passing collection run or monitor is functional/contract evidence, not load, stress, spike, or soak evidence.

## What Postman is

Postman is the API platform for building, testing, documenting, monitoring, and governing APIs. At its core is an API client: compose a request, send it, inspect the response, save the work to rerun it. Around that core sit collections (saved, organised requests), environments and variables (retargeting the same requests), scripts (dynamic behaviour and tests), mock servers, monitors, documentation publishing, workspaces (sharing and versioning), Flows (visual multi-step workflows), and the Postman CLI (running collections from a terminal or CI). It is available as a desktop app and a web app; signed-in work lives in Postman Cloud, and the signed-out lightweight API Client is request-only.

## The workflow: explore → save → parameterise → test → automate → share

- **Explore.** Send a first request against an endpoint, inspect the response, and iterate on the call. Use the Postman Echo service or the API's own sandbox for first contact — never a production endpoint.
- **Save.** Save the request into a collection, organised into folders by resource or workflow, so it can be found and rerun. A collection also holds saved responses, documentation, and tests, and has a changelog with revert-to-earlier-state.
- **Parameterise.** Replace hard-coded host and token values with variables (`{{name}}`), and switch environments to retarget the same requests at local, staging, or production without editing each request. One collection, many environments.
- **Chain.** Use a post-response script to save a value from one response (an id, a token) into a variable for the next request, so a multi-step flow runs in order.
- **Test.** Write assertions in post-response scripts: status, body shape, timing, and the contract's error and idempotency behaviour. Tests added to a folder or collection run after each request inside it.
- **Automate.** Run the whole collection in the Collection Runner, with datasets (CSV/JSON, one row = one iteration) for different inputs, or from the CLI/CI; schedule it with the Runner or a monitor for ongoing checks.
- **Mock before the backend exists.** Save response examples and create a mock server, so front-end or consumer work proceeds against agreed responses.
- **Share.** Share the collection, publish its documentation, or embed a Run in Postman button so teammates or API consumers can fork and run it.

## Collections, environments, and variables

- A collection is a group of saved requests in nested folders. Reorder requests to replicate a workflow; fork a collection to contribute without Editor access to the original; open a pull request to merge a fork back, with optional approvals and merge checks. Deleting a collection needs Editor permissions; deleted collections can be recovered from Trash.
- Variable scope precedence, broadest to narrowest: global, collection, environment, data, local — the narrowest wins for `pm.variables` lookups. An environment value overrides a collection value of the same name.
- Variable values are local by default and are not synced to Postman Cloud. The initial-vs-current value distinction (initial = shared/synced, current = local-only) is widely described but was not re-verified on an official page in this pass — treat the local-by-default rule as the safe one and verify the distinction in the current docs before relying on it.
- Environments are named sets of variables for one target (local, staging, production). Switching the selected environment switches the values used by every request at once.

## Secrets: Vault, not the collection

- Never type a secret directly into a request, an environment's shared value, an example, or published documentation. Postman recommends Postman Vault: Local Vault secrets stay on the individual machine and are never synced (AES-256); Shared Vault secrets are per workspace, synced, and per-secret access-controlled — and Shared Vault is what cloud runs (monitors, scheduled runs, CI) can resolve.
- Vault secrets can be referenced directly with vault reference syntax; the value is applied at runtime without exposing it in the collection or request. External vaults (Azure Key Vault, HashiCorp Vault) are supported by reference only, on Enterprise with the Advanced Security Administration add-on.
- Secret Scanner watches public elements for leaked tokens; Local Secret Protection moves a detected secret into a vault instead of saving it to the cloud, local files, or Git.
- Publishing documentation with an environment publishes the initial values of all its variables — check that no secret is among them before publishing. A mock created via the Postman API is public by default; a private mock needs an `x-api-key` header.
- Auth setup follows [OAuth and OpenID Connect Integration Security](../oauth-oidc-integration-security/SKILL.md): authorization code + PKCE, exact callback URLs, token refresh, and no real tokens in shared collections, examples, or logs.

## Scripts and tests

- The runtime is Node.js-based. Scripts run before the request is sent (pre-request) and after a response is received (post-response); GraphQL, gRPC, and MCP requests have their own script points. Collection-level scripts run first, then folder-level, then request-level.
- The Postman Sandbox is the JavaScript runtime for scripts; the `pm` object provides the test and response APIs. Name each test, then assert on status, body, headers, and timing. Use code snippets as a starting point and change them to suit the test logic; log to the Postman Console when debugging.
- Reuse shared scripts and tests through the team's Package Library; external packages can be imported from npm and JSR registries. Faker dynamic variables generate sample data (names, addresses, emails) per request.
- Data-driven runs: a dataset (CSV/JSON) supplies iteration data, one row per iteration, so the same requests run with different inputs. Request order follows the collection order unless changed in the Runner.
- Script assertions are contract and functional evidence. They are not load evidence, and a green run does not prove the API holds up under load — see [Load Testing Design](../load-testing-design/SKILL.md).

## Runs: Runner, monitors, Postman CLI, Newman

- **Collection Runner** runs a collection or folder in sequence, running each request's scripts and tests and showing a pass/fail summary. Use it for interactive runs and for automating API tests on a schedule.
- **Monitors** run a collection on a schedule in Postman Cloud and alert on errors or failures; use a monitor when alerts are wanted, the Runner schedule when only automation is needed. Monitors run HTTP, GraphQL, and gRPC requests.
- **Scheduled runs run in the cloud, not locally**, and do not support local-file body data, Local Vault-only secrets, or OAuth 2.0 authentication. Test data files must be uploaded for cloud runs, and only shared variable values are accessible.
- **Postman CLI (current).** The recommended command-line runner: runs collections in every format including v3, supports most Newman options with the same syntax, plus monitors, mock servers, Native Git workflows, and governance; bundled with the desktop app since Oct 2026. Use it for new CI work, with machine-readable output and exit codes that fail the build. It does not support OAuth 2.0 authentication for collection runs, and cannot run requests that use local files for body data.
- **Newman (legacy).** The open-source CLI collection runner, npm-installed, built on Node.js, same runtime as the native apps; exit codes signal pass/fail to CI. It runs v2.1-format collections only and cannot run the v3 collections Postman v12 uses in Local View, nor mocks, monitors, Git workflows, or governance. Migrate v3 collections to the Postman CLI. Do not start a new project on Newman without checking its current maintenance status first — none was verified in this pass.
- **Webhooks.** A collection run can be triggered by POSTing to a collection webhook created via the Postman API, with an optional custom payload accessible in scripts.
- **Rate limits apply to the tool too.** Collection runs and monitors are client traffic: respect `429` / `Retry-After` / RateLimit feedback and stay inside quotas — see [API Abuse and Resource Controls](../api-abuse-resource-controls/SKILL.md). Never point a run or monitor at production unless the run is explicitly approved for that target, and never use Postman as a load generator.

## Mock servers and documentation

- **Mock servers** simulate a real API from saved examples: add a request to a collection, send it, save the response as an example, edit the example to set the body, headers, or status code, then create the mock. A request can have more than one example, and the mock follows a matching algorithm to choose which one to return. Mocks let consumer work proceed before the backend exists — but a passing mock proves nothing about the real API; the collection must still run against the real service before release.
- **Documentation** is auto-generated per collection (request details, auth type, sample code). Two publishing routes: Postman docs for quick reference, Fern for fuller sites with guides. Publishing makes docs public and auto-syncs on collection updates. A collection linked to an API cannot be published this way.

## Workspaces, sharing, and versioning

- Workspace types: internal (private team collaboration), Partner (external partners), and public (anyone in the Postman community). A public workspace needs a public team profile managed by Admins, and Secret Scanner should be run over it before publishing.
- Roles and permissions can be defined at team, workspace, and element level; team members can be organised into groups. Collaboration features include sharing workspaces and elements, commenting, and live sessions in an HTTP request.
- Forks and pull requests are the versioning model for collections, environments, and specs: fork to contribute without Editor access, open a pull request to merge back, pull updates from the parent into a fork. Direct merge is possible where the user has Editor access.
- **Native Git (v12, desktop only).** Connect a local project folder (optionally a Git repo) and work in Local View with collections, specs, and environments as files next to code — Collection v3 YAML files under a `postman/` folder — offline, pushing to Cloud View only when ready to share. Native Git does **not** make Postman account-free or cloud-free: sign-in is still required, and pushes go to Postman Cloud. The old collection-level GitHub backup/sync integration is deprecated; Native Git is its replacement.

## Flows: when a flat run is not enough

- Flows is a visual, low-code tool that connects API requests, logic, and AI agents into flows that can be tested, run locally, and deployed to Postman Cloud at a public URL. Blocks include Start, HTTP Request, AI Agent, and Display, plus logic, looping, connectors, data, and output blocks.
- Use Flows instead of a flat collection run when testing needs conditional logic, branching, or a clear visual model of a multi-step transaction — or when less technical contributors need to build, review, and modify tests without scripting. A deployed flow is a public URL; anyone with the URL can call it, so do not deploy a flow that touches real data or real credentials.

## API design: Spec Hub and OpenAPI import

- Spec Hub handles OpenAPI 2.0/3.0/3.1/**3.2**, AsyncAPI 2.0/3.0, protobuf 2/3, GraphQL, Smithy 2.0, and RAML 1.0. Import a spec from a file, folder, URL, pasted text, or a GitHub/Bitbucket/GitLab/Azure DevOps repo — as a collection only, a spec only, or a spec plus a generated collection.
- Generate a collection (folders, requests, response examples) from an OpenAPI, AsyncAPI, RAML, or Smithy spec. Collections generated from OpenAPI 2.0/3.0/3.1/3.2 or RAML 1.0 can be kept in two-way sync with the spec. Import the OpenAPI 3.1 specification the contract skill mandates rather than re-typing the contract — see [API Contract Design](../api-contract-design/SKILL.md).
- Postman's working artifact is the collection, not the spec: importing converts the spec into a collection (with optional sync back). Spec validation and governance linting (including `postman spec lint`) is Enterprise.
- Protocols in one Collection v3 collection: HTTP, GraphQL, gRPC, WebSocket, Socket.IO, MQTT, MCP, and AI requests; Kafka became a request type in Nov 2026 (sending on every plan; running in Runner/CLI needs a paid plan).

## Plans and limits: what to know before choosing

- **Free ($0):** single user, cannot create a team. Core solo work: requests, collections, environments, local Vault, 100 AI credits/month. Enough to learn Postman and to test an API alone.
- **Solo ($9/month, billed annually):** individual power users — higher limits, more AI (400 credits/month), automation (data-driven runs with exports, reusable workflows/packages), Shared Vault.
- **Team ($19/user/month, billed annually):** teams shipping APIs together — collaboration, unlimited workspace/collection viewers, basic RBAC, 400 AI credits/user/month. Simple Security (SSO/SAML) is a $6/user/month add-on here.
- **Enterprise (contact sales):** organisation-wide scale — API Catalog, Private API Network, advanced RBAC and organisation controls, governance/audit logs/reporting, private test and Flows runners, EU data residency, 800 AI credits/user/month pooled.
- Collection runs and mock-server usage are unlimited on all new plans. All prices are the 2026-12-03 snapshot from postman.com — re-check the live pricing page before budgeting or recommending a plan, and never quote the Enterprise price from a secondary round-up (the official page says "Contact sales").
- **Data residency:** signed-in work lives in Postman Cloud by default. EU data residency (eu-central-1, Frankfurt) is Enterprise-only, and several features are unavailable on the EU instance (API Network, Fern docs/SDKs, Live Sessions, BYOK for collection runs); the Echo test service is US-based.

## Alternatives

The comparison below is secondary-sourced except where marked; treat it as a starting map, not as verified fact. The decision rule is: choose the tool that fits the team's sharing and governance needs, not the one with the most features.

| Tool | Best for | Where Postman still wins | Where Postman loses |
|---|---|---|---|
| Postman | One shared platform for design, testing, mocks, monitors, governance, and distribution | Platform breadth, API Network, Flows, governance, CLI + CI | Cloud-first account model; Free is single-user; paid collaboration |
| Insomnia (Kong, Apache-2.0) | A familiar Postman-like desktop app with a local-first choice | No Postman-scale API Network, governance, or Flows equivalent | Local-first, simpler mental model |
| Bruno (MIT) | Git-native, offline-only collections as plain files in your repo, no account, no cloud sync ever | No collaboration/governance/platform features — monitoring, docs, and sharing are assembled separately | Fully local, Git-native, zero account |
| Hoppscotch (MIT) | Running in any browser and self-hosting the whole thing | Less depth — browser requests need a local agent/proxy interceptor | Browser-first, self-hostable |
| curl | Being everywhere, free, and scriptable in any shell/CI with zero setup | No GUI, collections, environments, tests, mocks, or docs | Ubiquity, scriptability, zero setup |
| VS Code REST Client (MIT) | Staying inside the editor with requests as plain `.http`/`.rest` files in the repo — free, no account, Git-friendly | HTTP/GraphQL only; no runner, monitor, or governance | In-editor, Git-friendly, free |

Choice rule: if the priority is local files, no account, or self-hosting, Bruno, Insomnia, Hoppscotch, or REST Client win; if the priority is one shared platform for design, testing, mocks, monitors, governance, and distribution, Postman wins — and that trade-off is the decision to record.

## Capabilities and limitations

**Capabilities:** one place to compose, save, parameterise, test, run, mock, monitor, document, and share API work; multi-protocol collections (HTTP, GraphQL, gRPC, WebSocket, MQTT, Kafka, MCP); data-driven runs; CLI/CI execution with exit codes; mock servers from saved examples; documentation generated from the same collection; forks and pull requests for collections; OpenAPI import with two-way sync; Flows for branching multi-step work; Vault secret handling with scanner protection.

**Limitations:**

- **Cloud-first and account-bound.** Signed-in work lives in Postman Cloud; the signed-out client is request-only, with no collections or environments. Native Git adds a local workflow but still requires an account, and pushes go to Postman Cloud. There is no verified admin switch to turn off sync for signed-in team members.
- **Free is single-user.** Collaboration starts at a paid plan; a Free user cannot create a team.
- **Scheduled runs and monitors run in the cloud** and cannot use local-file body data, Local Vault-only secrets, or OAuth 2.0 authentication.
- **Newman is v2.1-only** and cannot run v3 collections, mocks, monitors, Git workflows, or governance; the Postman CLI is the current runner.
- **A passing collection run is functional/contract evidence, not load evidence.** Do not use Postman as a load generator; see [Load Testing Design](../load-testing-design/SKILL.md).
- **Mocks prove nothing about the real API.** A mock returns saved examples; the collection must still run against the real service before release.
- **A deployed Flow is a public URL.** Do not deploy a flow that touches real data or real credentials.
- **The collection is not the contract.** Hand-written Postman bodies drift from the shared schema — validate example payloads against the contract in [API Contract Design](../api-contract-design/SKILL.md), and import the spec rather than re-typing it.
- **Desktop vs web parity, and current v12 UI labels, were not verified hands-on** in the research pass; confirm in the app before writing a procedure that depends on a menu name or screen position.

## Anti-patterns

- Typing a real secret into a request, environment, example, or published documentation instead of using Vault.
- Putting everything in one flat collection with no folders, no environments, and hard-coded hosts and tokens.
- Hand-rolling a server cache or load test in Postman instead of using the right tool (RTK Query / a server-state library for caches; k6/Locust/JMeter for load).
- Treating a green collection run as a complete test strategy, or as load evidence.
- Running a collection or monitor against production without explicit approval for that target.
- Re-typing an OpenAPI contract into Postman instead of importing the spec.
- Starting a new CI setup on Newman when the collection is v3 — use the Postman CLI.

## Validation exercises

1. Build a collection for an owned API: one folder per resource, an environment per target (local, staging), variables for host and token, Vault for the secret, and post-response tests for status, body shape, and one contract error case. Run it in the Runner with a CSV dataset of three rows and record the pass/fail summary.
2. Import the API's OpenAPI 3.1 specification into Postman, generate the collection, and diff the generated requests against the hand-written ones — record every drift and fix the source (spec or collection) that is wrong.
3. Create a mock server from saved examples for one endpoint the backend has not built yet, and have a consumer build against it; then run the same collection against the real service and record what the mock hid.
4. Run the collection from the Postman CLI in CI (or a local CI-equivalent) with an exit-code gate, and confirm a deliberately broken assertion fails the run.
5. Publish the collection's documentation to a test workspace, then check that no secret appears in the published initial variable values.
6. Build the same multi-step flow twice — once as a flat collection run, once as a Flow — and record which one made the branching logic easier to review.

## Build checklist

- [ ] Collection organised by resource or workflow, with folders, saved responses, and tests — not one flat list.
- [ ] One collection, many environments; no hard-coded host or token in any request.
- [ ] Secrets in Vault only; no secret in a request, example, environment shared value, or published documentation.
- [ ] Post-response tests assert status, body shape, and at least one contract error case per resource.
- [ ] Data-driven runs use datasets, not duplicated requests.
- [ ] CI runs use the Postman CLI (v3 collections) with an exit-code gate; Newman only for v2.1 collections.
- [ ] Scheduled runs and monitors target a non-production environment unless explicitly approved.
- [ ] Mock servers are labelled as mocks; the collection still runs against the real service before release.
- [ ] OpenAPI spec imported rather than re-typed; collection and spec kept in sync where the tool supports it.
- [ ] Workspace sharing, roles, and public elements reviewed for secret exposure before publishing.
- [ ] Versions, plan, and prices re-checked against the snapshot date; Newman maintenance status confirmed before starting new work on it.
- [ ] Validation exercises run and recorded before the skill is treated as validated.

## State

Draft pending representative validation.
