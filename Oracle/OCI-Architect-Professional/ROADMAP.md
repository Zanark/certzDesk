# Teaching route — Oracle Cloud Infrastructure Architect Professional

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Advanced cloud architecture across failure domains, hybrid boundaries and operational constraints. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["Verified blueprint-domain route"]
    R04["1. Availability and disaster recovery (15%)"]
    R05["2. Cloud-native architecture (20%)"]
    R06["3. Layered security and tenancy governance (25%)"]
    R07["4. Enterprise database design and operation (20%)"]
    R08["5. Observable operations (20%)"]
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
    click R03 "#verified-blueprint-domain-route"
    click R04 "#1-availability-and-disaster-recovery-15"
    click R05 "#2-cloud-native-architecture-20"
    click R06 "#3-layered-security-and-tenancy-governance-25"
    click R07 "#4-enterprise-database-design-and-operation-20"
    click R08 "#5-observable-operations-20"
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
3. [Verified blueprint-domain route](#verified-blueprint-domain-route)
4. [1. Availability and disaster recovery (15%)](#1-availability-and-disaster-recovery-15)
5. [2. Cloud-native architecture (20%)](#2-cloud-native-architecture-20)
6. [3. Layered security and tenancy governance (25%)](#3-layered-security-and-tenancy-governance-25)
7. [4. Enterprise database design and operation (20%)](#4-enterprise-database-design-and-operation-20)
8. [5. Observable operations (20%)](#5-observable-operations-20)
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

A cloud is rented computing capacity plus managed services, not somebody else's automatic security policy. A **tenancy** is the account boundary; a **compartment** organizes resources and policies inside it. **Authentication** establishes who is calling; **authorization** decides whether that identity may act. A **region** is a geographic deployment area; an availability domain is a failure-isolation location within a region. Do not assume every region has the same number of domains or services.

A **VCN** is a private virtual network. Its subnets divide addresses, a route chooses the next hop, and a security rule permits or rejects traffic. An IPv4 address has four numbers from 0 to 255. In `10.0.0.0/24`, the prefix fixes 24 of 32 bits, leaving 256 addresses before provider reservations; it is not a public internet address. A route is not permission, and permission is not a route. A virtual machine runs an operating system; a container packages a process and dependencies; an object store holds named blobs rather than a mounted disk.

For AI, a **feature** is an input measurement and a **label** is the answer used in training. Inference applies a trained model. A token is a model's text unit, not necessarily a word. An embedding is a numeric representation used for similarity; retrieval-augmented generation (RAG) retrieves evidence before generating an answer. Neither similarity nor fluent writing proves truth.

**First action, without an account:** draw browser → application → data store. Mark identity, allowed network path, data owner, recovery copy and likely billable resource on each arrow. Explain the difference between losing one machine and losing a region before continuing.

**Working glossary:** IAM means identity and access management; a policy authorizes operations on resources. NSG means network security group, a set of virtual network interface traffic rules; a security list applies at the subnet level. DRG means dynamic routing gateway, a virtual router used for eligible connectivity scenarios. OKE is Oracle Kubernetes Engine, the managed Kubernetes service. Kubernetes orchestrates containers; Functions runs suitable event-driven functions. RPO is the maximum acceptable age of recovered data; RTO is the recovery-time target. High availability addresses selected routine failures; disaster recovery handles a defined larger outage. A VPN encrypts network traffic over a tunnel; FastConnect provides dedicated connectivity options, but neither proves application authorization. Infrastructure as code stores resource configuration as reviewable declarations. An HTTP API receives requests and returns status/data; a timeout means the caller does not know the final outcome, not proof nothing happened. OCIR is the OCI Container Registry for container images. FSDR means Full Stack Disaster Recovery, which coordinates supported recovery plans across application components. A bastion mediates administrative access; a WAF filters selected web application traffic; KMS manages cryptographic keys. ZPR is Zero Trust Packet Routing, an additional identity-based network policy layer, not a substitute for application authorization. A metric query selects/aggregates measurements; an alarm evaluates a condition and a notification routes the result. A Connector Hub routes supported service data/events; an audit log records supported administrative activity. ADS is the Accelerated Data Science SDK; Conda manages isolated dependency environments. AutoML automates parts of model selection/training, not the business acceptance decision.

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


## Verified blueprint-domain route

The public current exam's Review exam topics panel was expanded and read without an account. Five domains and all 16 published objective bullets are paraphrased into the stages below. Earlier generic hybrid/migration background is no longer presented as the current blueprint.

## 1. Availability and disaster recovery (15%)

**Objective map:** Both objectives: enterprise scalability/resilience/high availability; Full Stack Disaster Recovery for automated cross-region failover/recovery.

Define which component failures the service must tolerate, then separate worker replacement from regional data recovery. FSDR coordinates supported recovery steps but cannot invent an up-to-date recovery copy. Order identity/network/data/application dependencies, define acceptable loss and recovery time, and validate committed business records after failover. A failback plan must reconcile new writes, not simply reverse the traffic arrow.

**Do and check:** A dependency-ordered FSDR plan with prerequisites, validation, failback boundary and a region-loss retry. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: high-availability architecture and Full Stack Disaster Recovery — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Cloud-native architecture (20%)

**Objective map:** All three objectives: microservices/container/DevOps with OKE, Container Instances and OCI DevOps; OCIR/OKE image management/orchestration; Functions and Resource Manager IaC.

A microservice boundary owns a coherent capability and contract; splitting everything into services adds network and release coordination. Build a container image, version it in a registry and deploy that immutable version through a reviewed pipeline. OKE manages Kubernetes orchestration, while Container Instances and Functions fit different runtime/operations needs. Resource Manager declares infrastructure, not the business data restore itself.

**Do and check:** An image-to-release flow and a service/runtime/IaC choice with rollback to a known image. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: OKE, Container Instances, OCIR, DevOps, Functions and Resource Manager — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Layered security and tenancy governance (25%)

**Objective map:** All four objectives: layered enterprise security; Bastion/ZPR/Network Firewall; WAF/Certificates/KMS; Organizations Management governance.

Authenticate administrative access through a controlled path and narrow resource permissions. Network Firewall inspects eligible network traffic, WAF addresses selected application threats, Certificates supports TLS identity, and KMS governs encryption keys: none replaces the others. ZPR adds identity-based network policy. Organizations Management supports multi-tenancy governance; define central versus workload ownership and a logged emergency-access process.

**Do and check:** A threat/control matrix and a blocked request traced through identity, network, application and key boundaries. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Bastion, ZPR, Network Firewall, WAF, Certificates, Vault/KMS and Organizations — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Enterprise database design and operation (20%)

**Objective map:** All four objectives: Base Database/Autonomous AI Database availability; Autonomous Recovery Service; Globally Distributed Autonomous Database; OCI Cache.

Choose managed database responsibilities from consistency, availability and operational needs. A backup/recovery service must meet retention and restore requirements; a distributed database additionally needs a deliberate data-placement/consistency design. Cache can reduce repeated reads but creates invalidation/staleness decisions. A cache hit is not permission to serve another user's data, and cache availability does not replace the authoritative database.

**Do and check:** A state/backup/replication/cache map with a stale-cache and database-loss counterexample. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Base Database, Autonomous AI Database, Autonomous Recovery Service, globally distributed database and OCI Cache — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 5. Observable operations (20%)

**Objective map:** All three objectives: Monitoring/Alarms/Notifications/metric queries; service/custom/query/audit logging; Connector Hubs and OCI Search.

Map a business symptom to a metric, alarm condition, notification owner and diagnostic evidence. Logs describe events and audit records track supported administrative actions; metrics summarize measurements. Connector Hubs routes supported data/events, while resource search finds eligible inventory. Preserve correlation IDs without logging sensitive payloads, and verify an alert is actionable rather than just repeatedly noisy.

**Do and check:** A symptom-to-alarm-to-owner runbook and a correlated failure trace including an audited configuration change. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Monitoring, Alarms, Notifications, Logging, Audit, Connector Hub and Search — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional distributor migrates an order system with a 10-minute maximum data-loss tolerance. Designate the old database as the only writer during initial replication. Validate counts and order totals against a checkpoint, pause or drain writes for the defined cutover window, finish synchronization, then switch the application's writer. A failed validation stops cutover.

After switching, rollback is no longer simply changing a URL: new writes may exist only at the destination. Record how they will be reconciled or prohibit rollback past a named checkpoint. Network connectivity and identical row counts do not prove transaction-level equivalence.

## Changed-condition retry

The primary connectivity circuit fails midway through the migration. Separate the ability to keep serving existing traffic from the ability to complete synchronization. Resume from a checkpoint after verifying sequence/duplication; do not rerun an unbounded load into a live target.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Why is a second circuit not automatically independent? [Answer](#a1)
<a id="q2"></a>
**Q2.** When does rollback become a data problem? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does a green database endpoint meet recovery objectives? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** It can share a physical path, provider edge or power dependency. The design must identify and reduce common-mode failures. [Question](#q1)
<a id="a2"></a>
**A2.** As soon as the new system accepts writes not present in the old authority. A traffic switch alone would discard or hide those writes. [Question](#q2)
<a id="a3"></a>
**A3.** Only if the application can reach it, correct data is present and the measured recovery meets the loss/time requirements. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — coordinate recovery and evidence

<a id="cq1"></a>
**C1.** An OKE service fails over, but its database endpoint and secret still name the old region. The load balancer reports healthy pods. Why is this not successful application recovery, and what must the recovery plan validate? [Answer](#ca1)

<a id="cq2"></a>
**C2.** A database replica remains available but reproduces an accidental deletion. An alarm detects query failures; the team adds a network firewall rule. Separate the protection, recovery and diagnosis mechanisms that actually address this incident. [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** pod readiness alone does not establish correct dependent state or connectivity. Coordinate database recovery, secret/endpoint configuration, identity/network policy and application traffic switching; validate a business read/write and the agreed RPO/RTO. FSDR coordinates supported steps but does not infer a correct dependency plan. Reread stages 1–4. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** a replica can replicate logical corruption. Use a supported historical recovery copy/window and validate restored records. Query/log/audit evidence should establish deletion and impact; an unrelated firewall change does not recreate data. Preserve least privilege and investigate the deletion identity. Reread stages 1, 3–5. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [OCI-Enterprise-AI-Professional](../OCI-Enterprise-AI-Professional/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
