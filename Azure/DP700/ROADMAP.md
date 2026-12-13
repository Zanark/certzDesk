# DP-700: pipelines that survive retries

[Entry](README.md) · [Sources](SOURCES.md)

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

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
    R01["Stage 0: rebuilding the minimum vocabulary"]
    R02["Stage 1: configuration, lifecycle and governance"]
    R03["Stage 2: loading patterns and batch transformation"]
    R04["Stage 3: streaming and event-time reasoning"]
    R05["Stage 4: observe, repair and optimize"]
    R06["Blueprint-to-teaching map"]
    R07["Worked failure and changed-condition retry"]
    R08["Revision and readiness"]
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
    click R01 "#stage-0-rebuilding-the-minimum-vocabulary"
    click R02 "#stage-1-configuration-lifecycle-and-governance"
    click R03 "#stage-2-loading-patterns-and-batch-transformation"
    click R04 "#stage-3-streaming-and-event-time-reasoning"
    click R05 "#stage-4-observe-repair-and-optimize"
    click R06 "#blueprint-to-teaching-map"
    click R07 "#worked-failure-and-changed-condition-retry"
    click R08 "#revision-and-readiness"
```

**Text route and direct section links:**

1. [Stage 0: rebuilding the minimum vocabulary](#stage-0-rebuilding-the-minimum-vocabulary)
2. [Stage 1: configuration, lifecycle and governance](#stage-1-configuration-lifecycle-and-governance)
3. [Stage 2: loading patterns and batch transformation](#stage-2-loading-patterns-and-batch-transformation)
4. [Stage 3: streaming and event-time reasoning](#stage-3-streaming-and-event-time-reasoning)
5. [Stage 4: observe, repair and optimize](#stage-4-observe-repair-and-optimize)
6. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
7. [Worked failure and changed-condition retry](#worked-failure-and-changed-condition-retry)
8. [Revision and readiness](#revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Stage 0: rebuilding the minimum vocabulary

**Ingestion** brings data in; **transformation** changes its shape/meaning; **orchestration** coordinates steps. A **pipeline** connects activities/dependencies; a **notebook** combines executable cells and explanation; a **Dataflow Gen2** supplies a managed data-preparation experience. A **workspace** groups Fabric collaboration/assets; **OneLake** is Fabric's shared logical data-lake foundation.

**Full load** recopies all scoped data. **Incremental load** copies changes since a tracked point. A **watermark** records progress; **idempotent** means repeating an operation has the same intended effect as doing it once. **Event time** is when something happened; **processing time** is when the system handled it.

SQL queries/transforms tables. PySpark is Python access to Spark's distributed processing APIs; it is not merely ordinary Python on a larger computer. KQL queries event-oriented analytical data. This roadmap supplies conceptual entry points, not proficiency after one definition.

Returning-reader gate: explain why saving a watermark before destination commit can lose data. **Answer:** a failure after the watermark advances causes the next run to skip data that was never durably stored.

Read the [official course outline](https://learn.microsoft.com/en-us/training/courses/dp-700t00) and follow the [live study guide's](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-700) product-resource links for supported SQL/PySpark/KQL syntax and Fabric configuration.

## Stage 1: configuration, lifecycle and governance

Primary reading: [Data Factory in Fabric](https://learn.microsoft.com/en-us/fabric/data-factory/data-factory-overview) for movement, transformation and orchestration relationships. For Stage 2 read [Fabric lakehouse](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview), particularly lakehouse versus warehouse, shortcuts, SQL endpoint and table discovery. The paper route does not create either.

Separate workspace settings for Spark execution, domains, OneLake and Apache Airflow. Domains organize ownership/governance; they do not themselves implement every data permission. Spark settings affect execution behavior; orchestration settings affect coordination. Record owner, intended effect and rollback for a setting rather than changing defaults without a purpose.

Version control tracks reviewable definitions. Database projects track relevant database schema/code; deployment pipelines promote approved assets. Include environment-specific connections/permissions and validate downstream dependencies. Never put source passwords in project files.

Use workspace and item permissions deliberately; layer row, column, object and folder/file access where appropriate. Dynamic data masking changes presentation in supported paths; it is not equivalent to denying all access to the underlying value. Sensitivity labels, endorsement, audit logs and OneLake security have distinct governance roles. Test both direct data access and access through derived assets.

Choose Dataflow Gen2, pipeline or notebook according to transformation expressiveness, orchestration needs and team skills. Use parameters/dynamic expressions for controlled variation, not arbitrary untrusted command execution. Define schedules versus event triggers, dependency failures, retry limits, timeout and owner.

Deliverable: orchestration DAG (a directed graph of dependencies), access matrix, versioned change plan and environment-parameter contract. No real workspace/repository changes are part of this guide.

## Stage 2: loading patterns and batch transformation

State source grain, business key, change marker, delete semantics and destination upsert policy before designing the load. Full loads are simple but can be expensive and disruptive; incremental loads require trustworthy change tracking. Dimensional loads handle dimensions/facts and key resolution deliberately.

### Row-level loading, joins and grain

**Grain** means what one row represents. A **business key** identifies the same real event/record across loads. **Insert** adds a row; **update** changes an existing row; **upsert** chooses update if the key exists, otherwise insert. **Merge** describes matching source and target rows to apply selected changes; a particular database's `MERGE` statement has its own syntax, limits and concurrency behavior. The following is a paper algorithm, not a universal executable command.

Assume one current row per event, a unique `event_id`, and a `version` that increases whenever that event changes.

```text
Before destination(event_id, version, amount):
(1, 1, 20), (2, 1, 30)

Incoming batch:
(2, 2, 35), (3, 1, 10)
```

1. Incoming event 2 matches existing key 2; version 2 is newer than 1, so replace that event's amount 30 with 35.
2. Incoming event 3 has no matching destination key, so insert `(3,1,10)`.
3. Expected destination is `(1,1,20), (2,2,35), (3,1,10)`: **three rows, total 65**.
4. Replay the same batch. Event 2's equal version and event 3's equal version are already present, so make no change. The answer remains **three rows, 65**. This rule assumes equal versions have identical content; conflicting equal-version payloads must be flagged, not arbitrarily overwritten. An older version must not undo a newer one.

A durable **commit** confirms the destination changes are stored. Advance progress only after that commit; an actual design must also handle concurrency and unique-key enforcement. A watermark is not permission to forget uncommitted rows.

A **join** combines rows with matching keys. For events `(1,A,20)` and `(2,A,30)`, joining the unique customer row `(A,Ada)` gives `(1,A,Ada,20)` and `(2,A,Ada,30)`—still one row per event, total **50**. Grouping by customer then changes grain to one row per customer: `(A,50)`. If the customer lookup incorrectly has two matching A rows, the join produces four event-result rows and a naive sum of **100**. Validate lookup-key uniqueness before joining; “the join ran” does not prove its totals.

Choose a store from data shape/query/freshness requirements. OneLake shortcuts reference data rather than necessarily making a new full copy; mirroring replicates supported source changes. Both still need identity, permissions and failure/freshness checks. A shortcut is not automatically a backup.

Use pipelines for movement/coordination, Dataflow Gen2 for suitable managed preparation, and SQL/PySpark/KQL where their execution model fits. Denormalization supports analytic access; aggregation changes grain. Define rules for duplicate, missing and late records before processing.

Paper transformation:

```text
source: (event=1, customer=A, amount=20)
        (event=2, customer=A, amount=30)
        (event=2, customer=A, amount=30)
deduplicate by stable event identity -> events 1 and 2
aggregate by customer -> A:50
```

Deleting duplicates by amount would wrongly combine two legitimate different events with equal amounts. Null customer IDs may need quarantine or an explicit unknown-member policy; silently dropping them can understate totals.

## Stage 3: streaming and event-time reasoning

A stream is ongoing. Select a streaming engine using supported latency, state, window, ordering and throughput requirements. Eventstream routes/processes supported event flows; Spark structured streaming supports distributed streaming computation; KQL supports real-time analytical patterns. Explain why the chosen engine fits before selecting an interface.

Native Real-Time Intelligence tables ingest/manage data differently from references through shortcuts. Query acceleration for OneLake shortcuts and standard shortcuts have different supported behavior and trade-offs; check current documentation rather than assuming references are instant indexed copies.

A tumbling window uses fixed non-overlapping intervals; a sliding window overlaps intervals. State how late arrivals alter a closed result, whether corrections are emitted and how consumers reconcile them. Processing-time grouping alone can put a delayed event in the wrong business period.

Exercise: a 10:02 sale arrives at 10:12, after the 10:00–10:05 result was published. **Answer:** the policy must explicitly reject/quarantine it, reopen/recompute the old window, or issue a correction. “Use streaming” does not decide which is correct.

## Stage 4: observe, repair and optimize

Measure source freshness, ingestion completeness, transformation failures, semantic-model refresh and alert ownership. A successful pipeline can still omit records, so compare counts, key coverage and business aggregates.

Diagnose errors by boundary: pipeline dependency/connection, Dataflow transformation, notebook execution, Eventhouse ingestion/query, Eventstream routing, T-SQL or shortcut access. Inspect the first causal failure, not only the final downstream symptom. Preserve reproducible parameters and a safe retry point.

Optimize the measured bottleneck: lakehouse table layout, pipeline parallelism, warehouse query/data design, Eventstream/Eventhouse behavior, Spark partitions/shuffles and query plans. More parallelism can overload a source; more Spark workers cannot fix an invalid join. Verify correctness before/after tuning and compare end-to-end freshness, not only one task duration.

Deliverable: incident worksheet with evidence, causal hypothesis, bounded repair, expected result and rollback. This route does not claim to have benchmarked any actual Fabric deployment.

## Blueprint-to-teaching map

Snapshot **October 19, 2026**, all ten subskill groups mapped with paraphrased scope.

| Domain / official group | Teaching evidence |
|---|---|
| Implement/manage, 30–35%: workspace settings | Stage 1: Spark, domain, OneLake, Airflow settings; owner/effect/rollback register |
| Lifecycle | Stage 1: version control, database projects, deployment pipelines; environment-aware promotion plan |
| Security/governance | Stage 1: workspace/item, row/column/object/folder/file, masking, labels/endorsement/audit, OneLake security; access tests |
| Orchestration | Stage 1: Dataflow/pipeline/notebook choice, schedules/events, notebook/pipeline parameters and dynamic expressions; DAG |
| Ingest/transform, 30–35%: loading patterns | Stage 2/3: full/incremental, dimensional preparation, streaming load; progress/commit contract |
| Batch | Stage 2: store/tool selection, shortcuts/mirroring/pipelines, PySpark/SQL/KQL transforms, denormalization/grouping, duplicates/missing/late data; trace |
| Streaming | Stage 3: engine, native table/shortcut and acceleration choice, Eventstream/Spark/KQL, windows; event-time policy |
| Monitor/optimize, 30–35%: monitoring | Stage 4: ingestion/transformation/model refresh/alerts; freshness dashboard sketch |
| Resolve errors | Stage 4: pipeline, Dataflow, notebook, Eventhouse, Eventstream, T-SQL, shortcut errors; boundary diagnosis |
| Performance | Stage 4: lakehouse, pipeline, warehouse, Eventstream/Eventhouse, Spark and queries; measured bottleneck plan |

### Individual-objective traceability

There are **54 measured-objective bullets** across ten groups above, excluding audience, summaries and change history. G01 means the first table group; suffixes follow source order. Every ordinal in each inclusive range maps to the linked local teaching and primary continuation. [E2](SOURCES.md) retains the original wording rather than reproducing the entire syllabus here.

| Group / objective identifiers | Teaching / evidence | Primary continuation |
|---|---|---|
| G01.01–G01.04 | [Stage 1](#stage-1-configuration-lifecycle-and-governance): settings/rollback register | E2, E3, E5 |
| G02.01–G02.03 | [Stage 1](#stage-1-configuration-lifecycle-and-governance): lifecycle plan | E2, E3 |
| G03.01–G03.08 | [Stage 1](#stage-1-configuration-lifecycle-and-governance): multi-path access matrix | E2, E3 |
| G04.01–G04.03 | [Stage 1](#stage-1-configuration-lifecycle-and-governance): orchestration DAG | E2, E3, E5 |
| G05.01–G05.03 | [Stage 2](#stage-2-loading-patterns-and-batch-transformation) / [Stage 3](#stage-3-streaming-and-event-time-reasoning): loading contracts | E2, E3, E6 |
| G06.01–G06.09 | [Stage 2](#stage-2-loading-patterns-and-batch-transformation): batch transform/quality trace | E2, E3, E5, E6 |
| G07.01–G07.07 | [Stage 3](#stage-3-streaming-and-event-time-reasoning): engine/window policy | E2, E3 |
| G08.01–G08.04 | [Stage 4](#stage-4-observe-repair-and-optimize): monitoring/freshness contract | E2, E3 |
| G09.01–G09.07 | [Stage 4](#stage-4-observe-repair-and-optimize): error-boundary worksheet | E2, E3 |
| G10.01–G10.06 | [Stage 4](#stage-4-observe-repair-and-optimize): measured performance plan | E2, E3, E6 |

Use the official examples for feature-specific operations; paper evidence cannot establish all syntax, permissions and real service behavior.

## Worked failure and changed-condition retry

First rehearse a three-event crash using Stage 2's loading rule. The source batch is `(1,1,20), (2,1,30), (3,1,10)` and the destination starts empty. A crash happens after events 1 and 2 are durably committed, leaving **two rows totaling 50**.

- Blindly appending all three on restart yields `(1,1,20), (2,1,30), (1,1,20), (2,1,30), (3,1,10)`: **five rows totaling 110**.
- Matching on the event key/version skips already stored events 1 and 2 and inserts event 3: **three rows totaling 60**.
- A second replay still leaves **three rows, 60**. If source event 2 later changes to `(2,2,35)`, the newer-version update leaves **three rows, 65**, not four rows.

Now scale the same reasoning: a source exports events 1–100. The pipeline commits 1–60 then crashes. On restart, it rereads 1–100.

1. If the destination blindly appends, 1–60 duplicate.
2. Use stable event keys and a supported idempotent upsert/merge or carefully designed transactional staging/commit pattern.
3. Advance durable progress only after the intended destination commit. Validate 100 distinct event keys and expected totals.
4. Preserve rejected records and a retryable failure point rather than declaring success after dropping errors.

**Retry:** event 40 is corrected after the high watermark reaches 100. A watermark based only on increasing event ID will miss the correction. Use a trustworthy change/version marker, change feed, overlap-and-deduplicate window, or targeted reconciliation appropriate to the source. State how deletes are captured too. Correctness is more important than claiming every incremental approach is “exactly once.”

**Exercise:** will doubling pipeline concurrency always improve freshness? **Explained answer:** no. Source throttling, sink contention or skewed partitions can increase retries and delay. Measure the bottleneck, change one bounded parameter, compare correctness/latency, and retain rollback.

## Revision and readiness

At each session end retrieve key, grain, watermark and idempotence; trace a crash between read and commit. Repeat next session, about a week later and a month later with a late update/delete. Forgotten data basics go to Stage 0 and [DP900](../DP900/README.md), not an unexplained advanced course.

Portfolio: loading contract, DAG, access matrix, synthetic batch trace, event-window policy, crash/retry proof, monitoring worksheet and performance hypothesis. Use current official practice assessments only after explaining these artifacts. Mark live-guide objectives explain/simulate/implemented/troubleshoot separately; paper work does not prove service-operation skill.

Safe no-spend route: fictional numbered events, paper or an existing editor/spreadsheet only. No account, install, trial, capacity, real source connector or customer data. Future authorized live practice needs permissions, supported capacity/licensing, synthetic data and a cost/cleanup plan; no free sandbox is promised.
