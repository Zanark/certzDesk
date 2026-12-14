# Learning Certified Cloud Security Professional (CCSP)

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
    R04["Stage 1 — 1.1–1.6 / Cloud Concepts, Architecture and Design — 17%"]
    R05["Stage 2 — 2.1–2.9 / Cloud Data Security — 20%"]
    R06["Stage 3 — 3.1–3.5 / Cloud Platform and Infrastructure Security — 17%"]
    R07["Stage 4 — 4.1–4.7 / Cloud Application Security — 16%"]
    R08["Stage 5 — 5.1–5.6 / Cloud Security Operations — 17%"]
    R09["Stage 6 — 6.1–6.5 / Legal, Risk and Compliance — 13%"]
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
    click R04 "#stage-1--1116--cloud-concepts-architecture-and-design--17"
    click R05 "#stage-2--2129--cloud-data-security--20"
    click R06 "#stage-3--3135--cloud-platform-and-infrastructure-security--17"
    click R07 "#stage-4--4147--cloud-application-security--16"
    click R08 "#stage-5--5156--cloud-security-operations--17"
    click R09 "#stage-6--6165--legal-risk-and-compliance--13"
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
4. [Stage 1 — 1.1–1.6 / Cloud Concepts, Architecture and Design — 17%](#stage-1--1116--cloud-concepts-architecture-and-design--17)
5. [Stage 2 — 2.1–2.9 / Cloud Data Security — 20%](#stage-2--2129--cloud-data-security--20)
6. [Stage 3 — 3.1–3.5 / Cloud Platform and Infrastructure Security — 17%](#stage-3--3135--cloud-platform-and-infrastructure-security--17)
7. [Stage 4 — 4.1–4.7 / Cloud Application Security — 16%](#stage-4--4147--cloud-application-security--16)
8. [Stage 5 — 5.1–5.6 / Cloud Security Operations — 17%](#stage-5--5156--cloud-security-operations--17)
9. [Stage 6 — 6.1–6.5 / Legal, Risk and Compliance — 13%](#stage-6--6165--legal-risk-and-compliance--13)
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

You should be able to explain and defend core cloud-security architecture: data ownership, shared responsibility, application and operational controls for AI platforms. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — scope responsibility explicitly

- **Tenant:** a customer/organization sharing a service with others under an intended isolation boundary. Tenant separation must be enforced by identities, application rules and platform controls, not assumed from a customer-name field.
- **VM:** a virtual machine with a guest operating system. Virtualization separates execution environments, but host/guest management and shared infrastructure still need threat and responsibility analysis.
- **IaaS:** infrastructure as a service, such as a rented VM/network. The customer commonly operates the guest OS, applications, access and data; the provider operates underlying infrastructure.
- **PaaS:** platform as a service, such as a managed application runtime. The provider operates more runtime/platform layers, while customers retain application, configuration, identity and data duties.
- **SaaS:** software as a service, a vendor-operated application. Customers may not manage its host or code, but still choose users, permitted data, retention settings and contractual use. Verify the actual product/contract instead of relying on the label alone.
- **Data sovereignty versus region:** applicable control/legal obligations may depend on actors, contracts and access as well as storage location. A region choice is evidence about one dimension, not complete legal assurance.

### Filled first-ten-minute example

**Actor:** a fictional tenant-A support application. **Request:** send an approved, minimized paragraph to a hosted model. **State and owner:** the customer owns permission to use the paragraph and application access rules; the provider operates the endpoint under reviewed terms. **Failure:** a shared runtime identity retrieves tenant B's paragraph, or the provider retains submitted text for an unapproved purpose. **Check:** separate application tenant authorization from provider data-use/retention evidence. In ten minutes, draw source document → retrieval → hosted endpoint → response/logs and write owner, permitted purpose and retention next to each copy. No service-model label answers those fields for you.

Shared responsibility assigns tasks; accountability and contractual/legal duties require separate analysis. RTO is a recovery time objective; RPO bounds acceptable data loss in time under the design. Key control is not identical to data ownership. A tenant boundary is only as strong as its actual enforcement.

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

## Stage 1 — 1.1–1.6 / Cloud Concepts, Architecture and Design — 17%

**Question:** What decision does this part of the blueprint help you make?

Differentiate IaaS, PaaS and SaaS responsibilities, cloud roles and reference architectures. Secure design depends on identity, encryption, key ownership, resilience and provider evaluation. AI/ML adds data, model and pipeline assets with distinct trust assumptions. Assess provider evidence for your scoped use instead of treating a certification logo as complete assurance.

**Do and check:** Draw provider/customer responsibility for a hosted inference API and a self-managed model VM. Add a provider exit requirement and an AI-specific asset.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/ccsp/ccsp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — 2.1–2.9 / Cloud Data Security — 20%

**Question:** What decision does this part of the blueprint help you make?

Trace data from creation to storage, use, sharing, archive and deletion. Discovery finds data; classification determines handling; rights management controls permitted use. Encryption, tokenization and access control protect different exposures. Retention and deletion must include replicas/backups, auditability and accountability. AI training data, feature sets and residuals need rights, lineage and jurisdiction decisions.

**Do and check:** Build a data-flow inventory for fictional prompts, logs and training examples. For every store name owner, key custodian, retention and deletion evidence.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/ccsp/ccsp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — 3.1–3.5 / Cloud Platform and Infrastructure Security — 17%

**Question:** What decision does this part of the blueprint help you make?

Physical facilities, virtualization, network and management planes create layered dependencies. Evaluate risks such as shared-resource isolation, administrative compromise and region loss. Controls should follow data sensitivity and threat, not default network diagrams. Business continuity defines required outcomes; disaster recovery restores capability with testable recovery-time and recovery-point assumptions.

**Do and check:** Choose failure domains and a recovery approach for a fictional private model. Identify a common dependency that defeats nominal multi-region redundancy.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/ccsp/ccsp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — 4.1–4.7 / Cloud Application Security — 16%

**Question:** What decision does this part of the blueprint help you make?

Training, secure development, validation and software assurance belong across the lifecycle. API identity, input handling, dependency provenance and cloud-specific deployment boundaries matter. Verified software still needs configuration and operation checks. AI integrations add untrusted prompt/retrieval content and resource-exhaustion risks; authorization must remain outside model-generated instructions.

**Do and check:** Trace a user request through authentication, retrieval and model output. Add a negative authorization test and a third-party library/model approval check.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/ccsp/ccsp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — 5.1–5.6 / Cloud Security Operations — 17%

**Question:** What decision does this part of the blueprint help you make?

Build and maintain hardened physical/logical infrastructure, network controls, patched hosts and protected management access. Operational standards connect change, incident, configuration, capacity and continuity processes. Forensics needs collection authority and evidence integrity. Communicate with providers, customers and regulators through agreed channels; AI-assisted detection does not remove analyst accountability.

**Do and check:** Create a runbook with pre-change baseline, approved change, rollback, incident evidence and communication owner. Separate performance monitoring from security investigation.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/ccsp/ccsp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 6 — 6.1–6.5 / Legal, Risk and Compliance — 13%

**Question:** What decision does this part of the blueprint help you make?

Jurisdiction, privacy, contracts and auditability shape technical choices. Cloud outsourcing transfers work but not every legal duty. Assess vendor/subprocessor obligations, breach notice, evidence access, data location, portability and termination. Enterprise risk assessment should connect a technical exposure to business impact and an authorized acceptance decision.

**Do and check:** Review a fictional contract for training-data reuse, deletion, audit rights and exit. Escalate legal interpretation rather than inventing a compliant answer.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/ccsp/ccsp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional organization sends customer support text to a model API. Classify data, remove unnecessary identifiers, constrain vendor use, verify region/subprocessor arrangements and design access/audit controls. Reject the argument that TLS alone solves privacy: it protects a network segment, not provider reuse, retention or authorized-recipient behavior. Acceptance needs a documented data lifecycle and review owner.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now the provider offers customer-managed encryption keys but still processes plaintext during inference. Key control may improve storage governance without eliminating inference-time exposure. Re-evaluate the threat and contract; consider minimizing data, confidential-computing options where substantiated or a different deployment. Do not claim encryption proves the provider cannot see processed text.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — A provider change with two independent risks**

A company moves a tenant-separated inference service from IaaS VMs to SaaS. The new provider offers customer-managed storage keys, but its terms permit retaining prompts and the application still sends a caller-supplied tenant ID unchecked. Identify a responsibility shift, two remaining failures and the evidence/decision needed before accepting the design.

<a id="q1"></a>
**[Q1](#answer-q1) — Does earning CCSK remove every CCSP experience requirement?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Does a provider's audit report cover your application authorization?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Create a fictional cloud responsibility matrix, data lifecycle and contract review checklist. Simulate a region outage and a provider termination request. Expected evidence: owner per control, recovery assumptions, data export/deletion plan and unresolved legal questions. No cloud accounts, paid services or actual customer data are used.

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
**[Mixed-stage answer](#mixed-case):** Host/guest/application operation shifts toward the SaaS provider under the contract; the customer cannot assume it still patches the same layers directly. Unchecked tenant selection remains an application authorization failure, and unapproved prompt retention is a distinct data-lifecycle/contract risk. Require a synthetic cross-tenant denial test before data enters model input, plus reviewed permitted use, retention/deletion, access and incident/exit terms. Customer-managed at-rest keys do not prove plaintext cannot be processed or retained during authorized inference. Accept, redesign or reject through the accountable risk/legal decision, recording remaining evidence gaps rather than treating a key feature as complete compliance.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. It can substitute for one year under the official policy, not all five. Active CISSP has the distinct full-substitution rule.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** Not automatically. Read its scope, exclusions and complementary customer controls; test your own authorization boundary.

## Cross-roadmap retrieval

[CISSP](../CISSP/README.md) broadens organization-wide security; [AIGP](../AIGP/README.md) focuses AI lifecycle governance. Existing CISSP holders should verify the experience substitution before purchasing redundant prerequisite credentials.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
