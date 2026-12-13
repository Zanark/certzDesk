# CNPE — an internal platform that can say “not yet”

**2027 target;2026-12-12 baseline.** [Credential/cost](README.md) · [Sources](SOURCES.md).
This route maps **5 domains /18 competency bullets**. The official exam is performance-based:
the supplied paper exercises teach reasoning but do not establish terminal speed, execution skill
or readiness for the real remote environment.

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
    R01["0. Beginner-local prerequisite capsules"]
    R02["Supplied synthetic platform records"]
    R03["1. Platform Architecture and Infrastructure —15%, three bullets"]
    R04["2. GitOps and Continuous Delivery —25%, three bullets"]
    R05["3. Platform APIs and Self-Service Capabilities —25%, four bullets"]
    R06["4. Observability and Operations —20%, three bullets"]
    R07["5. Security and Policy Enforcement —15%, five bullets"]
    R08["Cumulative capstone and retrieval/revision"]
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
    click R01 "#0-beginner-local-prerequisite-capsules"
    click R02 "#supplied-synthetic-platform-records"
    click R03 "#1-platform-architecture-and-infrastructure-15-three-bullets"
    click R04 "#2-gitops-and-continuous-delivery-25-three-bullets"
    click R05 "#3-platform-apis-and-self-service-capabilities-25-four-bullets"
    click R06 "#4-observability-and-operations-20-three-bullets"
    click R07 "#5-security-and-policy-enforcement-15-five-bullets"
    click R08 "#cumulative-capstone-and-retrievalrevision"
```

**Text route and direct section links:**

1. [0. Beginner-local prerequisite capsules](#0-beginner-local-prerequisite-capsules)
2. [Supplied synthetic platform records](#supplied-synthetic-platform-records)
3. [1. Platform Architecture and Infrastructure —15%, three bullets](#1-platform-architecture-and-infrastructure-15-three-bullets)
4. [2. GitOps and Continuous Delivery —25%, three bullets](#2-gitops-and-continuous-delivery-25-three-bullets)
5. [3. Platform APIs and Self-Service Capabilities —25%, four bullets](#3-platform-apis-and-self-service-capabilities-25-four-bullets)
6. [4. Observability and Operations —20%, three bullets](#4-observability-and-operations-20-three-bullets)
7. [5. Security and Policy Enforcement —15%, five bullets](#5-security-and-policy-enforcement-15-five-bullets)
8. [Cumulative capstone and retrieval/revision](#cumulative-capstone-and-retrievalrevision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Beginner-local prerequisite capsules

### A. Linux, network and Kubernetes in one page

A **process** runs a program. A container packages its runtime; a **Pod** groups co-scheduled
containers sharing network/storage context. A **node** is a machine running Pods; losing a Pod
is different from losing the node and every Pod on it. A **namespace** scopes names and many policies,
but is not by itself a complete security boundary. A **Deployment** reconciles desired replicas;
a **Service** offers stable discovery/routing to matching ready backends.
DNS maps names to addresses, a port selects a listener, and TLS authenticates/encrypts a connection.
Successful DNS does not prove that TLS, authorization or application logic works.

### B. GitOps and a control loop

Git records versioned desired configuration. CI verifies/builds; CD delivers. A **GitOps reconciler**
compares declared desired state with observed state and works toward agreement. A manual live edit
can be reverted by that loop; it is not automatically a durable incident repair.
A **CRD** adds an API type; a custom resource is one instance; an **operator/controller** watches
instances and reconciles resources. `spec` requests desired state; `status` reports observation.
“API accepted” does not mean “service ready.”

### C. Tenancy, identity and evidence

**RBAC** means role-based access control: subjects get particular verbs on particular resources
within a scope. “Read Pods” does not imply “read Secrets.” **Admission** evaluates proposed API
changes; it is not a replacement for authentication, RBAC or network controls. A **quota** caps
resource consumption. A **request** reserves/schedules resources; a limit constrains runtime use.
A **service account** is a workload identity, not a human administrator.

**Warm-up:** two replicas share one node. Does losing that node leave one replica?
**Answer:** no, both can disappear. Replica count and failure-domain diversity solve different
problems. Reuse this distinction for the availability calculations below.

## Supplied synthetic platform records

All rows are fictional. Units, decision rules and prices are for teaching only.

```text
CAPACITY (allocatable, already excluding system reservation)
node zone cpu memory
n1   Z1   4   8Gi
n2   Z2   4   8Gi

TENANTS
team quota_cpu current_requested_cpu proposed_extra_cpu
A    4         3                     2
B    4         1                     1

DELIVERY
desired_git=abc1 image=registry.example.invalid/app@sha256:111
live_revision=old9 image=registry.example.invalid/app@sha256:000
manual_patch=replicas:3
git_spec=replicas:2

CANARY (same window, separate traffic populations)
version requests failed p95_ms
stable  900      9      180
canary  100      6      350
authored rollback gate: error_rate>2% OR p95_ms>300

IDENTITY/POLICY
teamA-dev: create PlatformDatabase in namespace team-a; no Secret reads
controller: manage backing databases for validated claims
claim admission: validate size, owner and retention; no image/security fields
workload admission: approved image digest + owner label + no privileged Pods

INCIDENT
minute deployment ready_pods request_failures queue_depth
0      old9       2          1/100            0
5      abc1       1          12/100           40
10     abc1       1          15/100           80
```

`example.invalid` and abbreviated digests are intentionally inert; the digest strings are not
valid deployable SHA-256 references. Do not copy this fixture into a real cluster.

## 1. Platform Architecture and Infrastructure —15%, three bullets

| Map ID | Official competency, paraphrased | Local evidence |
|---|---|---|
| C1.1 | Networking/storage/compute architecture practices | Draw tenant namespaces, service discovery, storage ownership, zones and scheduling; mark network and recovery boundaries. |
| C1.2 | Cost management/right-sizing/scaling | Compare requests, measured usage and failure headroom; write a justified adjustment rather than blindly shrinking requests. |
| C1.3 | Multi-tenant resource optimization | Reject A's quota breach, allow B's request if other checks pass, and preserve isolation/priority rather than pooling all tenants' rights. |

**Worked reasoning:** A requests3+2=5CPU, exceeding its4CPU quota even though global requested
capacity after both proposals is7CPU against8CPU total. Quota policy can reject a globally schedulable
change. B's1+1=2 fits quota, but scheduling, memory, topology and storage constraints still need checking.
If each worker Pod requests2CPU, four Pods fit total CPU in the two-node fixture, but only two fit
after a whole node is lost. Never budget four-replica peak capacity as one-node-failure capacity.

**Cost example:** two fictional nodes cost5 units/hour each. Consolidating to one saves5 units/hour
but removes zone/node redundancy and halvesCPU. Actual cloud pricing and savings are not established.
Use cost allocation by owner/team to identify waste without leaking one tenant's billing data to another.

**Changed-condition retry:** A's quota is raised to6, but its storage only attaches in Z1.
Can adding a Pod in Z2 meet the availability goal?
**Explained answer:** not necessarily. Passing quota does not make storage portable. Identify the
volume's topology/data replication/recovery properties, then choose a supported failover design or
state the availability gap. A scheduling workaround does not replicate data.

**Retrieval:** explain quota versus node capacity and replica versus failure domain without notes.
If either pair collapses into “more resources,” redo capsule A before stage2.

## 2. GitOps and Continuous Delivery —25%, three bullets

| Map ID | Official competency, paraphrased | Local evidence |
|---|---|---|
| C2.1 | GitOps application/infrastructure workflows | Reconcile desired `abc1` against `old9`; review diff, policy and observed health before declaring sync successful. |
| C2.2 | Kubernetes-integrated CI/CD pipelines | Draw source→tests→build→scan→signed digest→manifest review→reconcile→health verification; assign least-privilege identities. |
| C2.3 | Progressive delivery, blue/green or canary | Calculate separate stable/canary outcomes, apply stop gates and retain an actual rollback target. |

**Worked reasoning:** stable failures=9/900=1%; canary=6/100=6%.
Combined failures15/1000=1.5% hide the canary regression. Both6%>2% and350ms>300ms trigger
the fixture's rollback gate. Return traffic to healthy stable; stop promotion, preserve evidence,
and revert desired Git state or otherwise resolve reconciler intent. Changing live traffic alone
may be overwritten. A successful pipeline means checks ran, not that the user journey works.

**Changed-condition retry:** someone manually raises replicas from2 to3 during an incident,
but Git still requests2. **Answer:** the reconciler can restore2. Follow the platform's explicit
emergency-change/suspension procedure, record the change and reconcile reviewed Git intent afterward.
Do not silently disable reconciliation forever or claim a temporary live patch is durable.

**Cumulative retrieval:** canary fails only on Z2 and uses Z1-bound storage from stage1.
Would reverting the application image alone prove recovery?
**Answer:** no. Check placement/storage readiness and real user outcomes as well as image revision.
Separate application regression, infrastructure constraint and observation before choosing repair.

Tool-function map from C3: Argo/Flux are examples in the GitOps space, Tekton in pipeline
automation, Flagger in progressive delivery. This is orientation, not a promise of specific exam
commands or tool versions. A learner must be able to consult allowed help for unfamiliar tools.

## 3. Platform APIs and Self-Service Capabilities —25%, four bullets

| Map ID | Official competency, paraphrased | Local evidence |
|---|---|---|
| C3.1 | Design/create platform-service CRDs | Specify a namespaced database claim schema with size/owner/retention, allowed values and validation. |
| C3.2 | Self-service via platform APIs | Trace request→RBAC→admission→controller→provision→ready/failure status→consumer binding. |
| C3.3 | Operators for automation/integration | Write idempotent reconciliation, observed-generation handling, retry/backoff and cleanup ownership. |
| C3.4 | Automation frameworks for self-service | Compare controller-based desired state with a workflow/template runner; preserve the same policy, identity and audit contract. |

Inert API sketch:

```yaml
apiVersion: platform.example.invalid/v1
kind: PlatformDatabase
metadata:
  name: orders
  namespace: team-a
  generation: 4
spec:
  size: small
  owner: team-a
  retentionDays: 7
status:
  observedGeneration: 3
  conditions:
    - type: Ready
      status: "True"
```

**Worked reasoning:** generation4 is the requested version; status only observes3. Thus “Ready=True”
may describe the previous spec. Do not announce generation4 ready until the controller reports the
corresponding observation and conditions. Schema validation should reject unsupported `size=unlimited`;
the controller must still check policy and handle backend failure. A CRD without a controller only
stores API objects; it does not provision a database by magic.

**Keep the two API boundaries separate.** This database claim exposes `size`, `owner` and
`retentionDays`; it has **no image or Pod security fields**. In the example, users select a
supported size, not an arbitrary container image. The controller maps an accepted claim to a
trusted platform template and independently submits generated workload objects.

```text
teamA-dev -> PlatformDatabase claim request
          -> subject/namespace RBAC + claim schema/admission
          -> controller selects platform template and renders workload
          -> controller's workload RBAC + independent workload admission
          -> backing workload ready -> current-generation claim status

ILLUSTRATIVE CONTROLLER OUTPUT (not a deployable manifest)
kind=Deployment; namespace=team-a; owner_label=team-a
claim_identity=team-a/orders; source_generation=4
image=platform-selected approved digest; container_privileged=false
```

The controller's template/release configuration supplies image and security settings; they do not
come from nonexistent claim fields. Platform administrators change that template through reviewed
delivery. If a faulty/compromised controller submits an unapproved image or privileged Pod, the
workload boundary must reject it even when the original claim passed. Report that failure in the
claim's current-generation conditions; never translate “claim accepted” into “database ready.”

**Changed-condition retry:** provisioning succeeds, but the controller crashes before updating status.
**Answer:** on retry, discover/adopt the backing resource by stable claim identity; do not create a
second database. Set status for the current generation after verifying real state. Define deletion
and retention behaviour deliberately; finalizers must not be blindly removed to hide stuck cleanup.

**Cumulative retrieval:** team A tries requesting B's binding Secret through the new API.
**Answer:** namespace, subject authorization and ownership must be validated on the claim and
controller path. A privileged controller is a potential confused deputy; it must not convert an
untrusted caller-supplied reference into cross-tenant access. Recall quota and least privilege.

Crossplane is a curriculum example for platform control-plane provisioning; other automation
frameworks may fulfil similar contracts. Do not memorize a logo in place of reconciliation semantics.

## 4. Observability and Operations —20%, three bullets

| Map ID | Official competency, paraphrased | Local evidence |
|---|---|---|
| C4.1 | Monitoring/alerts/logging/tracing | Define API success, ready latency, reconciler errors and developer journey signals; correlate IDs without leaking Secrets. |
| C4.2 | Deployment metrics/performance indicators | Calculate failure rates and recovery time for defined populations; measure lead time and failed-change outcomes, not deployment count alone. |
| C4.3 | Diagnose/remediate incidents | Build a timeline from the supplied readiness/failure/queue rows, test a hypothesis, repair narrowly and verify user recovery. |

**Worked reasoning:** at5min, ready Pods fall2→1 while failures rise1%→12% and queue40; at10min
queue80 and failures15%. This is correlated evidence, not proof of cause. Inspect why the second
Pod is unready, whether the Service includes healthy endpoints, and the relevant deployment/policy
changes. A healthy API process and a synced Git revision do not prove a usable self-service platform.

Define a fictional SLO of99% successful provisioning in a window of1000 requests. Error allowance
is10 requests. Twenty failures consume200% of that allowance. This arithmetic needs complete
request accounting; trace samples or only completed-success counters are not the denominator.
Use Prometheus/Grafana for metric/visualization concepts and OpenTelemetry/Jaeger for telemetry/
trace concepts as example tools, without assuming these are the only valid implementations.

**Changed-condition retry:** rollback returns two ready Pods but failures remain15%.
**Answer:** do not declare recovery from readiness alone. Follow downstream database/network/queue
and client outcomes; stale claims, unhealthy dependencies or saturated queues can persist after
the deployment is reverted. Verify the affected user journey and compare the same time/window.

**Cumulative retrieval:** a controller's old `Ready=True` survives a failed new request; dashboards
count it as success. **Answer:** join readiness to observed generation and define the correct
provisioning population. Fix the measurement contract from stage3 before celebrating the SLO.

## 5. Security and Policy Enforcement —15%, five bullets

| Map ID | Official competency, paraphrased | Local evidence |
|---|---|---|
| C5.1 | Secure service-to-service communication | Draw workload identities, trust roots, encryption and authorization; mTLS peer identity alone does not grant every action. |
| C5.2 | RBAC/security across platform resources | Grant teamA-dev only scoped claim verbs; isolate controller permissions and block Secret discovery. |
| C5.3 | Audit/compliance evidence, including SBOM | Retain actor/request/revision/policy/decision/outcome with access/retention; link an SBOM to the exact image digest. |
| C5.4 | Policy engines/admission governance | Evaluate owner/image/privileged rules consistently, test deny/allow cases and define safe exception handling. |
| C5.5 | Pipeline security/compliance checks | Make scanning/signature/policy results promotion gates; assess vulnerabilities in the actual built digest, not a different tag. |

**Claim request checks** — evaluate the caller and fields actually present on `PlatformDatabase`:

```text
request actor       namespace spec.owner spec.size retentionDays expected
Q1      teamA-dev   team-a    team-a    small     7             accept claim, not ready
Q2      teamA-dev   team-b    team-b    small     7             deny: caller namespace scope
Q3      teamA-dev   team-a    missing   small     7             deny: required owner
Q4      teamA-dev   team-a    team-a    unlimited 7             deny: unsupported size
Q5      teamA-dev   team-a    team-a    small     -1            deny: retention validation
```

These teaching rules require a matching owner, supported size and nonnegative allowed retention.
Real schemas must specify their full approved retention range. Quota/capacity checks remain separate
platform gates; Q1 does not bypass them or grant Secret access.

**Generated workload checks** — separately evaluate the controller's request and rendered workload:

```text
request actor      namespace owner_label image_approved container_privileged expected
W1      controller team-a    team-a     yes            false                admit workload
W2      controller team-a    missing    yes            false                deny: owner rule
W3      controller team-a    team-a     yes            true                 deny: privileged
W4      controller team-a    team-a     no             false                deny: image/provenance
```

W1 assumes the controller's RBAC allows that operation. Workload admission is evaluated on actual
Pod specifications/templates under the platform's policy, including resulting Pods as applicable.
Even an accepted Q1 can produce rejected W3/W4 after a controller/template defect. Neither
claim validation nor controller privilege exempts generated workloads from policy. Admitting W1
still does not establish backend readiness; verify generation-specific observed state.

An SBOM inventories components; it neither proves absence of vulnerabilities nor proves that the
running Pod uses that artifact. Bind provenance/evidence to immutable digests and verify deployment.
Istio/Linkerd are service-mesh examples; OPA/Gatekeeper/Kyverno are policy examples named in C3.
OpenCost is a cost-management example. They are not independent domain requirements.

**Changed-condition retry:** a policy webhook is unavailable while an urgent security fix is needed.
**Answer:** inspect the documented failure policy and authorized break-glass path. Neither
“allow everything” nor “stop all services” is universally correct. Use scoped, time-bounded,
approved exceptions with audit/rollback, keep existing workloads and new admission decisions distinct,
and remove exceptions after validating the fix. Do not manufacture a live bypass from this exercise.

## Cumulative capstone and retrieval/revision

A developer submits generation5 of `orders` using a supported size that maps to2extraCPU:
A's3+2=5would exceed its4CPUquota. Separately, a faulty controller template renders an unapproved workload image. Git says2
replicas, an operator changed live to3, status observes4, and dashboards look green.
Explain the next decisions without notes.

**Answer:** hold the capacity request at the quota/resource gate; independently reject any generated
workload carrying the unapproved image at workload admission. The claim itself has no image field.
Do not treat observed4 as generation5 success; reconcile emergency replica intent through the
approved GitOps procedure; diagnose readiness/user outcomes with a complete population; preserve
claim identity to avoid duplicate provisioning. Increasing capacity does not waive authorization.

After each stage, reconstruct one map row and its worked failure from memory. At the next session
mix an earlier row into a changed-condition exercise; after a week solve the capstone with a different
quota or node failure. Keep a revision log of incorrect assumptions and the evidence that corrected
them. Revisit capsule definitions when you cannot explain the causal mechanism in plain English.

Retain an18-row coverage card, topology/quota plan, GitOps diff/rollback, API schema/state diagram,
incident timeline/SLI and security decision matrix. C4 publishes64% for the real exam; this small
paper set is not a mock score predictor. Remaining gaps include hands-on command execution, allowed
exam-resource familiarity, product versions, timed recovery and real simulator practice if later
authorized. No cluster, install, account, simulator or paid resource was used here.
