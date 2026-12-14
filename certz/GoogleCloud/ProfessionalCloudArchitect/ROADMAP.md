# Professional Cloud Architect — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [Professional Cloud Architect exam](https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf). Active credential / published exam route.
Weights below refer to the inspected standard content blueprint, not a guarantee of
the number of questions on any form or beta. Google weights are approximate; rounded
totals need not equal 100%. Provider material can change.


**Version/availability caution:** The current standard PDF explicitly includes Gemini Enterprise Agent Platform, end-to-end ML and prebuilt AI/API configuration. Do not use the older familiar domain weights or omit AI because an old PCA course did. The standard and shorter renewal guides are distinct.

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
    R06["Stage 1 — Designing and planning a cloud solution architecture"]
    R07["Stage 2 — Managing and provisioning a cloud solution infrastructure"]
    R08["Stage 3 — Designing for security and compliance"]
    R09["Stage 4 — Analyzing and optimizing technical and business processes"]
    R10["Stage 5 — Managing implementation"]
    R11["Stage 6 — Ensuring solution and operations excellence"]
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
    click R06 "#stage-1--designing-and-planning-a-cloud-solution-architecture"
    click R07 "#stage-2--managing-and-provisioning-a-cloud-solution-infrastructure"
    click R08 "#stage-3--designing-for-security-and-compliance"
    click R09 "#stage-4--analyzing-and-optimizing-technical-and-business-processes"
    click R10 "#stage-5--managing-implementation"
    click R11 "#stage-6--ensuring-solution-and-operations-excellence"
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
6. [Stage 1 — Designing and planning a cloud solution architecture](#stage-1--designing-and-planning-a-cloud-solution-architecture)
7. [Stage 2 — Managing and provisioning a cloud solution infrastructure](#stage-2--managing-and-provisioning-a-cloud-solution-infrastructure)
8. [Stage 3 — Designing for security and compliance](#stage-3--designing-for-security-and-compliance)
9. [Stage 4 — Analyzing and optimizing technical and business processes](#stage-4--analyzing-and-optimizing-technical-and-business-processes)
10. [Stage 5 — Managing implementation](#stage-5--managing-implementation)
11. [Stage 6 — Ensuring solution and operations excellence](#stage-6--ensuring-solution-and-operations-excellence)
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

Refresh projects/IAM, networking and managed compute before this route. An SLO is a measurable service objective; RTO limits recovery time and RPO limits data loss. A migration cutover changes the authoritative live path. Availability, consistency, cost and operability can conflict; document the priority rather than pretending all maximize together.

Recommended background: No formal prerequisites. Google recommends 3+ years in industry including 1+ years designing/managing Google Cloud solutions. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

Residency concerns every copy and processing path, not only the primary database.
An RTO is measured to useful service, including data, keys, routing and verification.
An RPO compares the last usable recovered record with failure time. **Recovery
answer:** a model prompt containing customer text is a processing/data transfer
even if no permanent 'AI database' is created. Redacted operational metadata and
raw prompts must not be casually treated as the same classification.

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
| 1 | Designing and planning a cloud solution architecture | ~25% | 1.1, 1.2, 1.3, 1.4, 1.5 | Stage 1 decision, exercise and correction |
| 2 | Managing and provisioning a cloud solution infrastructure | ~17.5% | 2.1, 2.2, 2.3, 2.4, 2.5 | Stage 2 decision, exercise and correction |
| 3 | Designing for security and compliance | ~17.5% | 3.1, 3.2 | Stage 3 decision, exercise and correction |
| 4 | Analyzing and optimizing technical and business processes | ~15% | 4.1, 4.2 | Stage 4 decision, exercise and correction |
| 5 | Managing implementation | ~12.5% | 5.1, 5.2 | Stage 5 decision, exercise and correction |
| 6 | Ensuring solution and operations excellence | ~12.5% | 6.1, 6.2, 6.3, 6.4, 6.5, 6.6 | Stage 6 decision, exercise and correction |

## Stage 1 — Designing and planning a cloud solution architecture

**Official scope:** approximately 25%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf).

**Task coverage:** 1.1 Business requirements; 1.2 Technical requirements; 1.3 Resource design; 1.4 Migration plan; 1.5 Future improvements.

### Learn the causal model

Map stakeholders, user journeys, budget and compliance to measurable latency, availability and recovery requirements. Choose network, storage and compute by workload and failure behavior. Inventory dependencies, transfer volume and data cutover constraints for migration. Include a roadmap for improvements with explicit triggers; a design that is optimal for today's scale may be wrong after tenfold growth.

### Produce evidence, then check it

**Try before reading the answer:** Can 'use the cheapest service' resolve a requirement for sub-second recovery?

**Explained answer:** No. First identify feasible recovery mechanisms, then optimize cost within that constraint. Clarify contradictory requirements.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google VPC resource and networking model](https://cloud.google.com/vpc/docs/overview); [SRE service-level objective reasoning](https://sre.google/sre-book/service-level-objectives/). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Managing and provisioning a cloud solution infrastructure

**Official scope:** approximately 17.5%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf).

**Task coverage:** 2.1 Network topologies; 2.2 Storage configuration; 2.3 Compute configuration; 2.4 ML lifecycle platform; 2.5 Prebuilt AI/API solutions.

### Learn the causal model

Design shared/private connectivity, load balancing, DNS and hybrid paths with ownership. Configure data placement, backup, access and lifecycle alongside compute scaling. The current blueprint adds Gemini Enterprise Agent Platform workflows, model/data pipelines and prebuilt solutions/APIs: distinguish using a managed model capability from operating custom training and serving infrastructure. Evaluate quotas, identity, regional support and inference cost as part of provisioning.

### Produce evidence, then check it

**Try before reading the answer:** An AI proof of concept works in one project. What is still needed for a production architecture?

**Explained answer:** Approved data access, supported locations, capacity/quotas, evaluation, deployment/rollback, logging privacy, cost controls and operational ownership.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Cloud Run execution model and constraints](https://cloud.google.com/run/docs/overview/what-is-cloud-run); [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 3 — Designing for security and compliance

**Official scope:** approximately 17.5%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf).

**Task coverage:** 3.1 Security architecture; 3.2 Compliance architecture.

### Learn the causal model

Apply identity federation, least privilege, resource hierarchy, organization policies and network boundaries. Encryption and key control support confidentiality but do not establish legal compliance by themselves. Assess residency, retention, auditability and deletion across data derivatives, models, logs and backups. Service perimeters and private networking solve different threats and need explicit ingress/egress reasoning.

### Produce evidence, then check it

**Try before reading the answer:** Is a private IP equivalent to a complete data-exfiltration control?

**Explained answer:** No. Authorized identities and allowed service paths can still move data. Combine identity, data perimeter and egress controls based on threat modeling.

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

## Stage 4 — Analyzing and optimizing technical and business processes

**Official scope:** approximately 15%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf).

**Task coverage:** 4.1 Technical process improvement; 4.2 Business process improvement.

### Learn the causal model

Review delivery, incident response, testing, capacity planning and automation for measurable bottlenecks. Tie technical investment to user value and total cost, including staff and migration risk. Use change management and stakeholder communication to prevent a technically correct solution failing operationally. Prefer evidence from a controlled improvement over a promise that a rewrite will solve everything.

### Produce evidence, then check it

**Try before reading the answer:** A new platform speeds deployment but doubles incident recovery time. How should the decision be evaluated?

**Explained answer:** Against business priorities and measured reliability/cost, not deployment speed alone. Improve rollback/recovery before claiming overall process improvement.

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

## Stage 5 — Managing implementation

**Official scope:** approximately 12.5%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf).

**Task coverage:** 5.1 Guide delivery teams; 5.2 Programmatic integration.

### Learn the causal model

Give teams clear interfaces, deployment sequencing, acceptance criteria and rollback boundaries. Understand SDK/API authentication, retries, quotas and idempotency so integrations behave under failure. Infrastructure-as-code and reproducible artifacts reduce drift but require review and state ownership. Coordinate schema/data changes with application rollout; an API returning success is not proof that the business transaction completed.

### Produce evidence, then check it

**Try before reading the answer:** When an API times out, is blindly repeating a money-transfer request safe?

**Explained answer:** No. The first call may have succeeded. Use an idempotency mechanism or reconcile operation state before retrying.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Cloud Build execution and configuration](https://cloud.google.com/build/docs/overview); [Cloud Deploy delivery model](https://cloud.google.com/deploy/docs/overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 6 — Ensuring solution and operations excellence

**Official scope:** approximately 12.5%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_cloud_architect_exam_guide_english.pdf).

**Task coverage:** 6.1 Operational framework; 6.2 Observability; 6.3 Release management; 6.4 Support readiness; 6.5 Quality controls; 6.6 Production reliability.

### Learn the causal model

Use the Well-Architected Framework to turn design assumptions into operating checks. Define meaningful service indicators, logs/traces, on-call ownership and support escalation. Assess release strategies, quality gates and failure/load exercises. Chaos or penetration testing needs separate authorization and bounded targets; the local substitute here is a tabletop failure review. Reliability requires surviving dependencies and data validation, not just redundant front ends.

### Produce evidence, then check it

**Try before reading the answer:** A regional recovery drill starts all VMs but cannot decrypt the database. Has it passed?

**Explained answer:** No. Key availability is a recovery dependency. Useful service and correct data are the acceptance boundary.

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

**Requirement:** A logistics company needs a global customer portal and regional control of personal data. It also wants an AI document assistant.

**Annotated reasoning:** Translate business deadlines, latency, residency and recovery targets into separate constraints. Choose compute and data placement by access and failure scope, with federated identity and least privilege. Retrieve only documents the caller may see. Define release gates, observable user journeys and recovery drills. Use a decision record that states why the rejected alternative fails a specific constraint.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Business constraints -> architecture decisions -> resource/data/identity design
                                          -> rollout -> observed user service -> recovery
```

**Original miniature exercise with solution and retry:** A fictional recovery takes 8 minutes to start compute, 12 to restore data and 7 more to restore routing and validate a correct transaction: 27 minutes total. For a 20-minute RTO it fails even though compute started quickly. Retry with a 10-minute RPO and a last usable recovery point 15 minutes before failure: the data objective fails too, independently of startup speed.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** A regulator forbids a required dataset leaving one jurisdiction, including AI processing.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Revisit storage, processing, model availability, logging and backups together. A regional database alone does not prove all downstream data paths stay within the boundary. If the required service/control combination is unavailable, choose another design or defer the feature.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Selected/rejected residency and recovery architecture

Fictional requirements: EU personal data must stay within the organization's
approved EU location set, including processing, AI context, logs and backups.
Primary is `europe-west1`; proposed recovery is `europe-west4`, subject to exact
service/location and contractual approval. RTO=30 minutes, RPO=5 minutes.
No claim is made that every AI service/control combination is available there.

| Data/path | Selected placement/control | Rejected alternative and reason |
|---|---|---|
| Customer records and operational processing | Approved regional database/compute, scoped identities and regional private paths | US-only processing for convenience violates the stated boundary. |
| Object/document sources and replicas | Explicit approved EU location/replication policy | 'Default location' without evidence does not establish residency. |
| AI retrieval and prompt context | Caller-authorized documents; approved regional processing endpoint with required controls | Global/cross-Region routing without evidence of processing location is not accepted. |
| AI invocation logs and application logs | Minimized/redacted fields and controlled EU sink/retention | Raw prompts in an unreviewed global log sink create another sensitive copy. |
| Backups, exports and recovery keys | Approved EU recovery placement and usable key/identity path | EU primary plus US backup still violates the fixture. |
| Analytics/features/caches | Derived sensitive data stays in approved locations; deletion/retention propagated | Calling a copy 'derived' does not remove its data obligations. |

Trace request A: client identity -> EU app -> tenant-filtered EU document -> approved
AI endpoint -> response. Audit stores request ID, authorization decision and model/
source version rather than full sensitive context unless specifically justified.
The app must not silently fail over inference to a location outside the policy.
If the necessary regional feature/control is unavailable, choose a supported
alternative or disable that function; do not invent compliance.

Supplied recovery timeline: failure 10:00, last usable replica 09:57, compute
10:06, database/key access 10:17, routes 10:20, correct transaction 10:24.
**RPO=3 minutes and RTO=24 minutes pass these targets.** An alternative using a
09:40 backup and correct transaction at 10:20 passes RTO but fails RPO (20 minutes).
Cross-Region replication can also copy logical corruption, so retain recoverable
history with tested key access.

**Mixed stages 1–6:** placement, provisioning feasibility, compliance evidence,
business priorities, implementation gates and recovery verification all matter.
**Retry:** rules change to a single approved Region. The selected second Region
is no longer permitted; redesign failure-scope expectations with stakeholders.
Do not claim regional disaster continuity that the legal placement constraint
and supported services cannot deliver. This is an architectural paper trace.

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


**Planning range:** 12–24 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[Professional Cloud Security Engineer](../ProfessionalCloudSecurityEngineer/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
