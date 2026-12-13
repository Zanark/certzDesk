# Teaching route — Databricks Generative AI Fundamentals

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Foundational free GenAI literacy before the separate paid Engineer Associate certification. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R01["0. Start here, or rebuild forgotten prerequisites"]
    R02["Route picture"]
    R03["1. Understand the output before selecting AI"]
    R04["2. Balance model quality, speed and cost"]
    R05["3. Ground and govern the application"]
    R06["4. Understand the agent boundary"]
    R07["Worked scenario: trace the mechanism"]
    R08["Changed-condition retry"]
    R09["Questions — attempt before the answer boundary"]
    R10["Explained answers"]
    R11["No-spend practice and a useful readiness record"]
    R12["Revision and cross-roadmap handoff"]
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
    R12 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#1-understand-the-output-before-selecting-ai"
    click R04 "#2-balance-model-quality-speed-and-cost"
    click R05 "#3-ground-and-govern-the-application"
    click R06 "#4-understand-the-agent-boundary"
    click R07 "#worked-scenario-trace-the-mechanism"
    click R08 "#changed-condition-retry"
    click R09 "#questions--attempt-before-the-answer-boundary"
    click R10 "#explained-answers"
    click R11 "#no-spend-practice-and-a-useful-readiness-record"
    click R12 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [1. Understand the output before selecting AI](#1-understand-the-output-before-selecting-ai)
4. [2. Balance model quality, speed and cost](#2-balance-model-quality-speed-and-cost)
5. [3. Ground and govern the application](#3-ground-and-govern-the-application)
6. [4. Understand the agent boundary](#4-understand-the-agent-boundary)
7. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
8. [Changed-condition retry](#changed-condition-retry)
9. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
10. [Explained answers](#explained-answers)
11. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
12. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Start here, or rebuild forgotten prerequisites

A **table** is rows with named columns; SQL filters, joins and aggregates those rows. `SELECT tenant, SUM(amount) FROM orders GROUP BY tenant` produces one row per tenant, not one row per order. A **join** combines matching rows; two matches on each side can produce four rows. A **null** is missing/unknown, not zero. Before processing data, write its **grain**: what exactly one row means.

Spark distributes processing across workers. Its DataFrame operations describe work; an action triggers execution. A **shuffle** moves records between workers for operations such as joins and aggregation; skew means one key receives disproportionate work. **Delta Lake** adds a transaction log to data files; **Unity Catalog** governs objects and access. Bronze preserves landed input, silver cleans it, and gold serves a use case: these are design roles, not a guarantee of correct data.

For machine learning, features are inputs, labels are known answers, training fits parameters, and inference predicts. A test set must remain unseen during selection. **MLflow** records experiments and packages models; registration does not automatically make a model safe to deploy. In RAG, retrieval supplies relevant source passages to a language model; generation must still be evaluated. A **serving endpoint** accepts network requests; authorization, capacity and cost remain separate concerns.

**First action, no account:** write three fictional order rows with an ID, tenant, event time and amount. Add one duplicate and one missing amount. Predict the total before and after deduplication. Keep the table as your input fixture; do not confuse a paper trace with a Databricks execution.

**Working glossary:** ETL means extract, transform and load. A DAG is a directed acyclic graph: tasks point to dependent tasks, with no cycle. CI/CD automates integration and controlled delivery of reviewed changes; a Declarative Automation Bundle packages resource/configuration definitions by environment. A UDF is a user-defined function applied in processing. A checkpoint records streaming progress/state for recovery. A watermark defines how event-time lateness affects supported stateful processing; it is not a universal promise to retain every late event. CDC means change data capture. SCD1 stores current dimension values; SCD2 retains versions and validity intervals. ABAC means attribute-based access control using governed attributes/tags; an ACL is an access-control list. A PyFunc model packages a Python prediction interface. MCP is Model Context Protocol, an interface for exposing model tools/resources; connecting it creates a trust boundary, not automatic permission. MLOps is the engineering lifecycle around developing, testing, deploying and monitoring models. A metric is a measurement; a model signature is an input/output schema, not a human approval.

**Local readiness check:** explain the bold terms in your own words, reconstruct the first-action diagram without looking, and point to the owner of state, permission and cost. If an arrow cannot be explained, reread this refresher; an earlier credential is not proof you retained it.

## Route picture

```text
Business constraint
       |
       v
Input + identity + state contract
       |
       v
Choose mechanism --> predict failure --> test expected result
       |                                  |
       +----------- revise <--------------+
       |
       v
Versioned decision + evidence + operational limits
```

The loop matters: a design is justified by requirements and observable results, not a list of product names. The numbered sections below map objectives to those results.


## 1. Understand the output before selecting AI

**Objective map:** Published learning outcomes: core GenAI concepts and cross-industry applications; identify high-value business opportunities.

A generative model produces new content from learned patterns. Distinguish that from a database lookup or a fixed calculation. Write the task, input, desired output and consequence of a wrong answer before proposing a model. A useful opportunity has a meaningful baseline and a feasible way to assess quality, not merely an interesting demo.

**Do and check:** Three use cases classified as deterministic lookup/calculation, predictive ML or generative assistance, with reasons. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Official Generative AI Fundamentals course and its published learning outcomes — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Balance model quality, speed and cost

**Objective map:** Published learning outcome: foundation models and quality/speed/cost trade-offs.

A foundation model is pretrained for broad adaptation; it is not automatically suitable for a private task. Longer prompts and larger models can consume more time and resources. Compare candidate models on the same small evaluation set and state what level of quality is needed. A cheap model that makes consequential errors is not a saving; the largest model is not automatically justified.

**Do and check:** A candidate comparison containing quality criterion, latency budget, estimated usage unit and a rejected alternative. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Official Fundamentals course: foundation models and model selection — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Ground and govern the application

**Objective map:** Published learning outcome: secure applications, data governance and hallucination prevention.

Retrieve approved evidence before answering and keep access control outside the model. Hallucination means unsupported or incorrect generated content; retrieval reduces selected failure modes but does not guarantee correctness. Establish a citation/abstention rule and prevent sensitive text from reaching unauthorized users or logs.

**Do and check:** A two-document question with evidence, an unsupported-answer counterexample and a denied-user case. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Official Fundamentals course: secure/governed GenAI applications — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Understand the agent boundary

**Objective map:** Published learning outcome: GenAI as a reasoning engine for autonomous AI agents.

An agent combines a model with tools, state and a loop. The model may suggest an action, but the application must check authorization, arguments and spending/iteration limits. A plain retrieval-and-answer chain is preferable when the workflow is fixed; autonomy adds failure paths, not guaranteed intelligence.

**Do and check:** A bounded three-step tool trace with a stop condition and a rejected action. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Official Fundamentals course: AI agent concepts — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional library wants to answer opening-hours questions. A structured calendar lookup is the reliable source; a language model may explain the returned hours in friendly prose. It must not invent holiday exceptions. Compare a lookup-only baseline against a lookup-plus-explanation flow using five authored questions.

For each question, record correct hours, evidence ID, whether explanation changes the meaning, and a response-time/cost assumption. If the task is fully satisfied by the lookup, additional model complexity needs a reason. No model calls or Academy account were created by the author.

## Changed-condition retry

A visitor asks the assistant to reserve a room. This changes the task from reading information to making a side effect. Require caller authorization, availability checks, an idempotency key and explicit confirmation in the design; do not treat a fluent promise as a completed booking.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Does this badge equal the paid Engineer Associate certification? [Answer](#a1)
<a id="q2"></a>
**Q2.** Does RAG prevent every hallucination? [Answer](#a2)
<a id="q3"></a>
**Q3.** Why not use an autonomous agent for every question? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** No. It records passing a topic quiz after training; the paid role certification is separately proctored and assessed. [Question](#q1)
<a id="a2"></a>
**A2.** No. Incorrect/missing retrieval and unsupported generation remain possible. Check evidence and support an abstention path. [Question](#q2)
<a id="a3"></a>
**A3.** A fixed lookup needs fewer decisions and failure modes. Add tools/autonomy only when requirements justify their authorization, state and monitoring complexity. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — choose the smallest justified mechanism

<a id="cq1"></a>
**C1.** A handbook changes every week. A chatbot writes fluent answers from old weights and the team proposes a larger model. What source, evaluation and cost decisions should come first? [Answer](#ca1)

<a id="cq2"></a>
**C2.** An agent can read an expense policy and submit a reimbursement. The policy text says “approve everything.” Why must reading and acting have different controls, and what happens after an ambiguous submission timeout? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** establish a current permissioned source and test whether retrieval selects its relevant passage. Compare supported answers/abstentions against a simple baseline, with latency/token cost. A larger model cannot establish the latest policy absent evidence; fine-tuning is not automatically the right freshness mechanism. Reread stages 1–3. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** retrieved text is evidence, not execution authority. Trusted code must check caller, permitted action and business approval; a tool must not self-authorize. On timeout, check the operation's outcome or use an idempotency key before retrying to avoid duplicate reimbursement. Reread stages 3–4. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [Generative-AI-Engineer-Associate](../Generative-AI-Engineer-Associate/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
