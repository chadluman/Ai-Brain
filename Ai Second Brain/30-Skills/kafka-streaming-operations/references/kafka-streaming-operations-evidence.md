# Kafka Streaming Operations Evidence

Verified 2026-12-21 from official Apache Kafka and Confluent Schema Registry documentation. Vendor-specific tools (such as Confluent Schema Registry) are primary sources for their own product behavior and examples to evaluate alongside open alternatives.

## Verified Facts (2026-12-21)

- [Apache Kafka Documentation](https://kafka.apache.org/documentation/) and [Apache Kafka 4.4 Design](https://kafka.apache.org/44/design/design/) (Apache Software Foundation, Kafka 4.4 series) document Kafka's core architecture: ordered, immutable partitioned logs, consumer groups where each partition is consumed by one consumer instance per group at a time, and configurable retention or log compaction.
- [Apache Kafka 4.4 Design — Message Delivery Semantics](https://kafka.apache.org/44/design/design/) distinguishes at-most-once, at-least-once, and exactly-once semantics across both publishing and consumption, and explicitly warns that "exactly-once" claims require careful reading of failure boundaries (producer retries, consumer crashes, and external side effects).
- [Confluent Schema Registry — Schema Evolution and Compatibility](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html) documents compatibility modes enforced before registering a new schema version: `BACKWARD` (default — new consumers read old data), `FORWARD` (old consumers read new data), `FULL` (both), and `*_TRANSITIVE` variants checked against all prior versions rather than only the latest version.

## Design Recommendations and Tradeoffs

- **Partition count changes:** Increasing partition count on a keyed topic changes the default hash-to-partition mapping for existing keys, which can break ordering across old and new records during transition. Plan initial partition counts carefully or migrate to a new topic when strict key ordering matters.
- **At-least-once + idempotency vs. transactions:** For most services interacting with external databases or APIs, idempotent producers plus manual post-processing offset commits and idempotent consumers are simpler and safer than relying on Kafka transactions alone. Reserve transactional read-process-write for Kafka-to-Kafka stream processing where the end-to-end boundary stays inside Kafka.
- **Dead-letter topics vs. blocking:** Blocking a partition on a poison-pill record stalls all keys sharing that partition. Route non-retryable records to a dead-letter topic only when strict per-key ordering can tolerate skipping or when a per-key pause mechanism is implemented.
- **Compatibility mode selection:** `BACKWARD` (upgrade consumers before producers) or `FULL_TRANSITIVE` (safe for mixed-version rolling upgrades and long-term replay) reduces deployment coupling; document upgrade order explicitly.
- **Boundary:** This evidence covers Kafka operational patterns only; selecting a broker distribution, managed provider, or client SDK still requires version-specific R2/R3 review and pricing verification.
