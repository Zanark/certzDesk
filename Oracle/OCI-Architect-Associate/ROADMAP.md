# Teaching route — Oracle Cloud Infrastructure Architect Associate

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Core cloud design: secure network, compute, storage, availability and cost trade-offs. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["1. Identity-first architecture"]
    R04["2. Network path design"]
    R05["3. Place compute, storage and databases"]
    R06["4. Operate and recover within constraints"]
    R07["Worked scenario: trace the mechanism"]
    R08["Changed-condition retry"]
    R09["Questions — attempt before the answer boundary"]
    R10["Explained answers"]
    R11["No-spend practice and a useful readiness record"]
    R12["Revision and cross-roadmap handoff"]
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
    R12 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#1-identity-first-architecture"
    click R04 "#2-network-path-design"
    click R05 "#3-place-compute-storage-and-databases"
    click R06 "#4-operate-and-recover-within-constraints"
    click R07 "#worked-scenario-trace-the-mechanism"
    click R08 "#changed-condition-retry"
    click R09 "#questions--attempt-before-the-answer-boundary"
    click R10 "#explained-answers"
    click R11 "#no-spend-practice-and-a-useful-readiness-record"
    click R12 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [1. Identity-first architecture](#1-identity-first-architecture)
4. [2. Network path design](#2-network-path-design)
5. [3. Place compute, storage and databases](#3-place-compute-storage-and-databases)
6. [4. Operate and recover within constraints](#4-operate-and-recover-within-constraints)
7. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
8. [Changed-condition retry](#changed-condition-retry)
9. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
10. [Explained answers](#explained-answers)
11. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
12. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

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


## 1. Identity-first architecture

**Objective map:** Service-learning route: IAM, compartments, policies and workload identities; detailed exam objectives unavailable.

Start with actors and operations, then choose boundaries. Separate application ownership from security administration. A workload should obtain only the permission needed for a specific resource scope; putting every operator in a tenancy-admin group makes incident response easy at the cost of a much larger compromise radius.

**Do and check:** A caller/action/resource matrix and a denied-action test written before any deployment. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: IAM policy reference and compartments — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Network path design

**Objective map:** Service-learning route: VCNs, subnets, gateways, routing, NSGs/security lists, load balancing and hybrid connectivity.

Trace a packet in both directions. Private backends need a deliberate route for approved outbound dependencies; an internet gateway is not the answer to every private-access problem. Select a service gateway or private endpoint where supported and appropriate. VPN/FastConnect design must include route propagation, overlap avoidance and redundant paths, not just bandwidth.

**Do and check:** An annotated ingress/egress/hybrid diagram with non-overlapping address ranges. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Virtual Networking, Load Balancing and FastConnect — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Place compute, storage and databases

**Objective map:** Service-learning route: instance shapes, pools/autoscaling, OKE/Functions, storage durability and managed databases.

Keep workers replaceable and move durable state to the correct managed data layer. Select storage by block/file/object access, throughput, retention and restore requirements. High availability is not backup: a replicated bad deletion is still a deletion. Database selection must include transaction semantics and operational responsibility.

**Do and check:** A state inventory and a compute/storage choice with a rejected alternative. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Compute, Storage, Kubernetes Engine and Database Services — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Operate and recover within constraints

**Objective map:** Service-learning route: resilience, monitoring, infrastructure automation, security and cost.

Write recovery point and recovery time targets in minutes before selecting replication. Instrument request failures, latency and resource limits. Infrastructure as code makes configuration repeatable but does not restore lost data by itself. Compare steady-state cost to recovery capacity and state the performance assumptions behind the estimate.

**Do and check:** A recovery runbook with a health signal, failover trigger, data check, rollback and cost inventory. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Resource Manager, Monitoring, Billing and disaster-recovery architecture — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional appointment service needs private patient records and public booking. The public load balancer is the only internet entry. Stateless workers receive the application's scoped identity, while the database stays private. Back up the data separately from the infrastructure declaration.

Assume an illustrative recovery point target of 15 minutes and recovery time target of 60 minutes. A nightly copy fails the data-loss target even if a new VM starts in five minutes. The design record should show a data-copy strategy consistent with the target, a DNS/traffic-switch procedure and a way to verify a known committed booking after recovery. No timings here are measured OCI guarantees.

## Changed-condition retry

The business now requires recovery from an entire region loss, and personal records may remain only in approved jurisdictions. Pick an eligible secondary location or document that the requested resilience cannot be achieved under the current constraint. Do not silently relax residency.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Can infrastructure as code restore the last committed booking? [Answer](#a1)
<a id="q2"></a>
**Q2.** Why is a private subnet insufficient evidence of isolation? [Answer](#a2)
<a id="q3"></a>
**Q3.** Is Architect Associate currently a paid USD 245 exam? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** Not by itself. It recreates resource configuration; data recovery requires a valid copy and a tested restore/replay path. [Question](#q1)
<a id="a2"></a>
**A2.** Identity policies, routes, gateways, security rules and service endpoints also determine reachability and access. Review the entire path. [Question](#q2)
<a id="a3"></a>
**A3.** No. The fully rendered current associated learning path explicitly labels its certification exam Free. The USD 245 technology exam product is not the price of this zero-fee route. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — reachability is not recovery

<a id="cq1"></a>
**C1.** A public frontend must read a private database. The database subnet now has a route to the frontend, but queries fail. What network, identity and application checks remain, and why is making the database public not the default repair? [Answer](#ca1)

<a id="cq2"></a>
**C2.** A cross-region copy is 45 minutes old and the business accepts at most 10 minutes of lost data. A rehearsal restores it in 8 minutes against a 15-minute recovery-time target. Has the design met both targets? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** inspect both traffic directions, security rules, name/endpoint selection, credentials/authorization and the application's connection configuration. A route is only a path choice; it is not permission or successful authentication. Public exposure widens attack surface without explaining the failed contract. Reread stages 1–3. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** the observed restore time meets the stated RTO, but 45-minute-old state violates the 10-minute RPO. Choose a supported replication/backup frequency and failure model that can satisfy freshness, then test both state correctness and timing. Account for extra copy/transfer costs. Reread stages 3–4. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [OCI-Architect-Professional](../OCI-Architect-Professional/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
