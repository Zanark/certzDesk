# Cloud development — reliable effects, observable failures

[Entry/cost/version](README.md) · [Sources](SOURCES.md)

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
    R01["0. Recover the vocabulary locally"]
    R02["Full post-April objective map"]
    R03["S1. Worked fictional fixture — Hazel Parcel API"]
    R04["S2. Build trust and test the right boundary"]
    R05["S3. Changed-condition retry — push is not exactly-once pull"]
    R06["S4. Bounded API integration"]
    R07["Cumulative mixed-stage exercise"]
    R08["Explained questions and revision"]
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
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-recover-the-vocabulary-locally"
    click R02 "#full-post-april-objective-map"
    click R03 "#s1-worked-fictional-fixture--hazel-parcel-api"
    click R04 "#s2-build-trust-and-test-the-right-boundary"
    click R05 "#s3-changed-condition-retry--push-is-not-exactly-once-pull"
    click R06 "#s4-bounded-api-integration"
    click R07 "#cumulative-mixed-stage-exercise"
    click R08 "#explained-questions-and-revision"
```

**Text route and direct section links:**

1. [0. Recover the vocabulary locally](#0-recover-the-vocabulary-locally)
2. [Full post-April objective map](#full-post-april-objective-map)
3. [S1. Worked fictional fixture — Hazel Parcel API](#s1-worked-fictional-fixture--hazel-parcel-api)
4. [S2. Build trust and test the right boundary](#s2-build-trust-and-test-the-right-boundary)
5. [S3. Changed-condition retry — push is not exactly-once pull](#s3-changed-condition-retry--push-is-not-exactly-once-pull)
6. [S4. Bounded API integration](#s4-bounded-api-integration)
7. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
8. [Explained questions and revision](#explained-questions-and-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Recover the vocabulary locally

A **process** executes code; a **container image** packages an application/runtime;
a running container is not durable storage. An **API** is an interface; HTTP REST
uses resource-oriented requests, while **gRPC** is a typed remote-call framework.
A client **SDK** supplies supported libraries; it does not remove network errors
or grant permissions. Stateless instances keep durable state outside local memory.
A queue decouples timing, but consumers still need duplicate/retry handling.

**Idempotent** means repeating a request has the same intended effect as doing it
once. Authentication proves identity; authorization checks permitted actions.
**IAM** grants cloud permissions. **ADC**, Application Default Credentials, is a
credential-discovery mechanism, not permission by itself. OAuth2.0/JWT identify
different token/protocol concepts; do not hardcode a credential file into an image.
Workload Identity Federation (**WIF**) can avoid distributing long-lived keys.

Unit tests isolate a function; integration tests check boundaries such as a
database or messaging client. A **readiness probe** asks whether an instance can
serve traffic; a **liveness probe** detects a stuck process. Confusing the two
can create restart storms when a dependency is slow.

Logs record events, metrics aggregate measurements and traces connect timed
operations across services. A trace ID joins spans; a request ID/business key
identifies an operation, not necessarily every trace. **p95** is the95thpercentile:
using nearest-rank over20sorted measurements selects the19th, not the mean.

Recovery check: a worker charges a card and crashes before acknowledging its message.
Expected: a retry is possible, so persist/use a business idempotency key and query
the prior outcome rather than charge again. If unfamiliar, trace write/receipt/
acknowledgment as three separate steps before continuing.

## Full post-April objective map

All4pages of `042426_professional_cloud_developer_exam_guide_english.pdf`
were read. Each row maps subordinate considerations to stages and evidence.

| Official objective | Detailed scope → study stage/artifact |
|---|---|
| 1. Scalable/secure/reliable design ~32% | **S1** choose boundaries and failure semantics. |
| 1.1 High-performance apps/APIs | Compute Engine/GKE/Cloud Run; container build/refactor/deploy, geography/latency/region/zone, load balancing/session affinity/cache, REST/gRPC, Apigee/Gateway auth/rate/observability, events/PubSub, resources/cost, replication/failover, traffic splits/rollback, Workflows/Eventarc/Tasks/Scheduler → architecture and failure matrix. |
| 1.2 Secure apps | Storage lifecycle/retention/org policies, IAP/scanning/vulnerabilities/Artifact Analysis/SCC; secrets/keys/rotation/KMS/WIF; ADC/JWT/OAuth/SQL and AlloyDB proxies/Identity Platform; service-account IAM, mesh/network policies/Direct VPC/private connectivity, least privilege/Binary Authorization → identity/network/artifact trust diagram. |
| 1.3 Data | Storage by volume/performance; relational/unstructured schema for AlloyDB/Spanner/Bigtable/Firestore; eventual/strong consistency implications across listed databases/Storage; signed URLs; BigQuery analytics/AI writes → schema/access-pattern and consistency table. |
| 2. Build/test ~23% | **S2** reproducible artifacts and independent tests. |
| 2.1 Environment | Local emulation/unit tests; console/Cloud SDK/Code/Assist/Shell/Workstations; IDE/AI/MCP integration → local configuration with no production credentials. |
| 2.2 Build | Cloud Build/Artifact Registry containers, provenance/Binary Authorization → source→build→digest→attestation chain. |
| 2.3 Test | AI-assisted unit tests and Cloud Build integration tests → positive/negative/retry fixture matrix. |
| 3. Deployment ~24% | **S3** release and runtime health contract. |
| 3.1 Cloud Run | Source deployments, Eventarc/PubSub triggers/receivers, API exposure/versioning/security/Apigee → authenticated receiver plus staged-release plan. |
| 3.2 GKE | Containers, Kubernetes health checks, horizontal autoscaling attributes/metrics → manifest review with probe/resource/scaling decisions. |
| 4. Integrate ~21% | **S4** bounded clients and causal diagnosis. |
| 4.1 Data/storage | Manage datastore connections, read/write APIs and message publishing/consumption → pool limits and idempotent consumer. |
| 4.2 Cloud APIs | Enable services; client library/REST/gRPC/Explorer; batch, projection, pagination, caching, exponential backoff; service accounts → paginated client/error contract. |
| 4.3 Troubleshoot | Instrument metrics/logs/traces, resolve issues, Error Reporting, cross-service trace IDs and AI-assisted observability → failure timeline with independently verified hypothesis. |

## S1. Worked fictional fixture — Hazel Parcel API

Business rules: one shipment per tenant/request key; caller can access only its
tenant; POST `/shipments` validates a positive integer quantity and returns the
existing receipt on an identical retry. Reusing the key with a different payload
is a conflict, not a new order. The worker must not email or charge twice.

```text
requests:
R1 tenant=A key=k1 quantity=2
R2 tenant=A key=k1 quantity=2
R3 tenant=A key=k1 quantity=3
R4 tenant=B key=k1 quantity=1
R5 tenant=A key=k2 quantity=0
deliveries: message m1 for R1; redelivery m1 for R1; message m2 for R4
```

Walk it: transactionally insert `(tenant,key,payload_hash,status)` with a unique
constraint; record an outbox event in the same transaction. R1 createsS1;
R2 returnsS1; R3 returns conflict; R4 createsS2 because tenantB is a different
scope; R5 rejects validation. The outbox publisher may retry; the worker's durable
`(tenant,shipment,operation)` record prevents repeat effects.
Expected:2shipments, quantitiesA2/B1, one completed effect per shipment, no effect
for R3/R5. An in-memory `seen` set fails when instances restart or scale.

A small stateless HTTP service is a candidate for Cloud Run; GKE is justified
when Kubernetes-level controls are actually required; a VM fits different OS/
runtime control requirements. Session affinity can improve locality but is not
durable correctness. Put authoritative state in an appropriate database and
cache only recoverable derived data. A signed object URL grants limited access
for its validity; do not log it or treat it as equivalent to a public bucket.

## S2. Build trust and test the right boundary

Write contract-derived tests before accepting an AI-generated implementation:
R1 creates, R2 duplicates safely, R3 conflicts, R4 remains isolated, R5 rejects.
Also simulate a crash between database commit and message publishing. Expected:
outbox later publishesS1; no shipment is lost. Mocked unit tests do not establish
real broker/database integration semantics.

Build source into a pinned image digest, retain build provenance, scan findings,
and deploy only the intended attested artifact where policy requires it.
A mutable tag alone does not establish which bytes ran. Binary Authorization is
an admission control, not proof the application logic is correct.
Keep secrets in an appropriate managed secret service and runtime identity,
not source/config logs. Separate build identity from deployment/runtime identity.
AI coding tools receive synthetic cases and only necessary source context;
their proposed patch must pass independent tests and review.

## S3. Changed-condition retry — push is not exactly-once pull

Original fictional deployment used a pull consumer with a specific exactly-once
delivery configuration. **Changed condition:** delivery now uses a Pub/Sub push
trigger to a Cloud Run receiver. Business idempotency rules do not change.
The inspected Pub/Sub documentation says exactly-once delivery is supported for
pull, **not push/export**, and the guarantee is region-scoped. Do not copy the
old guarantee into the new design.

Return success only after durable acceptance; design duplicate and ambiguous
acknowledgment handling. In a message retry, reuse the shipment operation key,
not a fresh random payment key. An API timeout may hide a successful downstream
write; check durable status before retrying an effect.

Stage a new image at5%traffic, keep a known-good digest, and compare per-revision
error/latency/business metrics. Supply this synthetic gate:

```text
old: A success99/100; B success100/100
new: A success100/100; B success0/1
new latency sorted seconds: [1 repeated18times,4,9]
gate: no cross-tenant leak; each tenant success>=99%; p95<=3seconds
```

Expected: fail tenantB0%, fail p95=4s; aggregate100/101≈99.01%does not authorize
B's rollout. The tinyBsample also makes general performance inference weak.
Pause/rollback and investigate, rather than increase traffic from the average.
Nearest-rank p95 uses19thmeasurement; mean1.55s hides the tail.

For GKE, readiness prevents routing to unready pods; liveness must not blindly
restart on any remote dependency failure. Autoscaling on CPU alone may miss
queue backlog. Set resources and max capacity consistent with database pool
limits and downstream quotas. A rollback of code may not reverse schema changes.

## S4. Bounded API integration

Fictional list API returns page1`[S1] token=t2`, page2`[S2] token=null`.
Expected client outputS1,S2exactly once; stop on absent token, detect repeated
tokens, and apply the same authorization on every page. Restrict returned fields
and batch only where supported. Cache keys include tenant and request parameters.
A public cache entry for tenantAdata is a correctness/security failure.

For429/temporary503, use bounded exponential backoff with jitter and a total
deadline; refresh auth or fix permissions for appropriate401/403 rather than
retry forever. API enablement, network reachability, authentication and IAM are
separate gates. The Cloud SQL Auth Proxy authenticates/protects a connection but
does not manufacture a missing underlying network path or SQL privilege.

## Cumulative mixed-stage exercise

Process R1–R5 and their supplied deliveries, redeliver m1, simulate an API timeout after commit and a page-token
loop, then inspect this synthetic trace:

```text
trace=t7 | receiver40ms | database20ms | downstream-tool3900ms
error:503 after downstream write; shipment S1 status=completed receipt=E1
list: token t2 returned twice
```

Expected portfolio:

1. LedgerS1/S2only; R3conflict and R5validation rejection. ReadE1rather than
   executeS1again after503.
2. Latency bottleneck is downstream-tool, not database based on these timings.
   Correlate trace IDs across receiver/worker; redact payload secrets.
3. Detect token repetition and surface a bounded failure rather than loop/cost growth.
4. Verify current code/schema compatibility before rollback; preserve old image digest.
5. Explain Run versus GKE choice, connection bounds, artifact identity, runtime
   permissions, and denied cross-tenant reads. Mark unexecuted APIs “paper-tested only.”

## Explained questions and revision

- Does exactly-once delivery mean exactly-once external side effects? **Not by
  itself.** Scope and acknowledgment semantics differ from the external transaction.
- Is a retry of every403resilient? **No.** Repeated authorization failure needs
  diagnosis, not uncontrolled load or broader credentials.
- Does a passing unit test prove the deployment is healthy? **No.** Runtime
  permissions, probes, service configuration and dependencies remain separate.
- Can session affinity replace a database? **No.** Instances fail and traffic moves.

Day1: replay the five requests and mark every effect. Day7: solve the push-delivery
change and ambiguous-write recovery without notes. Day30: change the schema
compatibility assumption and rehearse a safe release/rollback. Retain objective-
indexed tests, design notes, observable failures and lawful practical experience.
No account, install, paid lab or deployment is required for these fictional exercises;
they do not certify exam readiness or production competence.
