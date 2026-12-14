# Learning TOGAF Enterprise Architecture Foundation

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
    R04["Stage 1 — Concepts and terminology / why enterprise architecture exists"]
    R05["Stage 2 — ADM phases and scoping / the change method"]
    R06["Stage 3 — Techniques / moving from baseline to target"]
    R07["Stage 4 — Applying the ADM / iteration, partitioning and digital delivery"]
    R08["Stage 5 — Governance and architecture content"]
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
    click R04 "#stage-1--concepts-and-terminology--why-enterprise-architecture-exists"
    click R05 "#stage-2--adm-phases-and-scoping--the-change-method"
    click R06 "#stage-3--techniques--moving-from-baseline-to-target"
    click R07 "#stage-4--applying-the-adm--iteration-partitioning-and-digital-delivery"
    click R08 "#stage-5--governance-and-architecture-content"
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
4. [Stage 1 — Concepts and terminology / why enterprise architecture exists](#stage-1--concepts-and-terminology--why-enterprise-architecture-exists)
5. [Stage 2 — ADM phases and scoping / the change method](#stage-2--adm-phases-and-scoping--the-change-method)
6. [Stage 3 — Techniques / moving from baseline to target](#stage-3--techniques--moving-from-baseline-to-target)
7. [Stage 4 — Applying the ADM / iteration, partitioning and digital delivery](#stage-4--applying-the-adm--iteration-partitioning-and-digital-delivery)
8. [Stage 5 — Governance and architecture content](#stage-5--governance-and-architecture-content)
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

You should be able to explain and defend foundational enterprise-architecture language for connecting business capability, information and technology decisions. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — an ordinary business change first

- **Enterprise architecture:** a way to connect business goals, information, application behavior and technology choices. The “enterprise” can be the scoped organization or part under consideration, not necessarily every company system.
- **Retrieval:** finding relevant stored information for a request. In a support assistant, retrieval could select an approved handbook paragraph before a model drafts an answer; it is not automatically model training.
- **Cloud endpoint:** a network address where a cloud-hosted service accepts requests. Sending customer text there sends it across an organizational/service boundary; “the cloud” is not a location-free abstraction.
- **Jurisdiction:** the legal authority/rules relevant to a place, organization or activity. Which duties apply needs qualified review; merely selecting a nearby data-center region does not establish compliance.
- **Stakeholder concern:** a specific question an affected decision-maker needs answered, such as “Who may see support transcripts?” A useful architecture view answers that concern rather than listing every tool.

### Filled first-ten-minute example

**Actor:** the fictional support manager at Lantern Books. **Request:** help agents find the correct returns policy without exposing customer messages. **State and owner:** the policy editor owns approved handbook versions; the support team owns the customer conversation and human reply. **Failure:** a proposed assistant sends the entire conversation to an external cloud endpoint when retrieving one policy paragraph would meet the first goal. **Check:** begin with the actual business requirement—correct policy lookup—and a data-flow sketch. In ten minutes, draw agent → approved handbook lookup → agent-reviewed answer. Mark any external endpoint with “what crosses, who operates it, what rules need review?” The first architecture artifact is this grounded question/flow, not a vendor shopping list.

Capability means an ability the business needs; architecture is the organized design of a system and its relationships; governance assigns decision authority. ADM is a repeatable method, not a waterfall project plan. Separate a requirement ('answer in two languages') from a solution ('buy model X').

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

## Stage 1 — Concepts and terminology / why enterprise architecture exists

**Question:** What decision does this part of the blueprint help you make?

Enterprise architecture connects organizational change to business capability, information, applications and technology. A stakeholder has a concern; a viewpoint defines how to address a class of concerns; a view is an actual representation. A principle constrains decisions with rationale. A tool diagram without a business concern is not automatically architecture.

**Do and check:** For a fictional customer-support assistant, name three stakeholders and one concern each. Choose views answering those concerns without drawing every service.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — ADM phases and scoping / the change method

**Question:** What decision does this part of the blueprint help you make?

The Architecture Development Method is an iterative decision process. Preliminary establishes capability; A frames the vision; B develops business architecture; C addresses data/application architecture; D covers technology; E/F shape solutions and migration; G governs implementation; H manages change. Requirements management interacts throughout, rather than waiting until the end.

**Do and check:** Place a request for multilingual AI support in the cycle. Distinguish business outcome, architecture description and implementation work package.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Techniques / moving from baseline to target

**Question:** What decision does this part of the blueprint help you make?

Baseline describes the relevant current state; target describes the intended future. Gap analysis identifies what must change. Stakeholder mapping, readiness, risk and trade-off analysis help choose a feasible route. A building block expresses capability at an appropriate abstraction; a named product is not necessarily the right first architectural choice.

**Do and check:** Describe one baseline workflow, one target workflow and three gaps, then state a risk and rejected alternative for each.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Applying the ADM / iteration, partitioning and digital delivery

**Question:** What decision does this part of the blueprint help you make?

Iteration allows learning and revisiting decisions. Partitioning divides manageable concerns while keeping shared boundaries coherent. Agile delivery does not eliminate architecture; it changes cadence and the amount of detail justified now. Scope by enterprise needs, time horizon and risk rather than treating every ADM output as mandatory paperwork.

**Do and check:** Decide what a four-week pilot needs now and what should wait until an expansion decision. Explain how feedback can change the target architecture.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Governance and architecture content

**Question:** What decision does this part of the blueprint help you make?

Governance names decision rights, compliance checks and exception handling. Deliverables are agreed work products; artifacts represent particular views; building blocks describe reusable capability. A repository retains architecture knowledge, while an architecture board makes scoped decisions. Content must be useful to its consumer, not collected because a template exists.

**Do and check:** Create a one-page decision with owner, rationale, exception expiry and evidence. Label a view/artifact, a deliverable and a building block without conflating them.

**Primary reading:** [official blueprint/technical reference](https://www.opengroup.org/togaf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional support organization wants faster replies. Begin with a business measure such as verified resolution time, not an AI vendor shortlist. Describe current workflow and stakeholder concerns, identify required data/identity capabilities and compare manual improvement, retrieval support and autonomous response. The architecture decision is traceable when every proposed technology serves a requirement and a named owner accepts residual risk.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now policy forbids customer records leaving a jurisdiction. Revisit requirements and data/application/technology boundaries rather than assuming the original cloud design can remain unchanged. A smaller in-region pilot may be preferable to the cheapest global endpoint; record the trade-off and the conditions for revisiting it.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — A requirement changes the preferred option**

Lantern Books has approved local handbook search, a target of agent-reviewed multilingual drafts and a new constraint prohibiting customer text at an external endpoint until legal review. Identify the baseline, target, gap, stakeholder concern and first decision. Explain whether buying a vector database resolves the constraint.

<a id="q1"></a>
**[Q1](#answer-q1) — Must every initiative produce the same number of ADM documents?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Is choosing a vector database a business requirement?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Use a blank page, not a proprietary template: concern, baseline, target, gap, option, decision and review trigger. Populate it with fictional support data. No software, membership, cloud lab or paid course is necessary for this reasoning exercise; free standard access may require accepting personal-use/license terms.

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
**[Mixed-stage answer](#mixed-case):** The baseline is the current approved handbook-search workflow; the target adds reviewed multilingual drafting. Gaps include language/quality capability, a permitted data-processing design and operational ownership. Privacy/legal reviewers need to know what text crosses which boundary and under whose rules. Keep the approved baseline available while evaluating a constrained pilot with no customer-text transfer and obtaining the appropriate review. A vector database is a possible retrieval technology, not permission to transmit customer data or evidence of useful multilingual quality. Record the decision owner, unresolved duties and review trigger rather than calling a product choice a requirement.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. Tailor scope, iteration and content to stakeholder decisions and governance needs; unnecessary documents do not create architecture quality.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** Usually it is a solution decision. Trace it back to retrieval, latency, relevance, privacy and maintainability requirements.

## Cross-roadmap retrieval

[Practitioner](../TOGAFPractitioner/README.md) applies the method to scenarios. Foundation is a standalone certification, while OGEA-101 is its exam, not a separate third credential.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
