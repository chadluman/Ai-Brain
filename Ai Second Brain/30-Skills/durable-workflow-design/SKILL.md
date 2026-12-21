---
name: durable-workflow-design
description: Design or review vendor-neutral durable workflows and long-running stateful processes (such as Temporal or Inngest) covering determinism, step/activity boundaries, retries, sagas, safe versioning, human-in-the-loop waits, and observability. Use when multi-step orchestration must survive crashes or long waits; do not use when a simple queue or synchronous call suffices.
---

# Durable Workflow Design

## Outcome

Produce a durable execution architecture in which multi-step business processes survive worker restarts, network partitions, and long waits without losing state, duplicating side effects, or breaking in-flight executions during code deployments.

Read [durable workflow evidence](references/durable-workflow-design-evidence.md) before designing replay boundaries, versioning, or external-wait contracts. Use [Background Job and Queue Design](../background-job-queue-design/SKILL.md) for single-step background tasks and simple queues, and [Event-Driven System Design](../event-driven-system-design/SKILL.md) for cross-service event contracts.

## Required Inputs

- workflow business stages, total duration (seconds vs days/months), concurrency, and throughput
- external side effects (payments, emails, API calls, database writes) and idempotency capabilities of each target
- failure classes (transient vs non-retryable), compensation or rollback needs, and SLA/timeout bounds
- human-in-the-loop approvals, external webhooks, or timer/sleep waits
- payload sensitivity, history retention, auditability, and deployment/versioning cadence
- operational model (self-hosted engine vs managed durable execution platform) and team ownership

## Safety and Permission Constraints

- Never place secrets, raw credentials, or unnecessary personal data in workflow inputs, step outputs, or durable event histories; pass opaque IDs and resolve authorized state inside steps/activities, or apply client-side payload encryption when sensitive fields cannot be omitted.
- Separate deterministic orchestration logic from side-effecting steps/activities: network calls, database writes, random values, and wall-clock checks must live inside memoized steps or engine-provided deterministic APIs so replay never re-executes side effects or diverges.
- Treat durable execution engines, worker SDKs, and hosted platforms as untrusted R2/R3 assets requiring version pinning, network/data-residency review, and security review before adoption.
- Local workflow design and isolated replay tests are R0/R2. Deploying production workers, terminating/resetting live workflows, replaying real-data histories, or running compensating actions against external billing/data systems is R3 and requires explicit authorization and a verified reconciliation plan.

## Workflow

1. Confirm durable execution is justified: choose a durable workflow engine over plain queues or cron only when multi-step state persistence, long waits/timers, fan-out/fan-in coordination, or crash-safe sagas materially simplify reliability.
2. Partition deterministic workflow code from side-effecting activities/steps: keep orchestration pure and replay-safe, and give every side-effecting step an explicit idempotency key derived from the workflow and step identity.
3. Configure per-step timeouts and retry policies: define start-to-close and schedule-to-close timeouts, exponential backoff with jitter, maximum attempts, and explicit non-retryable error types so terminal failures fail fast instead of looping.
4. Design sagas and compensating transactions for multi-system mutations: register compensations in reverse order of committed steps, ensure compensations themselves are idempotent and retried, and escalate unrecoverable compensation failures to operator alerts.
5. Plan safe versioning for in-flight workflows before the first production deploy: use explicit workflow patching, versioned task queues/worker deployments, or additive step changes so long-running executions can finish without non-determinism errors.
6. Model human-in-the-loop waits and external signals safely: bound waits with explicit timeouts and escalation paths, validate signal/event authorization and correlation IDs, and handle duplicate or late signals idempotently.
7. Control history size and observability: bound loop iterations (using continue-as-new or child workflows for unbounded loops), emit structured correlation IDs, and monitor workflow failure rates, stuck/timed-out executions, task-queue backlog, and retry spikes.
8. Verify with replay and failure tests: run deterministic replay tests against recorded production-like histories on every workflow code change, plus fault-injection tests for worker crashes, duplicate signals, and saga compensations.

## Completion

Deliver the workflow state diagram, deterministic vs step/activity boundary, idempotency and retry/timeout matrix, saga compensation plan, in-flight versioning policy, wait/signal contract, payload privacy controls, observability signals, replay test plan, and unresolved risks.
