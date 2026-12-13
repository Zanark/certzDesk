# Learning TOGAF Enterprise Architecture Practitioner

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
    R04["Stage 1 — Context, stakeholder management and Architecture Vision"]
    R05["Stage 2 — ADM B/C/D / developing architectures and techniques"]
    R06["Stage 3 — ADM E/F/G / solutions, migration and governance"]
    R07["Stage 4 — Change and requirements management"]
    R08["Stage 5 — Supporting techniques, Library, landscape and content"]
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
    click R04 "#stage-1--context-stakeholder-management-and-architecture-vision"
    click R05 "#stage-2--adm-bcd--developing-architectures-and-techniques"
    click R06 "#stage-3--adm-efg--solutions-migration-and-governance"
    click R07 "#stage-4--change-and-requirements-management"
    click R08 "#stage-5--supporting-techniques-library-landscape-and-content"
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
4. [Stage 1 — Context, stakeholder management and Architecture Vision](#stage-1--context-stakeholder-management-and-architecture-vision)
5. [Stage 2 — ADM B/C/D / developing architectures and techniques](#stage-2--adm-bcd--developing-architectures-and-techniques)
6. [Stage 3 — ADM E/F/G / solutions, migration and governance](#stage-3--adm-efg--solutions-migration-and-governance)
7. [Stage 4 — Change and requirements management](#stage-4--change-and-requirements-management)
8. [Stage 5 — Supporting techniques, Library, landscape and content](#stage-5--supporting-techniques-library-landscape-and-content)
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

You should be able to explain and defend core enterprise transformation and governance decisions surrounding cloud/AI architecture. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — use the method before the acronym

- **Baseline:** the relevant current operating design, such as agents searching an approved local handbook. It is a scoped description, not every historical system.
- **Target:** the intended future design, such as agents reviewing multilingual suggested replies. **Gap:** a difference requiring change, such as a missing translation-evaluation capability or data-sharing agreement.
- **ADM:** Architecture Development Method. **Preliminary** establishes architecture capability/authority; **A** agrees vision/scope; **B** develops business architecture; **C** develops data/application architecture; **D** develops technology architecture.
- **E/F/G/H:** **E** groups opportunities/solutions; **F** plans migration and transition priorities; **G** governs implementation against agreed architecture; **H** manages architecture change. Requirements management interacts across phases. These are decision purposes, not a demand to finish every document once in rigid order.
- **Transition architecture:** a coherent intermediate operating state. “Read-only retrieval with human reply” can be a usable transition; “week three” by itself is only a date.

### Filled first-ten-minute example

**Actor:** Lantern Books' fictional support sponsor. **Request:** move from handbook search to agent-reviewed multilingual drafts. **State and owner:** the sponsor owns business acceptance; the policy editor owns approved content; architecture governance owns the design decision/exception record. **Failure:** a rollout proposal skips the data-rights gap and treats a model purchase as authorization to send customer text externally. **Check:** write baseline → target, then list a language-quality gap, a data-permission gap and an operating-support gap. In ten minutes, attach B/C/D questions to the relevant business/data/application/technology changes and put a human-reviewed pilot between current and target states. No vendor selection is required to make those dependencies visible.

A work package is a coherent implementation grouping; a transition architecture is a meaningful intermediate operating state; governance checks agreed decisions. Baseline, target and gap are descriptions, not authorization to deploy. Rebuild the Foundation terms locally before ranking scenario responses.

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

## Stage 1 — Context, stakeholder management and Architecture Vision

**Question:** What decision does this part of the blueprint help you make?

The practitioner starts by understanding mandate, enterprise boundaries and decision rights. Stakeholder management identifies influence and concerns, not a contact list. Vision connects business outcomes, constraints, scope and readiness. A Statement of Architecture Work should set expectations for the architecture engagement before detailed platform choice.

**Do and check:** Write a scoped charter for a fictional AI support pilot with sponsor, success criteria, excluded uses and approval authority.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — ADM B/C/D / developing architectures and techniques

**Question:** What decision does this part of the blueprint help you make?

Business architecture describes capabilities/value; data and application architecture describe information and supporting behavior; technology architecture supplies execution foundations. Compare baseline and target using appropriate views. Apply gap and trade-off analysis so a technology benefit does not hide a business regression. Requirements constrain all three domains.

**Do and check:** Trace one requirement through a business process, data lifecycle, application boundary and technology constraint. Identify a gap at each layer.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — ADM E/F/G / solutions, migration and governance

**Question:** What decision does this part of the blueprint help you make?

Opportunities/solutions group changes into coherent work packages. Migration planning balances dependencies, value, risk and readiness. Implementation governance checks conformance against accepted architecture and handles justified exceptions. A transition architecture is a usable intermediate state, not just a date on a slide.

**Do and check:** Sequence data classification, identity integration, limited pilot and wider rollout. Add a compliance review and a rollback/exit condition before each transition.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Change and requirements management

**Question:** What decision does this part of the blueprint help you make?

Requirements management traces changing needs and their effects. Architecture Change Management decides whether a change fits the current cycle or needs a new effort. Treat a material legal restriction or operating-model change as a decision trigger, not a ticket to silently patch a diagram. Version decisions and retain why prior alternatives were rejected.

**Do and check:** Receive a new constraint halfway through rollout. Record affected requirements, decisions, risks and the authority that can accept the revised target.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Supporting techniques, Library, landscape and content

**Question:** What decision does this part of the blueprint help you make?

Use the Library and Content Framework as reusable support rather than copying all content. Architecture levels organize strategic direction, segments and capabilities at suitable detail. The landscape should preserve consistent boundaries across initiatives; architecture content should answer current stakeholder concerns. A repository is useful only when people can find and judge the freshness of its evidence.

**Do and check:** Organize three related initiatives into a landscape and choose two reusable building blocks. Explain what must remain common and what can vary locally.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional enterprise wants autonomous support across twenty countries. Reject an all-at-once rollout because data rights, language quality and support readiness differ. Sequence a read-only retrieval pilot, human-reviewed drafting and only then bounded automation. For each transition document requirements, architecture conformance, data ownership and a business acceptance gate. The best scenario answer addresses the stated stakeholder and phase, not the most impressive technology.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now a regulator changes an allowed use while a transition is live. Reassess requirements and the affected architecture, contain the disallowed capability and obtain authorized change decisions. Do not restart every architecture activity automatically; explain whether targeted change management or a new ADM cycle is justified by scope and impact.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Scope a governed transition**

The target is autonomous support in twenty countries, but the baseline has only one-language handbook search. Customer-text export rights and support training are unresolved. Name two gaps, a coherent first transition, an implementation-governance check and a condition that would make you revisit requirements instead of merely accelerating deployment.

<a id="q1"></a>
**[Q1](#answer-q1) — Rank four responses to a changed data constraint**

During an approved pilot, a new restriction means customer text must not be sent to the external drafting endpoint. Rank these responses from strongest to weakest for this stated case:

- **A:** Pause the affected drafting flow, retain approved handbook search, trace affected requirements/data flows, obtain the authorized change decision and revise the transition/acceptance plan.
- **B:** Add a region flag to the endpoint and resume immediately; presume that geographical configuration resolves all duties.
- **C:** Abandon the entire architecture engagement and restart every ADM activity from scratch before even limiting the prohibited flow.
- **D:** Keep sending text because the previous pilot approval remains on file.

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Is “read-only retrieval, human-reviewed reply” a transition architecture or merely a work package? Explain the difference and what would make it usable.**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Write a two-page fictional architecture engagement: mandate, stakeholder concerns, baseline/target gaps, two options, transition sequence, governance exception and changed-condition decision. Rank the four actual responses supplied in Q1 and explain which requirement, phase purpose and authority supports your first choice. The exercise is original, not a reproduced exam scenario; no paid training is necessary for the base exam route.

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
**[Mixed-stage answer](#mixed-case):** Missing permitted data flows and unprepared human/support operation are architecture gaps, not just deployment tickets. A scoped approved-content retrieval pilot with human-reviewed output can be a coherent transition if its identities, content rights, quality gates and support owner are defined. Governance should verify the actual implementation against those boundaries and record scoped exceptions. A material new jurisdiction/use restriction or failed quality evidence should trigger requirements/architecture reassessment. Adding more countries before these decisions increases exposure without closing the gaps.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** For these stated facts, **A > C > B > D**. A contains the affected flow, preserves a permitted baseline and obtains a proportionate, traceable change decision. C at least recognizes that the design must be reconsidered, but needlessly discards unaffected work and delays immediate containment. B makes an unreviewed assumption: region selection alone does not establish permitted processing, contracts or operator duties. D knowingly continues the disallowed flow. This is an original teaching ranking, not an official exam scoring key; different facts could change the relative costs of C and B, but not justify ignoring a known restriction.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** It can describe an intermediate operating architecture because it defines a usable way the organization works before full automation. The implementation work packages are the changes needed to reach it, such as approved-content indexing, identity integration and agent training. To be usable, the transition needs an explicit scope, owners, allowed data flows, quality/acceptance evidence, support process and an exit/rollback condition. A label with none of those is not enough.

## Cross-roadmap retrieval

[Foundation](../TOGAFFoundation/README.md) repairs vocabulary; [AIGP](../../Security/AIGP/README.md) deepens AI lifecycle governance. Do not treat either as proof of legal competence.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
