# Durable Workflow Design Evidence

Verified 2026-12-21 from official Temporal and Inngest documentation. Both engines are cited as primary sources for their own execution models; select an engine only after evaluating project scale, runtime constraints, and operational ownership.

## Verified Facts (2026-12-21)

- [Temporal Platform Documentation](https://docs.temporal.io/) and [Temporal Workflows](https://docs.temporal.io/workflows) document crash-proof workflow execution backed by persisted event history so workflows resume from exact progress after worker restarts or failures.
- [Temporal Workflow Definition](https://docs.temporal.io/workflow-definition) documents determinism constraints for replay-based execution and handling code changes for in-flight workflows without inducing non-determinism errors.
- [Temporal Activities](https://docs.temporal.io/activities) defines Activities as the boundary for single, well-defined side-effecting operations (such as external API calls or database updates) executed with configurable timeouts and retries outside deterministic workflow replay.
- [Temporal Workflow Message Passing](https://docs.temporal.io/encyclopedia/workflow-message-passing) documents Signals (asynchronous state mutations), Queries (read-only state inspection), and Updates (validated synchronous/tracked mutations) for interacting with running workflows, including human-in-the-loop flows.
- [Inngest Documentation](https://www.inngest.com/docs) and [How Inngest Functions Run](https://www.inngest.com/docs/learn/how-functions-are-executed) document memoized step execution (`step.run`, sleeps, and waits) where completed step outputs are saved and replayed on subsequent invocations so failed steps retry independently without re-running prior completed steps.
- [Inngest `step.waitForEvent()` Reference](https://www.inngest.com/docs/reference/functions/step-wait-for-event) documents pausing a durable function until a matching correlated event arrives or a mandatory timeout expires, returning `null` on timeout for explicit branching.

## Design Recommendations and Tradeoffs

- **Durable workflow vs. plain queue:** Plain queues are simpler for single-step, fire-and-forget jobs. Durable workflows pay for their operational and mental-model overhead when processes span multiple dependent steps, long sleeps/waits, sagas, or human approvals.
- **Idempotency is still mandatory:** Durable execution guarantees step memoization after a step result is committed, not that an external API never saw a partial attempt before a crash or timeout. Pass deterministic idempotency keys to external systems.
- **Versioning discipline:** Changing step order, removing steps, or altering branching in an active workflow definition can break in-flight executions. Enforce automated replay tests in CI and adopt an explicit versioning strategy before workflows run longer than a single deployment window.
- **Boundary:** This evidence covers vendor-neutral durable workflow architecture; adopting Temporal, Inngest, or another platform still requires version-specific R2/R3 security, pricing, and data-residency review.
