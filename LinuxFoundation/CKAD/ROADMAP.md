# Learning Certified Kubernetes Application Developer (CKAD)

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
    R04["Stage 1 — Application Design and Build — 20%"]
    R05["Stage 2 — Application Deployment — 20%"]
    R06["Stage 3 — Application Observability and Maintenance — 15%"]
    R07["Stage 4 — Application Environment, Configuration and Security — 25%"]
    R08["Stage 5 — Services and Networking — 20%"]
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
    click R04 "#stage-1--application-design-and-build--20"
    click R05 "#stage-2--application-deployment--20"
    click R06 "#stage-3--application-observability-and-maintenance--15"
    click R07 "#stage-4--application-environment-configuration-and-security--25"
    click R08 "#stage-5--services-and-networking--20"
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
4. [Stage 1 — Application Design and Build — 20%](#stage-1--application-design-and-build--20)
5. [Stage 2 — Application Deployment — 20%](#stage-2--application-deployment--20)
6. [Stage 3 — Application Observability and Maintenance — 15%](#stage-3--application-observability-and-maintenance--15)
7. [Stage 4 — Application Environment, Configuration and Security — 25%](#stage-4--application-environment-configuration-and-security--25)
8. [Stage 5 — Services and Networking — 20%](#stage-5--services-and-networking--20)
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

You should be able to explain and defend core application delivery: safely package and operate cloud-native inference APIs and workers. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Local relationship capsule — container, Pod, node and namespace

A **container** runs an application's processes in an isolated environment. A **Pod** groups one or more containers that share a network address and can share storage; Kubernetes schedules them together onto one **node**, a physical or virtual machine. A node can host many Pods. A **namespace** scopes the names and access rules of many Kubernetes objects, including Pods; it is not a machine. Pods in different namespaces can share a node, so a namespace alone does not guarantee network or security isolation.

### Prerequisite cards — read a workload description

- **HTTP:** a request/response protocol commonly used by web APIs. A client sends a method and path, such as `GET /ready`; the server responds with a status and possibly content. A health endpoint must test the intended condition, not merely return 200 unconditionally.
- **YAML:** an indented text format used for Kubernetes manifests. Keys such as `kind: Pod` describe fields; lists use `-`; indentation changes nesting. It describes desired objects rather than executing commands line by line.
- **Node:** a worker machine with finite CPU/memory where Pods run. A Pod is not itself a node; several Pods can share one node and fail together.
- **Container port versus Service port:** the application listens on a container's network port, such as 8080; a Service can expose 80 and forward to 8080. Declaring a port does not start a listener.

### Filled first-ten-minute example

**Actor:** a fictional browser client. **Request:** `GET /summarize` through Service port 80. **State and owner:** the application team declares a Deployment and probe settings in YAML; a Service selects its ready Pods, whose process listens on 8080. **Failure:** the model needs 90 seconds to load but an early liveness check restarts it. **Check:** rising restart count before initialization completes points to probe behavior, not an absent Service port declaration. In ten minutes, sketch client → Service 80 → Pod 8080 and write “not ready while loading” beside the Pod. Then place startup, readiness and liveness decisions on that sketch before choosing timings.

A container image is a template, not the running container. The Pod is the replacement unit. Labels are key/value metadata; selectors match them. A probe is a test with operational consequences, not simply monitoring. A 503 may be intentional readiness protection.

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

## Stage 1 — Application Design and Build — 20%

**Question:** What decision does this part of the blueprint help you make?

Choose workload semantics before writing YAML. A Deployment serves replaceable long-running replicas, a Job finishes work, a CronJob schedules Jobs and a DaemonSet places a service on eligible nodes. An init container completes before application startup; a sidecar supports an ongoing lifecycle. Images package dependencies; persistent and ephemeral volumes have different failure promises.

**Do and check:** Choose a workload for an HTTP predictor, nightly embedding job and node log collector. Explain image versioning and which data must survive Pod replacement.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/workloads/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Application Deployment — 20%

**Question:** What decision does this part of the blueprint help you make?

Rolling updates gradually replace replicas. Canary and blue/green strategies additionally control traffic and version comparison; a second Deployment alone does not route requests. Helm assembles a package and Kustomize modifies declarative resources without copying every base. A rollout should stop when evidence fails, with a compatible rollback path.

**Do and check:** Write a traffic table for old/new versions during a canary, including acceptance metrics and who approves rollback. Distinguish Helm values from a Kustomize patch.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Application Observability and Maintenance — 15%

**Question:** What decision does this part of the blueprint help you make?

Readiness decides whether traffic should reach a container; liveness decides whether to restart it; startup probes protect slow initialization. Logs, events and resource observations test different hypotheses. Deprecated APIs can stop a previously valid manifest from being accepted, so maintenance includes schema/version review rather than only restarting Pods.

**Do and check:** Separate model download time from deadlocked inference. Design startup, readiness and liveness checks, then list a log and event that would invalidate your diagnosis.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Application Environment, Configuration and Security — 25%

**Question:** What decision does this part of the blueprint help you make?

Resource requests, limits and namespace quotas bound consumption at different layers. ConfigMaps and Secrets decouple configuration from images. ServiceAccounts identify workloads to the API. Authentication, authorization and admission are separate gates; a SecurityContext controls container behavior such as UID and Linux capabilities. CRDs/operators extend resources but may require privileged controllers.

**Do and check:** Draft a non-root workload with a dedicated identity, fake secret reference and measured resource budget. Explain why a namespace quota does not reserve node capacity.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/configuration/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Services and Networking — 20%

**Question:** What decision does this part of the blueprint help you make?

Selectors connect Services to Pods; targetPort must reach a listening process. Ingress defines routing for an installed controller. NetworkPolicies constrain allowed connections only when the CNI supports enforcement. A working loopback health check does not prove that the Service or external route works.

**Do and check:** Trace a fictional request through Ingress, Service and endpoint. Change a target port, then an egress rule, and identify the first failing boundary each time.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/services-networking/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A model takes 90 seconds to load. A liveness check beginning after 10 seconds repeatedly kills the process before it can become ready. Use a startup probe with a deliberate upper bound, readiness for loaded-model acceptance and liveness for a stuck process. Check restart count and endpoint readiness: a quiet restart counter plus delayed traffic is the intended outcome, not immediate success.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now initialization is fast but the remote feature store is unavailable. Restarting every Pod will not repair an external dependency. Keep startup about initialization, consider readiness behavior against the actual availability contract and avoid making liveness depend on every remote call. Compare fail-closed serving with a documented degraded mode; do not silently serve stale predictions.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — A rollout that never serves traffic**

The old version serves on 8080. A new model also listens on 8080 but loads for 90 seconds; its liveness probe kills it after 20 seconds. The Service still has the correct label selector and target port. Explain which probe responsibilities must change, how readiness affects traffic during the rollout and one security/configuration boundary that should remain unchanged while diagnosing it.

<a id="q1"></a>
**[Q1](#answer-q1) — Does a Secret object guarantee plaintext values never reach logs?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — A Deployment is healthy but clients fail. What next?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

On paper simulate probe results every ten seconds and update container state, restart count and Service readiness. Include one successful startup and one permanent deadlock. With an already available disposable local cluster, inspect manifests and logs read-only; do not deploy sample images, expose ports or pull resources as part of this guide.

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
**[Mixed-stage answer](#mixed-case):** Repeated startup-time restarts can prevent the model ever loading. Give initialization an intentionally bounded startup probe; after startup, use readiness for whether the Pod should receive requests and liveness for a genuinely stuck process. Do not send traffic to a loading model merely to make the rollout appear complete. Preserve correctly scoped ServiceAccount/Secret permissions and the correct port/selector while testing the probe hypothesis; cluster-admin permission does not fix a process killed by health settings. Check restart count, probe events and ready endpoint membership, and retain healthy old replicas according to the rollout's capacity/availability plan.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. An application can log injected values; access control, encryption configuration, secret handling and log hygiene remain necessary.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** Check Service selectors/endpoints, targetPort and routing/policy; healthy containers do not prove an end-to-end request path.

## Cross-roadmap retrieval

[CKA](../CKA/README.md) covers the platform you depend on; [KCA](../KCA/README.md) adds policy enforcement. CKAD is not a formal prerequisite for either.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
