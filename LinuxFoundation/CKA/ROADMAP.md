# Learning Certified Kubernetes Administrator (CKA)

[Credential/cost boundary](README.md) · [Sources](SOURCES.md)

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
    R01["Outcome and route"]
    R02["Local refresher"]
    R03["Blueprint-to-teaching map"]
    R04["Stage 1 — Cluster Architecture, Installation #amp; Configuration — 25%"]
    R05["Stage 2 — Workloads #amp; Scheduling — 15%"]
    R06["Stage 3 — Services #amp; Networking — 20%"]
    R07["Stage 4 — Storage — 10%"]
    R08["Stage 5 — Troubleshooting — 30%"]
    R09["Worked decision — trace before choosing"]
    R10["Changed-condition retry"]
    R11["Original exercises — attempt before answers"]
    R12["No-spend practice"]
    R13["Revision and local returning-reader route"]
    R14["Study pacing and readiness evidence"]
    R15["Explained answers"]
    R16["Cross-roadmap retrieval"]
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
    click R01 "#outcome-and-route"
    click R02 "#local-refresher"
    click R03 "#blueprint-to-teaching-map"
    click R04 "#stage-1--cluster-architecture-installation--configuration--25"
    click R05 "#stage-2--workloads--scheduling--15"
    click R06 "#stage-3--services--networking--20"
    click R07 "#stage-4--storage--10"
    click R08 "#stage-5--troubleshooting--30"
    click R09 "#worked-decision--trace-before-choosing"
    click R10 "#changed-condition-retry"
    click R11 "#original-exercises--attempt-before-answers"
    click R12 "#no-spend-practice"
    click R13 "#revision-and-local-returning-reader-route"
    click R14 "#study-pacing-and-readiness-evidence"
    click R15 "#explained-answers"
    click R16 "#cross-roadmap-retrieval"
```

**Text route and direct section links:**

1. [Outcome and route](#outcome-and-route)
2. [Local refresher](#local-refresher)
3. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
4. [Stage 1 — Cluster Architecture, Installation & Configuration — 25%](#stage-1--cluster-architecture-installation--configuration--25)
5. [Stage 2 — Workloads & Scheduling — 15%](#stage-2--workloads--scheduling--15)
6. [Stage 3 — Services & Networking — 20%](#stage-3--services--networking--20)
7. [Stage 4 — Storage — 10%](#stage-4--storage--10)
8. [Stage 5 — Troubleshooting — 30%](#stage-5--troubleshooting--30)
9. [Worked decision — trace before choosing](#worked-decision--trace-before-choosing)
10. [Changed-condition retry](#changed-condition-retry)
11. [Original exercises — attempt before answers](#original-exercises--attempt-before-answers)
12. [No-spend practice](#no-spend-practice)
13. [Revision and local returning-reader route](#revision-and-local-returning-reader-route)
14. [Study pacing and readiness evidence](#study-pacing-and-readiness-evidence)
15. [Explained answers](#explained-answers)
16. [Cross-roadmap retrieval](#cross-roadmap-retrieval)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Outcome and route

You should be able to explain and defend core platform operations: the reliability and recoverability underneath cloud-native AI services. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Local relationship capsule — container, Pod, node and namespace

A **container** runs an application's processes in an isolated environment. A **Pod** groups one or more containers that share a network address and can share storage; Kubernetes schedules them together onto one **node**, a physical or virtual machine. A node can host many Pods. A **namespace** scopes the names and access rules of many Kubernetes objects, including Pods; it is not a machine. Pods in different namespaces can share a node, so a namespace alone does not guarantee network or security isolation.

### Prerequisite cards — who makes which decision?

- **Control plane:** the cluster's management components. The API server accepts authorized requests, etcd persists cluster state and controllers work toward declared goals. Workers execute application Pods.
- **Scheduler:** the control-plane component that chooses an eligible node for an unscheduled Pod. It checks requested resources and placement constraints; it does not create physical CPU capacity.
- **RBAC verb/resource:** RBAC means role-based access control. A verb is an action such as `get` or `list`; a resource is an API object category such as `pods`. Allowing `get` on `pods` does not mean “may do anything on the node.”
- **Overlay:** a small, environment-specific customization applied over shared base manifests. Kustomize can overlay “staging uses two replicas” without copying the entire production configuration. The rendered result, not only the patch file, is what Kubernetes evaluates.
- **CPU request:** scheduling demand. `1000m` means one CPU; `1500m` is 1.5 CPUs. Allocatable capacity is the amount the node makes available to workloads after reservations.

### Filled first-ten-minute example

**Actor:** Ishan, a fictional namespace operator. **Request:** create a summarizer Deployment whose Pods request `1500m` CPU. **State and owner:** the API server stores an authorized desired replica count; controllers create Pods and the scheduler selects nodes. **Failure:** a Pod stays Pending because neither remaining node has 1.5 allocatable CPUs free. **Check:** a scheduling event should explain insufficient eligible capacity; application logs may not exist because the container has not started. In the first ten minutes, draw API server → controller → scheduler → worker and write “permission,” “desired count,” “placement” and “execution” beside the responsible step. Do not repair a placement failure by granting more RBAC permissions.

A request is scheduler accounting, a limit is an execution boundary, and allocatable is capacity left for workloads after reservations. etcd is control-plane state, not an application database backup. A namespace scopes many objects but is not a virtual cluster or automatic security boundary. CPU units use 1000m (one thousand millicpu) for one CPU; 1500m therefore means 1.5 CPUs of requested scheduling capacity.

**First ten minutes:** Write the refresher terms on one page. Draw an actor, a request, the component that owns the state and a failure boundary. Label what you know versus what needs verification. If any term remains unclear, keep its plain-language definition next to your diagram; no prior roadmap completion is assumed.

```mermaid
flowchart TD
    A[Purpose and constraints] --> B[Identify state and responsible owner]
    B --> C[Choose a mechanism and explain its limits]
    C --> D[Predict and check observable evidence]
    D --> E[Change one important condition]
    E --> B
```

This is the learning/decision loop, not a claim that every provider product has this architecture. The backward arrow means revise assumptions when conditions change.

## Blueprint-to-teaching map

The stage titles retain official domain names, weights or subskill ranges where recovered. Their prose and exercises are original teaching, not copied exam questions. S1 and the additional blueprint source in SOURCES establish scope; explicit access gaps remain gaps, not completed audits.

## Stage 1 — Cluster Architecture, Installation & Configuration — 25%

**Question:** What decision does this part of the blueprint help you make?

The control plane stores desired state and authorizes requests; worker nodes execute Pods. RBAC grants verbs on resource types, not Linux permissions. kubeadm coordinates bootstrap and lifecycle work but does not replace planning a highly available control plane. CNI connects Pod networks, CSI integrates storage and CRI integrates runtimes. CRDs add API types; operators reconcile them. Helm packages resources and Kustomize overlays configuration.

**Do and check:** Sketch a three-control-plane design and its etcd dependency. Assign a read-only namespace role, list upgrade checks, and compare rendering a Helm chart with applying a Kustomize overlay.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Workloads & Scheduling — 15%

**Question:** What decision does this part of the blueprint help you make?

A Deployment rolls ReplicaSets forward and can roll back a bad Pod template. Requests influence placement; limits constrain execution. Affinity and admission decisions can make a Pod unschedulable even when a machine exists. ConfigMaps carry configuration and Secrets carry sensitive values, but Secrets are not automatically an end-to-end secret-management strategy. Autoscaling needs metrics and available capacity.

**Do and check:** Given two 2-CPU nodes, place three Pods requesting 1500m CPU each; show why one stays Pending. Then add configuration and explain what triggers a rollout.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/scheduling-eviction/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Services & Networking — 20%

**Question:** What decision does this part of the blueprint help you make?

A Service maps a stable name to matching ready backends. ClusterIP, NodePort and LoadBalancer expose different boundaries. Ingress resources require a controller; Gateway API also requires a suitable implementation. CoreDNS provides discovery. NetworkPolicy only works when the network implementation enforces it, and allowing one direction may not establish all needed DNS and return paths.

**Do and check:** Trace client to gateway/controller to Service to endpoint to Pod. Break one selector and one DNS allowance separately and name the evidence that distinguishes them.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/services-networking/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Storage — 10%

**Question:** What decision does this part of the blueprint help you make?

A PersistentVolume is available storage; a PersistentVolumeClaim requests it; a StorageClass defines provisioning behavior. Access modes and topology restrict where a volume can mount. A reclaim policy governs storage lifecycle after release, not whether the application makes consistent backups. Dynamic provisioning can still fail because capacity or the driver is missing.

**Do and check:** Predict the outcomes of deleting a claim under Retain versus Delete using fictional objects only. Add a recovery plan for accidental application-level deletion.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/storage/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Troubleshooting — 30%

**Question:** What decision does this part of the blueprint help you make?

Work from symptoms toward the owner: node condition, control-plane component, scheduler event, container output, resource usage and network path. A Pending Pod differs from a crashing container. Events explain admission or scheduling failures; logs explain application behavior. A rollback is safe only when state and compatibility permit it. Record the original evidence before changing the system.

**Do and check:** Build a decision tree separating Pending, CrashLoopBackOff, failed readiness and empty Service endpoints; attach one read-only observation to each branch.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/tasks/debug/debug-cluster/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

Three summarizer Pods request 1500m CPU each. Two nodes expose 2000m allocatable each. One Pod fits per node, leaving the third Pending even though aggregate free CPU is 1000m. The architect checks scheduling events, rejects adding a replica as a capacity fix and considers reducing measured requests or adding appropriate capacity. The check is per-node feasibility, not total cluster arithmetic alone.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now a Pod also requires a volume confined to zone A while free capacity is only in zone B. CPU is no longer the sole constraint. Recompute feasible node intersection: resources AND topology AND affinity AND volume compatibility. Preserve data; do not remove a volume constraint merely to make the scheduler green.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Placement, storage and discovery**

A Pod requests 1500m CPU and a volume restricted to zone A. Node A has only 1000m free; node B has 2000m free but is in zone B. Its Service selector is correct, yet there are no ready endpoints. Should you change the Service, the volume's data location or the workload/capacity plan? Explain the placement calculation, a safe next action and which backup an etcd snapshot does not replace.

<a id="q1"></a>
**[Q1](#answer-q1) — Can a successful etcd snapshot restore an application's external database?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Why can a Service still fail after you fix DNS?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Use a paper scheduler with node allocatable CPU/memory, Pod requests, affinity and volume-zone columns. Try placements and write the rejecting condition. If you already own a disposable local cluster, optional read-only commands are kubectl get nodes, kubectl get pods -A and kubectl describe pod NAME -n NAMESPACE. Check the context first; do not run against work or production. No cluster creation or installation is required here.

**Stop rule:** if a step asks for payment details, a cloud account, software installation, a public endpoint, real data or privileged access, stop and use the paper version. 'Free tier' is not a hard spend cap. Read-only commands are only optional examples for a pre-existing, owned disposable environment, not executed results.

## Revision and local returning-reader route

After the first session, write three cards: a term you confused, a decision you could not justify and a failure you misdiagnosed. On the next day, rebuild the diagram without notes. After about a week, redo the changed-condition retry. After a longer gap, begin here at the refresher rather than assuming the previous guide is retained.

Keep a small mistake log with date, incorrect prediction, evidence, corrected mechanism and a new test case. Review weak stages more often; stop rereading what you can already explain. Compare two related terms in each revision session and say what observation distinguishes them.

## Study pacing and readiness evidence

Suggested planning, not a pass promise: take one or two stages per week at roughly four to six focused hours weekly; beginners may need extra weeks for the refresher and terminology. This is a starting cadence, not a validated completion-time estimate. Split dense domains into separate sessions and repeat until the evidence is reproducible.

Readiness means you can produce every stage artifact, explain each worked decision without copying, handle the changed condition, and answer the exercises with reasons. For practical exams, paper reasoning is not enough: separately obtain authorized disposable hands-on practice before booking. For knowledge exams, use current official sample questions and blueprint to find gaps; these few exercises do not cover every exam item or predict a score.

Immediately before any booking, re-read the current official blueprint and compare its subskills to your artifacts; record additions, retired items and unresolved gaps. Reconfirm eligibility, permitted resources, exam delivery, fees, tax and maintenance rather than using this dated guide as a checkout quote.

## Explained answers

<a id="answer-mixed-case"></a>
**[Mixed-stage answer](#mixed-case):** No node satisfies both constraints: A lacks CPU and B fails volume topology. The empty Service is a consequence of no ready backend, not evidence that its selector is wrong. Inspect scheduling/volume events, then propose compatible zone-A capacity or a justified, measured request change. Moving persistent data requires a separately designed migration/recovery plan; dropping topology constraints blindly can lose access to the data. An etcd snapshot protects control-plane state, not the application's volume or external database contents. Recheck readiness/endpoints only after a compatible Pod can run.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. It protects Kubernetes control-plane state; database-consistent backup and restoration are separate responsibilities.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** DNS only resolves the name. Selectors, readiness, target ports, policies and the actual application can still break the path.

## Cross-roadmap retrieval

[CKS](../CKS/README.md) requires the CKA exam pass; [Terraform Associate](../../HashiCorp/TerraformAssociate/README.md) adds infrastructure lifecycle, not replacement for operational competence.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
