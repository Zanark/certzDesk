# AWS Certified Data Engineer - Associate — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [DEA-C01](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html). Active credential / published exam route.
Weights below refer to the inspected standard content blueprint, not a guarantee of
the number of questions on any form or beta. AWS domain weights describe scored
content, not a raw passing percentage. Provider material can change.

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
    R01["Start here: ten-minute local refresher"]
    R02["Prerequisites rebuilt for this role"]
    R03["Prerequisite recovery — supplied mechanism, not assumed memory"]
    R04["How to study a stage without mistaking reading for learning"]
    R05["Blueprint-to-learning map"]
    R06["Stage 1 — Data Ingestion and Transformation"]
    R07["Stage 2 — Data Store Management"]
    R08["Stage 3 — Data Operations and Support"]
    R09["Stage 4 — Data Security and Governance"]
    R10["Worked case — decisions in sequence"]
    R11["Supplied mechanism fixture — cumulative case and explained results"]
    R12["Practice questions with explained answers"]
    R13["Revision, retention and readiness"]
    R14["Optional no-spend practice and stop conditions"]
    R15["Cross-roadmap handoff"]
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
    R14 --> R15
    R15 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#start-here-ten-minute-local-refresher"
    click R02 "#prerequisites-rebuilt-for-this-role"
    click R03 "#prerequisite-recovery--supplied-mechanism-not-assumed-memory"
    click R04 "#how-to-study-a-stage-without-mistaking-reading-for-learning"
    click R05 "#blueprint-to-learning-map"
    click R06 "#stage-1--data-ingestion-and-transformation"
    click R07 "#stage-2--data-store-management"
    click R08 "#stage-3--data-operations-and-support"
    click R09 "#stage-4--data-security-and-governance"
    click R10 "#worked-case--decisions-in-sequence"
    click R11 "#supplied-mechanism-fixture--cumulative-case-and-explained-results"
    click R12 "#practice-questions-with-explained-answers"
    click R13 "#revision-retention-and-readiness"
    click R14 "#optional-no-spend-practice-and-stop-conditions"
    click R15 "#cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [Start here: ten-minute local refresher](#start-here-ten-minute-local-refresher)
2. [Prerequisites rebuilt for this role](#prerequisites-rebuilt-for-this-role)
3. [Prerequisite recovery — supplied mechanism, not assumed memory](#prerequisite-recovery--supplied-mechanism-not-assumed-memory)
4. [How to study a stage without mistaking reading for learning](#how-to-study-a-stage-without-mistaking-reading-for-learning)
5. [Blueprint-to-learning map](#blueprint-to-learning-map)
6. [Stage 1 — Data Ingestion and Transformation](#stage-1--data-ingestion-and-transformation)
7. [Stage 2 — Data Store Management](#stage-2--data-store-management)
8. [Stage 3 — Data Operations and Support](#stage-3--data-operations-and-support)
9. [Stage 4 — Data Security and Governance](#stage-4--data-security-and-governance)
10. [Worked case — decisions in sequence](#worked-case--decisions-in-sequence)
11. [Supplied mechanism fixture — cumulative case and explained results](#supplied-mechanism-fixture--cumulative-case-and-explained-results)
12. [Practice questions with explained answers](#practice-questions-with-explained-answers)
13. [Revision, retention and readiness](#revision-retention-and-readiness)
14. [Optional no-spend practice and stop conditions](#optional-no-spend-practice-and-stop-conditions)
15. [Cross-roadmap handoff](#cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Start here: ten-minute local refresher

Use paper or an existing plain-text editor. **Do not create a cloud account or resource.**
Write four headings: user, application, data and operator. Draw arrows for requests,
responses and stored records. Label each arrow with who is allowed to use it.

- A **client** asks for work; a **server** performs it. An **API** is an agreed request/response interface.
  HTTP is a common web protocol; a 2xx status usually signals protocol-level success, not proof of a correct business result.
- **Compute** executes code. **Storage** retains bytes. A **database** adds a data model and query/update behavior.
  A container packages code and dependencies; orchestration schedules and manages containers.
- A **network** carries packets between addresses. DNS translates a name to records used to find a destination.
  Routing selects a path, a firewall filters traffic, and TLS encrypts a connection. None alone grants application/data permission.
- **Authentication** establishes identity; **authorization** determines allowed actions. A workload identity belongs to software.
  Least privilege grants only necessary actions on necessary resources. Secrets must never appear in practice notes.
- **Availability** means usable service; **durability** means retained data. Replication copies changes, including some mistakes;
  backups preserve recovery points. **RTO** is acceptable recovery time; **RPO** is acceptable data loss expressed as time.
- **Latency** is time per operation; **throughput** is work per unit time. Scaling a non-bottleneck can increase cost without helping.
  An **SLO** is a measurable service target; an **SLI** is the measurement used to evaluate it.
- **Training** learns model behavior from examples; **inference** applies it. Generative fluency is not factual accuracy.
  **RAG** retrieves relevant evidence before generation; it still needs authorization, freshness and evaluation.

When they appear below: **IAM** means identity and access management; a **VPC** is
a logically isolated cloud network; **MFA** uses multiple authentication factors;
**NAT** translates network addresses; a **WAF** filters web-application traffic.
**IaC** is versioned infrastructure-as-code, **CI/CD** automates integration and
delivery/deployment, and **ETL** extracts/transforms/loads data. **SQL** is a language
for querying structured data. **CPU/GPU/TPU** are processor/accelerator types; the
right type depends on supported work, not the biggest acronym.

**State** is information retained between operations. **Idempotency** means repeating
an operation does not repeat its final business effect. A **canary** exposes a small
population to a new version first. A **baseline** is the simple measured comparison.
**PII** identifies a person; **lineage** records where data/artifacts came from.
An **SCP** is an AWS organization policy limiting maximum available permissions,
not a grant; **RDS** is managed relational database service; **GKE** manages Kubernetes
clusters. Service product names elsewhere are choices to investigate, not prerequisites
you must already know.

**Refresher check:** can a replicated, encrypted database still lose correct business data?
Yes: replication can copy deletion/corruption, encryption does not establish correctness,
and inaccessible keys can prevent recovery. A tested recovery point and application validation are separate requirements.

## Prerequisites rebuilt for this role

A row represents an observation and a schema describes fields and types. SQL selects and aggregates records. ETL means extract, transform, load; ELT loads before transformation. A partition groups data for selective reads. An idempotent operation produces the same final effect when repeated.

Recommended background: AWS recommends roughly 2–3 years in data engineering/architecture and 1–2 years of hands-on AWS experience; no prerequisite certificate is required. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

A join matches rows, not business entities. If a customer ID appears twice in a
dimension table, one matching sale can appear twice in the joined result. SQL NULL
means unknown/missing; `SUM` ignores NULL values rather than proving they are zero.
Grain means what one row represents. **Recovery answer:** the required grain is one
accepted event ID, not one network delivery and not one joined dimension version.
Deduplicate deliveries and resolve dimension versions before reporting totals.

## How to study a stage without mistaking reading for learning

For each numbered stage below: read its explanation, draw the request/data/control path,
then open the linked official blueprint section and expand its detailed considerations.
Keep an original checklist of those bullets in your own words. Mark each **unseen → explained
→ attempted → corrected → recalled**; a completed video does not advance every skill automatically.
Use the stage's evidence exercise to connect the related subskills, complete the supplied cumulative mechanism fixture below, and only then add a small
counterexample for any official bullet the exercise did not yet test. This is a task-level
roadmap, not a claim that one short exercise exhausts every detailed blueprint bullet.

For every service in your diagram, record: input/output, state owner, identity, network
boundary, failure behavior, signal of success, cost driver and an alternative rejected
for a specific reason. If you cannot explain a term, return to the local refresher rather
than following an unexplained chain of external courses. Public documentation is the
free-first learning source; linked provider courses/labs can include paid components.

## Blueprint-to-learning map

The task IDs below map to the official guide, not to invented domains. Titles are compact
author summaries of the task groups. Detailed considerations/knowledge bullets remain
in the linked primary blueprint; use the checklist method above to identify gaps.

| Stage | Official domain | Weight | Task groups | Evidence |
|---|---|---:|---|---|
| 1 | Data Ingestion and Transformation | 34% | 1.1, 1.2, 1.3, 1.4 | Stage 1 decision, exercise and correction |
| 2 | Data Store Management | 26% | 2.1, 2.2, 2.3, 2.4 | Stage 2 decision, exercise and correction |
| 3 | Data Operations and Support | 22% | 3.1, 3.2, 3.3, 3.4 | Stage 3 decision, exercise and correction |
| 4 | Data Security and Governance | 18% | 4.1, 4.2, 4.3, 4.4, 4.5 | Stage 4 decision, exercise and correction |

## Stage 1 — Data Ingestion and Transformation

**Official scope:** 34%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01-domain1.html).

**Task coverage:** 1.1 Ingestion; 1.2 Processing; 1.3 Orchestration; 1.4 Programming concepts.

### Learn the causal model

Compare batch transfer, streaming ingestion and change data capture. Glue/EMR transformations and Lambda functions fit different scale and runtime needs; Kinesis and managed streaming handle continuous arrivals. Use SQL/Python concepts to filter, join and aggregate while handling nulls and duplicate keys. Step Functions or workflow schedulers coordinate dependencies and retries; a successful trigger is not proof of correct output.

### Produce evidence, then check it

**Try before reading the answer:** A join doubles revenue after a customer table gains duplicate IDs. Is retrying the job sufficient?

**Explained answer:** No. Validate uniqueness or define the intended many-to-many relationship. Retrying deterministic bad logic reproduces the error.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Glue integration and catalog capabilities](https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html); [AWS analytics service choices](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/analytics.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Data Store Management

**Official scope:** 26%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01-domain2.html).

**Task coverage:** 2.1 Store selection; 2.2 Catalogs; 2.3 Data lifecycle; 2.4 Models and schema evolution.

### Learn the causal model

Choose stores by access pattern: S3 for objects/lakes, Redshift for warehouse analytics, RDS for relational transactions and DynamoDB for key-value workloads. Glue Data Catalog describes data; it does not itself store the dataset. Partitioning and columnar formats reduce scanned bytes. Schema evolution needs compatibility rules; lifecycle policies must respect retention and legal holds. Distinguish a fact table's grain from its dimensional attributes.

### Produce evidence, then check it

**Try before reading the answer:** Can you delete raw data immediately after producing a dashboard table?

**Explained answer:** Only if retention, reproducibility and recovery needs explicitly allow it. Raw provenance often enables corrected transformations and audits.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [S3 object/storage management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html); [Glue integration and catalog capabilities](https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 3 — Data Operations and Support

**Official scope:** 22%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01-domain3.html).

**Task coverage:** 3.1 Automation; 3.2 Query and analysis; 3.3 Pipeline monitoring; 3.4 Data quality.

### Learn the causal model

Infrastructure and deployment automation make pipelines reproducible. Observe completeness, freshness, volume and schema as well as job success. Query plans, partition pruning and file size influence cost and speed. Use checkpoints and bounded replay after failures. Distinguish a transient service error from an invalid record; quarantine the latter rather than blocking or endlessly retrying every record.

### Produce evidence, then check it

**Try before reading the answer:** All scheduled jobs are green but today's dashboard contains yesterday's data. What should the monitor measure?

**Explained answer:** Business freshness and expected source/output counts. A job can succeed while reading an old partition or receiving no new input.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [CloudWatch monitoring capabilities](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html); [AWS analytics service choices](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/analytics.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Data Security and Governance

**Official scope:** 18%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01-domain4.html).

**Task coverage:** 4.1 Authentication; 4.2 Authorization; 4.3 Encryption and masking; 4.4 Audit logs; 4.5 Privacy and governance.

### Learn the causal model

Authentication establishes who is requesting; authorization determines allowed data/actions. IAM, Lake Formation grants and key policies can all matter. Encrypt transport and storage, mask sensitive columns and minimize copies. Preserve audit evidence without putting secrets in logs. Data lineage connects source, transformation and consumer; governance adds ownership, retention and deletion obligations across derived datasets.

### Produce evidence, then check it

**Try before reading the answer:** An analyst may count customers but not see email addresses. Is bucket-wide read permission appropriate?

**Explained answer:** No. Expose a governed aggregate or authorized view and constrain underlying access. Encryption at rest does not prevent an authorized reader seeing prohibited columns.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [IAM identity and permission boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html); [Organizations governance and account management](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A shop receives purchase events from mobile devices that retry when offline. Finance needs accurate daily totals and ML needs reproducible features.

**Annotated reasoning:** Preserve raw events in versioned object storage with source identifiers and event time. Deduplicate using a stable event ID, validate types and quarantine bad rows. Create curated partitioned datasets with catalog metadata and least-privilege access. A pipeline orchestrator records success only after durable output and quality checks. Separate ingestion time from purchase time for late events.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Source events -> raw immutable store -> validation/dedup -> curated partitions
                                           \-> quarantine -> correction/replay
```

**Original miniature exercise with solution and retry:** Use fictional events (a,10), (b,20), (b,20), where the first value is event ID and the second is amount. A naive sum is 50; deduplication by stable event ID yields 30. Retry with (b,25): the same ID now has conflicting payloads, so do not silently keep a random value. Apply the source contract's version/correction rule or quarantine for reconciliation.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** A device resends yesterday's purchases after the daily report was published.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Recompute affected event-time partitions or apply an explicitly designed correction process. Deduplicate against prior IDs and issue a versioned correction. Appending all arrivals to today's total double-counts revenue and corrupts training history.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Supplied tables, SQL and successive correct totals

Amounts are fictional units, not certification prices. `seq` is ingestion order.
The customer rows are deliberately versioned duplicates.

```sql
CREATE TABLE events(seq INTEGER, id TEXT, customer TEXT, amount REAL);
INSERT INTO events VALUES
 (1,'e1','c1',10),(2,'e2','c2',20),(3,'e2','c2',20),
 (4,'e3',NULL,5),(5,'e4','c1',NULL);
CREATE TABLE customers(customer TEXT, region TEXT, version INTEGER);
INSERT INTO customers VALUES ('c1','east',1),('c1','east',2),('c2','west',1);
SELECT SUM(e.amount) FROM events e
 JOIN customers c ON e.customer=c.customer; -- 60, WRONG business total
WITH dedup AS (
 SELECT *, ROW_NUMBER() OVER(PARTITION BY id ORDER BY seq) AS n FROM events
), latest AS (
 SELECT *, ROW_NUMBER() OVER(PARTITION BY customer ORDER BY version DESC) AS n
 FROM customers
)
SELECT COALESCE(c.region,'unknown') AS region, SUM(e.amount) AS total
FROM dedup e LEFT JOIN latest c ON e.customer=c.customer AND c.n=1
WHERE e.n=1 AND e.amount IS NOT NULL GROUP BY COALESCE(c.region,'unknown');
-- east=10, west=20, unknown=5; accepted known-amount total=35
```

Why 60 is wrong: e1 matches two c1 rows, contributing 20; the two e2 deliveries
each match c2, contributing 40; e3 disappears in the inner join; e4 contributes no
known amount. Corrected output has three accepted events and one quarantined
unknown-amount event e4. Preserve e3 as `unknown` customer, not dropped revenue.
Duplicate payload conflicts require quarantine/version rules, not arbitrary 'first wins';
the two e2 payloads here are identical.

**Schema change:** a new nullable `coupon` column does not change totals. A new
source event e5 has `amount_cents=2500`: explicit source-version normalization
produces 25 units, so total becomes **60**. Treating 2500 as the old amount field
is a unit error, not harmless schema evolution.

**Late replay:** e6 arrives late with event time in the already reported partition
and amount 7; a replay also resends e2. Rebuild/upsert by stable event ID and publish
revision 2 with total **67**, not 87. Store the source version, event/ingestion times,
dedup rule and correction ID. Repeating the same replay leaves 67.

**Mixed stages 1–4:** SQL transformations, modeled grain/catalog version, freshness/
quality checks and protected audit lineage must agree. **Retry:** e6's amount is
unknown instead: quarantine it and keep 60 pending resolution; inventing zero would
hide missing data. SQL can run in an already available local SQLite engine; no AWS
query, ingestion or deployment is implied.

## Practice questions with explained answers

The stage drills above are original practice questions, not real exam items. Add these
integrated checks after attempting every stage:

1. **Requirement check:** What is the first missing fact you would request before implementing the worked case?
   **Answer:** choose a concrete unresolved constraint—load shape, sensitivity, failure scope,
   response deadline or recovery target—and explain which design choice depends on it.
   'Use best practices' is not an answer because it does not resolve a decision.
2. **Failure check:** Can a technically successful deployment still fail this case?
   **Answer:** yes: it can violate data correctness, permissions, freshness, latency or recovery.
   Name the case-specific business invariant and a test that would reveal the failure.
3. **Counterexample check:** Is the most managed, largest or newest service always the right answer?
   **Answer:** no. Compare the actual execution, control, residency, availability and cost
   constraints. Reject an alternative for one explicit violated requirement, not familiarity.
4. **Credential check:** Does completing a free provider course or passing these questions issue this certification?
   **Answer:** no. The professional credential requires the provider's assessment and its
   current conditions. These exercises do not establish exam readiness, entitlement or learner mastery.

## Revision, retention and readiness

Use a flexible first pass rather than a promised exam date. At 4–6 focused hours a week,
the planning range below is only a starting estimate; a beginner or returning reader
may need substantially longer. Recommended professional experience is not replaced
by finishing these paper exercises.

1. **End of each session:** close the page and redraw one decision. Explain why the rejected choice fails.
2. **Next day:** answer the stage question from memory, then check the explanation. Record the error and its cause.
3. **After one week:** retry with a changed constraint: different failure scope, data sensitivity, traffic shape or response deadline.
4. **After one month / returning after a break:** redo the local refresher and capstone before continuing to another credential.
   Keep only concepts you can reconstruct; reopen source sections for the rest.
5. **Before considering an exam:** inspect the live credential page and exact current guide again.
   Review status, language, blueprint changes, fees, renewal and waiver/voucher terms.

Maintain a small evidence ledger: task ID, original explanation, diagram/example,
mistake, correction, delayed retry, source date and remaining uncertainty. A useful readiness
gate is being able to explain every task row, solve an unfamiliar scenario under time
pressure, identify unsafe/unsuitable alternatives, and revisit weak areas after a delay.
Use official sample questions to learn format; never use exam dumps. These are proposed
self-checks, **not an official passing threshold or proof of mastery**.

## Optional no-spend practice and stop conditions

### DEA-C01 award check — reconcile data and replay before tool selection

The [DEA-C01 guide](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html),
re-read 2026-12-13, reports a **720 minimum scaled score**, not 72% correct.
Its four domain weights are shares of scored content, not row-quality thresholds.

Carry a supplied record from ingestion/transformation through storage choice,
operational replay and authorized sharing. Change a duplicate delivery into a
later correction with the same business key: deduplication must not discard
the legitimate update. Reconcile accepted, rejected and quarantined totals,
then explain the recovery checkpoint and who may read each dataset.
An unexplained replay rule remains a targeted study gap; no pipeline execution
or issued certification follows from a correct paper answer.

The paper exercises are sufficient for this document's first pass: invent five records,
three users and two failure events. Trace the expected result manually. If an appropriate
editor/interpreter is already installed, you may inspect your own fictional text/CSV
locally; no install, model download, API call, cloud login, scanning, account creation,
paid subscription, trial activation, booking or deployment is required or authorized.

Do not treat free training, a free trial, credits, a course completion certificate or a
digital skill badge as a free professional certification. Live labs have billing and
cleanup risks, and a budget alert is not a hard spend cap. If hands-on cloud practice is
later explicitly authorized, first define account/project, identity, allowed services,
quota/budget controls, exact resources, teardown verification and data restrictions.
No live lab was executed for these guides.


**Planning range:** 10–18 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[AWS Certified Machine Learning Engineer - Associate](../MachineLearningEngineerAssociate/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
