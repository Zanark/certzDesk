# Teaching route — Databricks Certified Data Engineer Professional

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Advanced production data architecture, streaming correctness, cost, compliance and reproducible delivery. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R01["0. Start here, or rebuild forgotten prerequisites"]
    R02["Route picture"]
    R03["1. Production code and state (23%)"]
    R04["2. Ingest and collaborate (12%)"]
    R05["3. Manipulate and validate (12%)"]
    R06["4. Observe and optimize (10% + 15%)"]
    R07["5. Secure, retain and govern (8% + 5%)"]
    R08["6. Debug, deploy and model (10% + 5%)"]
    R09["Worked scenario: trace the mechanism"]
    R10["Changed-condition retry"]
    R11["Questions — attempt before the answer boundary"]
    R12["Explained answers"]
    R13["No-spend practice and a useful readiness record"]
    R14["Revision and cross-roadmap handoff"]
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
    R08 --> R09
    R09 --> R10
    R10 --> R11
    R11 --> R12
    R12 --> R13
    R13 --> R14
    R14 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#1-production-code-and-state-23"
    click R04 "#2-ingest-and-collaborate-12"
    click R05 "#3-manipulate-and-validate-12"
    click R06 "#4-observe-and-optimize-10--15"
    click R07 "#5-secure-retain-and-govern-8--5"
    click R08 "#6-debug-deploy-and-model-10--5"
    click R09 "#worked-scenario-trace-the-mechanism"
    click R10 "#changed-condition-retry"
    click R11 "#questions--attempt-before-the-answer-boundary"
    click R12 "#explained-answers"
    click R13 "#no-spend-practice-and-a-useful-readiness-record"
    click R14 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [1. Production code and state (23%)](#1-production-code-and-state-23)
4. [2. Ingest and collaborate (12%)](#2-ingest-and-collaborate-12)
5. [3. Manipulate and validate (12%)](#3-manipulate-and-validate-12)
6. [4. Observe and optimize (10% + 15%)](#4-observe-and-optimize-10--15)
7. [5. Secure, retain and govern (8% + 5%)](#5-secure-retain-and-govern-8--5)
8. [6. Debug, deploy and model (10% + 5%)](#6-debug-deploy-and-model-10--5)
9. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
10. [Changed-condition retry](#changed-condition-retry)
11. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
12. [Explained answers](#explained-answers)
13. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
14. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Start here, or rebuild forgotten prerequisites

A **table** is rows with named columns; SQL filters, joins and aggregates those rows. `SELECT tenant, SUM(amount) FROM orders GROUP BY tenant` produces one row per tenant, not one row per order. A **join** combines matching rows; two matches on each side can produce four rows. A **null** is missing/unknown, not zero. Before processing data, write its **grain**: what exactly one row means.

Spark distributes processing across workers. Its DataFrame operations describe work; an action triggers execution. A **shuffle** moves records between workers for operations such as joins and aggregation; skew means one key receives disproportionate work. **Delta Lake** adds a transaction log to data files; **Unity Catalog** governs objects and access. Bronze preserves landed input, silver cleans it, and gold serves a use case: these are design roles, not a guarantee of correct data.

For machine learning, features are inputs, labels are known answers, training fits parameters, and inference predicts. A test set must remain unseen during selection. **MLflow** records experiments and packages models; registration does not automatically make a model safe to deploy. In RAG, retrieval supplies relevant source passages to a language model; generation must still be evaluated. A **serving endpoint** accepts network requests; authorization, capacity and cost remain separate concerns.

**First action, no account:** write three fictional order rows with an ID, tenant, event time and amount. Add one duplicate and one missing amount. Predict the total before and after deduplication. Keep the table as your input fixture; do not confuse a paper trace with a Databricks execution.

**Working glossary:** ETL means extract, transform and load. A DAG is a directed acyclic graph: tasks point to dependent tasks, with no cycle. CI/CD automates integration and controlled delivery of reviewed changes; a Declarative Automation Bundle packages resource/configuration definitions by environment. A UDF is a user-defined function applied in processing. A checkpoint records streaming progress/state for recovery. A watermark defines how event-time lateness affects supported stateful processing; it is not a universal promise to retain every late event. CDC means change data capture. SCD1 stores current dimension values; SCD2 retains versions and validity intervals. ABAC means attribute-based access control using governed attributes/tags; an ACL is an access-control list. A PyFunc model packages a Python prediction interface. MCP is Model Context Protocol, an interface for exposing model tools/resources; connecting it creates a trust boundary, not automatic permission. MLOps is the engineering lifecycle around developing, testing, deploying and monitoring models. A metric is a measurement; a model signature is an input/output schema, not a human approval.

**Local readiness check:** explain the bold terms in your own words, reconstruct the first-action diagram without looking, and point to the owner of state, permission and cost. If an arrow cannot be explained, reread this refresher; an earlier credential is not proof you retained it.

## Route picture

```text
Business constraint
       |
       v
Input + identity + state contract
       |
       v
Choose mechanism --> predict failure --> test expected result
       |                                  |
       +----------- revise <--------------+
       |
       v
Versioned decision + evidence + operational limits
```

The loop matters: a design is justified by requirements and observable results, not a list of product names. The numbered sections below map objectives to those results.


## 1. Production code and state (23%)

**Objective map:** Modular bundle projects/dependencies; Pandas/Python/SQL/UC UDFs; Lakeflow/Auto Loader; Jobs UI/API/CLI; streaming table vs materialized view; AUTO CDC SCD1/SCD2; Structured Streaming vs declarative pipelines; control flow; compute/dependencies; DataFrame/schema tests; watermark/output/checkpoint/foreachBatch semantics.

Modularize transformations so a fixed fixture can test schema and values. SCD1 overwrites current state; SCD2 preserves change history with validity intervals. Streaming state needs a defined key, event-time policy and recoverable checkpoint. A checkpoint does not make an arbitrary external `foreachBatch` sink idempotent; specify deduplication/transaction semantics at the sink.

**Do and check:** A tested-on-paper change-history trace, checkpoint recovery and repeat-safe sink design. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: Lakeflow pipelines, AUTO CDC, Structured Streaming and testing — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Ingest and collaborate (12%)

**Objective map:** Delta/Parquet/JSON/Iceberg/CSV/binary; Kafka/Kinesis/PubSub/storage; CDC to Delta/Iceberg; relational Lakeflow Connect; OpenSharing D2D/open and Clean Rooms; governed federation and connection credentials.

Ingestion copies data into an owned lifecycle; federation queries another authority with its availability and permission constraints. Sharing and clean rooms expose defined collaboration interfaces, not unrestricted copies. Choose file/table formats and connectors from freshness, schema and recovery requirements; verify which identity owns each connection.

**Do and check:** A source-to-target matrix with copy/federate/share decisions and a failed-source behavior. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: Lakeflow Connect, Delta Sharing, Clean Rooms and Lakehouse Federation — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Manipulate and validate (12%)

**Objective map:** Windows/joins/aggregations; VARIANT parsing/access; ai_query enrichment; quarantine/drop/fail expectations.

A window computes values while retaining row context; aggregation collapses grain. Parse semi-structured values under an explicit contract and decide which malformed records fail the run versus enter quarantine. AI enrichment is a probabilistic external dependency with costs and possible unsafe output; preserve original values and validate the result before business use.

**Do and check:** A grain trace and bad-record handling table including an invalid model-generated classification. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: SQL/PySpark, VARIANT, AI functions and expectations — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Observe and optimize (10% + 15%)

**Objective map:** System billing/compute/access/lakeflow tables; APIs/CLI/SDK/event logs; Lakehouse alerts and Jobs; UC-managed optimization, Liquid Clustering/deletion vectors/CLUSTER BY AUTO; cache; CDF; query profile/skipping/joins/shuffle; partition/ZORDER comparison.

Separate resource consumption from business freshness. Use job/event/system evidence to locate the bottleneck, then compare targeted changes. Clustering improves selected access patterns at a maintenance cost; caching helps repeated reads, not every cold workload. CDF exposes row changes, but retention and downstream progress still need management.

**Do and check:** A query-profile diagnosis with baseline/after measurements specified and a CDF retention recovery plan. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: system tables, query profile, Delta optimization and Change Data Feed — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 5. Secure, retain and govern (8% + 5%)

**Objective map:** Least-privilege ACLs; governed-tag ABAC row/column controls; hashing/tokenization/suppression/generalization; PII policies; retention/deletion; tags/comments/discoverability; UC privilege inheritance.

Pseudonymization is not necessarily anonymization: a stable hash can remain linkable. Evaluate all retained copies, logs and historical files when implementing erasure, not just the current view. Permission inheritance reduces repeated grants but can broaden access to future objects, so test a new table under the inherited policy.

**Do and check:** A deletion/copy inventory and an inherited-permission negative test. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: Unity Catalog ABAC, privileges, masking and data retention — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 6. Debug, deploy and model (10% + 5%)

**Objective map:** Spark/cluster/system/query diagnostics; failed-run repairs/overrides; bundle and Git CI/CD; Delta/Iceberg grain/layout/partition/clustering/compaction; dimensional models; materialized and metric views.

Repair only tasks safe to replay against the current data state. An environment override should change configuration, not quietly change the approved transformation. Dimensional modeling separates measurable facts from descriptive dimensions; governed metric definitions prevent two dashboards inventing different revenue formulas. Compaction changes file layout, not logical totals.

**Do and check:** A repair runbook and dimensional/metric-view design with one shared revenue definition. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: Jobs repair, bundles, data modeling and metric views — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional retailer receives order changes keyed by order ID with sequence numbers. Order 7 arrives as version 1 amount 100, version 3 amount 80 and finally version 2 amount 90. A current-state pipeline must finish at version 3, not whichever message arrived last. An SCD2 design additionally retains valid history under its ordering rules.

Write a CDC fixture and replay it twice. The current total must remain 80, while a separate historical report follows the chosen validity intervals. Quarantine a record whose amount cannot be parsed. Record checkpoint and target version, because resetting input state against an already populated output can duplicate or reorder work. No distributed execution was performed.

## Changed-condition retry

A downstream consumer is offline beyond the change-feed retention window. Do not promise to resume from missing changes. Rebuild from a consistent snapshot plus an available change boundary, reconcile totals and resume only after the consumer's state aligns with that boundary.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Is arrival order a valid universal update ordering rule? [Answer](#a1)
<a id="q2"></a>
**Q2.** What changed from the landing-page outline? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does hashing fulfill every deletion obligation? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** No. A late older event can overwrite newer state. Use the source's supported sequence/event ordering contract and handle ties explicitly. [Question](#q1)
<a id="a2"></a>
**A2.** The current October 9 PDF has nine domains and weights 23/12/12/10/15/8/5/10/5. It is the mapped blueprint, not the stale ten-domain landing list. [Question](#q2)
<a id="a3"></a>
**A3.** No. Hashes may remain linkable, and copies/history/logs may retain the source. Apply the actual retention/legal requirement to the full data lifecycle. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — distinguish state correctness from speed

<a id="cq1"></a>
**C1.** CDC events for key K arrive as sequence 3 “active,” then sequence 2 “pending,” then a duplicate of 3. A faster job overwrites K with “pending.” Define the ordering/dedup invariant and the expected final row. [Answer](#ca1)

<a id="cq2"></a>
**C2.** A deployment shortens retention, breaks a replay consumer and exposes a sensitive derived column through a metric view. Which performance, governance and release checks were missing? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** derive current state from authoritative per-key ordering, not arrival order, and make duplicate application harmless. K remains at sequence 3 “active”; retain provenance to explain ignored stale/duplicate events. AUTO CDC or a custom design must satisfy its actual sequencing contract. Reread stages 1–3; faster execution in stage 4 cannot fix incorrect state semantics. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** verify every consumer's recovery horizon before reducing retained history, trace sensitive lineage/policies into the view, and test deployment compatibility and rollback. Observe lag/errors as well as runtime cost. A correct aggregate still fails if unauthorized users can see its underlying sensitive output. Reread stages 4–6. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with the [provider index](../README.md) to choose the next complementary architecture route. Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
