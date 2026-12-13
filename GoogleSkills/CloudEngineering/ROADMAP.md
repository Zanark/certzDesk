# Cloud Engineering — make the design survive a change

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

**Excluded research - outside the reviewed catalogue.** Partial institutional programme guide: current-cohort module and assessment mapping remains unverified; generic activities do not establish that cohort's award requirements.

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
    R01["0. Local prerequisite / refresher capsule"]
    R02["1. Complete published six-course/outcome map; current cohort partial"]
    R03["2. Supplied original engineering fixture"]
    R04["3. Changed-condition retries and answers"]
    R05["4. Cumulative exercise with explained answers"]
    R06["5. Revision and readiness"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-local-prerequisite--refresher-capsule"
    click R02 "#1-complete-published-six-courseoutcome-map-current-cohort-partial"
    click R03 "#2-supplied-original-engineering-fixture"
    click R04 "#3-changed-condition-retries-and-answers"
    click R05 "#4-cumulative-exercise-with-explained-answers"
    click R06 "#5-revision-and-readiness"
```

**Text route and direct section links:**

1. [0. Local prerequisite / refresher capsule](#0-local-prerequisite--refresher-capsule)
2. [1. Complete published six-course/outcome map; current cohort partial](#1-complete-published-six-courseoutcome-map-current-cohort-partial)
3. [2. Supplied original engineering fixture](#2-supplied-original-engineering-fixture)
4. [3. Changed-condition retries and answers](#3-changed-condition-retries-and-answers)
5. [4. Cumulative exercise with explained answers](#4-cumulative-exercise-with-explained-answers)
6. [5. Revision and readiness](#5-revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite / refresher capsule

A **process** is a running program; a **file system** stores named data. A **port** distinguishes a service on a network endpoint. An HTTP browser request reaches a server through addressing, routing and permitted traffic; application identity still controls data access.

A **VM** includes an operating system; a **container** packages an app/dependencies while sharing a host kernel. **Kubernetes** manages desired container state; a **Pod** is its basic workload unit and may be replaced. A **Service** offers stable access to changing Pods.

**IAM** grants identities resource actions. A **service account** is a workload identity. A **load balancer** routes traffic among eligible backends; **autoscaling** adjusts capacity, not correctness. A **health check** marks eligibility, not business-data integrity.

**Infrastructure as code (IaC)** records resource declarations; **Terraform** plans/applies declarative changes and tracks state. State may contain sensitive data and must be protected. A reviewed plan is not the same as authorization to apply it.

**Observability** uses metrics/logs/traces to infer system behavior. **p95 latency** is the latency at/below which95% of observed requests fall: sort the sample, then use an explicitly stated percentile method. It is not the mean or worst case.

**RTO** is allowable service recovery time; **RPO** is allowable data-loss interval. A successful deployment is not proof either is met.

Warm-up: will replacing a failed Pod recover data stored only on its temporary local disk? **Not necessarily:** workload replacement and durable storage are different concerns.

## 1. Complete published six-course/outcome map; current cohort partial

Sources S1–S3. The public educator guide names the six courses/four badge activities below. This accounts for its published programme structure; it does **not** prove the restricted current cohort still uses every version/order. Topic clusters are paraphrased from the guide, not copied lesson content.

| Published course | Outcome clusters in educator guide | Local artifact |
|---|---|---|
| Preparing for Your Associate Cloud Engineer Journey | Role/study planning; environment setup; solution planning/configuration; deployment; operations; access/security; next steps | Skills-gap map and project/identity/change plan |
| Google Cloud Fundamentals: Core Infrastructure | Cloud/service models, resources/access, VMs/networks, storage, containers/apps and cloud operations | Responsibility/storage/compute tradeoff record |
| Essential Google Cloud Infrastructure: Foundation | Interacting with cloud, virtual networks, VMs and supporting infrastructure | Traffic diagram, firewall boundary and VM assumptions |
| Essential Google Cloud Infrastructure: Core Services | IAM, storage/database choices, resource management and monitoring | Minimum permissions, data lifecycle and observability plan |
| Elastic Google Cloud Infrastructure: Scaling and Automation | Network interconnection; load balancing/autoscaling; infrastructure automation; managed services | Failure-domain/capacity plan and reviewed IaC change |
| Getting Started with Google Kubernetes Engine | Cloud review, containers/Kubernetes, cluster architecture and workload objects/management | Pod/Service/durable-data design and replacement tests |

| Published supplementary skill-badge activity | Outcome boundary | Local practice |
|---|---|---|
| Implement Load Balancing on Compute Engine | VM/backends/load-balancing configuration | Check health routing and independent failure domains |
| Set Up an App Dev Environment on Google Cloud | Storage/IAM/functions/messaging integration | Separate publisher/consumer/data permissions |
| Develop your Google Cloud Network | Network construction/connectivity/security | List allowed/denied paths and private addressing |
| Build Infrastructure with Terraform on Google Cloud | Declarative infrastructure changes | Review a text-only plan, state/security and rollback |

Badge names may differ from today's public catalog, e.g. Foundations path uses “Build a Secure Google Cloud Network.” Do not silently equate titles, assert a rename or substitute badge completion requirements without cohort confirmation. Full current restricted module/assessment mapping is **partial/inaccessible**, an enrollment-time gap, not invented clearance.

## 2. Supplied original engineering fixture

```text
Fictional Bluebird Library:
Two web replicas serve public event pages; private registration database.
Policy E1: web identity reads public events, creates registrations, never lists emails.
E2: lead Nia approves exact infrastructure plan version before application.
E3: no public database endpoint.
Goal: service survives loss of one zone; RTO60min; RPO15min.
Proposed plan v1: two replicas both in zone A; database backup every60min.
Observed request latencies in ms (20 sorted values):
50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,900,1200
Change proposal: open database access to0.0.0.0/0 to simplify debugging.
```

### Worked stages and expected intermediate outputs

1. **Environment/access:** separate project/resource ownership, workload identities and change approver. E1 permits registration creation but not email listing; “the app needs the database” is not a reason for unrestricted read/admin.
2. **Compute/storage:** two replicas in zone A still share a zone failure. Plan independent placement, load-balancer health checks and durable data availability. Replicas do not make a single-zone database resilient.
3. **Network:** public browser → application endpoint → private database operation. Reject the0.0.0.0/0 change under E3; a debugging convenience is not an authorized policy change.
4. **Operations arithmetic:** nearest-rank p95 index is `ceil(0.95×20)=19`, hence **900ms**. Mean is `(18×50+900+1200)/20=150ms`; worst case1200ms. Reporting mean150 as p95 hides tail latency.
5. **Recovery:** hourly backup alone cannot establish RPO15. Determine actual recoverable data points and measure a restore, including functional/data-integrity checks.
6. **IaC paper review:** plan v2 describes multi-zone web placement, private data access, tighter permissions and a recoverability approach needing validation. Diff must show which resources/permissions change, blast radius, protected state and rollback. State `approval:pending Nia`; do not run Terraform.
7. **Kubernetes sketch:** Pod replacement restores a process, Service keeps access stable, durable database retains registrations. Readiness probes should reject a backend unable to serve required requests; they are not proof every database row is valid.

## 3. Changed-condition retries and answers

**Retry A — one-zone loss:** zone A fails.

Expected under v1: both web replicas fail together; no survival claim. Under proposed multi-zone web design: remaining web capacity may route requests, but database/capacity/health behavior still require evidence. “Two replicas” alone is not adequate.

**Retry B — explicit workload change:** request rate doubles while E1/E2/E3 remain fixed.

Expected: evaluate backend capacity, data bottlenecks, safe scaling bounds and costs. Autoscaling web replicas does not authorize public database exposure or broad IAM. No unsupported numeric throughput/cost guarantee.

**Retry C — actual measured recovery:** service restored in45min; latest recovered registration is30min before failure.

Expected: RTO60 passes, RPO15 fails. Do not give overall green status just because one target passes.

**Retry D — plan revision after approval:** Nia approved plan v2, but engineer adds an owner-role grant in v3.

Expected: v2 approval does not authorize v3. Re-review exact changed permissions and obtain approval; no apply action in this guide.

## 4. Cumulative exercise with explained answers

1. A report says “mean150ms proves p95 under200ms.” Correct? **No:** this sample's nearest-rank p95 is900ms.
2. Can a load balancer meet zone-survival if every backend is in A? **No:** all eligible resources can fail together.
3. What is the smallest defensible handoff? **Answer:** corrected identity/network/failure-domain design, stated unresolved data/capacity/recovery evidence, versioned plan and Nia's pending decision—not a deployed/approved claim.
4. Does completing this local plan or a course badge award Associate Cloud Engineer? **No:** the optional exam is separate; course access and certification issuance differ.

## 5. Revision and readiness

- **Day 1:** redraw traffic/data/identity/failure boundaries and recompute mean/p95.
- **Day 7:** redo zone-loss and exact-plan-approval retries; explain recovery targets separately.
- **Day 30:** redesign for doubled load with no changed authority/privacy rules, then explain the current-cohort curriculum gap.

Keep error → cause → correction → delayed retest notes. Ready for authorized official labs when you can predict failure behavior and denied permissions, not merely name services. Institutional enrollment/current module requirements must still be verified. Continue to the existing Associate Cloud Engineer or architecture certification routes only as a separate goal.
