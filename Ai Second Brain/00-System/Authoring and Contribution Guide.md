---
status: draft
owner: vault-owner
created: 2026-12-21
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R0
tags: [system, authoring, governance]
sources: []
---

# Authoring and Contribution Guide

This note holds the extended authoring, structure, review-record, and maintenance standards referenced from the root `AGENTS.md` contract. Read this note when creating, updating, reviewing, or archiving vault content; the non-negotiable safety gate, `R0`–`R3` risk levels, and response contract always live in root `AGENTS.md`.

## Security Review Record

For each reviewed third-party skill, package, script, template, or executable asset, create a concise review note (see [Security Review](../60-Templates/Security%20Review.md)) containing:

- Name and purpose
- Source URL and immutable version, commit, or checksum when available
- License
- Review date and reviewer
- Risk level (`R0`–`R3`) and required permissions
- Dependencies and network destinations
- Telemetry or data handling
- Findings and mitigations
- Test evidence
- Decision: `approved`, `approved-with-conditions`, `quarantined`, `rejected`, or `retired`
- Next review trigger or date

Approval applies only to the reviewed version. Material changes require re-review.

## Technology Selection Standard

Do not maintain one universal "best stack." For every new project, first establish the decision-changing requirements:

- Product type, users, core journeys, and success criteria
- Web, iOS, Android, desktop, or cross-platform targets
- Prototype, proof of concept, MVP, production, or regulated-production stage
- Delivery date, budget, team skills, expected lifespan, and maintenance capacity
- Traffic, latency, availability, scaling, realtime, offline, and geographic needs
- Data model, sensitivity, retention, residency, privacy, accessibility, and compliance needs
- Authentication, authorization, integrations, AI, payments, search, media, notifications, and analytics needs
- SEO, browser/device support, app-store distribution, hosting, and portability constraints
- Monetization model and expected operating costs

Ask only questions whose answers could materially change the architecture. State reasonable assumptions when progress can safely continue.

### Research Rules

Technology facts age quickly. When choosing or documenting software or services:

- Verify current capabilities, support status, pricing, limits, licensing, security guidance, and compatibility using primary sources.
- Record the verification date and link directly to the supporting official documentation, release note, advisory, or specification.
- Distinguish verified facts from estimates and inferences.
- Compare credible candidates on product fit, maturity, security, accessibility, performance, developer experience, ecosystem, interoperability, vendor lock-in, total cost, observability, operational burden, and likely longevity.
- Prefer open standards, portable data, documented export paths, and replaceable boundaries when other factors are close.
- Select a primary option and, when failure or lock-in risk warrants it, a fallback or exit strategy.
- Use a short proof of concept for uncertain or high-impact claims before committing to the architecture.

Do not claim a tool is the latest, safest, cheapest, or best without current evidence and a stated comparison scope. See [Research Standard](Research%20Standard.md) for source qualification tiers.

### Architecture Decision Record

Record every material choice in an ADR (see [Technology ADR](../60-Templates/Technology%20ADR.md)) with:

1. Context and constraints
2. Options considered
3. Decision criteria and evidence
4. Decision and rationale
5. Consequences, risks, costs, and mitigations
6. Exit or migration path
7. Decision date and re-evaluation triggers

Project requirements and ADRs — not personal preference — determine whether to use technologies such as Vite, Tailwind CSS, Bootstrap, native mobile tooling, cross-platform frameworks, serverless functions, containers, managed databases, or other options.

## Capability Map

Grow the brain by adding focused skills and playbooks across these areas as real projects require them:

- Product discovery, requirements, scope, and project economics
- Information architecture, UX research, UI design systems, accessibility, and content
- Web frontend, rendering strategy, CSS/UI systems, performance, SEO, and browser compatibility
- Native and cross-platform iOS/Android development, offline behavior, notifications, and store release
- Backend architecture, domain logic, background jobs, realtime systems, and file/media processing
- Data modeling, databases, migrations, caching, search, backup, restoration, and retention
- APIs, webhooks, SDKs, integration contracts, rate limits, retries, idempotency, and versioning
- Authentication, authorization, identity, secrets, privacy, threat modeling, and compliance
- AI model/provider selection, retrieval, evaluation, guardrails, observability, latency, and cost control
- Payments, subscriptions, entitlements, pricing, taxes, refunds, fraud, marketplaces, credits, and ledger-based economic systems
- Testing, code review, static analysis, dependency health, performance, and release quality
- Hosting, infrastructure as code, environments, CI/CD, domains, certificates, and disaster recovery
- Logging, monitoring, tracing, alerting, product analytics, experimentation, support, and incident response
- Documentation, onboarding, maintenance, deprecation, migration, and end-of-life procedures

Do not create empty catalog sections merely to look comprehensive. Add a capability when it has a reviewed skill, maintained reference, or proven playbook.

Financial, medical, legal, privacy, safety-critical, and regulated work requires current authoritative sources and appropriate qualified review. Payment balances, credits, or stored-value systems must use auditable ledger principles rather than an informal mutable balance.

## Knowledge Architecture for Obsidian

Use Markdown, relative links, and portable attachments. Avoid making the knowledge base dependent on an Obsidian-only plugin unless the benefit and exit path are documented.

Build the following folders only as content is added:

```text
00-System/          Vault map, terminology, policies, review queue, maintenance log
10-Architecture/    Cross-cutting patterns and ADR templates
20-Catalog/         Evaluated technologies and services
30-Skills/          Reusable task skills
40-Playbooks/       End-to-end and provider-specific procedures
50-Projects/        Project briefs, ADRs, plans, and project-specific notes
60-Templates/       Reusable note and project templates
90-Archive/         Superseded material retained for history
```

Use a small number of map-of-content notes instead of dense tag systems. Prefer durable links and clear filenames. Do not duplicate the same instruction in multiple notes; keep one source of truth and link to it.

### Note Metadata

Maintained catalog entries, playbooks, and system notes should include only useful metadata:

```yaml
---
status: draft | reviewed | approved | deprecated | retired
owner: name-or-role
created: YYYY-MM-DD
last_verified: YYYY-MM-DD
review_by: YYYY-MM-DD
risk: R0 | R1 | R2 | R3
tags: []
sources: []
---
```

Omit fields that have no maintenance value. Dates use ISO 8601.

## Skill Standard

Each reusable AI skill belongs in `30-Skills/<skill-name>/SKILL.md`. Use lowercase, hyphenated folder names. A skill must solve a recognizable class of requests and must not be a catch-all.

The `SKILL.md` file requires concise YAML frontmatter with strictly `name` and `description`:

```yaml
---
name: example-skill
description: Use when <specific trigger and scope>.
---
```

Keep `description` crisp (~150–220 characters target; hard cap 1024 characters) and lead with the primary trigger so multi-LLM harnesses do not truncate skill metadata budgets. Never edit checksummed third-party skills (such as imported Bootstrap 6 prerelease skills) without triggering a full re-review and checksum update.

The body should contain only guidance that changes an AI's decisions or reliability:

- Intended outcome and invocation boundary
- Required inputs and decision criteria
- Safety, permission, and validation constraints
- Workflow and stopping conditions where order matters
- Outputs and evidence required for completion
- Links to conditional references, scripts, or assets

Place detailed, conditional material in `references/`; deterministic repeated operations in `scripts/`; and output templates or starter assets in `assets/`. Read or run only the resources needed for the current task. Do not add boilerplate READMEs, changelogs, examples, or folders without a concrete use.

Before approving a skill:

- Complete the safety review and record the exact version.
- Test it on realistic requests in an isolated workspace when behavior is complex or risky.
- Verify that it preserves user intent, asks for authorization at consequential boundaries, and does not silently expand scope.
- Confirm its description is specific enough to avoid accidental invocation.
- Verify its instructions and referenced resources are complete, non-duplicative, and free of unfinished placeholders.

## Service and Integration Playbooks

A provider-specific playbook must be executable without relying on memory. Include:

- What the service is for and when not to use it
- Current prerequisites, supported versions, account roles, permissions, pricing considerations, and official sources
- Architecture and data-flow diagram when it materially improves understanding
- Local, test, staging, and production setup
- Exact dependency, CLI, configuration, API, webhook, callback, and connection steps
- Environment variable names and where their values belong, never secret values
- Least-privilege access and data handling
- Error handling, retries, rate limits, idempotency, and failure modes
- Verification steps with expected observable results
- Monitoring and cost controls
- Rollback, disconnection, export, migration, and deletion steps
- Last verification date and re-review triggers

Keep provider details out of general skills when they are needed only for that provider.

## Project Delivery Workflow

For a new idea, use this path and scale the detail to the project's risk:

1. Create a brief that captures the problem, users, critical journeys, constraints, scope, and measurable success.
2. Classify data, security, compliance, cost, and operational risks.
3. Research current candidates and write the material ADRs.
4. Present the proposed architecture, assumptions, estimates, external accounts, expected costs, and approval boundaries.
5. Plan a thin end-to-end vertical slice before broad feature work.
6. Build in small verified increments. Reuse approved skills and playbooks; quarantine new dependencies until reviewed.
7. Test functionality, accessibility, security, performance, failure handling, data migration, backup/restore, and cost-sensitive behavior in proportion to risk.
8. Obtain explicit authorization before R3 actions such as publishing, production deployment, real-data migration, paid resource creation, app-store submission, or destructive cleanup.
9. Deliver reproducible setup, verification evidence, operations guidance, rollback steps, known limitations, and follow-up decisions.

Do not describe work as complete when required verification has not run. Clearly distinguish implemented, tested, inferred, and pending items.

## Maintenance and Evolution

This brain is living infrastructure. Review material when a scheduled review is due or when any trigger occurs:

- A major release, deprecation, pricing or licensing change
- A security advisory, breach, policy change, or dependency compromise
- A platform, API, app-store, browser, or operating-system change
- Repeated project friction or a better-supported alternative
- A project exposes a missing assumption, unsafe instruction, or failed workflow

For each update:

1. Re-verify the affected facts from primary sources.
2. Update the source note rather than layering contradictory advice elsewhere.
3. Record what changed, why, the date, and any migration impact.
4. Mark superseded content `deprecated` or `retired`, link to its replacement, and move it to `90-Archive/` when it no longer belongs in active navigation.
5. Re-test affected skills and playbooks in proportion to the change.

Prefer narrow improvements justified by real usage over accumulating universal rules for every hypothetical case.

## Initial Build Priorities (Historical Baseline)

The vault was bootstrapped in this sequence as a starting point, not a permanent stack decision:

1. A vault map and glossary
2. Security-review and technology-ADR templates
3. A project-intake brief and architecture-selection skill
4. One complete, reviewed end-to-end web application playbook
5. Additional mobile, AI, commerce, and operations skills as projects require them

## Navigation

- [Vault Map](Vault%20Map.md)
- [Operating Principles](Operating%20Principles.md)
- [Research Standard](Research%20Standard.md)
- [Skills Map](../30-Skills/Skills%20Map.md)
- [Playbooks Map](../40-Playbooks/Playbooks%20Map.md)
- [Templates Map](../60-Templates/Templates%20Map.md)
