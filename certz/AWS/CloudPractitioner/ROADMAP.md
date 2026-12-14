# AWS Certified Cloud Practitioner — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [CLF-C02](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html). Active credential / published exam route.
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
    R06["Stage 1 — Cloud Concepts"]
    R07["Stage 2 — Security and Compliance"]
    R08["Stage 3 — Cloud Technology and Services"]
    R09["Stage 4 — Billing, Pricing, and Support"]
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
    click R06 "#stage-1--cloud-concepts"
    click R07 "#stage-2--security-and-compliance"
    click R08 "#stage-3--cloud-technology-and-services"
    click R09 "#stage-4--billing-pricing-and-support"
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
6. [Stage 1 — Cloud Concepts](#stage-1--cloud-concepts)
7. [Stage 2 — Security and Compliance](#stage-2--security-and-compliance)
8. [Stage 3 — Cloud Technology and Services](#stage-3--cloud-technology-and-services)
9. [Stage 4 — Billing, Pricing, and Support](#stage-4--billing-pricing-and-support)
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

Start with the local refresher. A server runs a program for another computer; a service packages a capability behind an interface. No coding is needed for these paper exercises.

Recommended background: No prior IT or cloud experience is required to begin learning; the guide targets up to six months of AWS exposure. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

A byte is a unit of stored data; an object is a named blob with metadata, a block
device exposes numbered disk blocks, and a file system exposes paths and file operations.
Recover the distinction using these supplied operations: `GET cover.jpg` retrieves
an object; changing bytes on a VM's disk uses a block device; two hosts opening
`shared/report.txt` need a file service with the required sharing/locking behavior.
An object store does not become a shared POSIX file system merely because its keys
contain slashes. A relational row describes a record with defined columns and
relationships; a key-value lookup retrieves a record by its key. **Recovery answer:**
the loan query 'which readers have overdue books?' needs a data/query model, not an
image bucket or a disk volume. A managed database is not merely a cheaper disk.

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
| 1 | Cloud Concepts | 24% | 1.1, 1.2, 1.3, 1.4 | Stage 1 decision, exercise and correction |
| 2 | Security and Compliance | 30% | 2.1, 2.2, 2.3, 2.4 | Stage 2 decision, exercise and correction |
| 3 | Cloud Technology and Services | 34% | 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8 | Stage 3 decision, exercise and correction |
| 4 | Billing, Pricing, and Support | 12% | 4.1, 4.2, 4.3 | Stage 4 decision, exercise and correction |

## Stage 1 — Cloud Concepts

**Official scope:** 24%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02-domain1.html).

**Task coverage:** 1.1 Cloud benefits; 1.2 Design principles; 1.3 Migration reasoning; 1.4 Cloud economics.

### Learn the causal model

Elasticity follows demand; scalability is the ability to handle growth. Neither means an application scales automatically. Availability is the fraction of time a service is usable, while fault tolerance is continued operation despite a failure. Compare capital purchases with usage-based operating costs, including migration effort, licenses and data transfer. The Well-Architected pillars turn 'move to cloud' into questions about operations, security, reliability, performance, cost and sustainability.

### Produce evidence, then check it

**Try before reading the answer:** Compare buying a server for a once-a-year festival with consuming compute only while needed. List one non-compute cost and one migration risk.

**Explained answer:** Avoiding idle capacity can help, but network transfer, support, staff effort or licenses remain. Data migration, compatibility and downtime can dominate an initially cheaper compute bill.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [EC2 Auto Scaling behavior](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html); [Disaster-recovery strategy comparison](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Security and Compliance

**Official scope:** 30%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02-domain2.html).

**Task coverage:** 2.1 Responsibility boundary; 2.2 Governance and compliance; 2.3 Access management; 2.4 Security resources.

### Learn the causal model

A managed service transfers some operational work, not ownership of your data. IAM identifies principals and authorizes actions; MFA adds a second authentication factor. Use roles with temporary credentials instead of distributing long-lived keys. CloudTrail records account API activity, CloudWatch observes workload signals, and Artifact provides compliance reports. A report about AWS does not itself certify your application.

### Produce evidence, then check it

**Try before reading the answer:** For a virtual machine, assign responsibility for building security, guest operating-system patches, and application access.

**Explained answer:** AWS handles physical facilities; the customer manages the guest OS and application permissions. With a more managed service the patching boundary moves, but access and data decisions remain.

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

## Stage 3 — Cloud Technology and Services

**Official scope:** 34%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02-domain3.html).

**Task coverage:** 3.1 Deployment interfaces; 3.2 Regions and zones; 3.3 Compute choices; 3.4 Database choices; 3.5 Network choices; 3.6 Storage choices; 3.7 AI and analytics; 3.8 Other service families.

### Learn the causal model

A Region is a geographic area; Availability Zones separate failure locations within it. EC2 offers virtual machines, Lambda executes event-driven functions, and containers package dependencies. S3 stores objects, EBS attaches block storage to compute, and EFS provides shared files. RDS suits relational transactions; DynamoDB supports key-oriented access. Route 53 resolves names, VPC separates networks, and CloudFront caches content. Distinguish Bedrock foundation-model access, SageMaker AI model engineering, and analytics services such as Athena. Integration, migration and management services solve different problems from raw compute.

### Produce evidence, then check it

**Try before reading the answer:** Place an image, a bank transfer record, a shared directory, a DNS name, and a queued job into appropriate service categories.

**Explained answer:** Object storage, a transactional database, shared file storage, DNS and messaging respectively. A service name earns no credit without explaining the access pattern and responsibility boundary.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [VPC components and traffic paths](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html); [S3 object/storage management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html); [AWS analytics service choices](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/analytics.html); [Bedrock foundation-model capabilities](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Billing, Pricing, and Support

**Official scope:** 12%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02-domain4.html).

**Task coverage:** 4.1 Purchase models; 4.2 Cost tools; 4.3 Support and technical guidance.

### Learn the causal model

On-Demand avoids a commitment; Savings Plans exchange a usage commitment for discounts; Spot can be interrupted. Reserved capacity/pricing is not the same as buying physical servers. Budgets warn about spending and are not a universal hard stop. Cost Explorer analyzes spend; the Pricing Calculator estimates assumptions. Compare support needs against the current published support plans rather than memorizing historical plan names or fees.

### Produce evidence, then check it

**Try before reading the answer:** Can a budget alert guarantee that a runaway application cannot charge more?

**Explained answer:** No. Alerts and billing data can lag, and an alert alone does not stop resources. Restrict resource creation and design explicit limits before any authorized deployment.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [EC2 Auto Scaling behavior](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html); [S3 object/storage management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A small library receives unpredictable traffic to its public catalogue. It currently buys enough hardware for its annual festival.

**Annotated reasoning:** Separate the public web application from private patron records. Use elastic compute for requests, object storage for static covers, and a database for loan transactions. The provider operates facilities; the library still controls permissions, data classification and application code. Elasticity reduces idle capacity but an unbounded workload can still increase spending.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Reader -> public catalogue app -> private loan database
                   \-> public cover images
```

**Original miniature exercise with solution and retry:** Suppose normal demand needs one worker, but a festival needs ten for one hour. Buying ten workers' worth of capacity for every hour leaves nine idle normally. Elastic capacity can reduce that idle portion, but storage, transfer and operations still exist. This is a capacity comparison, not a quoted bill. Retry with ten workers needed continuously: the case for a predictable-capacity commitment is stronger, provided the workload and commitment terms fit.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** The library must keep sensitive records on premises for now.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Use a hybrid design: move public content first, retain the constrained records system, and account for connectivity, latency and operational ownership. A requirement forbidding data movement outweighs a generic preference for all-cloud migration.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Supplied library fixture: photo, shared edit, loan

This fictional trace mixes stages 2–4 with stage 1's responsibility/cost reasoning.
Read the input, predict the named operation, then compare the supplied result.

| Time / input | Selected capability | Derived result and reason |
|---|---|---|
| 09:00 upload `cover-7.jpg`, bytes `PHOTO-v1` | S3 object `covers/7` | Whole object stored; a later GET returns `PHOTO-v1` under the fixture's permissions. No shared open-file handle exists. |
| 09:01 replace image with `PHOTO-v2` | Object PUT; enable versioning if old versions are required | New GET returns v2; retaining v1 is a version/lifecycle decision, not an assumed backup. |
| 09:02 VM updates byte blocks in its local database cache | EBS block volume attached to that VM | The guest file system/database interprets blocks; EBS is not a bucket and does not itself coordinate two independent writers. |
| 09:03 two app hosts edit `shared/rota.txt` | EFS shared file service plus application locking/version checks | Both access the same path; app policy serializes edits. Shared storage alone does not resolve conflicting business edits. |
| 09:04 reader R1 borrows book B7 | Relational table `Loans(loan_id, reader_id, book_id, due_date)` | A transaction records loan L9 and enforces the application's borrowing invariant. |

Supplied loan rows are `(L9,R1,B7,2026-12-10)` and `(L10,R2,B8,2026-12-20)`.
On December 12, `due_date < 2026-12-12` returns **L9 only**. A DynamoDB-style
key lookup `loan_id=L9` can retrieve L9 efficiently, but the overdue-by-date query
needs a suitable key/index/data design; it is not automatically equivalent to
arbitrary relational querying.

**Mixed-stage result:** public image reads may use a cache; loan writes require
private authorized transactions; the shared rota has file coordination needs.
The customer owns access, application correctness and retention choices even when
AWS operates the underlying service. Storage bytes, operations, transfer, compute
and database capacity are separate cost drivers; this is not a priced deployment.

**Retry and answer:** two librarians both read rota version 4, then submit edits.
Require 'update only if version=4'; the first advances to 5, the second is rejected
and must merge/retry. Silently overwriting version 5 loses an edit. Moving the file
to S3 would require an appropriate object-level conditional-update design, not
assumed shared-file semantics. No real storage or database operation ran here.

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

### CLF-C02 award check — distinguish a foundation from an implementation

The [CLF-C02 guide](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html),
re-read 2026-12-13, reports a **700 minimum scaled score**, not 70% correct.
Its 50 scored and 15 unidentified unscored questions do not define a raw
percentage target for these fictional exercises.

Reconstruct one business choice across cloud value, shared responsibility,
service category and billing/support. If a customer moves from EC2 to a managed
database, explain which operating-system duties move to AWS and which data/access
duties stay with the customer. A memorized service list is insufficient evidence;
return to the responsibility stage if those duties blur. This foundation exam
does not certify that a reader has deployed or operated the proposed system.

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
[AWS Certified Solutions Architect - Associate](../SolutionsArchitectAssociate/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
