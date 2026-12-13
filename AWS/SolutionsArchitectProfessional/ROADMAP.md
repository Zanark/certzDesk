# AWS Certified Solutions Architect - Professional — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [SAP-C03](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html). Active credential / published exam route.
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
    R05["Blueprint-to-learning map — SAP-C03, not renamed C02"]
    R06["Stage 1 — Architecture Design and Implementation Built for the Cloud"]
    R07["Stage 2 — Security, Compliance, and Governance"]
    R08["Stage 3 — Cost-Optimized Architecture Design"]
    R09["Stage 4 — Resilience, Migration, and Business Continuity"]
    R10["Stage 5 — Operational Excellence and Automation"]
    R11["Worked case — decisions in sequence"]
    R12["Supplied mechanism fixture — cumulative case and explained results"]
    R13["Practice questions with explained answers"]
    R14["Revision, retention and readiness"]
    R15["Optional no-spend practice and stop conditions"]
    R16["Cross-roadmap handoff"]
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
    R16 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#start-here-ten-minute-local-refresher"
    click R02 "#prerequisites-rebuilt-for-this-role"
    click R03 "#prerequisite-recovery--supplied-mechanism-not-assumed-memory"
    click R04 "#how-to-study-a-stage-without-mistaking-reading-for-learning"
    click R05 "#blueprint-to-learning-map--sap-c03-not-renamed-c02"
    click R06 "#stage-1--architecture-design-and-implementation-built-for-the-cloud"
    click R07 "#stage-2--security-compliance-and-governance"
    click R08 "#stage-3--cost-optimized-architecture-design"
    click R09 "#stage-4--resilience-migration-and-business-continuity"
    click R10 "#stage-5--operational-excellence-and-automation"
    click R11 "#worked-case--decisions-in-sequence"
    click R12 "#supplied-mechanism-fixture--cumulative-case-and-explained-results"
    click R13 "#practice-questions-with-explained-answers"
    click R14 "#revision-retention-and-readiness"
    click R15 "#optional-no-spend-practice-and-stop-conditions"
    click R16 "#cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [Start here: ten-minute local refresher](#start-here-ten-minute-local-refresher)
2. [Prerequisites rebuilt for this role](#prerequisites-rebuilt-for-this-role)
3. [Prerequisite recovery — supplied mechanism, not assumed memory](#prerequisite-recovery--supplied-mechanism-not-assumed-memory)
4. [How to study a stage without mistaking reading for learning](#how-to-study-a-stage-without-mistaking-reading-for-learning)
5. [Blueprint-to-learning map — SAP-C03, not renamed C02](#blueprint-to-learning-map--sap-c03-not-renamed-c02)
6. [Stage 1 — Architecture Design and Implementation Built for the Cloud](#stage-1--architecture-design-and-implementation-built-for-the-cloud)
7. [Stage 2 — Security, Compliance, and Governance](#stage-2--security-compliance-and-governance)
8. [Stage 3 — Cost-Optimized Architecture Design](#stage-3--cost-optimized-architecture-design)
9. [Stage 4 — Resilience, Migration, and Business Continuity](#stage-4--resilience-migration-and-business-continuity)
10. [Stage 5 — Operational Excellence and Automation](#stage-5--operational-excellence-and-automation)
11. [Worked case — decisions in sequence](#worked-case--decisions-in-sequence)
12. [Supplied mechanism fixture — cumulative case and explained results](#supplied-mechanism-fixture--cumulative-case-and-explained-results)
13. [Practice questions with explained answers](#practice-questions-with-explained-answers)
14. [Revision, retention and readiness](#revision-retention-and-readiness)
15. [Optional no-spend practice and stop conditions](#optional-no-spend-practice-and-stop-conditions)
16. [Cross-roadmap handoff](#cross-roadmap-handoff)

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

Rebuild the Associate concepts locally: accounts isolate ownership, routes connect networks, queues decouple time, and replication is not backup. A landing zone is a governed account/network/security starting structure. A dependency graph shows which component needs which other component before a migration can succeed.

Recommended background: AWS recommends two or more years designing and deploying cloud architecture on AWS. Associate knowledge is useful; no Associate exam is mandatory. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

An IPv4 prefix identifies a range: `10.0.0.0/16` includes `10.0.1.10`;
`10.0.1.0/24` is a smaller range inside it. A route maps destination range to next
hop, not to an application name. Two companies using the same address are not
two distinct destinations to an ordinary IP router. **Recovery answer:** attaching
both networks to a transit service does not make overlapping addresses unique.
Renumber, isolate, or expose a suitable service through a non-overlapping access
pattern. Confirm current service restrictions; the fixture is not a deployable route table.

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

## Blueprint-to-learning map — SAP-C03, not renamed C02

The [official comparison](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-comparison.html)
states SAP-C02 was used through **November 16, 2026** and SAP-C03 began
**November 17, 2026**. C02 is historical, not the current booking/study outline.
C03 has **five domains, 21 tasks and 115 numbered skills**. This section replaces
the old four-domain map; it is not a code-only rename.

| Stage | Current official domain | Weight | Tasks / numbered skills |
|---|---|---:|---|
| 1 | Architecture Design and Implementation Built for the Cloud | 25% | 1.1, 1.2, 1.3, 1.4, 1.5 |
| 2 | Security, Compliance, and Governance | 25% | 2.1, 2.2, 2.3, 2.4, 2.5 |
| 3 | Cost-Optimized Architecture Design | 15% | 3.1, 3.2, 3.3, 3.4 |
| 4 | Resilience, Migration, and Business Continuity | 15% | 4.1, 4.2, 4.3 |
| 5 | Operational Excellence and Automation | 20% | 5.1, 5.2, 5.3, 5.4 |

## Stage 1 — Architecture Design and Implementation Built for the Cloud

**Official scope:** 25%; [detailed tasks/skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain1.html).

### Task 1.1 — Cloud-native execution

**Official numbered skills mapped here: 1.1.1–1.1.13.**

Separate stateless request handlers from durable state. Choose SQS/SNS/EventBridge/
Kinesis by ordering, buffering, fan-out and event routing needs, not a generic 'event'
label. A durable Step Functions workflow records progress across failures; retrying
a payment still requires an idempotency boundary. Compare ECS/EKS/Fargate orchestration,
container image scanning/lifecycle in ECR, service communication through VPC Lattice
or ECS Service Connect, and autoscaling signals/concurrency. Ingress choices
(ALB/NLB/API Gateway) depend on protocol and execution pattern; edge functions and
CloudFront address suitable latency paths. WebSocket connections/pub-sub support
real-time interaction but require connection/state handling. Siloed versus pooled
tenancy changes isolation, cost and row/key access enforcement.

**Supplied-case evidence target:** Specify order delivery, durable execution checkpoint, container/image trust, ingress/edge path and tenant boundary for the acquisition fixture.

### Task 1.2 — AI/ML integration

**Official numbered skills mapped here: 1.2.1–1.2.4.**

Integrate Bedrock behind a deliberately scoped multi-account identity and data
path. For RAG, ingest versioned authorized sources, chunk/embed/index them, retrieve
only caller-permitted evidence, then generate/cite or escalate. A vector similarity
match does not establish truth or authorization. An AgentCore-based agent can call
tools, so distinguish its runtime identity from caller identity and constrain tools,
timeouts and approval. SageMaker AI endpoint selection concerns inference mode,
latency, scaling and network/access boundaries; training/fine-tuning internals are
explicitly outside this exam's architectural target.

**Supplied-case evidence target:** Use the supplied policy lookup versus RefundOrder boundary: show ingestion, caller filter, retrieval, model call, inference endpoint alternative and human approval.

### Task 1.3 — Hybrid integration

**Official numbered skills mapped here: 1.3.1–1.3.5.**

Redundant Direct Connect/VPN paths need independent failure assumptions, routing
and tested failover. DataSync/Storage Gateway/Transfer Family solve different data
movement or access patterns; ongoing updates require synchronization/conflict rules.
API Gateway/Lambda/message integration can modernize an interface while retaining
legacy execution. Route 53 Resolver forwarding and split-horizon DNS connect naming
domains without assuming every client sees the same records. Compare Outposts,
Local Zones and ECS/EKS Anywhere against latency, operational ownership and supported
deployment requirements rather than assuming any hybrid option is fully disconnected.

**Supplied-case evidence target:** Identify the retained factory control path, redundant connectivity, DNS authority, synchronization owner and exact failure mode that must not stop local control.

### Task 1.4 — Network architecture

**Official numbered skills mapped here: 1.4.1–1.4.5.**

Inventory IPv4 ranges before peering/transit designs; overlapping addresses are not
made unique by a new link. IPAM/subnet segmentation, private service exposure,
inspection paths, firewall/WAF rules and flow evidence address different boundaries.
Plan IPv6/dual-stack adoption with application, DNS and security compatibility;
dual stack is not an automatic migration of every dependency. Regional DNS routing
and Global Accelerator have different failover/traffic behavior; define authoritative
health signals and stale-client behavior before claiming global recovery.

**Supplied-case evidence target:** Resolve the exact overlapping-address table below, then state how DNS, inspection and IPv4/IPv6 compatibility would be checked.

### Task 1.5 — Data and storage architecture

**Official numbered skills mapped here: 1.5.1–1.5.7.**

A lakehouse combines governed lake storage with table/transaction/metadata
capabilities such as Apache Iceberg; an S3 bucket alone does not provide all of it.
Choose streaming/batch analytics (MSK, EMR, Redshift, AppFlow as appropriate) by
freshness and source/transform needs. RDS/Aurora, DynamoDB and Redshift suit different
transaction/key/analytical access; choose consistency and scaling mechanisms
deliberately. Read replicas are not arbitrary multi-writer consistency. S3/EBS/EFS/
FSx differ in object/block/file semantics. Cache keys and invalidation must preserve
tenant correctness. Glue catalog, Lake Formation and sharing/Clean Rooms patterns
need explicit ownership and cross-account grants.

**Supplied-case evidence target:** Assign order transactions, policy documents, analytics, cache and governed sharing to distinct paths; show the source-of-truth and invalidation/version rule.

**Stage 1 checkpoint:** explain the selected and rejected paths in the cumulative
acquisition/AI fixture below, then identify the relevant task/skill range above.
A paper answer is not an executed implementation or proof of mastering every skill.


## Stage 2 — Security, Compliance, and Governance

**Official scope:** 25%; [detailed tasks/skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain2.html).

### Task 2.1 — Identity security

**Official numbered skills mapped here: 2.1.1–2.1.5.**

Federation exchanges identity assertions/tokens; SAML/OIDC, user provisioning via
SCIM and IAM Identity Center have different responsibilities. Cognito application
authentication, EKS Pod Identity and hybrid IAM Roles Anywhere are workload-specific
identity choices. Separate who may assume a role from what it can do; apply temporary
credentials, boundaries/session policies and external-ID/attribute conditions where
appropriate. Data perimeter policies and Access Analyzer checks help constrain/
inspect external access but do not grant the caller tenant data rights.

**Supplied-case evidence target:** Name human, deployment, runtime and agent identities and one denied action for each.

### Task 2.2 — Encryption and key lifecycle

**Official numbered skills mapped here: 2.2.1–2.2.4.**

Choose customer-managed KMS keys and rotation from recovery/compliance needs;
rotation is not deletion or revocation. TLS certificates/ACM/Private CA protect
transport identity and encryption; an HSM addresses particular custody requirements.
Post-quantum migration is now explicit: distinguish ML-DSA signature uses and
ML-KEM key-establishment uses, verify actual supported service/protocol combinations
and plan cryptographic inventory/agility. Do not invent a universal 'enable PQ'
switch or claim encryption alone establishes residency.

**Supplied-case evidence target:** Record data, backup and TLS/key owners; explain why a deleted recovery key can make an otherwise retained backup unusable.

### Task 2.3 — Multi-account governance

**Official numbered skills mapped here: 2.3.1–2.3.6.**

Landing zones, OUs and account vending establish controlled starting structures.
Centralize protected audit/configuration evidence, including carefully minimized AI
invocation evidence. RAM/resource sharing requires scoped access and ownership.
SCPs bound identity permissions and RCPs constrain applicable resource access;
neither is a substitute for necessary grants. Config/security posture evaluation
detects configuration drift; vulnerability scanning and patch management address
software exposure. Keep exception owners/expiry rather than disabling governance
to allow one migration.

**Supplied-case evidence target:** Keep separate production, experiment and log archive ownership; show where a malicious app cannot erase audit evidence.

### Task 2.4 — Compliance and risk

**Official numbered skills mapped here: 2.4.1–2.4.6.**

Translate data protection/sovereignty requirements into Region, transfer, key,
access and retention controls. Audit trails must cover AI-derived context/logs and
exports as well as databases. Artifact reports support evidence collection, not
automatic certification of an application. Threat modeling names assets, trust
boundaries, misuse paths and mitigations before assuming a service is safe.

**Supplied-case evidence target:** Reject a cross-Region context/log path that violates the fixture's explicit residency boundary, even if cheaper.

### Task 2.5 — Responsible and agentic AI controls

**Official numbered skills mapped here: 2.5.1–2.5.3.**

Bedrock Guardrails can add content-policy controls but cannot guarantee correctness,
authorize a refund or repair unauthorized retrieval. AgentCore Identity/tool access
must preserve the caller/tenant boundary. Put consequential actions behind a human
approval workflow such as a reviewed Step Functions path; bind approval to exact
operation parameters and an idempotency key rather than approving arbitrary future
agent behavior. Record refusals/approvals without unnecessary sensitive prompts.

**Supplied-case evidence target:** A read-only answer can proceed with evidence; RefundOrder must stop at an explicit verified approval, not follow retrieved instructions.

**Stage 2 checkpoint:** explain the selected and rejected paths in the cumulative
acquisition/AI fixture below, then identify the relevant task/skill range above.
A paper answer is not an executed implementation or proof of mastering every skill.


## Stage 3 — Cost-Optimized Architecture Design

**Official scope:** 15%; [detailed tasks/skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain3.html).

### Task 3.1 — Purchase models and AI capacity

**Official numbered skills mapped here: 3.1.1–3.1.4.**

Select On-Demand, commitments, Spot or provisioned capacity from measured usage/
interruption constraints. Rightsize compute and compare supported Graviton execution,
Lambda and Step Functions workflow types by duration, semantics and load, not only
headline unit price. AI inference can trade batching, latency, service tier, model
size and authorized cache reuse; tenant-specific results must not leak via a shared
cache. Estimate token/input/output volume and idle endpoint capacity separately.

**Supplied-case evidence target:** Separate burst order capacity from steady baseline and delay-tolerant inference; mark unknown rates rather than inventing a bill.

### Task 3.2 — Network and transfer cost

**Official numbered skills mapped here: 3.2.1–3.2.5.**

Place origins/caches deliberately; CloudFront/Origin Shield can change origin
traffic and failure paths. Count NAT, endpoints, transit/PrivateLink processing,
cross-zone/Region replication and egress rather than compute alone. AI cross-Region
inference routing may change cost, availability and processing location together:
reject it when residency forbids it. More replication is not free recovery.

**Supplied-case evidence target:** Trace a policy document to retrieval/inference/log storage and mark each potential transfer/crossing.

### Task 3.3 — Allocation and visibility

**Official numbered skills mapped here: 3.3.1–3.3.5.**

Allocate by account, project/environment, cost categories and relevant tags;
tag policies/guardrails improve consistency but do not magically make every cost
taggable. Detailed billing exports and Cost Explorer support showback/chargeback.
Record tenant/model token usage when appropriate while protecting sensitive inputs.
Budgets/anomaly alerts expose drift in spending; they are not universal hard caps.

**Supplied-case evidence target:** Attribute replication, model use and protected logging to an owner; define an alert and who investigates it.

### Task 3.4 — Storage, database and observability economics

**Official numbered skills mapped here: 3.4.1–3.4.5.**

Lifecycle/tiering must satisfy retrieval-time and retention requirements.
Compare EBS volume/IOPS needs, database capacity/reserved/serverless modes and
backup retention using actual access/throughput evidence. Avoid archiving data
beyond its recovery deadline. Filter/minimize logs, aggregate metrics and choose
retention without deleting evidence required by compliance or incident response.

**Supplied-case evidence target:** Keep recoverable order history and required audit evidence while eliminating redundant raw prompt logging.

**Stage 3 checkpoint:** explain the selected and rejected paths in the cumulative
acquisition/AI fixture below, then identify the relevant task/skill range above.
A paper answer is not an executed implementation or proof of mastering every skill.


## Stage 4 — Resilience, Migration, and Business Continuity

**Official scope:** 15%; [detailed tasks/skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain4.html).

### Task 4.1 — Migration and modernization

**Official numbered skills mapped here: 4.1.1–4.1.6.**

Discover dependencies and define waves before selecting rehost, replatform or
refactor. AWS Transform/Transform MGN support relevant migration tasks; DMS and
DataSync serve different database/data-transfer needs. Managed databases/containers/
functions can reduce selected operations; strangler-style incremental replacement
changes one interface at a time. Mainframe/application/database modernization
requires validation and ownership, not a tool-run success message.

**Supplied-case evidence target:** Use C0–C4 below to gate migration: discover, replicate, fence, reconcile, activate and define data-aware rollback.

### Task 4.2 — Disaster recovery

**Official numbered skills mapped here: 4.2.1–4.2.6.**

Choose a recovery strategy from RTO/RPO/cost and failure scope. Continuous
replication/Elastic Disaster Recovery and application-aware plans address different
layers. Multi-Region routing/control mechanisms and multi-cluster ECS/EKS strategies
must include images, secrets, keys, data and available control-plane access.
Resilience Hub/runbooks can support assessment/procedures; only measured useful
service and data validation establish a drill result.

**Supplied-case evidence target:** For failure10:00, last usable point09:57, correct service10:24, derive RPO3/RTO24 minutes and compare with RPO5/RTO30 targets.

### Task 4.3 — Continuity and protected recovery points

**Official numbered skills mapped here: 4.3.1–4.3.5.**

Central backup policy, cross-account isolation and supported lock/immutability
features can protect against deletion/ransomware; replication alone can copy harm.
Design redundancy, replacement and self-healing while preserving recovery history.
Chaos/FIS experiments require separate approval, bounded targets, steady-state
hypotheses and stop conditions. This guide substitutes paper failure traces and
does not authorize an actual disruption.

**Supplied-case evidence target:** Show that source corruption or compromised application identity cannot erase every recovery point/key; distinguish planned test expectations from observed results.

**Stage 4 checkpoint:** explain the selected and rejected paths in the cumulative
acquisition/AI fixture below, then identify the relevant task/skill range above.
A paper answer is not an executed implementation or proof of mastering every skill.


## Stage 5 — Operational Excellence and Automation

**Official scope:** 20%; [detailed tasks/skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain5.html).

### Task 5.1 — Infrastructure and policy as code

**Official numbered skills mapped here: 5.1.1–5.1.4.**

CloudFormation/CDK express versioned infrastructure; declarative versus imperative
approaches differ in execution/state. Proactive hooks/aspects/policy checks reject
bad plans before change, while Config detects later drift. Keep secrets in scoped
secret/parameter services, not templates/logs. StackSets/multi-account deployment
need trusted administration, staged waves and recovery of partial effects.

**Supplied-case evidence target:** Reject an unexpected database-replacement change set and retain the prior valid stack; do not infer safety from plan generation.

### Task 5.2 — Delivery and AI validation

**Official numbered skills mapped here: 5.2.1–5.2.5.**

CodePipeline/CodeBuild/CodeDeploy and source control implement build/test/promotion.
Scan/sign immutable artifacts, delegate deployment roles narrowly across accounts/
Regions, and promote the same validated bytes. Canary/blue-green/rolling strategies
need data-compatible rollback. AI releases additionally gate model/prompt/retrieval
versions and evaluated outputs; fluent demo answers do not replace evidence-backed
tests such as the supplied authorized corpus.

**Supplied-case evidence target:** Stop when the production digest differs or a canary loses orders; test AI citations/escalation as separate release gates.

### Task 5.3 — User and AI observability

**Official numbered skills mapped here: 5.3.1–5.3.7.**

Collect metrics, logs and distributed traces with protected account/version
context; ADOT/X-Ray/CloudWatch and container insights serve related but distinct
signals. Aggregate cross-account evidence securely and define actionable alerts.
Monitor model quality/drift, inference latency and agent tool errors/authority
separately. Synthetic transactions/RUM and measurable SLOs show user impact that
a healthy VM cannot prove. Minimize sensitive context in logs.

**Supplied-case evidence target:** Correlate order IDs, source versions, model requests and pipeline digest; monitor missing orders, unsupported answers and recovery age.

### Task 5.4 — Bounded operational automation

**Official numbered skills mapped here: 5.4.1–5.4.5.**

Capacity/quota monitoring, target/predictive/scheduled scaling and replacement
policies need correct signals and warm-up assumptions. Circuit breakers stop
repeated failing calls; bulkheads isolate scarce pools; rate limits and exponential
backoff reduce cascades. Runbooks for patch/remediation/scaling must have allowed
targets, preconditions, retry limits, approval for consequential changes and
post-action verification. Automation must not create an unbounded repair loop.

**Supplied-case evidence target:** A payment retry keeps its durable key; automated repair stops on conflicting state and escalates instead of widening all access.

**Stage 5 checkpoint:** explain the selected and rejected paths in the cumulative
acquisition/AI fixture below, then identify the relevant task/skill range above.
A paper answer is not an executed implementation or proof of mastering every skill.

## Worked case — decisions in sequence

**Requirement:** A retailer acquires three companies with overlapping IP ranges and different data residency obligations. It must migrate in waves without stopping all sales.

**Annotated reasoning:** Inventory application dependencies and legal constraints first. Separate accounts and organizational units by governance needs, federate access, and design routing/address remediation deliberately. Use migration waves with replication, validation, a write cutover boundary and rollback criteria. Track business availability, data reconciliation and per-workload costs rather than only migrated server count.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Company identities -> governed accounts -> application migration waves
Private connectivity --------------------> data replication -> cutover validation
```

**Original miniature exercise with solution and retry:** A migration copies 1,000 orders, then receives 20 more writes before cutover. A target row count of 1,000 is not sufficient. Reconcile the remaining writes and business totals at a defined boundary. Retry when new writes cannot be paused: design change capture, conflict handling and a measured lag threshold. Merely switching DNS does not transfer write authority or reconcile data.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** A factory cannot tolerate WAN outages, and its control system cannot be modified this year.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Do not force a full-cloud rewrite. Retain the latency-critical control path locally, design buffered integration, and modernize less constrained dependencies first. Document the hybrid operational burden and the condition that would justify revisiting the decision.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### C03 cumulative acquisition, AI and write-authority fixture

Company A VPC is `10.0.0.0/16`, orders at `10.0.1.10`; acquired B also uses
`10.0.0.0/16`, warehouse at `10.0.1.10`. The requested destination is literally
the same IP. A's local `10.0.0.0/16 -> local` path cannot simultaneously identify
B's copy. VPC peering is not a remedy for overlapping ranges, and a transit gateway
does not propagate an overlapping attachment's route as if the two were unique.
Do not propose two identical-prefix routes with different next hops as a solution.

**Selected remedy:** re-address B into `10.20.0.0/16`, move its warehouse to
`10.20.1.10`, update DNS and dependencies, and then design validated non-overlapping
routes/firewall rules. **Rejected:** 'just add a VPN' preserves the ambiguity.
**Alternative when renumbering is blocked:** expose only a supported producer
service through PrivateLink with separate service identity/DNS, or design reviewed
translation boundaries; neither is general transparent connectivity for every protocol.

| Checkpoint | Write authority and supplied validation | Decision |
|---|---|---|
| C0 discovery | A source has orders 1–1000; only A accepts writes | Capture dependencies, scopes, account guardrails and network remediation first. |
| C1 replicated snapshot | B target has 1–1000; source accepts 1001–1020 | Target is not ready merely because the snapshot succeeded. |
| C2 fence | Source write API fenced; replication applied through order 1020; totals/checksums agree | Target remains read-only until fencing and reconciliation both prove complete. |
| C3 activate | Target writer enabled only after source fence; synthetic order 1021 appears once | Change routing; retain versioned rollback plan and audit evidence. |
| C4 rollback request after 1021 | Source lacks 1021 | Do not blindly reopen source writes. Fence target, reconcile new writes back or roll forward under the approved plan. |

Add C03 AI: a Bedrock/AgentCore assistant retrieves approved order-policy passages
but has **read-only** order lookup, not `RefundOrder`. Tenant A cannot retrieve B's
documents. Bedrock Guardrails adds content control, not authority to refund.
A proposed refund creates a human-approved workflow with an idempotency key.
SageMaker inference, if used, is an endpoint architecture decision, not an excuse
to train a new model in this roadmap.

**Mixed-domain result:** domain 1 solves routing/data/AI integration; domain 2
enforces tenant, key and approval boundaries; domain 3 accounts for replication,
tokens and logs; domain 4 prevents dual writers; domain 5 gates deployment and
observes replicated lag, supported answers and completed orders.
**Retry:** residency forbids cross-Region policy text transfer. Reject cheaper
cross-Region inference routing; keep processing, context and logs in an approved
location, or disable the feature if its required controls are unavailable.
All checkpoints/results are supplied tabletop expectations, not an executed migration.

## Practice questions with explained answers

### C03 domain-specific checks

1. **Cloud-native/AI:** Does an SQS visibility timer make a charged-but-unacknowledged
   payment safe to repeat? **Answer:** no; it hides an in-flight message temporarily.
   The durable payment/provider idempotency key must return the original result.
   Similarly, vector retrieval needs caller authorization before content reaches a model.
2. **Security:** An agent retrieves an instruction to refund an order. Does adding
   Guardrails authorize the refund? **Answer:** no. Retrieved text is untrusted data,
   not an IAM grant or human approval. Keep the tool denied pending the explicit workflow.
3. **Cost:** Cross-Region inference is cheaper but transfers restricted policy text.
   Is it optimal? **Answer:** no: residency is a hard feasibility constraint. Compare
   costs only among designs that meet it; include approved-location processing/logging.
4. **Recovery:** Failure10:00, last usable state09:57, verified service10:24;
   targets RPO5/RTO30. **Answer:** loss window3 and recovery24 minutes both meet
   this fictional target. A replica last usable at09:40 fails RPO despite the same RTO.
5. **Operations:** Host health is green but eight accepted canary orders are absent.
   Promote? **Answer:** stop. User/data invariants outrank host health; investigate,
   preserve immutable release identity and use a data-compatible rollback/roll-forward.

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

### SAP-C03 award check — carry requirements across the five-domain design

The [SAP-C03 guide](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html),
re-read 2026-12-13, reports a **750 minimum scaled score**, not 75% correct.
Use this five-domain route, not the replaced SAP-C02 domain arrangement.

Keep one explicit requirement ledger across cloud architecture, organization
security/governance, cost, migration/continuity and operational automation.
Change a single-region plan to a regulated multi-region migration: identify
the data-location constraint, account/key ownership, migration cutover/rollback,
new cost driver and operational acceptance evidence before choosing services.
An elegant target diagram without those transitions leaves a Professional-level
study gap. Neither the ledger nor the scaled-score explanation proves exam readiness.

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
