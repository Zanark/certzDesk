# Learning Kubernetes and Cloud Native Security Associate (KCSA)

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
    R04["Stage 1 — Overview of Cloud Native Security — 14%"]
    R05["Stage 2 — Kubernetes Cluster Component Security — 22%"]
    R06["Stage 3 — Kubernetes Security Fundamentals — 22%"]
    R07["Stage 4 — Kubernetes Threat Model — 16%"]
    R08["Stage 5 — Platform Security — 16%"]
    R09["Stage 6 — Compliance and Security Frameworks — 10%"]
    R10["Worked decision — trace before choosing"]
    R11["Changed-condition retry"]
    R12["Original exercises — attempt before answers"]
    R13["No-spend practice"]
    R14["Revision and local returning-reader route"]
    R15["Study pacing and readiness evidence"]
    R16["Explained answers"]
    R17["Cross-roadmap retrieval"]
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
    R16 --> R17
    R17 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#outcome-and-route"
    click R02 "#local-refresher"
    click R03 "#blueprint-to-teaching-map"
    click R04 "#stage-1--overview-of-cloud-native-security--14"
    click R05 "#stage-2--kubernetes-cluster-component-security--22"
    click R06 "#stage-3--kubernetes-security-fundamentals--22"
    click R07 "#stage-4--kubernetes-threat-model--16"
    click R08 "#stage-5--platform-security--16"
    click R09 "#stage-6--compliance-and-security-frameworks--10"
    click R10 "#worked-decision--trace-before-choosing"
    click R11 "#changed-condition-retry"
    click R12 "#original-exercises--attempt-before-answers"
    click R13 "#no-spend-practice"
    click R14 "#revision-and-local-returning-reader-route"
    click R15 "#study-pacing-and-readiness-evidence"
    click R16 "#explained-answers"
    click R17 "#cross-roadmap-retrieval"
```

**Text route and direct section links:**

1. [Outcome and route](#outcome-and-route)
2. [Local refresher](#local-refresher)
3. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
4. [Stage 1 — Overview of Cloud Native Security — 14%](#stage-1--overview-of-cloud-native-security--14)
5. [Stage 2 — Kubernetes Cluster Component Security — 22%](#stage-2--kubernetes-cluster-component-security--22)
6. [Stage 3 — Kubernetes Security Fundamentals — 22%](#stage-3--kubernetes-security-fundamentals--22)
7. [Stage 4 — Kubernetes Threat Model — 16%](#stage-4--kubernetes-threat-model--16)
8. [Stage 5 — Platform Security — 16%](#stage-5--platform-security--16)
9. [Stage 6 — Compliance and Security Frameworks — 10%](#stage-6--compliance-and-security-frameworks--10)
10. [Worked decision — trace before choosing](#worked-decision--trace-before-choosing)
11. [Changed-condition retry](#changed-condition-retry)
12. [Original exercises — attempt before answers](#original-exercises--attempt-before-answers)
13. [No-spend practice](#no-spend-practice)
14. [Revision and local returning-reader route](#revision-and-local-returning-reader-route)
15. [Study pacing and readiness evidence](#study-pacing-and-readiness-evidence)
16. [Explained answers](#explained-answers)
17. [Cross-roadmap retrieval](#cross-roadmap-retrieval)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Outcome and route

You should be able to explain and defend foundational threat and control vocabulary before Kubernetes/AI-platform security specialization. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Local relationship capsule — container, Pod, node and namespace

A **container** runs an application's processes in an isolated environment. A **Pod** groups one or more containers that share a network address and can share storage; Kubernetes schedules them together onto one **node**, a physical or virtual machine. A node can host many Pods. A **namespace** scopes the names and access rules of many Kubernetes objects, including Pods; it is not a machine. Pods in different namespaces can share a node, so a namespace alone does not guarantee network or security isolation.

### Prerequisite cards — four layers, not four product names

- **Cloud:** the underlying provider accounts, machines, networks and services. A stolen cloud administrator identity may change the infrastructure below Kubernetes.
- **Cluster:** the cooperating Kubernetes control-plane and worker machines. Its API permissions and configuration govern shared platform behavior.
- **Container:** an isolated process environment on a machine. It shares important host-kernel surfaces and is not automatically equivalent to a separate machine.
- **Code:** the application logic and dependencies running inside that environment. An application can expose data even when infrastructure is correctly configured.
- **Privileged Pod/container:** a Pod can request containers with highly elevated host access, for example `securityContext.privileged: true`. That is much broader than permission to read one application file. “Privileged” is about authority, not whether the workload is important.

### Filled first-ten-minute example

**Actor:** a fictional summary worker's service identity. **Request:** read one model-configuration Secret. **State and owner:** the platform owner controls cluster permissions; the application owner controls which configuration the code consumes. **Failure:** the identity can list every namespace's Secrets, and the Pod also requests privileged execution without needing host access. **Check:** narrow the API permission to the required object/scope and remove the unjustified host privilege; these are two separate controls. For the first ten minutes, write four boxes labeled cloud, cluster, container and code. Put account access, Secret permissions, privileged execution and accidental secret logging into the appropriate boxes. No test attack is needed to see that a private cloud does not repair the other three layers.

A trust boundary separates actors or components with different authority. A policy says what is permitted; enforcement is the mechanism making it true; evidence is how you check it. A namespace is organization/scoping, not guaranteed hostile-tenant isolation.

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

## Stage 1 — Overview of Cloud Native Security — 14%

**Question:** What decision does this part of the blueprint help you make?

The 4Cs connect cloud, cluster, container and code security. Controls owned by a cloud provider do not eliminate customer workload risk. Artifact repositories and image contents form a supply-chain boundary. Isolation reduces possible impact only under explicit trust assumptions; a control framework organizes questions rather than executing controls.

**Do and check:** Assign one owner and one failure to each C for a fictional document assistant. Distinguish provider evidence from application evidence.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Kubernetes Cluster Component Security — 22%

**Question:** What decision does this part of the blueprint help you make?

The API server is the entry point, etcd stores cluster state, controllers reconcile and the scheduler places Pods. Kubelet, runtime, kube-proxy, networking, clients and storage each introduce identities and connections. Exposing a kubelet endpoint creates a different risk from exposing a user-facing Service.

**Do and check:** Draw every component and identify which store contains Secrets and which node component starts containers. Explain certificate protection at each administrative boundary.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/overview/components/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Kubernetes Security Fundamentals — 22%

**Question:** What decision does this part of the blueprint help you make?

Authentication identifies the caller; authorization decides allowed actions; Pod Security admission validates acceptable Pod settings. Secrets handling, segmentation, audit logging and NetworkPolicy protect different paths. An allow rule does not encrypt a connection, and base64 encoding does not protect a secret from a reader.

**Do and check:** Follow a request to create a privileged Pod through the three gates and predict the result when identity is valid but admission rejects it.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/controlling-access/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Kubernetes Threat Model — 16%

**Question:** What decision does this part of the blueprint help you make?

Data-flow diagrams reveal trust crossings. Persistence, denial of service, malicious execution, network attackers, sensitive-data access and privilege escalation have different goals. Threat modeling asks what an attacker can reach from a starting position; it is not an invitation to test unauthorized systems.

**Do and check:** Start with a stolen namespace credential and list reachable objects under a fake read-only role. Separate possible data disclosure from unsupported claims of node takeover.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/security-checklist/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Platform Security — 16%

**Question:** What decision does this part of the blueprint help you make?

Supply-chain validation, registry policy and admission control act before execution. Observability detects behavior later. PKI manages trust in certificate-bearing identities; a service mesh can help secure service traffic but adds operational trust and complexity. Connectivity must remain narrow enough to explain.

**Do and check:** Compare image signing, TLS and an audit log: write the specific assertion each supports and one important assertion it does not.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 6 — Compliance and Security Frameworks — 10%

**Question:** What decision does this part of the blueprint help you make?

Compliance evidence should connect a control requirement to implementation, ownership and a repeatable check. Threat-modeling frameworks support structured analysis; automation reduces repeated work but can repeat a bad policy quickly. Supply-chain compliance includes dependencies and build identities, not only a final scan report.

**Do and check:** Create three rows: control, responsible owner and evidence freshness. Mark a screenshot from last year as stale rather than treating it as proof of today's state.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/security-checklist/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A new AI team assumes its managed Kubernetes provider secures every Secret. Trace provider control-plane responsibility versus the team's RBAC, application logging and mounted credentials. Restrict readers and prevent secrets from entering logs. Evidence must include both platform configuration and application behavior; the managed-service label cannot prove either.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now two teams are mutually untrusted. Reusing the same namespace design with more RBAC entries is insufficient. Revisit network, node, admission and storage boundaries, escalation paths and whether stronger isolation or separate clusters are justified. Explain the operational cost as well as the benefit.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — A secure image in an unsafe platform**

A signed summary image runs in a privileged container. Its identity can read all Secrets, and the operator shows yesterday's clean image scan as proof of safety. Map the risks to the 4Cs, choose two controls at different boundaries and name evidence for each. Explain what the scan and signature do not establish.

<a id="q1"></a>
**[Q1](#answer-q1) — Is Kubernetes Secret encoding encryption?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Does a framework compliance statement prove every Pod is safe?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Use blank cards for cloud, API server, etcd, node and Pod. Add one fictional identity and trace only its permitted reads/writes. Add a malicious intent card without executing an attack. Expected result: a bounded impact statement plus explicit unknowns, not an invented exploit.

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
**[Mixed-stage answer](#mixed-case):** Signing/scanning concerns artifact provenance and known image contents, not all runtime or cluster permissions. Unnecessary privileged execution expands the container-to-host boundary; a restrictive Pod admission/security configuration should reject it, with a denied synthetic fixture as evidence. Broad Secret reads are a cluster identity/authorization issue; a narrowly scoped role and a permitted-versus-denied access matrix demonstrate the intended boundary. Code could still log an allowed Secret, requiring application handling checks. Cloud-account security remains a separate underlying concern. Yesterday's scan is time-scoped evidence, not proof that today's entire system is secure.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. Base64 is reversible encoding; use access controls and appropriate encryption/key handling, and avoid logging values.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. Scope, evidence date, exceptions and enforcement matter; map the statement to actual controls.

## Cross-roadmap retrieval

[CKA](../CKA/README.md) builds practical operations; [CKS](../CKS/README.md) then requires a prior CKA exam pass. You may learn KCSA without paying for its exam.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
