# Kafka administration: availability is a conditional promise

[Overview](README.md) | [Evidence](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-placement-leadership-and-a-separate-quorum)

**PARTIAL SKILLS GUIDE — quarantined from full exam-blueprint release.**
The credential is active; current granular objectives remain unreadable.
Worked operations traces do not establish exam readiness.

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
    R01["0. First action and returning-reader refresher"]
    R02["1. Official outcomes mapped, not an invented granular blueprint"]
    R03["2. Configure and deploy with explicit boundaries"]
    R04["3. Worked example: maintenance with two failures"]
    R05["4. Changed-condition retry and diagnosis"]
    R06["5. No-spend practice, revision and handoff"]
    R07["Feedback"]
    R08["6. Cumulative case: placement, leadership and a separate quorum"]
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
    click R01 "#0-first-action-and-returning-reader-refresher"
    click R02 "#1-official-outcomes-mapped-not-an-invented-granular-blueprint"
    click R03 "#2-configure-and-deploy-with-explicit-boundaries"
    click R04 "#3-worked-example-maintenance-with-two-failures"
    click R05 "#4-changed-condition-retry-and-diagnosis"
    click R06 "#5-no-spend-practice-revision-and-handoff"
    click R07 "#feedback"
    click R08 "#6-cumulative-case-placement-leadership-and-a-separate-quorum"
```

**Text route and direct section links:**

1. [0. First action and returning-reader refresher](#0-first-action-and-returning-reader-refresher)
2. [1. Official outcomes mapped, not an invented granular blueprint](#1-official-outcomes-mapped-not-an-invented-granular-blueprint)
3. [2. Configure and deploy with explicit boundaries](#2-configure-and-deploy-with-explicit-boundaries)
4. [3. Worked example: maintenance with two failures](#3-worked-example-maintenance-with-two-failures)
5. [4. Changed-condition retry and diagnosis](#4-changed-condition-retry-and-diagnosis)
6. [5. No-spend practice, revision and handoff](#5-no-spend-practice-revision-and-handoff)
7. [Feedback](#feedback)
8. [6. Cumulative case: placement, leadership and a separate quorum](#6-cumulative-case-placement-leadership-and-a-separate-quorum)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and returning-reader refresher

Draw three brokers in different failure domains and one replicated
partition with a leader and follower copies. **Replication factor** is
the number of copies; **ISR** describes a current synchronized subset.
**min.insync.replicas** constrains supported acknowledged writes when
producers use the relevant acknowledgment setting. A configured copy is
not proof that it is healthy and synchronized.

First task: remove one broker card and name which partitions lost a leader
and which retained eligible copies. Returning readers: distinguish broker
failure, partition leader failure and metadata-quorum failure. More brokers
do not automatically repair an incorrectly placed replica set.

## 1. Official outcomes mapped, not an invented granular blueprint

The official page explicitly validates configure/deploy/monitor/support
Kafka clusters. Detailed guide course 1071 returned a client loading shell.
Current domain weights, full subskills and any legacy ZooKeeper exam scope
were not read and are **unverified**. Use the role-outcome map below for
learning; reconcile the live official guide before exam planning.

| Verified role outcome | Teaching stage/evidence | Primary resource |
|---|---|---|
| Configure clusters | Stage 2: broker/listener/storage/topic/security relationships; declared config with owners and validation. | [Kafka documentation](https://docs.confluent.io/kafka/overview.html), [official guide, unreadable](https://training.confluent.io/learn/courses/1071/confluent-certified-administrator-exam-preparation-guide) |
| Deploy clusters | Stages 2–3: failure-domain placement, metadata quorum, replica health and safe lifecycle planning. Draw a topology and one-failure trace. | [KRaft documentation](https://docs.confluent.io/platform/current/kafka-metadata/kraft.html) |
| Monitor clusters | Stage 4: correlate throughput/latency/lag, ISR/under-replication, disk and request errors. Define a useful alert with a discriminating check. | [Confluent documentation](https://docs.confluent.io/), [Kafka 101](https://developer.confluent.io/courses/apache-kafka/events/) |
| Support reliable performance/operations | Stages 3–5: bounded maintenance, capacity, recovery and client/application handoff. Define stop conditions and evidence before a rolling change. | Same primary product documentation |

The original guessed `platform/current/kafka/kraft.html` URL redirects to
the documentation home. Use the current KRaft path above; an HTTP redirect
is not verification of the old page's content.

## 2. Configure and deploy with explicit boundaries

Separate advertised client endpoints from the broker's local bind address;
clients can bootstrap successfully and still fail when returned endpoints
are unreachable. Separate TLS identity, authentication and authorization.
Plan certificate rotation and least-necessary topic operations with owners.

Storage capacity depends on input rate, retention, replication and overhead.
For an illustrative constant input of 1 MB/s, one hour contains 3,600 MB
of uncompressed logical data. Three copies imply 10,800 MB before compression,
indexes, protocol/segment overhead and safety headroom. This arithmetic is
a planning model, not an exact disk quote.

## 3. Worked example: maintenance with two failures

Assume a partition has replication factor 3, all three replicas initially
in sync, producers configured with `acks=all`, and minimum ISR of 2.
Taking one broker offline leaves two eligible replicas, so the ISR threshold
can still be satisfied under these simplified assumptions.

Before the first broker returns and catches up, taking another offline
leaves only one. New writes requiring the threshold should fail rather
than silently accepting this weakened durability state.

```text
3 synchronized copies -> remove one -> 2 remain
                      -> wait for full health
                      -> only then consider next maintenance step
```

**KA-Q1:** Should the operator lower minimum ISR to 1 merely to make the
maintenance dashboard green? [Answer](#feedback).

## 4. Changed-condition retry and diagnosis

Now all brokers are online, but one replica is badly lagging and has left
the ISR. Recompute the safety of the first maintenance step using **observed**
state, not configured replication factor. What if the outage is the metadata
controller quorum rather than a data broker? [Answer](#feedback).

For diagnosis, compare under-replication, disk capacity/latency, network
errors and client throughput. Consumer lag can rise because production
accelerated, consumers slowed, partitions are skewed or work is stalled;
it does not uniquely prove broker failure. Change one supported cause at
a time and verify actual catch-up.

## 5. No-spend practice, revision and handoff

Use cards for brokers, controllers, partition copies and ISR membership.
Run the failure trace without commands. Draft a rolling-change checklist:
topology inventory, supported version/compatibility, health gate, one bounded
change, postcondition, catch-up gate, rollback/stop criteria.
No broker installation, cloud cluster, trial credits or account is required.
Do not use a production cluster for study.

Tomorrow replay the failed second step. Next week vary replication placement
and retention rate. Exit artifacts: topology, capacity assumptions, access
map, observed-health gate, recovery and alert triage plan. Final readiness
still requires the unread detailed guide and authorized practical rehearsal;
paper correctness is not command fluency.

## Feedback

- **KA-Q1:** Not as a cosmetic fix. It changes the durability/availability
  trade-off and may permit acknowledgments with fewer surviving copies.
  Such a risk change needs explicit approval and an understood failure
  model, not a dashboard target.
  [Return](#3-worked-example-maintenance-with-two-failures).
- **Retry:** With only two in-sync copies before maintenance, removing one
  can immediately violate the minimum ISR requirement. Wait for recovery
  or use an explicitly approved alternate plan. Metadata quorum health
  is a different control-plane condition; count and verify its voters
  separately rather than applying a partition's replica count to it.
  [Return](#4-changed-condition-retry-and-diagnosis).

Handoff to [Developer](../Developer/README.md) to align application retries,
acknowledgments and consumer recovery with the cluster's actual guarantees.

## 6. Cumulative case: placement, leadership and a separate quorum

This supplied model uses clean ISR-based leader election, unclean election
disabled and no alternate eligible-leader mechanism. Newer/version-specific
features must be checked separately; no actual cluster or exam-version
coverage is claimed. Brokers B1/B2/B3 are in zones A/B/C respectively.

| Partition | Assigned replicas | Leader | Observed ISR | min ISR / producer |
|---|---|---|---|---|
| P0 | B1, B2, B3 | B1 | B1, B2, B3 | 2 / `acks=all` |
| P1 | B1, B2, B3 | B1 | B1 only; B2/B3 lagging | 2 / `acks=all` |

With B1 lost, P0 has B2/B3 as eligible synchronized candidates and can
elect a leader; with both available, the minimum-two write condition can
still be met. P1 has assigned copies but no surviving eligible synchronized
candidate under this stated model. Even before losing B1, P1's observed
ISR of one could not meet the minimum-two write gate.

Now inspect a **different** inventory: three metadata controller voters
C1/C2/C3, independent of B1/B2/B3. A majority of three is two.

| Separate failure fixture | Data-plane observation | Metadata decision |
|---|---|---|
| C1 down, C2/C3 communicating | P0 replicas still healthy | Two voters remain; quorum can operate |
| C1/C2 down, only C3 available | All three data brokers still online | No controller majority; metadata progress/elections cannot be assumed |
| All controllers healthy, B1 down | P0/P1 differ as above | Healthy quorum cannot manufacture an in-sync P1 copy |

Existing steady-state data requests may continue in some controller-loss
conditions; that is not proof metadata changes or future failover will
work. Do not equate loss of controller majority with a precise immediate
outcome for every partition/client.

**KA-M1 — attempt:** decide whether taking B1 down for planned maintenance
is acceptable given **both** partitions. Name independent health gates for
replica catch-up and voter majority. Retry: all replicas are caught up,
but B1 and B2 are placed in zone A, B3 in zone B, and zone A fails.
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Block maintenance: P1 is already below the write threshold and would have
no eligible leader in this clean-election model after B1 loss. Restore
replica health and validate all affected partitions, not just P0 or broker
process liveness. Separately require sufficient communicating controller
voters and metadata health before a change. In the placement retry, three
copies span only two zones; losing A leaves one synchronized copy, so
minimum-two acknowledged writes fail even if B3 can lead. Repair placement/
capacity or use an explicitly approved alternate failure contract; lowering
minimum ISR or enabling unsafe election changes risk, not the physical
failure domain. [Return to KA-M1](#6-cumulative-case-placement-leadership-and-a-separate-quorum).
