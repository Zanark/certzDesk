# Teaching route — Oracle Cloud Infrastructure Foundations Associate

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Foundational cloud vocabulary and cost/security boundaries before cloud architecture. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["1. Cloud, geography and responsibility"]
    R04["2. Identity and reachable networks"]
    R05["3. Compute, storage and data choices"]
    R06["4. Security, billing and operational checks"]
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
    click R03 "#1-cloud-geography-and-responsibility"
    click R04 "#2-identity-and-reachable-networks"
    click R05 "#3-compute-storage-and-data-choices"
    click R06 "#4-security-billing-and-operational-checks"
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
3. [1. Cloud, geography and responsibility](#1-cloud-geography-and-responsibility)
4. [2. Identity and reachable networks](#2-identity-and-reachable-networks)
5. [3. Compute, storage and data choices](#3-compute-storage-and-data-choices)
6. [4. Security, billing and operational checks](#4-security-billing-and-operational-checks)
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


## 1. Cloud, geography and responsibility

**Objective map:** Learning-path topics: cloud concepts, OCI architecture and distributed cloud.

Start with the three-service model: infrastructure supplies machines, a platform manages a runtime, and software supplies a finished application. For each, the customer still owns some configuration and data decisions. A region choice affects latency, jurisdiction and recovery; two virtual machines in one failure domain are not regional disaster recovery.

**Do and check:** A three-row responsibility table and a region/failure-domain diagram with one plausible outage. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Key Concepts, regions and availability domains — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Identity and reachable networks

**Objective map:** Learning-path topics: tenancy, compartments, authentication/authorization, VCNs, routing and security, load balancing.

Put the application in a compartment and distinguish a human operator from the workload identity. Trace browser traffic through a load balancer to a private backend. Require both a usable route and narrowly scoped ingress. A compartment label without a policy does not prove isolation; a public address without authorization is not a secure deployment.

**Do and check:** A request trace showing identity, source/destination, next hop and allow rule. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: IAM and Virtual Networking — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Compute, storage and data choices

**Objective map:** Learning-path topics: instances/scaling, OKE, Functions, object/block/file storage; basic database choices.

Choose a VM when you need OS control, containers for portable packaged workloads, and a function for suitable event-driven execution. Compare a boot/block volume, a shared file system and object storage by access pattern. Scaling stateless workers does not replicate a local disk or solve database contention.

**Do and check:** A decision record for images, shared uploads and a transactional order record. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Compute, Kubernetes Engine, Functions, Storage and Database Services — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Security, billing and operational checks

**Objective map:** Learning-path topics: Cloud Guard, Security Zones, encryption/Vault, pricing, tags, budgets and support.

Encryption protects data with keys; authorization still determines who can request plaintext. Monitoring detects symptoms, while backup/recovery needs a separate design. Tag resources by owner and purpose, enumerate compute/storage/transfer costs, and treat a budget as a warning rather than a universal spending cap.

**Do and check:** A resource inventory with owner, key boundary, retention, alert and deletion plan. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Security, Vault, Monitoring, Billing and Cost Management — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional shop needs a small ordering site. Its uploaded pictures are objects; orders need a transactional data service. Place a load balancer on the public path and backend workers on private addresses. Give workers only the data permissions needed, not tenancy administration. On paper, remove one worker: the balancer can use another healthy worker, but a picture stored only on the failed worker disappears. Moving pictures to object storage removes that particular local-disk dependency; it does not itself create cross-region recovery.

Estimate costs by listing resources rather than declaring the whole architecture free. A free exam says nothing about a compute instance's shape, runtime, network transfer or database tier. The outcome to check is that an authorized buyer can submit an order, an unauthorized caller cannot read other buyers' orders, and a lost worker does not lose committed data.

## Changed-condition retry

Now the chosen region is unavailable, not merely one worker. Identify which data must be copied to another region, how old the recovery copy may be, and who changes traffic. Explain why adding another worker in the original region no longer meets the requirement.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Does an open security rule create a network route? [Answer](#a1)
<a id="q2"></a>
**Q2.** Are object storage and a VM's block disk interchangeable? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does an exam fee of zero mean the practice tenancy cannot incur a bill? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** No. Routing chooses a next hop; security filtering permits traffic on an otherwise viable path. Check both independently. [Question](#q1)
<a id="a2"></a>
**A2.** No. Object APIs retrieve named objects; a block volume provides disk blocks to a host. Application access and failure boundaries differ. [Question](#q2)
<a id="a3"></a>
**A3.** No. Exam pricing and cloud-resource billing are separate. This roadmap's paper exercise spends nothing; deployed resources require their own checked limits. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — attempt without the earlier stages

<a id="cq1"></a>
**C1.** A VM in a private subnet cannot read an object bucket. Someone proposes moving it to a second region. Name two independent checks before that change, and explain why a new region does not establish access. [Answer](#ca1)

<a id="cq2"></a>
**C2.** An application stores its only data on one VM. After VM loss, a second VM starts successfully but has no records. What failed in the design, and which state/cost questions must the revised design answer? [Answer](#ca2)

**Answer boundary — finish your predictions first.**

<a id="ca1"></a>
**C1 explained:** check the instance/application identity's bucket permissions and the actual supported network route/endpoint path. Authorization and reachability are separate; region placement resolves neither automatically. An access-denied response suggests different evidence from a connection timeout. Reread stages 1–2 and the security part of stage 4. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** compute availability was confused with durable recoverable state. Specify where records persist, backup/restore ownership, acceptable data loss/time, and how recovery is validated. Budget storage, retained copies and any relevant transfer/compute separately; a running empty VM is not recovery. Reread stages 3–4. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [OCI-Architect-Associate](../OCI-Architect-Associate/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
