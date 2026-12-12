# Cloud Foundations — understand the moving parts before deploying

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
