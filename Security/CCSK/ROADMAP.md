# Learning Certificate of Cloud Security Knowledge (CCSK), v5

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
    R04["Stage 1 — Domains 1–3 / Cloud architecture, governance, risk/audit/compliance"]
    R05["Stage 2 — Domains 4–6 / Organization management, IAM, security monitoring"]
    R06["Stage 3 — Domains 7–8 / Infrastructure/networking and workload security"]
    R07["Stage 4 — Domains 9–10 / Data and application security"]
    R08["Stage 5 — Domains 11–12 / Incident response/resilience and related technologies"]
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
    click R04 "#stage-1--domains-13--cloud-architecture-governance-riskauditcompliance"
    click R05 "#stage-2--domains-46--organization-management-iam-security-monitoring"
    click R06 "#stage-3--domains-78--infrastructurenetworking-and-workload-security"
    click R07 "#stage-4--domains-910--data-and-application-security"
    click R08 "#stage-5--domains-1112--incident-responseresilience-and-related-technologies"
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
4. [Stage 1 — Domains 1–3 / Cloud architecture, governance, risk/audit/compliance](#stage-1--domains-13--cloud-architecture-governance-riskauditcompliance)
5. [Stage 2 — Domains 4–6 / Organization management, IAM, security monitoring](#stage-2--domains-46--organization-management-iam-security-monitoring)
6. [Stage 3 — Domains 7–8 / Infrastructure/networking and workload security](#stage-3--domains-78--infrastructurenetworking-and-workload-security)
7. [Stage 4 — Domains 9–10 / Data and application security](#stage-4--domains-910--data-and-application-security)
8. [Stage 5 — Domains 11–12 / Incident response/resilience and related technologies](#stage-5--domains-1112--incident-responseresilience-and-related-technologies)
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

You should be able to explain and defend foundational vendor-neutral cloud security with explicit AI/GenAI and Zero Trust relevance. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — what are you renting?

- **IAM:** identity and access management: establish who a person/service is, what it may do and when access must change or end. Network location is not a substitute for these decisions.
- **VM:** a virtual machine, an execution environment with its own guest operating system on virtualization infrastructure. With a typical rented infrastructure VM, you patch/configure that guest even though the provider operates the physical host.
- **Container:** packaged application processes sharing a host kernel under isolation controls. The application/image, container platform and host each need an assigned security owner.
- **Serverless:** a managed execution model where the provider operates more of the servers/runtime. You still own important code, configuration, permissions and data decisions; servers have not ceased to exist.
- **Shared responsibility:** a task-by-task split between provider and customer, depending on the service/contract. **SaaS** is a ready-to-use software service; you may not patch its host but must still configure appropriate users, data use and retention.
- **Tenant:** a logically separated customer or organization sharing a service. A tenant identifier supplied by a caller must be checked against the caller's permitted scope.

### Filled first-ten-minute example

**Actor:** a fictional tenant-A analyst. **Request:** summarize document `A-17`. **State and owner:** the application knows the authenticated user's tenant, and the retrieval store contains records labeled by owning tenant. **Failure:** the API accepts a request for `B-09` and gives tenant B's text to the model. **Check:** enforce authorization before retrieval/context assembly, not merely in the model's final wording. In ten minutes, write two invented records (`A-17`, tenant A; `B-09`, tenant B) and two requests from the same A identity. Mark one allowed and one denied. Those are the first concrete positive/negative fixtures; do not query a live cloud store.

Cloud service models allocate operational work. A control plane manages resources; a data plane serves application traffic. Key management, IAM and data retention protect different boundaries. CCSK's open-book format means reference skills help, not that understanding is optional.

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

## Stage 1 — Domains 1–3 / Cloud architecture, governance, risk/audit/compliance

**Question:** What decision does this part of the blueprint help you make?

Distinguish service/deployment models and customer/provider responsibility before allocating controls. Governance assigns authority; risk analysis connects threats to business impact; audit evaluates scoped evidence. A contract or provider report is not a substitute for testing your own configuration. Start with data and business requirements rather than a list of products.

**Do and check:** Draw a responsibility matrix and an audit-evidence row for a fictional managed inference API. Name one provider control and one customer control.

**Primary reading:** [official blueprint/technical reference](https://cloudsecurityalliance.org/education/ccsk). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Domains 4–6 / Organization management, IAM, security monitoring

**Question:** What decision does this part of the blueprint help you make?

Organization management establishes consistent accounts, ownership and guardrails. IAM gives humans and workloads only necessary authority through their lifecycle. Monitoring connects identities, assets and events so suspicious actions can be investigated. A central log store with no accountable responders is incomplete security operation.

**Do and check:** Trace a new team, a workload identity and a departing analyst. Choose one useful alert, evidence source and response owner.

**Primary reading:** [official blueprint/technical reference](https://cloudsecurityalliance.org/education/ccsk). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Domains 7–8 / Infrastructure/networking and workload security

**Question:** What decision does this part of the blueprint help you make?

Separate management, network and workload boundaries. Segmentation, secure images, patching and deployment controls complement identity. Containers and serverless shift responsibility rather than removing it; tenants still own their code, data and permissions. A workload's internet accessibility must be justified by required flows.

**Do and check:** Compare a VM, container and serverless function serving the same fictional request. Mark which operating-system and application responsibilities move.

**Primary reading:** [official blueprint/technical reference](https://cloudsecurityalliance.org/education/ccsk). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Domains 9–10 / Data and application security

**Question:** What decision does this part of the blueprint help you make?

Data protection follows lifecycle, classification, keys and retention. Application security includes API access, secure development and supply-chain review. Storage encryption cannot stop an overprivileged application from disclosing plaintext. DevSecOps should turn requirements into repeatable checks at build/release/runtime boundaries, not only attach a scan to the end.

**Do and check:** Trace a prompt into logs, caches and backups; design minimization and deletion checks. Add an authorization test to the retrieval endpoint.

**Primary reading:** [official blueprint/technical reference](https://cloudsecurityalliance.org/education/ccsk). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Domains 11–12 / Incident response/resilience and related technologies

**Question:** What decision does this part of the blueprint help you make?

Prepare evidence collection, provider coordination, containment and recovery before incidents. Verify recovery dependencies rather than trusting a replication label. v5's related-technologies scope emphasizes AI/GenAI, including data, model and integration risk. Zero Trust means evaluating actual access conditions and minimizing implicit trust, not purchasing a named appliance.

**Do and check:** Run a paper leaked-key incident while a model provider is unavailable. Separate confidentiality response from continuity and user-impact decisions.

**Primary reading:** [official blueprint/technical reference](https://cloudsecurityalliance.org/education/ccsk). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional retrieval assistant stores documents privately but gives its runtime identity access to every customer index. A private network and encrypted disks do not prevent cross-customer reads. Narrow the data-access policy, enforce tenant authorization in retrieval and test a mismatched tenant request. The expected result is denial before model context assembly, not merely filtering the model's final answer.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now the model is supplied as SaaS. You cannot patch its host, but must assess permitted data use, retention, subprocessors, evidence and incident support. Preserve application-side authorization and minimize submitted data. Shared responsibility changes the control owner; it does not erase the control objective.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Move a retrieval application without moving its duties away**

A retrieval API moves from a self-managed VM to a serverless function. It still uses a shared identity able to read all tenants' records and logs full retrieved paragraphs. Name what operational work changes, two security duties that do not disappear and an exact negative test with an expected result.

<a id="q1"></a>
**[Q1](#answer-q1) — Tenant A is authenticated and the retrieval store is encrypted. May a request parameter alone select tenant B's document? Where must denial occur?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — A failed request is denied to the client, but the log stores tenant B's paragraph. Did the authorization/data-minimization check pass? Explain what to inspect.**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Use the free official prep-kit route and fictional diagrams. Build a data-flow/identity matrix, then prove on paper that tenant A cannot retrieve tenant B's record. Include positive and negative cases and a log-redaction check. No vendor account, live data or paid lab is necessary.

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
**[Mixed-stage answer](#mixed-case):** The provider assumes more host/runtime operation, subject to the actual service model; the team no longer treats guest-OS patching as the same direct VM task. Application authorization and safe data/log handling remain. Narrow the function identity where feasible and enforce tenant authorization from trusted identity/context before selecting records. Test identity tenant A requesting document B-09: expected denial before B's text enters retrieval output, model context or logs. Also test A requesting A-17 as allowed so “deny everything” cannot masquerade as correct isolation. Inspect sanitized metadata/correlation evidence without retaining the protected paragraph.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. Authentication establishes the caller, while authorization must bind the requested document to that caller's permitted tenant/scope. Encryption at rest does not prevent an authorized runtime from decrypting the wrong tenant's record. Deny before protected content is selected into model context; filtering only the final answer is too late to prevent internal disclosure.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. A denied user response is insufficient if unauthorized data was already retrieved and copied to logs. Inspect the order of authorization and retrieval, what the logging path receives, and who can read the logs. Redesign the test to assert both denial and absence of protected content from model input/logs. Keep only necessary sanitized event metadata and apply retention/access rules to that evidence.

## Cross-roadmap retrieval

[CCSP](../CCSP/README.md) can accept CCSK for a limited one-year experience substitution; that is not a full waiver. [AIGP](../AIGP/README.md) extends AI governance beyond security.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
