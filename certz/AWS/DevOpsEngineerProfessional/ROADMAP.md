# AWS Certified DevOps Engineer - Professional — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [DOP-C02](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02.html). Active credential / published exam route.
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
    R06["Stage 1 — SDLC Automation"]
    R07["Stage 2 — Configuration Management and IaC"]
    R08["Stage 3 — Resilient Cloud Solutions"]
    R09["Stage 4 — Monitoring and Logging"]
    R10["Stage 5 — Incident and Event Response"]
    R11["Stage 6 — Security and Compliance"]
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
    click R06 "#stage-1--sdlc-automation"
    click R07 "#stage-2--configuration-management-and-iac"
    click R08 "#stage-3--resilient-cloud-solutions"
    click R09 "#stage-4--monitoring-and-logging"
    click R10 "#stage-5--incident-and-event-response"
    click R11 "#stage-6--security-and-compliance"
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
6. [Stage 1 — SDLC Automation](#stage-1--sdlc-automation)
7. [Stage 2 — Configuration Management and IaC](#stage-2--configuration-management-and-iac)
8. [Stage 3 — Resilient Cloud Solutions](#stage-3--resilient-cloud-solutions)
9. [Stage 4 — Monitoring and Logging](#stage-4--monitoring-and-logging)
10. [Stage 5 — Incident and Event Response](#stage-5--incident-and-event-response)
11. [Stage 6 — Security and Compliance](#stage-6--security-and-compliance)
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

Git records versioned changes. CI tests integrated changes; continuous delivery prepares a releasable artifact; deployment changes a running environment. IaC describes infrastructure as versioned inputs. An artifact is a built, immutable release unit. Rollback must address data/schema compatibility, not only a prior executable.

Recommended background: AWS recommends two or more years provisioning, operating and managing AWS environments plus software-development and automation experience. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

A pipeline is a sequence of checks and controlled promotions, not necessarily
SageMaker Pipelines. A content digest identifies artifact bytes; a mutable tag does
not. A deployment role belongs to the release control path and is not the application's
runtime role. **Recovery check:** rolling back code r8 cannot restore compatibility
if r9 dropped a column r8 still requires. Preserve an explicit schema compatibility
window and use a data-aware recovery plan.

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
| 1 | SDLC Automation | 22% | 1.1, 1.2, 1.3, 1.4 | Stage 1 decision, exercise and correction |
| 2 | Configuration Management and IaC | 17% | 2.1, 2.2, 2.3 | Stage 2 decision, exercise and correction |
| 3 | Resilient Cloud Solutions | 15% | 3.1, 3.2, 3.3 | Stage 3 decision, exercise and correction |
| 4 | Monitoring and Logging | 15% | 4.1, 4.2, 4.3 | Stage 4 decision, exercise and correction |
| 5 | Incident and Event Response | 14% | 5.1, 5.2, 5.3 | Stage 5 decision, exercise and correction |
| 6 | Security and Compliance | 17% | 6.1, 6.2, 6.3 | Stage 6 decision, exercise and correction |

## Stage 1 — SDLC Automation

**Official scope:** 22%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02-domain1.html).

**Task coverage:** 1.1 Delivery pipelines; 1.2 Automated testing; 1.3 Artifact lifecycle; 1.4 Deployment patterns.

### Learn the causal model

Separate build, tests, security checks, approval and deployment identities. Immutable artifacts prevent environment-specific rebuild drift. Unit, integration and deployment tests catch different failures. Canary, linear and blue/green releases trade speed, resource duplication and rollback behavior. CodePipeline, CodeBuild and deployment tooling are mechanisms; choose gates from workload risk rather than blindly copying a sample.

### Produce evidence, then check it

**Try before reading the answer:** Why is rebuilding the same commit separately in production weaker than promoting a tested artifact?

**Explained answer:** Dependencies, build environment or generated inputs may differ. The exact deployed bytes should be the validated release unit.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [CodePipeline concepts and delivery stages](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Configuration Management and IaC

**Official scope:** 17%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02-domain2.html).

**Task coverage:** 2.1 Reusable infrastructure; 2.2 Account automation; 2.3 Large-scale automation.

### Learn the causal model

CloudFormation/CDK and configuration automation turn infrastructure intent into reviewed changes. Manage state, drift, secrets and failure recovery. Multi-account/Region rollout needs delegated roles, staged waves and bounded blast radius. Reusable components need versioning and compatibility; a change to a shared module should not silently alter every production account at once.

### Produce evidence, then check it

**Try before reading the answer:** A common template update affects fifty accounts. Why deploy to one representative wave first?

**Explained answer:** It limits blast radius and validates permissions, service limits and environment assumptions before broader propagation.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Organizations governance and account management](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 3 — Resilient Cloud Solutions

**Official scope:** 15%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02-domain3.html).

**Task coverage:** 3.1 High availability; 3.2 Scalability; 3.3 Automated recovery.

### Learn the causal model

Implement capacity across failure zones, health-based routing and suitable scaling signals. Recovery procedures must satisfy RTO/RPO and be executable with surviving dependencies. Backups, replication and automated failover address different failures. Test reduced capacity and unavailable dependencies; an automation that depends on the failed Region may not recover it.

### Produce evidence, then check it

**Try before reading the answer:** A cross-Region failover script stores its only credentials in the failed Region. What dependency was missed?

**Explained answer:** The recovery control plane must remain accessible and authorized during the planned failure scope.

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

## Stage 4 — Monitoring and Logging

**Official scope:** 15%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02-domain4.html).

**Task coverage:** 4.1 Telemetry collection; 4.2 Analysis and detection; 4.3 Event automation.

### Learn the causal model

Centralize logs/metrics with retention and access boundaries; preserve account and deployment identity. Correlate traces and user-facing indicators with releases. Define actionable alarm thresholds and missing-data behavior. Event-driven automation must handle duplicate delivery and loops; automated remediation should emit its own evidence and verify the resulting state.

### Produce evidence, then check it

**Try before reading the answer:** A remediation event triggers another identical event indefinitely. What design controls prevent a loop?

**Explained answer:** State/precondition checks, idempotency, deduplication, bounded retries and a circuit breaker or explicit stop condition.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [CloudWatch monitoring capabilities](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 5 — Incident and Event Response

**Official scope:** 14%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02-domain5.html).

**Task coverage:** 5.1 Event processing; 5.2 Event-driven configuration; 5.3 Failure troubleshooting.

### Learn the causal model

EventBridge/SNS/SQS and automation services offer routing, notification and buffering with different delivery semantics. Classify incidents, preserve evidence and choose an approved runbook. Diagnose by timeline and dependencies, not only by the last deployment. Separate containment from repair and verify end-to-end recovery. Post-incident changes need owners and tests rather than blame.

### Produce evidence, then check it

**Try before reading the answer:** An event is delivered twice. Can a handler assume each delivery is a unique business operation?

**Explained answer:** No. Deduplicate or design idempotent effects using stable operation identity and durable completion state.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [CloudWatch monitoring capabilities](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 6 — Security and Compliance

**Official scope:** 17%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02-domain6.html).

**Task coverage:** 6.1 Identity at scale; 6.2 Automated protection; 6.3 Security auditability.

### Learn the causal model

Use federation, temporary deployment roles and least privilege across accounts. Protect the software supply chain with trusted source, reviewed dependencies, artifact integrity and secret handling. Policy checks can block unsafe infrastructure before release; runtime checks find drift afterwards. Log approvals and actions without leaking credentials, and test that an ordinary build job cannot grant itself production privileges.

### Produce evidence, then check it

**Try before reading the answer:** Should a build worker possess permanent administrator keys for all production accounts?

**Explained answer:** No. Separate build from deployment, use scoped temporary roles and restrict assumption/trust to the approved promotion path.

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

**Requirement:** A team releases an order service every day across several AWS accounts. A bad migration can break both current and previous application versions.

**Annotated reasoning:** Build once, test and sign the artifact, then promote that exact version through environments using narrowly scoped roles. Use backward-compatible expand/migrate/contract schema changes so a canary can coexist with the old version. Gate deployment on health and business signals, define rollback/roll-forward thresholds, and preserve a verifiable release trail.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Commit -> test/build -> immutable artifact -> staged promotion -> canary -> broad release
                          scoped identities + provenance + recovery gates
```

**Original miniature exercise with solution and retry:** A release writes a new required database column and immediately removes the old one. Rolling back only the application binary can fail because the old binary still expects the removed column. Retry with expand/migrate/contract: add compatible structure first, migrate and verify, switch consumers, and remove old structure only after the rollback window. Data rollback can require reconciliation, not merely redeploying an artifact.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** The canary has excellent HTTP success rates but silently omits orders from downstream processing.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Gate on end-to-end business invariants and queue/data freshness as well as HTTP health. Stop promotion, reconcile affected orders idempotently and fix the compatibility/data path. A green endpoint cannot prove correct business behavior.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Annotated delivery configuration and decision trace

This is **pseudoconfiguration**, not valid CodePipeline JSON and not an execution command.
Read it alongside [CodePipeline concepts](https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html);
SageMaker Pipelines is not the general delivery-system tutorial.

```yaml
source: commit-42                 # fixed source revision
build:
  output: order-api@sha256:<digest-D>  # placeholder: exact immutable bytes, not a tag
  checks: [unit, integration, dependency-scan, signature, schema-compatibility]
promote:
  staging: digest-D               # promote same bytes; do not rebuild
  production_role: scoped-release-role
  runtime_role: order-app-role    # separate authority
  canary_percent: 5
  minimum_observation_minutes: 10
  gates:
    http_error_rate_max: 0.01
    missing_order_count_max: 0
    p95_latency_ms_max: 300
  on_failure: stop-and-reconcile-before-rollback
```

The values are author-chosen exercise thresholds, not AWS defaults. A real digest
must be a verified hash, not the placeholder above.

Supplied artifact ledger: build has D; staging receipt has D; a proposed production
tag resolves to E. **Stop:** the approved bytes differ. After pinning D, run the
paper gate: 1,000 canary requests, 2 HTTP errors (0.2%), p95=220ms, but accepted
orders=998 and durable downstream orders=990. Missing-order count is **8**, so
**stop promotion** despite passing HTTP/latency checks.

Schema fixture: current r7 reads `amount`; proposed r8 writes `amount_cents`.
Safe sequence: add nullable cents column; deploy a compatible dual-read/write
bridge with deterministic conversion; backfill/reconcile; switch consumers; only
after the rollback window remove the old column. Validate e.g. amount=12.50 becomes
1250 cents, not 12 cents. For this fixture no production data is changed.

**Mixed stages 1–6:** artifact integrity, approved IaC, capacity/recovery, business
telemetry, incident handling and least-privilege separation all gate the same release.
**Explained rollback:** stop routing new work to the canary, retain compatible schema,
identify the eight missing operation IDs and replay/reconcile idempotently; restore
previous code only if its data contract remains valid. Do not run 'down' migrations
that delete live data merely because code rollback is requested.
**Retry:** downstream count becomes 998 but the signature check fails. Still stop:
business correctness is not a substitute for artifact integrity. No pipeline ran.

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

### DOP-C02 award check — connect delivery gates to recovery and audit evidence

The [DOP-C02 guide](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02.html),
re-read 2026-12-13, reports a **750 minimum scaled score**, not 75% correct.
It identifies 65 scored and 10 unidentified unscored questions; these are not
the SAA question counts or a raw percentage target.

Trace a revision through automated tests, IaC desired state, resilient deployment,
monitoring, incident/event response and least-privilege release authorization.
Change a successful deployment into a rising error-rate signal: a green build
does not authorize continued rollout. State the stop/rollback gate, data/schema
compatibility constraint and evidence that would justify resuming.
This is a proposed cross-stage check, not an executed release or mastery claim.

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
[AWS Certified Security - Specialty](../SecuritySpecialty/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
