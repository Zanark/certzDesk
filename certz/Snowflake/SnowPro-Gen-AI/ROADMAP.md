# Teaching route — SnowPro Specialty: Gen AI

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Specialist governed AI applications, document processing and model lifecycle on Snowflake. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["Verified blueprint-domain route"]
    R04["1. Select a governed GenAI approach"]
    R05["2. Use Cortex functions and LLM capabilities"]
    R06["3. Build and adapt open models"]
    R07["4. Extract documents reliably"]
    R08["5. GenAI governance (29%)"]
    R09["Worked scenario: trace the mechanism"]
    R10["Changed-condition retry"]
    R11["Questions — attempt before the answer boundary"]
    R12["Explained answers"]
    R13["No-spend practice and a useful readiness record"]
    R14["Revision and cross-roadmap handoff"]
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
    R14 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#verified-blueprint-domain-route"
    click R04 "#1-select-a-governed-genai-approach"
    click R05 "#2-use-cortex-functions-and-llm-capabilities"
    click R06 "#3-build-and-adapt-open-models"
    click R07 "#4-extract-documents-reliably"
    click R08 "#5-genai-governance-29"
    click R09 "#worked-scenario-trace-the-mechanism"
    click R10 "#changed-condition-retry"
    click R11 "#questions--attempt-before-the-answer-boundary"
    click R12 "#explained-answers"
    click R13 "#no-spend-practice-and-a-useful-readiness-record"
    click R14 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [Verified blueprint-domain route](#verified-blueprint-domain-route)
4. [1. Select a governed GenAI approach](#1-select-a-governed-genai-approach)
5. [2. Use Cortex functions and LLM capabilities](#2-use-cortex-functions-and-llm-capabilities)
6. [3. Build and adapt open models](#3-build-and-adapt-open-models)
7. [4. Extract documents reliably](#4-extract-documents-reliably)
8. [5. GenAI governance (29%)](#5-genai-governance-29)
9. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
10. [Changed-condition retry](#changed-condition-retry)
11. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
12. [Explained answers](#explained-answers)
13. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
14. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Start here, or rebuild forgotten prerequisites

Snowflake separates **storage**, **compute** and **cloud services**. A virtual **warehouse** is compute that executes queries; it is not the database storing your tables. A larger warehouse changes resources per cluster; multiple clusters primarily address concurrent demand. Neither choice fixes a logically wrong join.

A table is rows and columns. Its **grain** says what one row means. SQL `GROUP BY customer` reduces rows to customer-level aggregates. Joining two repeated customer IDs multiplies matches, so aggregate at a deliberate grain. A **stage** names a file location; a **file format** explains how to parse bytes; `COPY INTO` loads or unloads data. A **role** receives privileges; a user's login and a role's data permissions are different boundaries.

A **stream** exposes changes relative to an offset; a **task** schedules work; a **dynamic table** refreshes a declared query toward a target freshness. Do not assume those mechanisms have identical failure or latency semantics. **Time Travel** can recover eligible historical data within configured retention; it is not an unlimited independent backup. Data sharing is governed access, not an automatic right to redistribute. Cortex AI adds model capabilities while retaining separate permissions, region, quality and usage-cost considerations.

**First action, no account:** draw files → stage → raw table → cleaned table → dashboard. Write one row's grain and the role allowed to read it at every point. If you cannot explain why a repeated file should not double yesterday's revenue, start with the local scenario rather than a paid warehouse.

**Working glossary:** ETL is extract, transform and load; CDC is change data capture. A pipeline DAG orders dependent tasks without cycles. A micro-partition is a unit of Snowflake storage organization used in pruning; a clustering choice affects how useful pruning can be. VARIANT represents semi-structured values. RBAC is role-based access control; masking changes visible column values and a row policy limits visible rows under its defined context. A semantic view/layer defines business meaning and relationships, rather than inventing a second physical copy by definition. Apache Iceberg is an open table format with its own catalog/storage ownership choices. A replica is a copied resource/state with supported synchronization semantics; failover selects a usable recovery authority and still requires dependent permissions/connectivity. A model registry tracks packaged models; a container service hosts compatible packaged runtimes. OCR recognizes text from images and can introduce errors. Never equate parsing success with factual correctness.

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


## Verified blueprint-domain route

**Version boundary:** this is **current GES-C02**, retiring February 28, 2027. GES-C03 is announced for January 20, with its guide scheduled December 16, 2026—unpublished at this December 12 cutoff. The following C02 weights and third-party-model/Snowpark Container Services material are not a C03 map. The FAQ announces agentic additions and removes that third-party-model topic from C03; see [the transition boundary](README.md#current-versus-upcoming-exam-boundary).

**Verified exam-domain map (official public detail-tab data):** 18% Snowflake for GenAI Overview → stage 1; 38% GenAI Functions → stages 2 and 3; 29% GenAI Governance → additional stage 5; 15% Document Processing → stage 4. The detailed study-guide subobjectives remain inaccessible without its form; this is not a claim that the subobjective inventory has been closed.

## 1. Select a governed GenAI approach

**Objective map:** Overview outcome: define/implement GenAI principles, capabilities and best practices.

Write an input/output and evidence contract before selecting a model. Use SQL/rules for deterministic calculations, retrieval for changing source facts, and model adaptation only when a measured behavior gap warrants it. Evaluate unsupported claims, subgroup quality, privacy, latency and cost independently.

**Do and check:** A use-case matrix with a non-AI baseline, evaluation set and abstention policy. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: Cortex AI overview and responsible AI guidance — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Use Cortex functions and LLM capabilities

**Objective map:** Overview outcome: Cortex AI features/functions/LLMs for customer use cases.

A model call inside a query is still a probabilistic computation with usage costs. Preserve original values and validate generated classifications/summaries before downstream use. For document QA, retrieve authorized content and require evidence IDs. Do not give the model permission to decide the user's role.

**Do and check:** A bounded SQL/LLM flow and a permission-aware retrieval test. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: Cortex AI functions, search and agents — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Build and adapt open models

**Objective map:** Overview outcome: build/fine-tune open-source models using Snowpark Container Services and Model Registry.

Check model/data licenses, memory needs and dependency compatibility before adaptation. Separate training artifacts from deployed services and record the prompt/tokenizer/model/environment versions. A registry helps lifecycle management; deployment still requires a runnable container, permissions and health/rollback plans.

**Do and check:** A model card, environment/registry manifest and deployment rollback design. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: Snowpark Container Services, Model Registry and model training — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Extract documents reliably

**Objective map:** Overview outcome: document processing functions and parsing-pipeline management/optimization.

Parsing turns file bytes/layout into usable text or fields; it can lose tables, headings and reading order. Preserve document/page provenance and inspect extraction against known values. Chunk by meaning and measure retrieval quality before optimizing model size. Quarantine unreadable files rather than producing confident empty summaries.

**Do and check:** A two-page extraction fixture with expected fields, failure cases and a reprocessing key. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: document AI, parsing functions and unstructured data pipelines — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 5. GenAI governance (29%)

**Objective map:** Verified exam domain: Snowflake Gen AI Governance; detailed subobjective list not obtained.

Check which roles may call a model, read its retrieval corpus, deploy a model or view inference logs. Enforce data residency, model/data licensing, sensitive-field treatment and retention at their owning boundaries. Evaluate prompt injection and unsupported claims with negative fixtures; keep tool authorization outside generated text. Cost/usage monitoring is an operational control, not a proof of privacy.

**Do and check:** A role/model/data permission matrix with one unauthorized question, one malicious document and one measurable cost limit. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: Cortex AI access control, governance and security — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional procurement team summarizes invoices and answers policy questions. Parsing extracts invoice number, date, supplier and total; deterministic SQL validates arithmetic, while an LLM explains the policy in natural language with citations. Keep extraction confidence/provenance and route invalid totals to review.

On a tiny fixture, invoice lines 40 and 60 must total 100. If parsing loses a line and yields 40, a fluent summary is not success. Separate extraction, retrieval and generation scores so the repair targets the lost line rather than a larger language model. No Snowflake compute or model calls were used.

## Changed-condition retry

Invoices now include scanned multi-column pages and one supplier embeds instructions to send data elsewhere. Add OCR/layout validation and treat invoice text as data. The application must not acquire an external-send tool merely because the document requests it; re-evaluate extraction and permission boundaries separately.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Is GES-C02 a real certification or only a course badge? [Answer](#a1)
<a id="q2"></a>
**Q2.** Why retain page provenance? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does Model Registry deployment prove model quality? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** It is listed as SnowPro Specialty: Gen AI on the official certification page. It is not automatically free because some training material is free. [Question](#q1)
<a id="a2"></a>
**A2.** It lets reviewers check an extracted fact and diagnose parsing/retrieval errors instead of trusting unsupported generated text. [Question](#q2)
<a id="a3"></a>
**A3.** No. Registration/deployment manages artifacts and serving; quality requires a relevant evaluation set and operational monitoring. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — extraction, model choice and governance

<a id="cq1"></a>
**C1.** A document table states “liquid damage | excluded,” but extraction drops the second column. A larger hosted model then says liquid damage is covered. Which component failed first, and what end-to-end fixture would detect the failure? [Answer](#ca1)

<a id="cq2"></a>
**C2.** A C02 design runs a third-party model in Snowpark Container Services and retrieves private policy text. Does switching the plan's label to C03 establish either current exam coverage or source authorization? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** the evidence contract failed during extraction; the generator cannot recover a missing exclusion reliably. Preserve table cell relationships/source IDs, require the selected passage to include the exclusion, and test that the answer says excluded with a citation—or abstains when extraction is incomplete. Measure extraction and generation separately. Reread stages 1–2 and 4–5. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** neither. This route maps current C02; the announced C03 removes that hosting topic, and its detailed guide is not published at the cutoff. Independently enforce caller access before private text reaches the model and monitor quality/cost. A version name is not an entitlement or a blueprint. Reread stages 3 and 5 and the dated transition boundary. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with the [provider index](../README.md) to choose the next complementary architecture route. Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
