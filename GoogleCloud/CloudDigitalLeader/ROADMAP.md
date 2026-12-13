# Cloud Digital Leader — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [Cloud Digital Leader exam](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf). Active credential / published exam route.
Weights below refer to the inspected standard content blueprint, not a guarantee of
the number of questions on any form or beta. Google weights are approximate; rounded
totals need not equal 100%. Provider material can change.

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
    R06["Stage 1 — Digital Transformation with Google Cloud"]
    R07["Stage 2 — Exploring Data Transformation with Google Cloud"]
    R08["Stage 3 — Innovating with Google Cloud Artificial Intelligence"]
    R09["Stage 4 — Modernize Infrastructure and Applications with Google Cloud"]
    R10["Stage 5 — Trust and Security with Google Cloud"]
    R11["Stage 6 — Scaling with Google Cloud Operations"]
    R12["Worked case — decisions in sequence"]
    R13["Supplied mechanism fixture — cumulative case and explained results"]
    R14["Practice questions with explained answers"]
    R15["Revision, retention and readiness"]
    R16["Optional no-spend practice and stop conditions"]
    R17["Cross-roadmap handoff"]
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
    R15 --> R16
    R16 --> R17
    R17 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#start-here-ten-minute-local-refresher"
    click R02 "#prerequisites-rebuilt-for-this-role"
    click R03 "#prerequisite-recovery--supplied-mechanism-not-assumed-memory"
    click R04 "#how-to-study-a-stage-without-mistaking-reading-for-learning"
    click R05 "#blueprint-to-learning-map"
    click R06 "#stage-1--digital-transformation-with-google-cloud"
    click R07 "#stage-2--exploring-data-transformation-with-google-cloud"
    click R08 "#stage-3--innovating-with-google-cloud-artificial-intelligence"
    click R09 "#stage-4--modernize-infrastructure-and-applications-with-google-cloud"
    click R10 "#stage-5--trust-and-security-with-google-cloud"
    click R11 "#stage-6--scaling-with-google-cloud-operations"
    click R12 "#worked-case--decisions-in-sequence"
    click R13 "#supplied-mechanism-fixture--cumulative-case-and-explained-results"
    click R14 "#practice-questions-with-explained-answers"
    click R15 "#revision-retention-and-readiness"
    click R16 "#optional-no-spend-practice-and-stop-conditions"
    click R17 "#cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [Start here: ten-minute local refresher](#start-here-ten-minute-local-refresher)
2. [Prerequisites rebuilt for this role](#prerequisites-rebuilt-for-this-role)
3. [Prerequisite recovery — supplied mechanism, not assumed memory](#prerequisite-recovery--supplied-mechanism-not-assumed-memory)
4. [How to study a stage without mistaking reading for learning](#how-to-study-a-stage-without-mistaking-reading-for-learning)
5. [Blueprint-to-learning map](#blueprint-to-learning-map)
6. [Stage 1 — Digital Transformation with Google Cloud](#stage-1--digital-transformation-with-google-cloud)
7. [Stage 2 — Exploring Data Transformation with Google Cloud](#stage-2--exploring-data-transformation-with-google-cloud)
8. [Stage 3 — Innovating with Google Cloud Artificial Intelligence](#stage-3--innovating-with-google-cloud-artificial-intelligence)
9. [Stage 4 — Modernize Infrastructure and Applications with Google Cloud](#stage-4--modernize-infrastructure-and-applications-with-google-cloud)
10. [Stage 5 — Trust and Security with Google Cloud](#stage-5--trust-and-security-with-google-cloud)
11. [Stage 6 — Scaling with Google Cloud Operations](#stage-6--scaling-with-google-cloud-operations)
12. [Worked case — decisions in sequence](#worked-case--decisions-in-sequence)
13. [Supplied mechanism fixture — cumulative case and explained results](#supplied-mechanism-fixture--cumulative-case-and-explained-results)
14. [Practice questions with explained answers](#practice-questions-with-explained-answers)
15. [Revision, retention and readiness](#revision-retention-and-readiness)
16. [Optional no-spend practice and stop conditions](#optional-no-spend-practice-and-stop-conditions)
17. [Cross-roadmap handoff](#cross-roadmap-handoff)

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

A business outcome is the change you want, such as faster order completion. A technical output, such as ten servers, is not that outcome. Data is recorded information; analytics summarizes it; ML learns patterns from examples.

Recommended background: No formal prerequisites. Google recommends experience collaborating with technical professionals. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

Recover operations versus analytics with two questions: 'May customer C buy the
last apple now?' is a concurrent transactional decision; 'How many apples sold last
month?' is a historical analytical query. Freshness is how recent the answer must
be. **Recovery answer:** exporting a nightly sales table into a warehouse is useful
for trend analysis but cannot alone reserve the last item in the live till system.
Managed service means less infrastructure work, not no data/process responsibility.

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
| 1 | Digital Transformation with Google Cloud | ~18% | 1.1, 1.2 | Stage 1 decision, exercise and correction |
| 2 | Exploring Data Transformation with Google Cloud | ~18% | 2.1, 2.2, 2.3 | Stage 2 decision, exercise and correction |
| 3 | Innovating with Google Cloud Artificial Intelligence | ~18% | 3.1, 3.2 | Stage 3 decision, exercise and correction |
| 4 | Modernize Infrastructure and Applications with Google Cloud | ~18% | 4.1, 4.2, 4.3 | Stage 4 decision, exercise and correction |
| 5 | Trust and Security with Google Cloud | ~18% | 5.1, 5.2 | Stage 5 decision, exercise and correction |
| 6 | Scaling with Google Cloud Operations | ~10% | 6.1, 6.2 | Stage 6 decision, exercise and correction |

## Stage 1 — Digital Transformation with Google Cloud

**Official scope:** approximately 18%; [primary domain/task detail](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf).

**Task coverage:** 1.1 Business transformation; 1.2 Cloud foundations.

### Learn the causal model

Digital transformation changes how an organization creates value, not just where servers run. Distinguish public, private, hybrid and multicloud approaches. IaaS gives infrastructure control, PaaS removes more runtime work, and SaaS delivers an application. Shared responsibility changes with service type. Geography, latency, scalability and operating versus capital spending constrain a business case. Agentic AI adds action-taking workflows, so business accountability matters as much as automation.

### Produce evidence, then check it

**Try before reading the answer:** A team migrates unchanged servers but leaves a five-day manual approval queue. Has customer lead time necessarily improved?

**Explained answer:** No. Infrastructure migration may help capacity but leaves the business bottleneck intact.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Cloud Run execution model and constraints](https://cloud.google.com/run/docs/overview/what-is-cloud-run); [Google VPC resource and networking model](https://cloud.google.com/vpc/docs/overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Exploring Data Transformation with Google Cloud

**Official scope:** approximately 18%; [primary domain/task detail](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf).

**Task coverage:** 2.1 Data value; 2.2 Data management choices; 2.3 Analytics and business intelligence.

### Learn the causal model

Structured data has explicit fields; unstructured content includes text and images. A database serves operational access; a warehouse supports analytical queries; a lake holds varied source data. Compare Cloud SQL, Spanner, Bigtable, Cloud Storage and BigQuery by workload rather than popularity. Looker presents governed business metrics, while stream processing handles continuously arriving events. Data quality, ownership and accessibility determine whether information creates value.

### Produce evidence, then check it

**Try before reading the answer:** Would a daily sales dashboard alone support fraud prevention before a transaction completes?

**Explained answer:** No. Its freshness is too low. A real-time decision path requires timely ingestion, analysis and operational integration.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [BigQuery data and analytics capabilities](https://cloud.google.com/bigquery/docs/introduction); [Dataflow batch/stream processing model](https://cloud.google.com/dataflow/docs/overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 3 — Innovating with Google Cloud Artificial Intelligence

**Official scope:** approximately 18%; [primary domain/task detail](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf).

**Task coverage:** 3.1 AI/ML fundamentals; 3.2 Google AI options.

### Learn the causal model

A predictive model estimates an outcome; a generative model produces new content. Supervised learning uses known labels, while unsupervised learning looks for structure. Choose prebuilt APIs, low-code options or custom engineering by data, control and skills. Foundation models can reduce initial modeling work but still need evaluation, privacy controls and oversight. A business should compare a simple baseline before buying an AI solution.

### Produce evidence, then check it

**Try before reading the answer:** Can a fluent product-description generator be treated as an authoritative stock database?

**Explained answer:** No. Generated language is not a verified inventory record; ground outputs in authorized current data.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform); [RAG Engine ingestion, retrieval and generation](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Modernize Infrastructure and Applications with Google Cloud

**Official scope:** approximately 18%; [primary domain/task detail](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf).

**Task coverage:** 4.1 Migration choices; 4.2 Infrastructure value; 4.3 API value.

### Learn the causal model

Rehosting moves an existing application; modernization changes its architecture or delivery. Compute Engine, containers/GKE and Cloud Run offer different control and management tradeoffs. APIs expose a capability through a defined interface so systems can integrate without sharing all internals. Modernization may improve release speed but introduces migration, compatibility and skills costs. Retain constrained components when that is the sound business choice.

### Produce evidence, then check it

**Try before reading the answer:** Is Kubernetes mandatory for a small stateless web application?

**Explained answer:** No. A more managed platform can reduce operational burden; the workload's requirements determine whether cluster-level control is justified.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Cloud Run execution model and constraints](https://cloud.google.com/run/docs/overview/what-is-cloud-run). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 5 — Trust and Security with Google Cloud

**Official scope:** approximately 18%; [primary domain/task detail](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf).

**Task coverage:** 5.1 Security foundations; 5.2 Layered cloud protection.

### Learn the causal model

Authentication, authorization, encryption and auditing solve different problems. Defense in depth uses independent layers so a failed control is not the only barrier. Google protects its infrastructure; customers still configure access, classify data and manage application risk. Compliance support and data residency features must be checked against specific obligations. Trust requires transparency, least privilege and evidence, not merely a provider logo.

### Produce evidence, then check it

**Try before reading the answer:** If data is encrypted, can every employee receive read access?

**Explained answer:** No. Encryption does not prevent an authorized reader from seeing it. Least privilege remains necessary.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google IAM roles, principals and policy](https://cloud.google.com/iam/docs/overview); [Security Command Center coverage and capabilities](https://cloud.google.com/security-command-center/docs/security-command-center-overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 6 — Scaling with Google Cloud Operations

**Official scope:** approximately 10%; [primary domain/task detail](https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf).

**Task coverage:** 6.1 Financial governance; 6.2 Reliability and operations.

### Learn the causal model

Budgets and billing reports provide visibility, not guaranteed spend caps. Define ownership, quotas and resource lifecycle controls. Reliability starts from a user-facing service objective, then uses redundancy, monitoring and recovery. Availability is not durability; a service can be reachable while data is corrupt. Operational improvement includes sustainability and matching resources to real demand.

### Produce evidence, then check it

**Try before reading the answer:** Does a green infrastructure dashboard prove that checkout works?

**Explained answer:** No. Monitor successful user transactions and data correctness alongside resource health.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [SRE service-level objective reasoning](https://sre.google/sre-book/service-level-objectives/). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A regional grocer wants to reduce food waste and claims that buying cloud servers will automatically achieve this.

**Annotated reasoning:** Define waste reduction and stock availability as outcomes, identify trusted inventory and sales data, then compare analytics, deterministic replenishment rules and predictive models. Cloud elasticity helps variable demand; managed services reduce some operations. Staff training, privacy, integration and unit costs remain business responsibilities.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Business outcome -> trusted data -> suitable cloud/AI capability -> measured result
                       people + process + security + operations
```

**Original miniature exercise with solution and retry:** A fictional store discards 100 units a week. After a pilot it discards 80, but unmet orders rise from 5 to 30. Waste fell 20%, yet the business result may be worse. Retry with a joint objective for waste, stock availability and margin. A technical output such as 'model deployed' cannot settle that tradeoff.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** The stores have unreliable connectivity and cannot stop taking payments.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Preserve a local transaction path and synchronize safely when connectivity returns. A cloud-first strategy does not justify making an essential store operation depend on an unavailable link.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Grocery records and completed option matrix

Original fixture: at 09:00 stock for apple is 1. Till A and till B each request
quantity 1 at 09:00:01. Historical rows are `(Dec10,apple,10 sold)` and
`Dec11,apple,14 sold)`. The nightly warehouse copy was last updated at midnight.

| Work / freshness | Selected candidate and reason | Rejected substitute | Customer responsibility / cost driver |
|---|---|---|---|
| Reserve one apple now, transactional invariant | Cloud SQL with an appropriate transactional conditional decrement for this modest regional fixture | A stale BigQuery export as the live reservation authority | Application transaction/isolation, IAM, backup/HA choices; instance, storage, I/O and network costs |
| Last two days' sales by product, hours acceptable | BigQuery analytics over governed historical sales | One object per sale with no query/curation plan | Correct grain/query filters, data access; bytes scanned or capacity model, storage |
| Receive near-real-time till events | Pub/Sub transport plus Dataflow transform where justified | Claiming transport alone produces a correct report | Event schema, duplicates/late data and pipeline operation; message volume, processing and transfer |
| Store receipt photos | Cloud Storage objects with retention/access policy | Relational database as the default image-file server | Classification, retention and permissions; stored bytes, operations, retrieval/transfer |
| Present governed management metrics | Looker with an agreed sales definition | Arbitrary spreadsheets each defining 'sale' differently | Metric ownership and authorized sharing; current product licensing requires separate verification |

Conditional stock operation says 'decrement only if stock≥1' within an appropriate
transaction. **Derived result:** one till succeeds, the other sees out-of-stock;
stock ends at **0**, not -1. Historical analytics total is **24**; the two queries
have different mechanisms and freshness requirements.

**Mixed stages:** business target is fewer spoiled units *without* more lost sales;
data ownership and access remain customer duties; managed compute can host the API;
monitor successful reservations and reconcile event delivery. A forecast may later
assist purchasing, but cannot override authoritative stock transaction rules.

**Retry and answer:** stores lose WAN for 30 minutes. Preserve an explicitly designed
local sale/reservation authority or bounded offline allocation and reconcile later.
Do not promise a cloud-only check will work offline. Exact live database/isolation,
offline concurrency and billing need separate design/authorization; this is a
paper option analysis, not a built grocery application.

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


**Planning range:** 4–8 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[Associate Cloud Engineer](../AssociateCloudEngineer/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
