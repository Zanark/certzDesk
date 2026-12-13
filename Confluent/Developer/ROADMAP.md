# Kafka developer: replay without losing the meaning of an event

[Overview](README.md) | [Sources](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-atomic-records-offsets-and-remapping)

**PARTIAL SKILLS GUIDE — quarantined from full exam-blueprint release.**
The credential is active, but its complete current objective guide remains
unreadable. These lessons and answers do not establish exam readiness.

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

**Excluded research - outside the reviewed catalogue.** Partial Kafka skills guide: current detailed official exam blueprint was unreadable; no complete exam-domain/subskill mapping clearance.

Follow the arrows from top to bottom. This is the guide's **reading order**,
not an issuer prerequisite graph or proof of exam readiness. Use the numbered
section links below; some viewers disable diagram clicks. Each box is one
distinct lesson in this credential's guide.
Close the notes after each section, recall one idea, compare and repair.
If the diagram is unavailable, the numbered links below are the same route.

```mermaid
---
config:
  theme: neutral
---
flowchart TD
    accTitle: Roadmap reading order and revision loop
    accDescr: Read consecutive section boxes from top to bottom. After the final section, retry if recall is difficult or choose your next learning gap.
    START(["Start here"])
    R01["0. First action and refresher"]
    R02["1. Verified outcomes and explicit blueprint gap"]
    R03["2. Producers, consumers and schema boundaries"]
    R04["3. Worked example: duplicate payment effect"]
    R05["4. Changed-condition retry and platform choices"]
    R06["5. No-spend practice and revision"]
    R07["Feedback"]
    R08["6. Cumulative case: atomic records, offsets and remapping"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> R07
    R07 --> R08
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-first-action-and-refresher"
    click R02 "#1-verified-outcomes-and-explicit-blueprint-gap"
    click R03 "#2-producers-consumers-and-schema-boundaries"
    click R04 "#3-worked-example-duplicate-payment-effect"
    click R05 "#4-changed-condition-retry-and-platform-choices"
    click R06 "#5-no-spend-practice-and-revision"
    click R07 "#feedback"
    click R08 "#6-cumulative-case-atomic-records-offsets-and-remapping"
```

**Text route and direct section links:**

1. [0. First action and refresher](#0-first-action-and-refresher)
2. [1. Verified outcomes and explicit blueprint gap](#1-verified-outcomes-and-explicit-blueprint-gap)
3. [2. Producers, consumers and schema boundaries](#2-producers-consumers-and-schema-boundaries)
4. [3. Worked example: duplicate payment effect](#3-worked-example-duplicate-payment-effect)
5. [4. Changed-condition retry and platform choices](#4-changed-condition-retry-and-platform-choices)
6. [5. No-spend practice and revision](#5-no-spend-practice-and-revision)
7. [Feedback](#feedback)
8. [6. Cumulative case: atomic records, offsets and remapping](#6-cumulative-case-atomic-records-offsets-and-remapping)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and refresher

Write three fictional events:

```text
key=order-7, event=created, sequence=1
key=order-7, event=paid, sequence=2
key=order-8, event=created, sequence=1
```

An event records something that happened, unlike a command asking for an
action. A partition assigns each appended record an **offset**, a position
in that partition. A consumer group's committed offset tracks where that
group should resume; it is not the event's business identity.
**Serialization** converts a value to bytes; a **schema** documents their
structure. **Idempotency** means repeating an operation does not repeat
its business effect.

First paper action: put the same key's records in one partition and trace
them in order. Returning readers: explain key versus offset, retention
versus consumption and partition order versus global order.

## 1. Verified outcomes and explicit blueprint gap

The official certification page says develop, deploy and maintain robust
streaming applications using Kafka core APIs and platform capabilities.
Its granular guide at course 1072 returned only a loading shell. No domain
percentages or complete current subskill inventory were independently read.
The map below is therefore **role-outcome mapping**, not invented official
exam domains.

| Verified scope | Local teaching or deferred further study | Primary resource |
|---|---|---|
| Develop applications using Kafka core APIs | Stages 2–3: event/key/topic/partition model; producer/consumer behavior, offsets, serialization and recovery semantics. Produce a record/offset trace and state transitions. | [Kafka 101](https://developer.confluent.io/courses/apache-kafka/events/), [clients](https://docs.confluent.io/kafka-clients/overview.html) |
| Deploy streaming applications | Further study, not supplied local lessons: client configuration, bootstrap discovery, authentication, deployment identity and safe configuration rollout. These remain gaps to study through the linked documentation, not teaching attributed to stage 4. | [Confluent documentation](https://docs.confluent.io/), [official detailed guide, access gap](https://training.confluent.io/learn/courses/1072/confluent-certified-developer-exam-preparation-guide) |
| Maintain robust real-time applications | Stages 3–5: replay/deduplication, tests, lag/throughput/error signals and operational handoff. Demonstrate duplicate handling and failure recovery. | Kafka 101 and client documentation |
| Platform capabilities | Further study: Schema Registry, Connect and processing capabilities and their configuration. Section 2 only introduces schema contracts; section 4 briefly contrasts Connect and Streams. Those introductions are not full lessons on these topics or verified claims about detailed exam weights. | Kafka 101 chapters on schemas, Connect and processing |

Before final exam preparation, read the live official guide through a
normal authorized browser and reconcile each published subskill to an
artifact. Account creation is not authorized by this document.

## 2. Producers, consumers and schema boundaries

A producer chooses a key and serializes data. Related records normally
need a stable partitioning strategy if their relative order matters.
Consumers in one group divide partitions; another group can independently
read the same history. Reading a record does not itself delete it;
retention/compaction policy governs log availability.

Add a new optional field to a fictional order schema. Ask whether old
readers can tolerate it before deployment. “Valid JSON” is not a compatibility
policy. Schema Registry can coordinate contracts, but producers and readers
still need correct compatibility decisions and rollout sequencing.

## 3. Worked example: duplicate payment effect

Assume a consumer reads offset 41 and charges an external payment system.
It crashes after the charge succeeds but before committing its next read
position. On restart, record 41 can be delivered again.

```text
read -> external side effect -> commit offset
                  \-> crash before commit -> replay may repeat effect
```

Committing first has the opposite failure window: a crash can lose the
unperformed effect. Use a business-level idempotency key and a sink that
enforces deduplication, or a deliberately designed transactional/outbox
pattern appropriate to the systems involved. Kafka transaction semantics
do not magically make an unrelated external service transactional.

**K-Q1:** Is the record's partition offset a universally unique payment key?
[Answer](#feedback).

## 4. Changed-condition retry and platform choices

The consumer now updates a Kafka output topic instead of an external
payment system, and the requirement is atomic consume/process/produce
behavior. Explain why Kafka transactions and consumer isolation settings
may now be relevant, while still requiring correct application configuration.
Then change the topic's partition count and reconsider assumptions about
key placement/order.

Distinguish **Connect**, which integrates sources/sinks with managed task
lifecycle, from a custom consumer, and **Streams**, which embeds processing
in applications. These are not interchangeable simply because all move data.
Design a unit test for transformation logic, an integration test for
serialization/cluster behavior and a restart test for processing semantics.
[Retry feedback](#feedback).

## 5. No-spend practice and revision

Make two partition logs and two consumer-group offset tables on paper.
Replay one record and track business deduplication state. Add a schema field,
then predict old-reader behavior from a stated compatibility contract.
No Kafka/Java/container installation, cloud account or trial credit is needed.
Cloud offers embedded in Kafka 101 are optional and not used here.

Tomorrow redraw the crash window. Next week replay with a lost network
acknowledgment and explain which identity is stable across retries.
Exit artifacts: partition trace, schema evolution contract, processing
failure tests and observability plan. Final exam readiness remains blocked
on the unread granular guide and actual authorized hands-on rehearsal.

## Feedback

- **K-Q1:** No. An offset is scoped to a topic partition and identifies a
  log position, not necessarily the business operation across pipelines,
  re-ingestion or environments. Use an appropriately scoped stable business
  event/operation identifier. [Return](#3-worked-example-duplicate-payment-effect).
- **Retry:** Kafka-to-Kafka transactional processing can coordinate supported
  record/offset operations within Kafka when correctly configured; it does
  not cover arbitrary external effects. Changing partition count can change
  key-to-partition mapping, so reason about migration and ordering rather
  than assuming all old/new records remain colocated.
  [Return](#4-changed-condition-retry-and-platform-choices).

Handoff to [Administrator](../Administrator/README.md) for cluster durability,
capacity and policy, or [OpenShift AI](../../RedHat/OpenShiftAI/README.md)
to connect event-driven data freshness with model lifecycle boundaries.

## 6. Cumulative case: atomic records, offsets and remapping

This Kafka-to-Kafka example is separate from the external payment example.
Use these inert client settings and supplied state; do not connect clients:

```text
input consumer: group.id=lesson-transform; enable.auto.commit=false
input/output-reading consumers: isolation.level=read_committed
producer: transactional.id=lesson-worker-1; enable.idempotence=true; acks=all
initial group committed next offset: input partition 0 -> 41
record to process: input partition 0, offset 41, event_id=E7
```

`transactional.id` identifies a transactional producer across recovery and
must not be shared by concurrently active independent workers. Producer
idempotence alone does not atomically update a consumer checkpoint.
The offset committed after processing record 41 is **42**, the next record
to read, not 41.

| Step | Transaction state | Output/checkpoint visible to committed readers |
|---|---|---|
| Initialize producer, poll input 41, begin transaction T1 | Open | Group checkpoint still 41 |
| Send transformed E7 at output partition 2, offset 100 | Pending in T1 | Record 100 not yet returned as committed data |
| Add input next-offset 42 with current consumer-group metadata using `sendOffsetsToTransaction` | Pending in same T1 | Checkpoint still 41 until transaction commits |
| Commit T1 successfully | Committed | Output record becomes committed; checkpoint becomes 42 |
| Alternative: abort T1 before commit | Aborted | Output record not returned by `read_committed`; checkpoint remains 41 |

After abort, the consumer's in-memory position may already be 42. A correct
recovery must deliberately reset/reseek to the committed checkpoint or
restart/recover appropriately; aborting a producer transaction does not
automatically rewind the consumer. Handle rebalance/fencing/fatal errors
according to the actual client's contract, not a universal catch-and-loop.
An unresolved commit result must be reconciled, not guessed to be an abort.

**KD-M1 — attempt:** state the visible result of commit versus abort and
predict what changes if a downstream reader uses `read_uncommitted`.
Then retry with this **toy partitioner**, not a claim about Kafka's default:
`partition = hash(key) modulo partition_count`; supplied hash(order-7)=5.
At two partitions, `created` is in partition 1 at offset 9. After expansion
to three, `paid` is in partition 2 at offset 0; its consumer runs first.
Is per-key business order preserved? [Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Commit coordinates output and checkpoint within Kafka; abort publishes
neither as a committed transaction, so replay starts at the old checkpoint
after correct position recovery. An uncommitted reader can observe aborted
transactional records and defeats this visibility expectation. This does
not make the earlier external payment atomic. In the toy retry, 5 mod 2=1
and 5 mod 3=2; separate partition offsets cannot order the two records.
Use a deliberate migration barrier/drain-and-cutover, stable routing or
business sequencing/reordering with explicit tests. Replay E7 and verify
event-level deduplication where required; transactions are not automatic
deduplication of separately re-ingested business events.
[Return to KD-M1](#6-cumulative-case-atomic-records-offsets-and-remapping).
