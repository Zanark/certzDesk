# Learning Certified Kubernetes Security Specialist (CKS)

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
    R04["Stage 1 — Cluster Setup — 15%"]
    R05["Stage 2 — Cluster Hardening — 15%"]
    R06["Stage 3 — System Hardening — 10%"]
    R07["Stage 4 — Minimize Microservice Vulnerabilities — 20%"]
    R08["Stage 5 — Supply Chain Security — 20%"]
    R09["Stage 6 — Monitoring, Logging and Runtime Security — 20%"]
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
    click R04 "#stage-1--cluster-setup--15"
    click R05 "#stage-2--cluster-hardening--15"
    click R06 "#stage-3--system-hardening--10"
    click R07 "#stage-4--minimize-microservice-vulnerabilities--20"
    click R08 "#stage-5--supply-chain-security--20"
    click R09 "#stage-6--monitoring-logging-and-runtime-security--20"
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
4. [Stage 1 — Cluster Setup — 15%](#stage-1--cluster-setup--15)
5. [Stage 2 — Cluster Hardening — 15%](#stage-2--cluster-hardening--15)
6. [Stage 3 — System Hardening — 10%](#stage-3--system-hardening--10)
7. [Stage 4 — Minimize Microservice Vulnerabilities — 20%](#stage-4--minimize-microservice-vulnerabilities--20)
8. [Stage 5 — Supply Chain Security — 20%](#stage-5--supply-chain-security--20)
9. [Stage 6 — Monitoring, Logging and Runtime Security — 20%](#stage-6--monitoring-logging-and-runtime-security--20)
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

You should be able to explain and defend specialist defense of Kubernetes-hosted AI services, build artifacts, identities and runtime. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Local relationship capsule — container, Pod, node and namespace

A **container** runs an application's processes in an isolated environment. A **Pod** groups one or more containers that share a network address and can share storage; Kubernetes schedules them together onto one **node**, a physical or virtual machine. A node can host many Pods. A **namespace** scopes the names and access rules of many Kubernetes objects, including Pods; it is not a machine. Pods in different namespaces can share a node, so a namespace alone does not guarantee network or security isolation.

### Prerequisite cards — name the protected boundary

- **TLS:** Transport Layer Security authenticates a peer through certificate validation and protects a connection's confidentiality/integrity. A certificate is meaningful only with the expected name and a trusted issuer/key chain; encryption alone does not grant application authorization.
- **Kubelet:** the node agent that makes assigned Pods run. Its administrative interface deserves protection because it sits close to workload execution.
- **etcd:** the control plane's key/value data store. Cluster objects, including Secret data, can be stored there; its access and backups need protection. It is not the application's database.
- **ServiceAccount:** a Kubernetes identity for a workload. It is not the same as a human administrator's login, and it needs only the required API permissions.
- **RBAC:** role-based access control authorizes API operations. A namespace-scoped **Role** lists allowed actions, such as `get`, on resource categories, such as `configmaps`; a **RoleBinding** grants that role to an identity, such as a ServiceAccount. Permission to read ConfigMaps does not imply permission to read Secrets. RBAC is not a network-traffic filter.
- **Token mount:** exposing an API authentication token inside a Pod, commonly as a projected file. If the application does not need the Kubernetes API, automatically providing that credential creates an avoidable theft/use path.

### Filled first-ten-minute example

**Actor:** a fictional summary Pod using ServiceAccount `summary-reader`. **Request:** read its own namespace's non-secret configuration through the API. **State and owner:** platform RBAC grants only the required operation; the Pod's token supplies authentication. **Failure:** the Pod unnecessarily has a token even when configured to read only a local file, and a broad role permits Secret reads. **Check:** distinguish “token available” from “permission granted”; remove unnecessary token mounting and narrow the role separately. Draw Pod/token → TLS-protected API → authorization → stored object. Label kubelet as the node execution agent and etcd as the backing cluster-state store, not as alternative URLs for the application's configuration request.

A threat is a possible adverse action; a vulnerability is an exploitable weakness; risk combines context, likelihood and impact. Authentication, RBAC authorization, admission policy and runtime enforcement are successive boundaries. Defense-in-depth is complementary checks, not four names for the same check.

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

## Stage 1 — Cluster Setup — 15%

**Question:** What decision does this part of the blueprint help you make?

Reduce the initial trust surface: protect API and node metadata endpoints, enforce network paths, use TLS for ingress and verify downloaded platform binaries. A CIS benchmark checks a configuration baseline; it does not prove all workloads are safe. Decide which component owns a control before changing it.

**Do and check:** Draw external client, ingress, API server, kubelet and etcd boundaries. Attach TLS, endpoint restriction and binary-verification evidence to the appropriate edge.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/security-checklist/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Cluster Hardening — 15%

**Question:** What decision does this part of the blueprint help you make?

RBAC should grant only required verbs/resources; a wildcard role makes future API additions a risk. ServiceAccount defaults and token mounting deserve explicit decisions. Restrict administrative API access and plan upgrades, including compatibility checks and rollback/recovery. Network restriction does not replace API authorization.

**Do and check:** Review a fake worker identity that can read one ConfigMap but has cluster-admin. Replace the proposal with namespace-specific permissions and explain each denied action.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/reference/access-authn-authz/rbac/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — System Hardening — 10%

**Question:** What decision does this part of the blueprint help you make?

A container shares important kernel surfaces with its host. Minimize packages, external network exposure and administrative identities. seccomp limits system calls; AppArmor constrains behavior through profiles. These controls have different purposes and compatibility costs. Unnecessary root or privileged mode expands impact beyond an application's normal job.

**Do and check:** For a fictional inference worker, inventory required syscalls/devices and explain why a broad privileged setting is not the first solution to a permission error.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/linux-kernel-security-constraints/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Minimize Microservice Vulnerabilities — 20%

**Question:** What decision does this part of the blueprint help you make?

Pod Security Standards/admission limit risky Pod configurations; application isolation, sandboxing and least-privilege Secrets access address other boundaries. Multi-tenancy requires a threat model, not just namespaces. Pod-to-Pod encryption through an appropriate mesh or network implementation protects traffic in transit; it does not make compromised endpoints trustworthy.

**Do and check:** Compare two mutually trusting services with two hostile tenants. Identify which isolation assumptions break and what stronger boundary or separate cluster might be needed.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/security/pod-security-standards/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Supply Chain Security — 20%

**Question:** What decision does this part of the blueprint help you make?

A small image reduces unnecessary contents, but size alone is not trust. Track dependencies with an SBOM, validate provenance/signatures, restrict registries and analyze workload/image configuration. A digest identifies bytes; a signature binds those bytes to a trusted signer under policy. Scanning is evidence with a time/version limit.

**Do and check:** Trace code, CI identity, artifact repository and admission. Record what you would verify before allowing a model-serving image, and the risk a clean scan cannot rule out.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/concepts/containers/images/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 6 — Monitoring, Logging and Runtime Security — 20%

**Question:** What decision does this part of the blueprint help you make?

Audit logs show API actions; runtime telemetry shows process behavior. Establish a baseline, identify a suspicious deviation, preserve evidence and contain within authorized procedures. Immutable runtime filesystems reduce unexpected mutation but require deliberate writable paths. Detection is not automatically prevention or proof of attacker attribution.

**Do and check:** Compare an API secret-read event with a container launching an unexpected shell. Name evidence, containment owner and a false-positive possibility for each.

**Primary reading:** [official blueprint/technical reference](https://kubernetes.io/docs/tasks/debug/debug-cluster/audit/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional inference Deployment requests privileged mode merely to write a cache. Reject the privilege escalation, identify the actual writable-path need and propose a narrowly scoped volume plus non-root ownership. Verify Pod Security admission, RBAC and intended write access independently. The secure outcome preserves inference function while removing host-level privilege; a green deployment alone is insufficient.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now the workload legitimately needs a GPU device. A blanket ban on all device access may break the service. Reassess the device-plugin/runtime trust boundary, constrain the supported access path and document residual host risk. Do not equate 'AI workload' with permission for privileged containers or disable policy cluster-wide.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — A signed worker with excess authority**

A signed GPU worker image requests privileged mode solely to write a cache. It automatically mounts a ServiceAccount token although it never calls the API, and a runtime alert reports an unexpected shell. Choose a safe design correction, an identity correction and an incident-evidence action. Explain why TLS and image signing do not settle this case.

<a id="q1"></a>
**[Q1](#answer-q1) — Is a signed image necessarily vulnerability-free?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Does denying internet egress prevent all data theft?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Perform a paper threat model of a fictional Pod manifest: privilege, UID, token mount, capabilities, host access, writable paths and egress. For each unsafe proposal write the least-change alternative and a compatibility test. No exploit, external scanning, production changes or cluster hardening commands are performed.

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
**[Mixed-stage answer](#mixed-case):** Provide a narrowly scoped writable cache volume/ownership configuration instead of granting host privilege for a file-write need; evaluate legitimate GPU access separately through the supported runtime/device path. Remove the unnecessary API token mount and retain narrowly scoped permissions for any identity that truly needs API access. Preserve authorized runtime/audit evidence and follow the incident containment owner before making destructive changes; an alert is a hypothesis, not proof of attribution. Signing says something about accepted artifact provenance, and TLS protects a connection; neither proves safe runtime behavior, minimum permissions or an absence of malicious use.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. Signing establishes an accepted provenance/integrity assertion; vulnerable software can still be signed. Combine trust policy, scanning and runtime controls.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. Permitted destinations, logs, shared storage, API access and compromised peers may still expose data; model the actual paths.

## Cross-roadmap retrieval

[KCA](../KCA/README.md) specializes in policy-as-code; [CCSP](../../Security/CCSP/README.md) broadens cloud governance. Retain the CKA pass boundary when planning exam spend.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
