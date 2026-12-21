---
name: kafka-streaming-operations
description: Design or operate Apache Kafka-style event streaming topologies, partitioning, consumer groups, offset semantics, log retention and compaction, dead-letter handling, schema compatibility, and lag monitoring. Use when building or operating Kafka or Kafka-compatible streams; do not mutate production topics, ACLs, or offsets without explicit authorization.
---

# Kafka Streaming Operations

## Outcome

Produce an operable Kafka streaming design with explicit partition-key ordering guarantees, clear delivery and offset-commit semantics, bounded retention and dead-letter handling, backward-compatible schema governance, and actionable consumer-lag monitoring.

Read [Kafka streaming evidence](references/kafka-streaming-operations-evidence.md) before fixing delivery guarantees, compaction settings, or schema compatibility modes. Use [Event-Driven System Design](../event-driven-system-design/SKILL.md) for broker-agnostic domain event modeling and ownership, and [Service Resilience Design](../service-resilience-design/SKILL.md) for downstream isolation and backpressure.

## Required Inputs

- event producers, consumer groups, throughput, message sizes, burst ratios, and end-to-end latency SLOs
- ordering unit (entity, tenant, or account key), key cardinality, and hot-partition risk
- delivery tolerance (at-most-once, at-least-once with idempotent consumers, or transactional read-process-write)
- retention horizon, replay needs, log-compaction semantics, and regulatory deletion or privacy obligations
- schema format (Avro, Protobuf, or JSON Schema), registry governance, and consumer upgrade cadence
- cluster runtime (self-managed KRaft vs managed Kafka/compatible service), ACLs, encryption, and on-call ownership

## Safety and Permission Constraints

- Do not assume exactly-once end-to-end processing with external databases or third-party APIs; Kafka transactions cover Kafka-to-Kafka flows, while external side effects still require idempotency keys, transactional outbox, or deduplication.
- Never place plaintext secrets, bearer tokens, or unnecessary personal data in Kafka records; retained and compacted logs act as durable data stores subject to access control, encryption, and retention/deletion rules.
- Treat Kafka clients, connectors, schema registries, and managed brokers as untrusted R2/R3 assets requiring version pinning, TLS/SASL authentication, least-privilege topic ACLs, and security review.
- Local topic design and test-cluster checks are R0/R2. Creating or altering production topics, changing partition counts (which changes key-to-partition hashing), modifying retention, resetting consumer-group offsets, or replaying dead-letter queues is R3 and requires explicit authorization and a verified rollback or reconciliation plan.

## Workflow

1. Design topics and partition keys around the smallest required ordering scope: size partition count from target consumer parallelism and throughput while avoiding key skew and unnecessary partition proliferation.
2. Specify producer durability and idempotency: configure acknowledgments (`acks=all`), retries, delivery timeouts, compression, and idempotent producers (`enable.idempotence=true`) to prevent broker-side duplicates during retries.
3. Choose consumer-group and offset-commit semantics: prefer manual offset commits after durable processing (at-least-once) paired with idempotent consumers; tune poll intervals (`max.poll.interval.ms`, `max.poll.records`) and cooperative rebalancing to avoid rebalance storms.
4. Define failure and dead-letter handling: separate transient retries (bounded backoff or retry topics) from poison pills routed to a monitored dead-letter topic with original metadata, error reason, and replay runbook.
5. Configure retention and compaction deliberately: use time/size retention for append-only event logs and log compaction (with explicit tombstone retention) only for keyed latest-state topics, aligned with replay and privacy rules.
6. Enforce schema evolution through a Schema Registry: set an explicit compatibility mode (`BACKWARD`, `FORWARD`, `FULL`, or transitive variants), require schema checks in CI, and define producer/consumer upgrade order.
7. Instrument streaming health: monitor consumer-group lag (offset and time lag), under-replicated partitions, broker disk/ISR health, rebalance frequency, produce/consume error rates, and dead-letter volume.
8. Verify failure modes before production: test consumer crash/restart, poison-pill routing, rebalance under load, schema upgrade compatibility, and controlled offset replay in a staging environment.

## Completion

Deliver the topic and partition-key specification, producer/consumer configuration baseline, offset and idempotency contract, retry and dead-letter topology, retention/compaction policy, schema-evolution rules, ACLs, monitoring and alert thresholds, replay runbook, and unresolved risks.
