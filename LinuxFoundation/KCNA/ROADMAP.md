# Learning Kubernetes and Cloud Native Associate (KCNA)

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
    R04["Stage 1 — Kubernetes Fundamentals — 44%"]
    R05["Stage 2 — Container Orchestration — 28%"]
    R06["Stage 3 — Cloud Native Application Delivery — 16%"]
    R07["Stage 4 — Cloud Native Architecture — 12%"]
    R08["Worked decision — trace before choosing"]
    R09["Changed-condition retry"]
    R10["Original exercises — attempt before answers"]
    R11["No-spend practice"]
    R12["Revision and local returning-reader route"]
    R13["Study pacing and readiness evidence"]
    R14["Explained answers"]
    R15["Cross-roadmap retrieval"]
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
    R15 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#outcome-and-route"
    click R02 "#local-refresher"
    click R03 "#blueprint-to-teaching-map"
    click R04 "#stage-1--kubernetes-fundamentals--44"
    click R05 "#stage-2--container-orchestration--28"
    click R06 "#stage-3--cloud-native-application-delivery--16"
    click R07 "#stage-4--cloud-native-architecture--12"
    click R08 "#worked-decision--trace-before-choosing"
    click R09 "#changed-condition-retry"
    click R10 "#original-exercises--attempt-before-answers"
    click R11 "#no-spend-practice"
    click R12 "#revision-and-local-returning-reader-route"
    click R13 "#study-pacing-and-readiness-evidence"
    click R14 "#explained-answers"
    click R15 "#cross-roadmap-retrieval"
```

**Text route and direct section links:**

1. [Outcome and route](#outcome-and-route)
2. [Local refresher](#local-refresher)
3. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
4. [Stage 1 — Kubernetes Fundamentals — 44%](#stage-1--kubernetes-fundamentals--44)
5. [Stage 2 — Container Orchestration — 28%](#stage-2--container-orchestration--28)
6. [Stage 3 — Cloud Native Application Delivery — 16%](#stage-3--cloud-native-application-delivery--16)
7. [Stage 4 — Cloud Native Architecture — 12%](#stage-4--cloud-native-architecture--12)
8. [Worked decision — trace before choosing](#worked-decision--trace-before-choosing)
9. [Changed-condition retry](#changed-condition-retry)
10. [Original exercises — attempt before answers](#original-exercises--attempt-before-answers)
11. [No-spend practice](#no-spend-practice)
12. [Revision and local returning-reader route](#revision-and-local-returning-reader-route)
13. [Study pacing and readiness evidence](#study-pacing-and-readiness-evidence)
14. [Explained answers](#explained-answers)
15. [Cross-roadmap retrieval](#cross-roadmap-retrieval)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Outcome and route

You should be able to explain and defend foundational cloud-native vocabulary for choosing and explaining an AI-serving platform. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — start here

- **Kernel:** the operating-system core that manages memory, processes and devices. Containers on a host normally share that host's kernel; they do not each bring a separate kernel as a virtual machine does.
- **API server:** the Kubernetes front door for reading and changing cluster objects. An API is a defined way for software to request an operation. The API server records accepted desired state; it does not itself run your application.
- **Label and selector:** a label is metadata such as `app: summary` on a Pod. A selector is a matching rule such as “choose Pods with app=summary.” A Service with a different selector will not discover that Pod.
- **Port:** a numbered network conversation endpoint at a host/address, such as a process listening on TCP 8080. A Service can accept port 80 and forward to a different target port, 8080. Neither number means that a process is actually listening.

### Filled first-ten-minute example

**Actor:** Mina, the fictional application owner. **Request:** “Make my summarizer reachable after a Pod is replaced.” **State and owner:** Mina declares two replicas in a Deployment and `app: summary` on the Pod template; controllers own reconciliation. A Service selects `app=summary` and forwards port 80 to application port 8080. **Failure:** one replacement Pod has been mislabeled `app: summarizer`, while the other replica remains healthy, Ready (able to accept traffic) and correctly labeled `app: summary`. The replacement is excluded from selection, but the surviving matching replica keeps serving; capacity is reduced, not necessarily lost entirely. **Check:** compare the exact selector, each Pod's label and readiness before blaming the network. Correct the inconsistent label/template source, not a remembered Pod IP. For your first action, copy the selector and both replicas' key/value pairs onto paper and draw the port-80-to-port-8080 arrow only to the healthy match. The expected conclusion is “replacement excluded; surviving replica keeps serving,” not “no backend” or “the cluster is down.”

A node is a machine; a Pod is a scheduling unit; a Deployment owns replacement replicas; a Service selects Pods by labels. Declarative means writing the wanted result, while reconciliation repeatedly tries to approach it. Rebuild this chain without memorizing product logos.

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

## Stage 1 — Kubernetes Fundamentals — 44%

**Question:** What decision does this part of the blueprint help you make?

A container packages a process and its dependencies; it is not a virtual machine with a separate kernel. A Pod groups containers sharing networking and lifecycle. The API server accepts desired state, controllers reconcile it, the scheduler selects a node and the kubelet runs containers. Administration means observing and safely changing this state, not SSH-editing a running container.

**Do and check:** Draw those five actors. Trace a Deployment asking for two replicas, then one node disappearing. Explain why the replacement Pod may have a different address.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/overview/components/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Container Orchestration — 28%

**Question:** What decision does this part of the blueprint help you make?

Scheduling answers where work runs; networking answers how it is reached. A Service gives changing Pods a stable discovery point. Persistent volumes separate durable data from replaceable Pods. Authentication establishes an identity; authorization limits what that identity can do. Diagnose in layers: object state, scheduling event, container log, Service selection, then network path.

**Do and check:** Build a paper table with Pod labels, Service selector, container port and claim name. Deliberately mismatch a label and predict which path fails.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/services-networking/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Cloud Native Application Delivery — 16%

**Question:** What decision does this part of the blueprint help you make?

An image is an immutable build artifact; a deployment declares how copies are rolled out. Continuous integration tests a proposed change, while delivery prepares or performs a release. A failed release should be reversible and observable. Debugging requires evidence about the running version, not confidence that the source repository looks correct.

**Do and check:** Describe a release from image digest to Pod readiness. Place a test, a deployment decision and a rollback check on the path.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Cloud Native Architecture — 12%

**Question:** What decision does this part of the blueprint help you make?

Metrics summarize quantities, logs record events and traces connect a request across components. Elasticity is useful only when demand, capacity and state are understood. The cloud-native ecosystem contains complementary projects; membership in CNCF is not proof that a tool fits your workload. Community participation includes documentation, issues and governance, not only code.

**Do and check:** For a fictional inference API, choose one latency metric, one error log and one trace boundary; state what each cannot prove.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/cluster-administration/observability/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional document-summary API runs two Pods. The architect first rejects putting client traffic directly onto Pod IPs because replacement changes those IPs. A Service selects app=summary; a Deployment replaces failed replicas. Model files live on an explicitly chosen durable store, not an assumed permanent container filesystem. The observable result is continued discovery after replacement, not a guarantee of zero lost requests.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now both replicas sit on one failed node. A second replica alone did not create fault-domain independence. Add placement constraints and enough surviving capacity to the design, then revisit the storage dependency. Explain why orchestration cannot manufacture unavailable capacity.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Selection, replacement and evidence**

Two summary Pods listen on 8080 and are labeled `app=summary`. A Service forwards 80 to 8080 but selects `app=api`. One node then fails. Explain (1) why two replicas did not make this Service work even before the failure, (2) which component family should replace a lost managed Pod, and (3) what extra condition is needed for replacement to help availability. Name one useful observation rather than proposing a new product.

<a id="q1"></a>
**[Q1](#answer-q1) — Does restarting a Pod guarantee the old local model cache survives?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — A Service has no ready endpoints. Should you buy a load balancer first?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

On paper create three object cards: Deployment, Pod and Service. Move the Pod card to another node and change its IP. Recompute discovery using labels. Expected result: Service identity stays stable if a ready matching Pod remains. This is free and does not require software, an account or cloud access.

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
**[Mixed-stage answer](#mixed-case):** The selector matches neither Pod, so a healthy listening process is not enough. Correct the declared selector or labels to the intended common value and inspect matching ready endpoints. The Deployment's controller/reconciliation chain seeks the desired replica count after loss; the scheduler still needs a surviving feasible node with capacity, and storage/network dependencies must work. More replicas on the same failed machine cannot restore service. Endpoint membership and scheduling events distinguish selection failure from lack of replacement capacity; adding a load balancer solves neither.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. Container and ephemeral Pod storage are replaceable; explicitly design persistence or a repeatable download/cache rebuild.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. Check selector-to-label matching and readiness before the outer networking layer; a load balancer cannot create healthy backends.

## Cross-roadmap retrieval

[CKAD](../CKAD/README.md) applies workload delivery; [CKA](../CKA/README.md) adds cluster operation. Paid exams are optional; carry the object diagram, not an assumed pass.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
