# Learning Artificial Intelligence Governance Professional (AIGP)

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
    R04["Stage 1 — Domain I, I.A–I.C / Foundations of AI governance"]
    R05["Stage 2 — Domain II, II.A–II.D / Laws, standards and frameworks"]
    R06["Stage 3 — Domain III, III.A–III.C / Governing AI development"]
    R07["Stage 4 — Domain IV, IV.A–IV.C / Governing deployment and use"]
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
    click R04 "#stage-1--domain-i-iaic--foundations-of-ai-governance"
    click R05 "#stage-2--domain-ii-iiaiid--laws-standards-and-frameworks"
    click R06 "#stage-3--domain-iii-iiiaiiic--governing-ai-development"
    click R07 "#stage-4--domain-iv-ivaivc--governing-deployment-and-use"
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
4. [Stage 1 — Domain I, I.A–I.C / Foundations of AI governance](#stage-1--domain-i-iaic--foundations-of-ai-governance)
5. [Stage 2 — Domain II, II.A–II.D / Laws, standards and frameworks](#stage-2--domain-ii-iiaiid--laws-standards-and-frameworks)
6. [Stage 3 — Domain III, III.A–III.C / Governing AI development](#stage-3--domain-iii-iiiaiiic--governing-ai-development)
7. [Stage 4 — Domain IV, IV.A–IV.C / Governing deployment and use](#stage-4--domain-iv-ivaivc--governing-deployment-and-use)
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

You should be able to explain and defend core AI lifecycle governance: rights, accountability, evaluation and ongoing use; not a model-building or security-engineering qualification. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — distinguish changes to data, model and deployment

- **Provenance:** evidence of where data/model material came from, who transformed it and under what rights/approvals. A filename or vendor claim alone does not establish permission to reuse training examples.
- **Subgroup evaluation:** assess outcomes separately for relevant groups/conditions, such as supported languages, rather than relying only on one aggregate score. Groups and measures must fit the use and lawful data handling; this is not permission to collect sensitive attributes indiscriminately.
- **Fine-tuning:** additional training that changes model parameters. **Retrieval** instead supplies selected context to an inference request; it need not change those parameters. Both can introduce data-rights and quality risks, but at different points.
- **Edge deployment:** execution on or close to the user's device/site rather than only a distant shared service. It can change connectivity and control assumptions; it does not automatically eliminate data leakage, updates or governance duties.
- **Agentic integration:** a system in which model-driven steps can choose or invoke tools/actions. Tool permissions, limits, authorization and human oversight must constrain actions; a model's generated instruction is not itself authority.

### Filled first-ten-minute example

**Actor:** a fictional employee requesting a summary of approved public training material. **Request:** draft a summary, not email customers or change records. **State and owner:** the content owner records provenance/rights; the application owner controls retrieval and enabled tools; a reviewer checks the draft. **Failure:** a broadly permissioned agent emails the draft externally although the approved purpose was local drafting. **Check:** compare purpose and tool authority before discussing model quality. In ten minutes, draw approved source → selected context → draft → human review and cross out the unapproved send-email edge. Record one language-specific quality check and a deactivation owner. No model call or real person data is required.

A model maps inputs to outputs; a system includes data, interfaces, people and operational controls. Training changes learned parameters; inference uses a model; retrieval supplies context without necessarily retraining it. An impact assessment considers affected people and context, not only model accuracy. Governance is repeatable accountable decisions, not a document folder.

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

## Stage 1 — Domain I, I.A–I.C / Foundations of AI governance

**Question:** What decision does this part of the blueprint help you make?

AI systems make context-dependent, often probabilistic inferences from data; a model is one component of the larger system. Complexity, opacity, autonomy and scale create risk to individuals and organizations. Governance establishes principles, roles, cross-functional collaboration, training and policies so decisions remain accountable. Fairness, safety, privacy and transparency can conflict and need context-specific choices.

**Do and check:** Create an AI inventory entry with purpose, owner, affected people, prohibited uses and review trigger. Assign business, technical, privacy and security responsibilities.

**Primary reading:** [official blueprint/technical reference](https://assets.contentstack.io/v3/assets/bltd4dd5b2d705252bc/blt0d33152fd20bc134/AIGP_Cert%20BOK.pdf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Domain II, II.A–II.D / Laws, standards and frameworks

**Question:** What decision does this part of the blueprint help you make?

Existing privacy, discrimination, consumer-protection and intellectual-property rules can apply even without an AI-specific law. Identify jurisdiction, actor role, data rights, notice, purpose and automated-decision impacts. AI-specific laws add obligations under their actual scope and effective dates. OECD, NIST and ISO frameworks/standards support governance but are not interchangeable with legal authorization.

**Do and check:** Make an applicability worksheet: jurisdiction, provider/deployer role, use, data category, affected people, legal reviewer and unresolved question. Do not fill missing law with a confident guess.

**Primary reading:** [official blueprint/technical reference](https://assets.contentstack.io/v3/assets/bltd4dd5b2d705252bc/blt0d33152fd20bc134/AIGP_Cert%20BOK.pdf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Domain III, III.A–III.C / Governing AI development

**Question:** What decision does this part of the blueprint help you make?

Define a justified use case and assess impacts before building. Data collection/training/testing require rights, representativeness, quality, provenance and security. Evaluate model and system behavior with meaningful thresholds, including subgroup and misuse cases. Release evidence, model documentation, monitoring, incident handling and retraining form a lifecycle; an offline accuracy number is not deployment approval.

**Do and check:** Design a synthetic evaluation table for a document assistant: grounded answer, refusal, unauthorized retrieval and language subgroup. Specify an acceptance gate and response when a threshold fails.

**Primary reading:** [official blueprint/technical reference](https://assets.contentstack.io/v3/assets/bltd4dd5b2d705252bc/blt0d33152fd20bc134/AIGP_Cert%20BOK.pdf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Domain IV, IV.A–IV.C / Governing deployment and use

**Question:** What decision does this part of the blueprint help you make?

Choose model/deployment options against purpose, constraints, data and workforce readiness: owned/vendor models, cloud/on-premises/edge, fine-tuning, retrieval or agentic integration change responsibility. Assess vendor terms and impact before adoption. Operate with training, monitoring, periodic assessment, communication, incident records and an actual deactivation/localization process.

**Do and check:** Compare retrieval plus a hosted model with a locally managed model using the same requirements. Write vendor questions, residual risks, a human-oversight point and a shutdown owner.

**Primary reading:** [official blueprint/technical reference](https://assets.contentstack.io/v3/assets/bltd4dd5b2d705252bc/blt0d33152fd20bc134/AIGP_Cert%20BOK.pdf). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional employer wants to rank job candidates using an AI service. Identify affected people, fairness and privacy harms, relevant employment/data-law review and the vendor's actual role. Compare abandoning automated ranking with a lower-risk administrative assistive use. Require justified purpose, data rights, representative tests, human review and a contestability path before any deployment decision. 'Human in the loop' is meaningful only if that human can understand, challenge and change outcomes.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now the same service merely drafts meeting summaries from public fictional text. The impact profile changes: prioritize recording permission, factuality, retention, sensitive-data leakage and correction rather than copying the hiring-risk worksheet unchanged. Keep a proportionate inventory, evaluation and incident route. Lower risk does not mean no governance.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — One aggregate score, a new use and excessive tools**

A summary assistant scores well overall but performs poorly in one supported language. Its training-data rights are undocumented. A team wants to fine-tune it and let it email customers automatically, claiming that moving it to edge devices removes governance concerns. Identify a data issue, an evaluation issue, an authority/use change and an accountable next decision.

<a id="q1"></a>
**[Q1](#answer-q1) — Can NIST framework alignment replace compliance with applicable law?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Does vendor certification prove your deployment is safe?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Use only fictional/public-domain-style invented text and a paper model; no external AI endpoint is required. Create an inventory, impact assessment, evaluation cases, vendor questionnaire and kill-switch procedure. Mark legal questions for review, not as resolved. Do not upload workplace data or simulate discriminatory decisions on real people.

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
**[Mixed-stage answer](#mixed-case):** Missing provenance/rights must be resolved for the intended training/reuse; moving or fine-tuning a model does not manufacture those rights. Examine the affected language separately and set justified acceptance thresholds/mitigations rather than hiding failure in an aggregate. Autonomous customer email adds an action, affected people and tool authority beyond reviewed drafting, requiring a renewed impact/use assessment, permission boundaries and an oversight/deactivation route. Edge execution changes deployment assumptions but not accountability, data rights, update or output risks. The responsible governance/business owners should defer or narrow the change until evidence and authorization support it; legal applicability still needs qualified review.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. A voluntary framework helps organize risk controls; legal applicability and duties must be assessed separately.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. Your context, data, integration, affected people and monitoring can introduce risks outside vendor evidence.

## Cross-roadmap retrieval

[CCSP](../CCSP/README.md) adds technical cloud-security boundaries; [TOGAF Practitioner](../../Architecture/TOGAFPractitioner/README.md) connects organizational change and governance. Neither is a mandatory AIGP prerequisite.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
