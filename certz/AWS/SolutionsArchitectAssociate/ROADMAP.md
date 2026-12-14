# AWS Certified Solutions Architect - Associate — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [SAA-C03](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html). Active credential / published exam route.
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
    R06["Stage 1 — Design Secure Architectures"]
    R07["Stage 2 — Design Resilient Architectures"]
    R08["Stage 3 — Design High-Performing Architectures"]
    R09["Stage 4 — Design Cost-Optimized Architectures"]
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
    click R06 "#stage-1--design-secure-architectures"
    click R07 "#stage-2--design-resilient-architectures"
    click R08 "#stage-3--design-high-performing-architectures"
    click R09 "#stage-4--design-cost-optimized-architectures"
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
6. [Stage 1 — Design Secure Architectures](#stage-1--design-secure-architectures)
7. [Stage 2 — Design Resilient Architectures](#stage-2--design-resilient-architectures)
8. [Stage 3 — Design High-Performing Architectures](#stage-3--design-high-performing-architectures)
9. [Stage 4 — Design Cost-Optimized Architectures](#stage-4--design-cost-optimized-architectures)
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

First learn the Cloud Practitioner concepts, but the exam is not a mandatory prerequisite. A subnet is an IP-address range; a route chooses where packets go; a security group controls permitted traffic. A /24 IPv4 prefix fixes 24 of 32 bits, leaving 256 addresses before provider reservations. More prefix bits mean a smaller range.

Recommended background: AWS recommends about one year of hands-on experience designing cloud solutions; this is recommended experience, not a required lower-level certification. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

A queue's visibility timeout temporarily hides a received message; it does not
delete it or guarantee exactly-once business effects. A receipt handle identifies
one delivery. Acknowledging/deleting finishes that delivery; a crash before deletion
can cause redelivery. A durable idempotency record survives worker restarts.
**Recovery answer:** a local Python set is not sufficient if a new worker replaces
the old one. Use a durable operation key plus an atomic effect protocol or a
payment provider honoring the same idempotency key; a marker written separately
after a non-idempotent external charge still leaves a crash gap.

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
| 1 | Design Secure Architectures | 30% | 1.1, 1.2, 1.3 | Stage 1 decision, exercise and correction |
| 2 | Design Resilient Architectures | 26% | 2.1, 2.2 | Stage 2 decision, exercise and correction |
| 3 | Design High-Performing Architectures | 24% | 3.1, 3.2, 3.3, 3.4, 3.5 | Stage 3 decision, exercise and correction |
| 4 | Design Cost-Optimized Architectures | 20% | 4.1, 4.2, 4.3, 4.4 | Stage 4 decision, exercise and correction |

## Stage 1 — Design Secure Architectures

**Official scope:** 30%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03-domain1.html).

**Task coverage:** 1.1 Resource access; 1.2 Workload boundaries; 1.3 Data controls.

### Learn the causal model

Start with who needs which action on which resource. Federation and roles reduce static credentials; separate accounts reduce blast radius. Place private services behind controlled network paths and choose endpoints when private access is needed. WAF handles application-layer filtering while security groups govern network access. Apply TLS in transit, encryption at rest, key policies and secret rotation; a public route is not permission to read an object.

### Produce evidence, then check it

**Try before reading the answer:** A private workload can reach S3 but receives AccessDenied. Should you widen its subnet?

**Explained answer:** No. Connectivity already exists. Inspect IAM, bucket policy, encryption-key access and explicit denies; routing and authorization are distinct.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [IAM identity and permission boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html); [VPC components and traffic paths](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Design Resilient Architectures

**Official scope:** 26%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03-domain2.html).

**Task coverage:** 2.1 Decoupling and scaling; 2.2 Availability and fault tolerance.

### Learn the causal model

Queues buffer bursts but require retry limits and dead-letter handling. Stateless workers can scale horizontally because durable state is elsewhere. Multi-zone placement reduces a zone failure's impact; backups address deletion and corruption but must be restored to prove usefulness. Decide RTO and RPO before choosing backup/restore, pilot light, warm standby or active-active. More replicas can replicate an error faster as well as a valid write.

### Produce evidence, then check it

**Try before reading the answer:** A queue retries a failed payment indefinitely. What additional design is needed?

**Explained answer:** Idempotent payment handling, bounded retries with backoff, visibility-timeout reasoning and a dead-letter workflow. Additional workers alone can amplify duplicate effects.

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

## Stage 3 — Design High-Performing Architectures

**Official scope:** 24%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03-domain3.html).

**Task coverage:** 3.1 Storage throughput; 3.2 Elastic compute; 3.3 Database performance; 3.4 Network performance; 3.5 Ingestion and transformation.

### Learn the causal model

Storage selection follows access pattern: object, block and file are not interchangeable. Compute selection follows execution duration, startup time, memory and accelerators. Read replicas help suitable reads, not write contention; cache invalidation must preserve correctness. CloudFront helps cacheable edge content while network acceleration and private connectivity solve different problems. Batch, streams and ETL differ in freshness, ordering and processing needs.

### Produce evidence, then check it

**Try before reading the answer:** CPU is low but database response time rises during writes. Is adding web servers the first fix?

**Explained answer:** No. Identify the bottleneck using latency, locks, I/O and query behavior. More front-end capacity can increase pressure on the constrained database.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [S3 object/storage management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html); [EC2 Auto Scaling behavior](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html); [AWS analytics service choices](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/analytics.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Design Cost-Optimized Architectures

**Official scope:** 20%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03-domain4.html).

**Task coverage:** 4.1 Storage economics; 4.2 Compute economics; 4.3 Database economics; 4.4 Network economics.

### Learn the causal model

Right-size before committing to discounted usage. S3 lifecycle transitions trade retrieval time and access charges against storage cost. Spot is suitable only when interruption is tolerable; Savings Plans require a predictable baseline. Query access patterns determine whether provisioned or on-demand database capacity fits. Include NAT processing, cross-zone/Region traffic, egress and idle load balancers in estimates rather than counting only instance-hours.

### Produce evidence, then check it

**Try before reading the answer:** An archive is rarely read but must be restored in seconds. Is the deepest archive tier automatically best?

**Explained answer:** No. Retrieval latency can violate the requirement even if storage is cheapest. Compare the total lifecycle bill and retrieval service characteristics.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [S3 object/storage management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html); [VPC components and traffic paths](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A ticket site must survive one Availability Zone failing and accept orders during a tenfold sale spike.

**Annotated reasoning:** Put stateless web capacity behind a load balancer across zones. Queue asynchronous work so arrival rate is decoupled from processing rate. Store orders transactionally and use idempotency keys so retrying the same purchase does not charge twice. Choose a database availability configuration and test failover. Cache static assets, not an unverified claim that an order succeeded.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Buyer -> load balancer -> stateless app in multiple zones -> order database
                                      \-> queue -> idempotent worker
```

**Original miniature exercise with solution and retry:** Assume the recovery requirement is RTO 30 minutes and RPO 5 minutes. An isolated restore completes in 20 minutes but recovers data only through 12 minutes before failure. The time-to-service target passes, but the data-loss target fails by seven minutes. Retry with continuous replication preserving a two-minute-old point: RPO may now pass, but measure actual recovery and consistency before claiming RTO also passes.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** The entire Region must be unavailable for an hour, with at most five minutes of lost data.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** A multi-zone design alone cannot meet this. Add an explicitly evaluated cross-Region recovery design, data replication with a measured recovery point, routing and an exercised failover procedure. Five-minute RPO is a data-loss objective, not automatically a five-minute RTO.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Timed queue and payment fixture

Hypothetical standard SQS queue: visibility timeout 30 seconds; poison messages
have redrive `maxReceiveCount=3`. Queue semantics allow duplicate delivery, so the
business design must work even outside the convenient times below. Backoff and
redrive timing are not exact scheduling promises.

| Time | Input/action | Durable state and expected result |
|---|---|---|
| t=0 | Worker A receives M1, purchase key `order-7` | M1 invisible for its visibility period; no money charged yet. |
| t=5 | A calls payment service with idempotency key `order-7` | Provider atomically stores key/result and charges once: receipt P77. |
| t=6 | A crashes before writing local status/deleting M1 | Provider's durable key survives; queue does not know the business effect completed. |
| t≈31 | Worker B receives M1 again | B uses the same key; payment service returns P77 without a second charge. |
| t=33 | B persists `order-7=paid,P77`, then deletes using its receipt handle | Order is complete; subsequent duplicate delivery still sees the durable paid result. |

If processing may take 45 seconds, extend visibility before expiry or use a
larger justified timeout; an extension is not a replacement for idempotency.
If payment times out, reconcile using the same operation key: timeout does not
prove the payment failed.

Poison message M2 has malformed currency. Its receive attempts at t=0, t≈30 and
t≈90 fail validation. A consumer's retry policy delays successive attempts by
changing visibility to 30 then 60 seconds; another receive after the configured
receive limit causes redrive to a DLQ under the queue policy. **Expected business
effect: zero charges**, one quarantined operation to investigate, not endless retries.
Do not treat these illustrative times as guaranteed DLQ arrival latency.

**Mixed stages:** stage 1 restricts the worker to its queue/payment identity;
stage 2 handles duplicate/failure effects; stage 3 sizes consumers without
overloading payments; stage 4 recognizes repeated work and idle capacity as costs.
Add a durable outbox/reconciliation process if order-state and external payment
cannot share a transaction.

**Retry and answer:** the provider does not support idempotency and cannot query
by operation key. Blindly retrying a timed-out charge is unsafe. Change the payment
integration/protocol, or stop and reconcile manually; a queue or database flag alone
cannot manufacture atomicity across that boundary. No payment or SQS call ran.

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

### SAA-C03 award check — design evidence is not a score

The [SAA-C03 guide](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html),
re-read 2026-12-13, reports a **720 minimum scaled score**, not 72% correct.
Its four weights apply to scored content; the 50 scored and 15 unidentified
unscored questions do not turn the paper exercises into an exam simulation.

Before treating this route as a booking plan, explain the same architecture
through all four lenses: least-privilege access, zone-failure behavior,
the actual performance bottleneck and the dominant cost driver. Change the
requirement from zone failure to accidental deletion: replication alone no
longer answers the recovery requirement. Repair that stage, not the whole route.
The exam is compensatory overall; that does not make an unexplained domain a
safe study omission. Eligibility, current exam availability and actual issuance
remain separate from this proposed evidence check.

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


**Planning range:** 10–16 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[AWS Certified Solutions Architect - Professional](../SolutionsArchitectProfessional/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
