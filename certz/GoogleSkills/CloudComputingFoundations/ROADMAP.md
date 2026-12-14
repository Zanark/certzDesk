# Cloud Foundations — understand the moving parts before deploying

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
    R01["0. Local prerequisite and returning-reader capsule"]
    R02["1. Complete named path map"]
    R03["2. Original worked architecture fixture"]
    R04["3. Changed-condition retries"]
    R05["4. Cumulative exercise and explained answers"]
    R06["5. Revision and handoff"]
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
    click R01 "#0-local-prerequisite-and-returning-reader-capsule"
    click R02 "#1-complete-named-path-map"
    click R03 "#2-original-worked-architecture-fixture"
    click R04 "#3-changed-condition-retries"
    click R05 "#4-cumulative-exercise-and-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Local prerequisite and returning-reader capsule](#0-local-prerequisite-and-returning-reader-capsule)
2. [1. Complete named path map](#1-complete-named-path-map)
3. [2. Original worked architecture fixture](#2-original-worked-architecture-fixture)
4. [3. Changed-condition retries](#3-changed-condition-retries)
5. [4. Cumulative exercise and explained answers](#4-cumulative-exercise-and-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite and returning-reader capsule

- A **server** runs a service; a **virtual machine (VM)** is an isolated software computer sharing physical hardware. A **container** packages an application and its dependencies; Kubernetes coordinates containers.
- **Infrastructure/platform/software as a service (IaaS/PaaS/SaaS)** allocate different operational responsibilities. Managed does not mean you stop controlling data access or cost.
- **IAM (Identity and Access Management)** answers who may do what to which resource. Authentication proves identity; authorization grants permission.
- A **VPC** is a virtual network. An **IP address** identifies a network endpoint; routes select paths; firewall rules permit or deny traffic. A reachable server is not necessarily authorized to read data.
- An **API** is an interface a program calls. An **SDK** packages tools/libraries for developers; its local installation, supported version, authentication and updates must be managed. Reading this guide requires neither.
- **SQL** queries tables: `SELECT region, COUNT(*) FROM requests GROUP BY region`. A row is one record; the grouping counts records per region. Never silently treat duplicate events as separate business transactions.
- A **data pipeline** moves/transforms data. **Machine learning (ML)** fits patterns from examples; a prediction is not a guaranteed fact.

Warm-up: can a private database still leak if IAM permits everyone to read it? **Yes:** network boundaries and permissions solve different problems.

## 1. Complete named path map

Sources S1/S2. Four core course titles and four badge titles come from the live path's public structured data/activity cards. Topic clusters below come from public course activity lists, paraphrased rather than reproducing lessons. No hidden lab instructions/answers are supplied.

| Core course | Public topic/outcome clusters | Local evidence |
|---|---|---|
| Cloud Computing Fundamentals | Cloud versus traditional architecture; service models; Google resource/project/billing organization; console, CLI/SDK, Cloud Shell/APIs; compute, autoscaling, App Engine, functions, containers/GKE and Cloud Run | Responsibility table; project boundary; compute selection and cost-stop plan |
| Infrastructure in Google Cloud | Structured/unstructured storage; Cloud Storage, relational SQL services/Spanner/AlloyDB, document/wide-column stores; APIs/management/Pub/Sub; shared responsibility, encryption, IAM and identity-aware access | Storage/permission/event-flow diagram |
| Networking & Security in Google Cloud | VPCs, internal/public IPs, routes/firewalls, multiple/hybrid networks; load balancing; infrastructure as code/Terraform; monitoring/observability | Traffic path, denied-path cases, reviewed change and alert |
| Data, ML, and AI in Google Cloud | Spark managed processing; Dataflow batch/stream pipelines; BigQuery; model training versus prebuilt language/speech/video APIs | Data lifecycle and bounded prediction/error checks |

| Supplementary skill-badge activity in same path | Public outcome boundary | Local design check |
|---|---|---|
| Implementing Cloud Load Balancing for Compute Engine | VM creation/deployment and network/application load balancers | Explain why two healthy backends differ from two names on one failed host |
| Set Up an App Dev Environment on Google Cloud | Storage, IAM, functions and Pub/Sub integration | Separate event-publisher from data-reader permissions |
| Build a Secure Google Cloud Network | Build, scale and secure network resources | Permit only the intended application path |
| Prepare Data for ML APIs on Google Cloud | Dataflow/Spark processing plus language, speech and video APIs | Record input consent/classification and validate outputs |

These are eight **path activities**, not eight core courses, and not eight certifications. Current account-specific requirements/lab versions are unverified. Local work below does not award badges.

Read the four course topics below in this order, then combine your sketches in
the Bluebird Library fixture. This is a suggested local reading order, not a
new issuer completion rule. Each checkpoint is a paper exercise; no additional
paid lab, SDK installation or billed cloud project is needed.

### Cloud Computing Fundamentals

Start with cloud versus traditional hosting and IaaS/PaaS/SaaS, then study
projects/billing, console/CLI/SDK/API access and the compute options in the
[official course](https://www.skills.google/course_templates/153) (S3).
For Bluebird Library, sketch the project boundary and compare a managed web
service with a VM. Write who patches the server and who controls application
permissions; add a cost-stop plan before considering deployment.
Carry this responsibility sketch into the infrastructure topic.

### Infrastructure in Google Cloud

Next, study storage types, relational and non-relational services, APIs/Pub/Sub,
encryption and IAM in the
[official course](https://www.skills.google/course_templates/154) (S4).
Separate Bluebird's event rows, poster objects and private registration records.
Draw which identity may read or write each store and how an accepted
registration becomes an event for later processing. Check that the public
web-reader cannot list emails; keep this storage/permission sketch for the
networking topic.

### Networking & Security in Google Cloud

With the data and identities marked, read VPCs, addresses, routes/firewalls,
hybrid networks, load balancing, infrastructure as code and observability in the
[official course](https://www.skills.google/course_templates/155) (S5).
Trace browser → public app → authorized storage operation. Mark one denied
network path and one denied identity operation: reachability does not grant
data access. Record Mira's change approval and an alert for request failures
or latency. Carry these boundaries into the data pipeline.

### Data, ML, and AI in Google Cloud

Finally, study Spark processing, Dataflow batch/stream pipelines, BigQuery and
training models versus using prebuilt AI APIs in the
[official course](https://www.skills.google/course_templates/156) (S6).
Trace registration records into de-identified counts: the fixture's duplicate
`r2` must not turn two unique registrations into three. Explain why counting
these rows needs no predictive model, then name an output check you would need
if adding a prediction. Close the notes and redraw the data lifecycle before
working through the full fixture below.

## 2. Original worked architecture fixture

```text
Fictional Bluebird Library:
App: public event catalogue; 100 reads/min normally, 500 during announcements.
Data: events(id,title,seats); public event text may be read by anyone.
Private registrations: reg_id,event_id,email; public users must never list emails.
Service identities: web-reader, registration-writer, analyst.
Policy P1: web-reader reads public events only.
P2: registration-writer may create registrations, not list/export emails.
P3: analyst reads de-identified attendance counts, not raw emails.
P4: owner Mira approves every infrastructure/access change.
Recovery target: restore service within 60min; tolerate at most 15min lost registrations.
```

### Worked stages and intermediate artifacts

1. **Service responsibility:** a managed web service is a plausible starting candidate because the team wants less server patching. The team still owns application correctness, identity assignments and data exposure. No service is selected solely because its name includes “serverless.”
2. **Resource split:** public catalogue and private registration store have different permissions. A single `allUsers` read grant over both violates P1/P2 even if the website hides the email field.
3. **Storage:** rows with relationships/constraints suit a relational design; a poster image is an object. Choosing a document database is possible only after explaining query/consistency needs, not because “cloud means NoSQL.”
4. **Traffic:** browser → public app → authorized storage operation. Database is not publicly exposed. A firewall alone does not let the app identity list registrations under P2.
5. **Event/pipeline:** count accepted registrations into a de-identified analytical table. Original fixture rows `(r1,e1,a@fiction.invalid)`, `(r2,e1,b@fiction.invalid)`, duplicate delivery of `r2`. Deduplicate on `reg_id`: expected event `e1` count **2**, not 3. Analyst receives `{event_id:e1,count:2}`; no emails.
6. **Observability:** record request failures/latency and count-processing lag. An alert is a signal to investigate, not proof of a specific root cause.
7. **Resilience:** one backup every hour cannot establish a 15-minute data-loss target. A recovery test must show both restored service time and latest accepted registration recovered. “We have backups” is not a test result.
8. **No-spend change plan:** describe resources, permissions, estimated charging dimensions, approval and deletion/rollback steps on paper. Do not open a personal billed project or install the SDK for this guide.

## 3. Changed-condition retries

**Retry A — explicit new traffic fact:** peaks reach 5,000 reads/min; privacy/approval/recovery rules unchanged.

Expected: evaluate caching public catalogue data, capacity and load-balancing options; load-test only later in an authorized environment. Never cache private emails in a public cache to meet the traffic target. No numeric service cost/throughput guarantee is invented.

**Retry B — duplicate/out-of-order processing:** r2 is delivered twice and r1 arrives late. Expected final unique count remains 2; retain event identifiers/idempotent processing so retries do not double count. **Idempotent** means repeating the same operation has the same business result as doing it once.

**Retry C — authorized policy proposal, not approval:** a developer asks for project-wide owner access to debug. Expected: document minimum required permissions, request Mira's specific approval; no blanket owner grant inferred from urgency.

## 4. Cumulative exercise and explained answers

1. A design handles peak traffic but exports emails to the analyst. Accept? **No:** throughput does not override P3.
2. A backup restored after 45min but lacks the last 40min of registrations. Which target passes? **Answer:** service restore time may meet 60min, but data loss exceeds 15min. Separate the two.
3. Does event delivery count equal attendance count? **No:** the duplicate fixture gives three deliveries but two unique registrations. Attendance also requires actual attendance evidence, absent here.
4. Can completing the four core videos alone be claimed as the whole issued path certificate? **Not established:** the live path contains eight activities. Confirm current requirements; do not infer issuance.

## 5. Revision and handoff

- **Day 1:** redraw resource/data/identity boundaries; define IAM, VPC, API and SQL without looking.
- **Day 7:** redo duplicate-processing and privacy retries; explain both recovery targets.
- **Day 30:** redesign for 5,000 reads/min while preserving permissions, approval and recoverability; recheck current path activities and price.

Ready for official labs when you can predict an allowed and denied operation for each identity, distinguish resource access from network reachability, and explain failed recovery evidence. Keep an error log and delayed retest. Official labs require authorized sandbox access; this guide is not completion evidence. Continue to Cloud Engineering, Data Analytics or Cybersecurity according to the missing skill.
