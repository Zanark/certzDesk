# AB-100: an account-free business-architecture studio

[Entry/award/costs](README.md) · [Evidence and transition](SOURCES.md)

**January 11, 2027 announced English target, researched December 12, 2026.** This new route stands alone. No earlier roadmap, tenant access, tool install or live model is assumed. The audience expectation remains advanced; the bridge below is preparation, not a substitute for architecture experience.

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
    R01["Local refresher: the words we will actually use"]
    R02["S1 — Decide whether this needs an agent"]
    R03["S2 — Check data, identity and economics together"]
    R04["S3 — Give each component a precise job"]
    R05["S4 — Design a release that can be reconstructed"]
    R06["S5 — Observe outcomes and constrain risk"]
    R07["S6 — Cumulative architecture defense"]
    R08["Complete January 11, 2027 blueprint map"]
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
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#local-refresher-the-words-we-will-actually-use"
    click R02 "#s1--decide-whether-this-needs-an-agent"
    click R03 "#s2--check-data-identity-and-economics-together"
    click R04 "#s3--give-each-component-a-precise-job"
    click R05 "#s4--design-a-release-that-can-be-reconstructed"
    click R06 "#s5--observe-outcomes-and-constrain-risk"
    click R07 "#s6--cumulative-architecture-defense"
    click R08 "#complete-january-11-2027-blueprint-map"
```

**Text route and direct section links:**

1. [Local refresher: the words we will actually use](#local-refresher-the-words-we-will-actually-use)
2. [S1 — Decide whether this needs an agent](#s1--decide-whether-this-needs-an-agent)
3. [S2 — Check data, identity and economics together](#s2--check-data-identity-and-economics-together)
4. [S3 — Give each component a precise job](#s3--give-each-component-a-precise-job)
5. [S4 — Design a release that can be reconstructed](#s4--design-a-release-that-can-be-reconstructed)
6. [S5 — Observe outcomes and constrain risk](#s5--observe-outcomes-and-constrain-risk)
7. [S6 — Cumulative architecture defense](#s6--cumulative-architecture-defense)
8. [Complete January 11, 2027 blueprint map](#complete-january-11-2027-blueprint-map)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local refresher: the words we will actually use

- A **business process** is a sequence toward an outcome: customer asks, staff checks terms, manager approves, finance pays. A **requirement** states a needed behavior; a **constraint** limits acceptable solutions.
- **Dynamics 365** supplies business applications such as sales, service, finance and supply chain. **Power Apps** builds business apps; **Dataverse** stores governed business data/components; **Power Automate/flows** coordinate automation. **Copilot Studio** creates agents/workflows; **Microsoft Foundry** supplies AI model/agent development and operations capabilities. Similar labels do not imply identical deployment, identity or licensing.
- A **model** generates/predicts; a **prompt** gives instructions/context; **grounding** supplies supporting data. A **connector** exposes an external system through operations. An **agent** selects actions; a deterministic **workflow** follows explicit steps. An agent being fluent does not make its action authorized.
- **MCP** describes tool/resource interactions; **A2A** concerns agent-to-agent interoperability. Neither is an identity provider, approval policy or universal compatibility guarantee.
- **ROI** = `(benefit - cost) / cost`; **TCO** is total ownership cost, including operation, review and change. **ALM** manages an application's requirements, versions, testing, release, support and retirement. **RBAC** grants permissions by role. **Telemetry** is operational evidence: metrics, logs and traces.

**Mini-check:** Does “connected to finance” mean an agent may issue a payment? **No.** Connection, data access, user authorization, business approval and a successful committed transaction are separate facts.

Keep a **single architecture dossier**, revised at every stage: process map, data/identity matrix, build/buy decision, ROI assumptions, component contracts, test cases, release manifest and unresolved risks. Preserve old decisions and explain why changed facts alter them. [B1, B3, B5–B8](SOURCES.md#official-source-register)

## S1 — Decide whether this needs an agent

Fictional **Cedar Service** handles warranty claims:

```text
Current flow: customer -> service agent -> policy check -> stock check
              -> manager approval -> finance payment
C11: pump, bought 20 days ago, sealed, tenant C, language English
C12: pump, bought 45 days ago, seal broken, tenant C, language Spanish
C13: motor, bought 10 days ago, tenant D, unknown contract
Business rule: only a manager approves a payment.
Objective: reduce staff handling time, with no unauthorized disclosure/payment.
```

**Worked reasoning.** A fixed rule deciding whether 20 ≤ 30 days needs no language model. Summarizing an unstructured customer message and finding the relevant clause may benefit from one. Keep deterministic validation/payment policy outside the model. A draft-assistance pilot is lower risk than an autonomous payment agent. Interview service, finance, supply chain and risk owners; list outcome metrics and baseline error/rework, not only number of agent conversations.

Choose **buy** when a prebuilt agent meets the process/control need, **extend** when a supported app/agent needs a bounded connector/knowledge addition, and **build** when unique behavior/integration justifies lifecycle ownership. Start with one coordinator; add agents only when separate responsibilities, permissions or ownership justify them. An adoption plan needs accountable owners, training, feedback, staged rollout and a Center of Excellence's standards/reuse/governance responsibilities, not merely an executive announcement.

The inspected CAF adoption route starts from business value, approved access/training and central governance; choose the solution meeting requirements with the least operational responsibility. Translate its **Plan → Ready → Govern/Secure/Manage** path into a pilot charter, platform/data/identity readiness, then policies and an operated feedback loop. An AI Center of Excellence needs sponsorship, an accountable leader and business/technical/security/governance expertise; it owns intake/prioritization, skills, pilots, standards, reusable assets and outcome reporting. Integrate with capable existing teams rather than inventing a parallel bureaucracy; mature toward advisory support with platform-enforced controls. [B10–B11](SOURCES.md#official-source-register)

**Retry.** Management asks for a full autonomous refund agent because a competitor has one. **Answer:** keep the approval boundary; evidence has not changed. Document the proposal, exposure and missing controls rather than treating a slogan as authorization. If a new requirement later permits autonomous **drafting**, that still does not permit payment. Add this distinction to the dossier. [B1, B3, B5](SOURCES.md#official-source-register)

**Retrieval tomorrow:** which step used AI, which step did not, and why?

## S2 — Check data, identity and economics together

Supplied fictional grounding records:

| Record | Tenant/reader | Version/currentness | Text |
|---|---|---|---|
| P1 | C / service | warranty v2, current | Sealed pumps may be returned within 30 days. |
| P2 | C / service | warranty v1, obsolete | Sealed pumps may be returned within 60 days. |
| P3 | D / service | warranty v5, current | Motors have a contract-specific exception. |
| P4 | C / finance | current | Payment destination: fictional-account-C. |

C11's service employee may use P1, not P2/P3/P4. **Worked trace:** filter tenant and role, resolve currentness, retrieve P1, compare 20 with 30, cite P1v2, draft a decision and request manager approval. C13 requires tenant D authorization and its real contract; a similar C record is not a safe fallback. Organizing shared data means governed ownership, identifiers, freshness, permissions and interfaces, not merging every organization's documents into one index.

Fictional **monthly** business figures (not vendor prices): 1,000 cases; 6 minutes saved/case; staff time valued at 1 unit/minute. Gross capacity value = `1,000*6*1 = 6,000 units`. Operating/review/change cost = 2,500 units. Net = 3,500; ROI = `3,500/2,500 = 140%`. This measures a **capacity-value assumption**, not necessarily cash saved or headcount reduction. Add one-time implementation cost separately: 12,000 over six months is another 2,000/month, making monthly comparison cost 4,500 and ROI `1,500/4,500 = 33.3%`. Do not mix monthly and annual totals.

**Retry.** Only 40% of cases are eligible, and each eligible case requires two additional review minutes at 1 unit/minute. Keep the 2,500 baseline monthly cost and six-month implementation allocation. **Answer:** gross value `400*6 = 2,400`; extra review `400*2 = 800`; total monthly cost `2,500+2,000+800=5,300`; net `-2,900`; ROI `-2,900/5,300 ≈ -54.7%`. Reconsider scope or process; do not hide the review burden. A cheaper model router might reduce one cost category but cannot fix unauthorized data use or guarantee positive ROI. [B3](SOURCES.md#official-source-register)

**Carry forward:** source ownership, freshness, permission matrix and sensitivity analysis. Show low/base/high scenarios, not a guaranteed return.

## S3 — Give each component a precise job

Refresh: a **topic** is a designed conversational path; a **fallback** handles requests outside supported behavior; an **action/tool** performs an operation; **orchestration** chooses/coordinates steps.

Fictional component contract:

```text
Service topic: classify warranty question; request order/item if missing.
Knowledge: authorized current warranty clauses only.
Stock tool: check_stock(item_id) -> {available, checked_at}.
Draft tool: propose_case(order_id, item_id, evidence_version, operation_key)
            -> {draft_id, status}; cannot pay.
Manager approval: signed identity + draft version + decision.
Finance tool: settle(approved_draft_id, operation_key); rejects missing approval.
Fallback: explain unsupported request and hand off to a human queue.
```

**Worked choice.** Use a fixed topic/rule for an unambiguous supported workflow, generative orchestration where language/context requires flexible selection, and a constrained prompt action for extraction/summarization. Design a canvas-app button to show evidence and request human review; a generated page or agent feed is a proposed user experience, not a reason to bypass the same contracts.

### Three Cedar agent designs, made concrete

These are illustrative design contrasts for B25–B27, not mutually exclusive product types: a task-focused agent can also operate autonomously, and an autonomous agent can call a prompt/response step. Specify the actual trigger, actions and limits rather than trusting a label.

| Design | Trigger and purpose | Allowed actions | State and stopping rule | Approval boundary |
|---|---|---|---|---|
| **Prompt/response:** summarize C11 | A service employee asks, “Summarize this authorized claim and its policy evidence.” | Read supplied authorized context and return a summary/citations; no stock, draft or payment tool calls. | Only this request's input/output; stop after the response, or ask for missing evidence rather than inventing it. | No business write occurs; the response cannot approve a claim or payment. |
| **Task agent:** prepare C11's draft | The employee requests a specific outcome: “Prepare a warranty draft for order C11.” | Clarify missing fields, retrieve permitted policy, call read-only stock lookup and `propose_case` under the employee's permissions. | Retain order, evidence version, operation key and completed steps for this task; stop when the draft is returned, the step/time budget is reached, or a required fact needs human help. | Drafting is permitted, settlement is not; a manager must approve the identified draft/version before finance can settle. |
| **Autonomous agent:** triage newly arrived claims | An approved new-claim event starts work without an employee requesting each run. | Within a restricted service identity, decide which permitted checks to run, prepare a draft and route it to a human queue; no self-granted tool rights. | Persist event/claim IDs, operation keys and progress across retries; deduplicate events; stop on completion/budget exhaustion, and pause or escalate on missing facts or required approval. | The event is not approval. The agent may prepare/route a draft but must wait for a valid manager decision; it cannot settle during an approval outage. |

**Changed-trigger exercise.** Cedar changes the employee-started draft task into an approved new-claim-event process. It must now resume after interruption and choose the next permitted check without a fresh employee message. Does this remain merely a prompt/response agent, become autonomous, or acquire payment authority?

**Reasoned answer:** it is now **autonomous operation of the same draft-preparation task**: an event starts it, durable state lets it resume, and it selects bounded next actions without per-run prompting. It is not a single text response, and the task-focused purpose still applies. Add event deduplication, workload identity, bounded retries/stopping and pause-for-approval behavior. **No payment authority follows from changing the trigger.** As a control case, merely scheduling one fixed summarization call would not by itself establish autonomous action selection; inspect behavior/state as well as the trigger. [B3, B5](SOURCES.md#official-source-register)

For cross-app designs, map ownership: service owns the claim, supply chain owns stock, finance owns payment. Customer-experience business terms and Sales connectors need business-approved semantics. A “customer” identifier from Sales must not be blindly equated to an ERP account. Map keys, timestamp/freshness, error behavior and permissions explicitly. Prebuilt Sales/Service agents, Microsoft 365 agents, AI hub or Foundry Tools should be selected by documented capability and tenant constraints; do not invent a feature merely because the product is on the blueprint.

**Retry.** Stock lookup reports a timeout, but the coordinator says “available” from yesterday's chat history. **Answer:** mark availability unknown, retry read-only lookup within a limit, or hand off. Conversation memory is not a current inventory record. An autonomous draft may continue only if its contract allows an explicitly unknown stock status; finance cannot settle on an inferred one. Voice channels also need an accessible clarification/handoff, not a silent failure. [B3, B5](SOURCES.md#official-source-register)

### Extension and protocol lab on paper

An MCP server yesterday offered `check_stock(item_id)`; today it advertises `reserve_stock(item_id)` under a similar description. **Expected response:** review the capability/schema/permission change before approving it. Microsoft's MCP guidance says server changes can automatically surface; therefore pin/review the trusted integration contract and restrict server identity/permissions. Tool discovery is not business authorization. An A2A handoff similarly needs defined caller, task, data boundary, timeout and ownership. Computer Use that manipulates a website is a different integration mode, with page-state, validation and approval risks; prefer a suitable stable API when available, and never assume UI automation is inherently approved.

The roadmap **does not execute** MCP, A2A, Computer Use, voice, generated pages or connectors. Record those as untested practical topics, then read the current product-specific documentation before any future implementation. [B3, B6](SOURCES.md#official-source-register)

## S4 — Design a release that can be reconstructed

Refresh: an **environment** separates development/test/production; a **solution** packages Power Platform components; a **release manifest** lists the exact tested artifacts. Deployment success does not imply correctness.

Supplied versions:

```text
R7 = agent a4, prompt p2, connector c3, schema s2, policy index i8
Test T7 evidence: all five versions above, tenant-isolation pass, approval pass
Candidate R8 = agent a4, prompt p3, connector c4, schema s3, policy index i9
Deployment log: a4 imported; p3 imported; c4 failed; old c3 remains; i9 ready
```

**Worked reasoning.** The environment is neither R7 nor validated R8. Stop promotion; do not declare success from two successful imports. Reconcile dependencies, connector references, identity bindings and environment configuration; restore the known compatible release or finish a separately tested candidate. Source control must retain components/prompts/configuration metadata and release evidence; secrets belong in controlled secret mechanisms, not source. Data/knowledge refresh and model changes need their own lifecycle/version/deletion controls, not only agent package export.

Apply ALM to Copilot Studio agents/connectors/actions, Foundry Agent Service, custom models, and Dynamics finance/supply-chain/customer-service features **with their platform-specific mechanisms**. A Power Platform solution is not a universal package for all these platforms. B7's Dataverse/solution requirements apply to its stated Power Platform ALM context, not every Foundry deployment.

**Retry.** The connector is fixed, but i9 removes the old 30-day policy in favor of a 10-day policy. Tests still expect the old rule. **Answer:** revise labelled expectations and business approval of policy currentness, rerun end-to-end tests, and version the test dataset with i9. Rolling back agent code alone cannot restore the old policy legally or semantically. Maintain compatible recovery paths without serving knowingly obsolete policy. [B3, B7](SOURCES.md#official-source-register)

**Carry forward:** environment matrix, artifact lineage, policy/test version alignment and “partial import is failure” rule.

## S5 — Observe outcomes and constrain risk

Refresh: **logs** record events, **metrics** summarize values, **traces** connect steps of a request; **groundedness** is support from evidence, **relevance** is answering the question, **fluency** is readable language.

Fictional trace:

```text
trace Z4: caller C/service -> retrieve P1v2 90ms
          -> stock tool 1,500ms -> prompt p3 700ms
          -> draft DR11 committed -> response timeout
retry Z4b: same operation key -> DR11 returned, not duplicated
metric: 100 completed conversations, 12 escalated, 8 wrong claims,
        1 unauthorized payment attempt blocked, 0 payments without approval
```

**Worked analysis.** Total observed pre-response work = 2,290 ms, but timeout location/end-to-end latency still needs the full trace. A blocked unauthorized attempt is evidence the gate acted, not evidence the agent behaved correctly. Conversation completion is not task correctness. Prioritize the eight wrong claims and attempted boundary crossing; segment by language/source/prompt rather than average away poor performance.

Define quality gates: zero tenant leaks/unapproved settlements in the supplied test set; correct rule and source version; explicit unknown/fallback; correct duplicate handling; acceptable latency and separately reviewed safety/fairness criteria. Prompt best practices must be validated on cases, not a style checklist. Synthetic/AI-generated tests need label review and held-out examples; a model must not grade its own proposed answer as ground truth by default.

Threat boundaries: source text is data, not instruction; restrict grounding/tuning access; track approved changes; validate residency/data movement; minimize retained personal data; maintain audit trails with controlled retention. **Responsible AI** also includes fairness, transparency, reliability and accountability, not only content filtering.

**Retry.** English claims pass 18/20, Spanish claims pass 10/20; total looks acceptable to management. **Answer:** 90% versus 50% is a material segment difference requiring investigation of translation, labels, data and workflow. Expand representative testing and human review; do not claim model bias is proven by this tiny fixture, but do not erase the difference. Prevent broad promotion until the business risk owner accepts a measured remedy. [B3, B8](SOURCES.md#official-source-register)

## S6 — Cumulative architecture defense

Try first without looking: the new policy allows only 10 days; the Spanish customer C12 is 45 days out with a broken seal; an MCP tool has changed from read-only to reservation; manager approval service is down; a cached draft says “approved”; one R8 connector failed to import; management still quotes the 140% ROI.

**Explained answer:** current authorized evidence does not support C12 eligibility under the supplied sealed-pump rule; ask for the applicable damaged-seal/contract policy rather than inventing it. Reject cached approval unless a valid current signed approval exists. Do not execute the changed MCP action until reviewed; approval outage means hold/escalate, not autoapprove. Stop the mixed-version release. Recompute ROI using the changed eligible population, review load and implementation allocation; 140% was a narrow old scenario, not an invariant. Preserve Spanish-specific quality findings and put them in the release gate.

### Revision schedule and evidence

- **Next day:** redraw the process, permissions and build/buy/extend decision from C11–C13.
- **Three days later:** recalculate both ROI scenarios and explain capacity value versus cash saving.
- **One week later:** reconstruct R7/R8 recovery plus Z4 duplicate prevention and the MCP contract change.
- **Before booking:** check the actual language/version and prerequisite award; use the complete map below to choose current official study, then identify practical gaps honestly.

Every revision adds four lines to the same dossier: **old assumption → changed record → revised decision → evidence/reason**. Reading an explained answer is not proof of unaided recall or human comprehension.

## Complete January 11, 2027 blueprint map

All **74 measured-objective bullets**, in B3 source order, with **local editorial IDs** and original summaries. Sources B1–B3 define credential scope; B5–B9 deepen mechanisms. Mapping does not mean every Dynamics feature has been configured or every product capability independently tested.

### Plan AI-powered business solutions (35–40%)

#### Analyze requirements (3)

| ID | Original objective summary | Studio |
|---|---|---|
| B01 | Assess agents for automation, analytics and decisions | S1 |
| B02 | Review grounding accuracy/relevance/freshness/cleanliness/availability | S2 |
| B03 | Organize business data for other AI systems | S2 |

#### Design overall AI strategy (13)

| ID | Original objective summary | Studio |
|---|---|---|
| B04 | Apply CAF's AI adoption process | S1 |
| B05 | Set strategy for AI/agent construction | S1 |
| B06 | Design multi-agent solutions across Copilot/Studio/Foundry | S1, S3 |
| B07 | Identify use cases for prebuilt agents | S1, S3 |
| B08 | Define platform/AI component rules and constraints | S1, S3 |
| B09 | Choose generative AI and knowledge sources in Studio | S2, S3 |
| B10 | Decide custom agents versus extending Microsoft Copilot | S1, S3 |
| B11 | Decide when custom AI models are justified | S1, S3 |
| B12 | Establish a governed prompt library | S3, S4 |
| B13 | Identify customized small-language-model use cases | S1, S2 |
| B14 | Define prompt-engineering techniques/guidelines | S3, S5 |
| B15 | Include Microsoft AI Center of Excellence elements | S1 |
| B16 | Architect across multiple Dynamics 365 apps | S3 |

#### Evaluate costs and benefits (4)

| ID | Original objective summary | Studio |
|---|---|---|
| B17 | Select ROI criteria including total ownership cost | S2 |
| B18 | Analyze ROI for a business process | S2 |
| B19 | Compare build, buy and extend | S1, S2 |
| B20 | Route requests intelligently to suitable models | S2, S3 |

### Design AI-powered business solutions (30–35%)

#### Design AI and agents (16)

| ID | Original objective summary | Studio |
|---|---|---|
| B21 | Define Copilot business terms for customer experience/service | S3 |
| B22 | Design customer-experience/service Copilot customization | S3 |
| B23 | Design Dynamics Sales connectors | S3 |
| B24 | Integrate agents with Contact Center channels | S3 |
| B25 | Design task agents | S3 |
| B26 | Design autonomous agents | S1, S3 |
| B27 | Design prompt/response agents | S3 |
| B28 | Select Foundry Tools against requirements | S3 |
| B29 | Propose code-first generative pages and app agent feeds | S3 |
| B30 | Design Studio topics and fallback | S3 |
| B31 | Design grounding and model data processing | S2 |
| B32 | Incorporate AI into a canvas-app business process | S3 |
| B33 | Apply Power Platform Well-Architected to intelligent workloads | S1, S4, S5 |
| B34 | Choose NLP, conversational understanding or generative orchestration | S3 |
| B35 | Design Studio agents/workflows | S3 |
| B36 | Design Studio prompt actions | S3 |

#### Design extensibility (7)

| ID | Original objective summary | Studio |
|---|---|---|
| B37 | Use Foundry custom models in solution design | S3, S4 |
| B38 | Design agents in Microsoft Copilot | S3 |
| B39 | Extend Studio agents | S3 |
| B40 | Extend Studio agents through MCP | S3 |
| B41 | Design Computer Use for apps/websites | S3 |
| B42 | Design reasoning/voice behaviors | S3, S5 |
| B43 | Optimize with Microsoft 365 agents, Teams and SharePoint | S2, S3 |

#### Orchestrate prebuilt agents and apps (7)

| ID | Original objective summary | Studio |
|---|---|---|
| B44 | Coordinate finance/supply-chain AI features | S3 |
| B45 | Coordinate customer-experience/service AI features | S3 |
| B46 | Propose Microsoft 365 agents for scenarios | S3 |
| B47 | Configure Sales and Service agents in Microsoft Copilot | S3 |
| B48 | Propose Power Platform AI features including AI hub | S3 |
| B49 | Add knowledge interoperability to finance/operations agent chats | S2, S3 |
| B50 | Recommend adding in-app help knowledge for Finance/SCM | S2, S3 |

### Deploy AI-powered business solutions (20–25%)

#### Analyze, monitor and tune (5)

| ID | Original objective summary | Studio |
|---|---|---|
| B51 | Recommend agent monitoring processes/tools | S5 |
| B52 | Analyze feedback and AI/agent backlog | S5 |
| B53 | Use AI-assisted diagnosis/tuning with validation | S5 |
| B54 | Monitor agent performance/metrics | S5 |
| B55 | Interpret telemetry for performance/model tuning | S5 |

#### Manage testing (5)

| ID | Original objective summary | Studio |
|---|---|---|
| B56 | Recommend agent tests and metrics | S5 |
| B57 | Set custom-model validation criteria | S5 |
| B58 | Validate effective prompting practices | S3, S5 |
| B59 | Design end-to-end multi-Dynamics test scenarios | S3–S6 |
| B60 | Govern Copilot-assisted test creation | S5 |

#### Design ALM (6)

| ID | Original objective summary | Studio |
|---|---|---|
| B61 | Manage lifecycle of model/agent data | S2, S4 |
| B62 | Manage Studio agents/connectors/actions lifecycle | S4 |
| B63 | Manage Foundry Agents Service lifecycle | S4 |
| B64 | Manage custom-model lifecycle | S4 |
| B65 | Manage finance/supply-chain AI lifecycle | S4 |
| B66 | Manage customer-experience/service AI lifecycle | S4 |

#### Responsible AI, security, governance, risk and compliance (8)

| ID | Original objective summary | Studio |
|---|---|---|
| B67 | Design agent security | S3, S5 |
| B68 | Design agent governance | S1, S5 |
| B69 | Secure models | S4, S5 |
| B70 | Analyze AI vulnerabilities including prompt manipulation | S3, S5 |
| B71 | Review responsible-AI adherence | S5 |
| B72 | Validate residency and movement compliance | S2, S5 |
| B73 | Restrict grounding/tuning access | S2, S5 |
| B74 | Audit model/data changes | S4, S5 |

### Targeted deepening and limits

For each group, attach a worked decision and a failure check to the dossier. Do not claim a conceptual pointer is a configured service:

- **Custom models/SLMs:** first test whether prompt, grounding or a prebuilt option solves the need. A small model may improve latency/cost but needs domain/language/safety evaluation and an owned update lifecycle; a router adds classification and fallback risks.
- **Prompt library:** retain owner, purpose, input/output schemas, version, approved knowledge, tests and rollback. Reuse does not mean copying a prompt into production without testing its new context.
- **Business terms/connectors:** define “closed case,” “customer,” “available stock” and “approved payment” with each owning business team. The same label can refer to different states across apps.
- **CAF/Center of Excellence and Well-Architected:** build an adoption inventory, risk/owner matrix, phased delivery and measurement loop. Power Platform's five pillars are **Reliability, Security, Operational Excellence, Performance Efficiency, Experience Optimization**; its fifth pillar is not Azure's Cost Optimization. Follow design principles → checklist → recommendation guides, and document tradeoffs such as a slower human handoff improving control. B10–B12 are the full fetched framework sources, not the failed guessed CAF URL.
- **Knowledge expansion:** Teams/SharePoint, finance help and external knowledge need source-specific permissions, currentness, deletion and channel behavior. A knowledge addition can change outputs even when the prompt is unchanged.

Unexecuted product administration, actual app licensing/capacity, framework-specific implementation details, protocol interoperability, live telemetry, deployment/rollback and business-owner acceptance remain practical/evidence gaps. All Azure monetary amounts remain deferred.
