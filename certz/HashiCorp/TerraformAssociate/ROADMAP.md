# Learning HashiCorp Certified: Terraform Associate (004)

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
    R04["Stage 1 — 1a–1c / Infrastructure as code"]
    R05["Stage 2 — 2a–2d and 3a–3g / Providers, state and workflow"]
    R06["Stage 3 — 4a–4h / Configuration"]
    R07["Stage 4 — 5a–5d / Modules"]
    R08["Stage 5 — 6a–6d and 7a–7c / State, drift and investigation"]
    R09["Stage 6 — 8a–8d / HCP Terraform and Enterprise context"]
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
    click R04 "#stage-1--1a1c--infrastructure-as-code"
    click R05 "#stage-2--2a2d-and-3a3g--providers-state-and-workflow"
    click R06 "#stage-3--4a4h--configuration"
    click R07 "#stage-4--5a5d--modules"
    click R08 "#stage-5--6a6d-and-7a7c--state-drift-and-investigation"
    click R09 "#stage-6--8a8d--hcp-terraform-and-enterprise-context"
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
4. [Stage 1 — 1a–1c / Infrastructure as code](#stage-1--1a1c--infrastructure-as-code)
5. [Stage 2 — 2a–2d and 3a–3g / Providers, state and workflow](#stage-2--2a2d-and-3a3g--providers-state-and-workflow)
6. [Stage 3 — 4a–4h / Configuration](#stage-3--4a4h--configuration)
7. [Stage 4 — 5a–5d / Modules](#stage-4--5a5d--modules)
8. [Stage 5 — 6a–6d and 7a–7c / State, drift and investigation](#stage-5--6a6d-and-7a7c--state-drift-and-investigation)
9. [Stage 6 — 8a–8d / HCP Terraform and Enterprise context](#stage-6--8a8d--hcp-terraform-and-enterprise-context)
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

You should be able to explain and defend core repeatable infrastructure lifecycle for cloud/AI platforms; not an architect or professional-level credential. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — three representations of one thing

- **API object:** an actual remotely managed item, such as a cloud network with provider ID `net-7`. An API is the interface Terraform's provider uses to read or change it.
- **Configuration:** your desired description in Terraform's language. Its **address**, such as `example_network.main`, identifies a resource declaration inside a configuration/module structure; it is not the remote provider's object ID.
- **State:** Terraform's recorded association between configuration addresses and actual object identities, plus relevant attributes. Losing that mapping does not delete the remote object.
- **Schema:** the provider's definition of a resource's allowed fields, types and behavior. It is the contract behind errors such as “replicas must be a number”; it is not proof that the intended design is sensible.
- **Plan:** proposed actions after comparing configuration, recorded identity and observed remote state. A plan showing replacement deserves different review from a harmless output change.

### Filled first-ten-minute example

**Actor:** a fictional platform engineer. **Request:** change a managed network's display name. **State and owner:** configuration address `example_network.main` is mapped in Terraform state to remote object `net-7`; the cloud service owns the actual object. **Failure:** the engineer instead renames the configuration address to `example_network.primary` without describing how identity should move. Terraform can interpret the old declaration as removed and the new one as new, depending on configuration/provider behavior. **Check:** inspect the proposed actions before applying, preserve state and use the supported identity-move mechanism when a refactor is intended. In ten minutes, draw three boxes—desired configuration, state mapping and API object—and connect the two different identifiers. These are fictional names, not an installable provider example.

Configuration is desired intent; state is object identity/history; a plan is a proposal against a particular observed state. Providers supply resource schemas. A workspace is not, on its own, a strong authorization boundary. Learn these four distinctions before any cloud examples.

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

## Stage 1 — 1a–1c / Infrastructure as code

**Question:** What decision does this part of the blueprint help you make?

Infrastructure as code expresses a desired system in versionable configuration rather than a sequence of console clicks. Terraform compares that configuration with managed objects through providers. Multi-cloud means the workflow can use different providers; it does not make a cloud-specific database portable or eliminate service design.

**Do and check:** Compare a manual change log with a reviewed configuration diff. Name a cloud-specific property that remains different across providers.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/terraform/tutorials/certification-004). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — 2a–2d and 3a–3g / Providers, state and workflow

**Question:** What decision does this part of the blueprint help you make?

Providers translate resource operations to APIs. State maps configuration addresses to real identities; configuration alone cannot always reconstruct that mapping safely. init prepares dependencies, validate checks configuration, plan proposes changes and apply executes an accepted plan. fmt normalizes style; destroy proposes deletion and is not routine cleanup on an unknown workspace.

**Do and check:** Write the expected inputs/outputs of init, validate, plan and apply. Explain why passing validate cannot prove provider credentials or real capacity.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/terraform/docs). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — 4a–4h / Configuration

**Question:** What decision does this part of the blueprint help you make?

A resource manages an object; a data source reads information. References create dependency edges; depends_on handles relationships not expressed in values. Variables accept inputs, outputs expose results and complex types/functions support reusable logic. Conditions reject invalid assumptions. Sensitive marking hides some display but does not automatically remove values from state; avoid real secrets.

**Do and check:** Draft typed inputs for region, replicas and labels; reject negative replicas. Predict which output changes when an upstream resource is replaced.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/terraform/language). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — 5a–5d / Modules

**Question:** What decision does this part of the blueprint help you make?

A module is a reusable configuration boundary with inputs, outputs and resource addresses. Variable scope is local to the module; callers pass values explicitly. Pin versions/sources to review change deliberately. Reuse reduces duplication but can spread a defective default to many environments.

**Do and check:** Design a model-serving module interface without cloud deployment. Name what belongs in the module versus environment-specific configuration.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/terraform/language/modules). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — 6a–6d and 7a–7c / State, drift and investigation

**Question:** What decision does this part of the blueprint help you make?

A backend stores state; locking coordinates writers when supported. Remote state is not automatically private or universally locked. Drift means observed infrastructure differs from recorded intent. Import associates existing objects with configuration/state but does not by itself prove the configuration is correct. State inspection and verbose logs can expose sensitive information.

**Do and check:** Trace two competing writers, then a console-edited object. Decide when to inspect, import or correct configuration; never delete state merely to hide drift.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/terraform/language/state). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 6 — 8a–8d / HCP Terraform and Enterprise context

**Question:** What decision does this part of the blueprint help you make?

HCP Terraform adds managed runs, collaboration and governance around Terraform; projects/workspaces organize execution and access. An integration can trigger plans from version-control changes, so repository trust becomes infrastructure trust. Distinguish available product features and tiers rather than assuming every governance feature exists in Community edition.

**Do and check:** Diagram a pull request triggering a plan and an approved apply. Add a separation-of-duties boundary and identify which parts can be understood without signing up.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/terraform/cloud-docs). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

Two engineers plan updates to a fictional inference environment from the same state. The first adds capacity, while the second uses an older plan. Locking serializes supported state operations, but review still needs current state and safe approvals. Choose a shared backend with supported locking/access control and regenerate stale proposals. Do not assume a checked-in state file is a collaboration solution.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now an operator manually changes the model endpoint outside Terraform. A lock cannot prevent out-of-band API changes. Refresh/plan exposes drift; decide whether code should adopt the change or restore intended state. Import is for bringing an unmanaged identity under management, not a universal fix for every drift event.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Refactoring amid drift**

A module resource address is renamed while someone has manually changed the real object's size. The state still maps the old address to that object. Another engineer has a plan generated yesterday. Explain which issue is identity/refactoring, which is drift, why locking alone is insufficient and what you would review before accepting a new plan.

<a id="q1"></a>
**[Q1](#answer-q1) — Does sensitive=true keep a password out of state?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Can validate prove an apply is safe?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

No-account route: write a fictional configuration/dependency graph on paper and simulate state before/after a rename. If Terraform is already installed, an optional built-in terraform_data exercise can teach inputs/outputs without a cloud provider; do not add provider blocks, initialize downloaded plugins or run apply here. Avoid copying real state or credentials into exercises.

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
**[Mixed-stage answer](#mixed-case):** The renamed configuration address changes Terraform's internal identity path; preserve the intended remote association through a reviewed supported move rather than deleting state. The out-of-band size change is drift and needs an explicit adopt-or-restore decision in configuration. Backend locking coordinates supported writers but does not stop cloud-console edits or make an old plan reflect new intent. Regenerate/review a plan against current configuration and observations, examining replacement/deletion, dependency effects and module version changes. Keep state/plan access restricted because both may contain sensitive attributes; hiding console output is not state encryption.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** Not necessarily. It primarily controls presentation; provider/resource behavior and state access remain important. Use synthetic values in practice.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. It checks configuration consistency, not all remote conditions or business correctness. Review the plan, scope and deletion/replacement consequences.

## Cross-roadmap retrieval

[Vault Associate](../VaultAssociate/README.md) adds secrets identity and leases; [CKA](../../LinuxFoundation/CKA/README.md) adds operations after provisioning.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
