# AAISM — current-outline learning, eligibility first

**Baseline2026-12-12; conditional2027 target.** [Credential/gates/fees](README.md) · [Sources](SOURCES.md).
Map: **3 current domains /13 areas /22 supporting tasks**. The official page announces a new
outline effective18May2027. This file is **not** a fabricated map of that future outline.
For a sitting on/after that date, stop the exam plan until the replacement is fully verified/remapped.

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
    R01["0. Eligibility gate and beginner-local capsules"]
    R02["Supplied synthetic enterprise case"]
    R03["1. AI Governance and Program Management —31%, five areas"]
    R04["2. AI Risk Management —31%, three areas"]
    R05["3. AI Technologies and Controls —38%, five areas"]
    R06["All22 supporting tasks — explicit traceability"]
    R07["Cumulative capstone and revision"]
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
    R07 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-eligibility-gate-and-beginner-local-capsules"
    click R02 "#supplied-synthetic-enterprise-case"
    click R03 "#1-ai-governance-and-program-management-31-five-areas"
    click R04 "#2-ai-risk-management-31-three-areas"
    click R05 "#3-ai-technologies-and-controls-38-five-areas"
    click R06 "#all22-supporting-tasks--explicit-traceability"
    click R07 "#cumulative-capstone-and-revision"
```

**Text route and direct section links:**

1. [0. Eligibility gate and beginner-local capsules](#0-eligibility-gate-and-beginner-local-capsules)
2. [Supplied synthetic enterprise case](#supplied-synthetic-enterprise-case)
3. [1. AI Governance and Program Management —31%, five areas](#1-ai-governance-and-program-management-31-five-areas)
4. [2. AI Risk Management —31%, three areas](#2-ai-risk-management-31-three-areas)
5. [3. AI Technologies and Controls —38%, five areas](#3-ai-technologies-and-controls-38-five-areas)
6. [All22 supporting tasks — explicit traceability](#all22-supporting-tasks--explicit-traceability)
7. [Cumulative capstone and revision](#cumulative-capstone-and-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Eligibility gate and beginner-local capsules

Before spending, record one of: `active CISM verified`, `active CISSP verified`, or `not verified`.
For this owner the only supported value is **not verified**. A prerequisite exam pass alone is
insufficient. CISM requires qualifying management experience and approval; CISSP requires qualifying
experience/endorsement, and Associate status is not CISSP. You may learn concepts while ineligible.

### A. Security management without assumed vocabulary

An **asset** is something of value (model, dataset, credentials, service or decision process).
A **threat** is a potential harmful event; a **vulnerability** is a weakness it can exploit.
A **control** reduces likelihood or impact. **Residual risk** remains after controls.
**Risk appetite** is the enterprise's broad willingness to take risk; a **threshold** makes a
specific escalation/acceptance boundary measurable. Risk acceptance belongs to the authorized
business/risk owner, not whoever runs a tool.

**Governance** sets decision rights and accountability; a **program** organizes resources,
policies, controls and measurements to implement them. A policy says what must be true; a standard
makes requirements testable; a procedure explains how work happens. **Evidence** records what
was actually done. Writing a policy does not prove compliance with it.

### B. AI lifecycle and trust boundaries

Training adjusts model parameters using examples. Inference uses a model to produce outputs.
Retrieval supplies external evidence but can introduce malicious instructions or restricted data.
A model can hallucinate, memorize sensitive examples, be manipulated through inputs or change
behaviour after an update. A vendor service shifts some operational responsibility, not all
accountability. **Data provenance** records origin/permission/transformation; **lineage** follows
where data moves; retention/deletion must cover copies, indexes and backups appropriately.

An AI output is not authorization. A human-review step is a control only if the reviewer has enough
time, context, competence and authority to intervene. **RTO** is the target time to restore a
service; **RPO** is the acceptable data-loss interval. They are business recovery objectives,
not observed recovery performance.

**Warm-up:** a policy says “all AI answers are checked,” but900answers arrive daily and reviewers
can inspect only100. Is the control implemented?
**Answer:** not as stated. Quantify coverage, prioritize risk and redesign the workflow/capacity.
A documented intention does not eliminate the unreviewed800answers.

## Supplied synthetic enterprise case

Every row is fictional; no private data, live scanner, account or paid lab is needed.

```text
USE CASE: employee benefits assistant, initially advisory, no payment/write tools.
BUSINESS OWNER: Benefits Director; SECURITY: advises/tests; PRIVACY/LEGAL: review obligations.

ASSETS
id type        owner       classification source_permission retention
M1 model       AI lead     internal       vendor contract   versioned
D1 handbook    HR          internal       approved          90days in index
D2 payroll     Finance     restricted     not approved      excluded
I1 vectorindex AI ops      internal       D1only            90days
K1 APIidentity AI ops      restricted     scoped read       rotate by policy

RISK REGISTER (ordinal1–5 scales; product is a local prioritization heuristic)
id scenario                  inherent_L inherent_I proposed_control      residual_L residual_I
R1 restricted data retrieved  4          5          ACL+redaction+tests   2          5
R2 fabricated benefits rule  4          4          cite+abstain+review   2          4
R3 vendor unavailable        3          3          manualfallback       2          3
local escalation rule: residual product>8 OR impact=5 -> business/risk owner decision

EVALUATION
version cases grounded_correct restricted_disclosures
v1      20    16               2
v2      20    18               0

INCIDENT TIMELINE
09:00 suspicious answer reported
09:10 restricted D2 identified in index
09:20 retrieval disabled; approved static handbook remains available
10:00 index rebuilt from D1; verification pending
10:30 approved test suite completes; affected-scope review still open
```

The lifecycle includes acquisition/design, training or adaptation if any, evaluation, deployment,
monitoring, change and retirement. Not every use case trains a model; do not invent a training
stage for a pure vendor inference integration.

## 1. AI Governance and Program Management —31%, five areas

| Map ID | Current official area, paraphrased | What to learn / retain |
|---|---|---|
| A1.A | Stakeholders/frameworks/regulation | Map owner, security, privacy, legal, supplier and users; record which jurisdiction/framework applies and who validates interpretation. |
| A1.B | AI strategies/policies/procedures | Translate “advisory only” into no write tools, source citation, escalation and approved-use procedure. |
| A1.C | AI asset/data lifecycle | Inventory M1/D1/D2/I1/K1 with permissions, lineage, versions, retention/deletion and accountable owners. |
| A1.D | AI security program development/management | Define charter, resourcing, risk-based control backlog, test cadence, awareness and metrics with accountable sign-off. |
| A1.E | Continuity/incident response | Connect the incident runbook, manual fallback, RTO/RPO, notification decisions and tested recovery criteria. |

### Worked governance decision

The business goal is advisory benefits lookup, so permitting payroll retrieval is not “more helpful”;
it expands purpose and risk. D2 has no approved source permission and should not enter I1.
The security team can detect/advise, but the Benefits Director owns the service decision and
authorized risk owners decide acceptance within enterprise governance. Privacy/legal owners assess
notification/regulatory obligations; the roadmap does not supply legal conclusions.

Produce a one-page charter: purpose, prohibited use, accountable owner, source/data boundary,
control owners, acceptance authority, change approval and decommission/deletion evidence.
Inventory changes must trigger reassessment; a static project-start checklist is insufficient.

**Changed-condition retry:** management changes the assistant from advisory to automatically
changing employee benefits elections. May you reuse the existing approval?
**Explained answer:** no. Reassess purpose, decision impact, authority, input validation, identity,
human intervention, records and legal obligations before enabling write tools. Require new
business/risk approval and control testing. A successful20-case advisory evaluation does not
validate a higher-impact transactional service.

**Retrieval:** policy versus evidence; RTO versus observed recovery?
**Answer:** a required condition versus proof of actions/results; a target versus a measured
duration. Use both distinctions in the incident plan.

## 2. AI Risk Management —31%, three areas

| Map ID | Current official area, paraphrased | What to learn / retain |
|---|---|---|
| A2.A | AI risk assessment/thresholds/treatment | Calculate fixture priorities, test control assumptions and escalate according to authorized thresholds. |
| A2.B | Threat/vulnerability management | Trace prompt injection, poisoned sources, data leakage and insecure tools to assets/control failures; schedule scoped tests and reassessment triggers. |
| A2.C | Vendor/supply-chain management | Record model/data/service provenance, contract/security requirements, subprocessors, changes, evidence access and exit/fallback plans. |

### Worked risk and vendor reasoning

R1 inherent product=4×5=20; proposed residual=2×5=10.
R2 moves16→8; R3 moves9→6. Under this **authored local rule**, R1 must be escalated because
10>8 and impact5. R2's product8 meets the numeric boundary, but that is not automatic security
approval: validate the controls, applicable obligations and authorized acceptance authority.
Ordinal scores rank within this exercise; subtracting them does not establish a monetary risk
reduction or statistical breach probability.

Vendor case:

```text
vendor V supplies M1 inference
contract promises encryption; update notice=none; retention=30days;
customer control requires no retained employee queries
```

Encryption does not satisfy a no-retention requirement. Resolve the contractual/technical gap,
minimize permitted data and obtain verifiable settings/evidence, or choose another design.
A supplier badge or marketing assurance is not proof that this use case's controls operate.

**Changed-condition retry:** V adds a subprocessor and silently changes the model version while
its annual security report remains unchanged.
**Answer:** trigger change-driven reassessment: map data destinations and control obligations,
review notices/contracts, rerun representative evaluations and decide whether to pause sensitive
use or use fallback. A once-yearly assessment is not enough for material midyear changes.

**Cumulative retrieval:** if D2 enters I1 despite a policy ban, can you lower R1 likelihood because
the policy exists? **Answer:** no. The incident disproves the assumed control operation.
Update observed control effectiveness and residual risk, investigate lineage/copies and seek
appropriate owner decisions. Do not keep an old “green” score to protect the release date.

## 3. AI Technologies and Controls —38%, five areas

| Map ID | Current official area, paraphrased | What to learn / retain |
|---|---|---|
| A3.A | AI security architecture/design | Draw user→identity→retrieval→model→output→review boundaries; keep authorization outside model-generated text. |
| A3.B | Lifecycle/model selection/training/validation | Set security/quality criteria for M1 selection, version changes, any adaptation, release and retirement. |
| A3.C | Data-management controls | Apply least privilege, source permission, minimization, encryption, lineage, retention and deletion verification across D1/I1/backups. |
| A3.D | Privacy/ethics/trust/safety | Evaluate affected groups, explainability, user notice and risk-based human oversight; test negative effects, not only average accuracy. |
| A3.E | Security controls/monitoring | Combine preventive/detective/corrective controls, audit trails, meaningful metrics, incident triggers and verified recovery. |

### Worked evaluation and recovery

v1 grounded correctness=16/20=80%; v2=18/20=90%.
Restricted disclosures fall2→0 **on these20cases**. That is evidence of improvement on a tiny
fixture, not proof of zero production disclosure risk or fairness across populations.
Record dataset scope, sensitive-case coverage, severity, version and adjudication.

Incident reasoning:

1. At09:10 confirm source lineage and access scope; preserve restricted evidence safely.
2. At09:20 contain retrieval while keeping the approved static handbook available.
3. Investigate how D2 entered, which copies/indexes/outputs were affected and which obligations apply.
4. At10:00 a rebuilt index is only a remediation step, not recovery proof.
5. At10:30 tests complete, but the affected-scope review remains open; business/incident owners
   decide phased restoration and communications using verified evidence.

If a fictional RTO is60minutes from09:00, verified restoration by10:30 would miss it by30minutes;
but the fixture does not yet establish complete restoration. Do not call09:20 containment “full
recovery” solely to meet the target. For an RPO, identify actual source/index change/recovery times;
no unsupported data-loss claim can be calculated from the supplied timeline alone.

**Changed-condition retry:** the team disables retrieval but a response cache still serves a D2
answer. **Answer:** containment must cover caches, downstream copies and access paths, not just
one component. Identify affected cache keys/versions, purge or restrict safely, verify absence via
authorized synthetic tests and reassess previously served outputs. Preserve necessary incident
records under access/retention rules instead of deleting evidence indiscriminately.

**Cumulative retrieval:** procurement offers a cheaper model with no version pinning, and v2 was
tested only on the current model. Can the lower fee close R3?
**Answer:** no. Reassess vendor/change/continuity controls, repeat validation and compare total
operational risk/cost. Governance scope, supplier requirements and monitoring all travel together.

## All22 supporting tasks — explicit traceability

The issuer lists these separately from the13 knowledge areas. Each is mapped below so domain
headings cannot conceal an omitted job practice. Task-to-area associations are authored teaching
mappings, not additional issuer weightings.

| Task | Supporting practice, paraphrased | Map and required local output |
|---|---|---|
| T01 | Collaborate on charter/roles aligned to business | A1.A/D: advisory-only charter and named acceptance authority. |
| T02 | Establish/maintain AI security policy/procedures | A1.B: no-payroll rule with testable ingestion/review procedure. |
| T03 | Responsible use/frameworks/ethics/regulation | A1.A, A3.D: applicability/obligation register reviewed by qualified owners. |
| T04 | Oversee risk lifecycle/enterprise impact | A2.A: R1–R3 assessment, treatment, acceptance and reassessment plan. |
| T05 | Assess AI threat landscape | A2.B: source injection/leakage/supplier-change scenarios tied to assets. |
| T06 | Monitor internal/external risk-change factors | A2.A/C: transactional-use and vendor-version triggers. |
| T07 | Testing/vulnerability management | A2.B, A3.E: scoped test plan, severity, remediation and retest evidence. |
| T08 | AI impact assessment/regulatory conformity | A1.A, A3.D: affected-person/decision impact and qualified compliance review. |
| T09 | Embed/verify vendor AI security requirements | A2.C: retention/version/notice contract gap and verification request. |
| T10 | AI-specific security architecture | A3.A: trust-boundary diagram and independent authorization path. |
| T11 | Integrate AI with enterprise architecture | A1.D, A3.A: identity/data/incident ownership integration, not an isolated model island. |
| T12 | Implement/review controls for acceptable risk | A2.A, A3.E: control effectiveness and authorized R1 decision. |
| T13 | Inventory/classify AI data/assets | A1.C: M1/D1/D2/I1/K1 lifecycle register. |
| T14 | Treat data-lifecycle security risk | A3.B/C: source permission, index/cache deletion and backup handling plan. |
| T15 | Investigate/document/report AI incidents | A1.E: evidence/affected-scope/obligation record and reporting owners. |
| T16 | Contain/notify/escalate/eradicate/recover | A1.E, A3.E: timed incident runbook, cache retry and verified restoration gates. |
| T17 | Include AI risk in BCP/DR | A1.E: static-handbook fallback plus RTO/RPO assumptions and test plan. |
| T18 | Define/monitor security metrics | A3.E: scoped disclosure/correctness/coverage metrics with denominators. |
| T19 | Review/implement AI security tools | A1.D, A3.E: tool selection by control gap, operation/ownership and evidence, not brand count. |
| T20 | Risk-based human oversight/trust/safety | A3.D: reviewer workload/intervention/appeal and quality/robustness checks. |
| T21 | AI-specific awareness/acceptable use | A1.B/D: teach staff no payroll entry, source verification and incident reporting. |
| T22 | Advise lifecycle security risk/controls | A3.B: stage gates from supplier/model selection through decommissioning. |

## Cumulative capstone and revision

Close the answers. The owner has no verified active prerequisite. The proposed exam is June2027.
The assistant has become transactional, V changes retention to90days and the cached D2 response
survives retrieval shutdown. What comes first?

**Explained answer:** keep exam eligibility and June's replacement outline explicitly unresolved;
do not pay as if either were verified. For the service, contain every active disclosure path,
preserve scoped evidence, escalate to incident/privacy/business owners, reassess changed purpose
and supplier conditions, retest revised controls and require authorized restoration/risk decisions.
Passing a practice quiz or having a security certificate cannot replace those operational decisions.

After each stage, reconstruct the relevant asset/control/risk relationship without notes. At the
next session mix one previous task into a new scenario. After a week change a threshold, source
permission or vendor condition and explain which prior approval is invalidated. Keep a mistake log:
claim, evidence, missing assumption, corrected decision. This cumulative method is study design,
not a claim that the learner has completed CPE or earned a credential.

Retain: eligibility/date gate,13-area checklist,22-task checklist, charter/inventory, risk/vendor
register, architecture/evaluation card, incident/continuity runbook and revision log. None establishes
personal eligibility, legal compliance, production control effectiveness or exam readiness.
Current-outline learning can proceed; later2027 examination completeness stays **on hold** until
the announced new blueprint is actually available and read.
