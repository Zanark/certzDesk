# Teaching route — SnowPro Advanced: Architect

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Advanced enterprise data/AI architecture, governed sharing and cost/performance decisions. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R04["1. Requirements and end-to-end flows"]
    R05["2. Security, compliance and continuity"]
    R06["3. Performance and tool selection"]
    R07["4. Sharing, semantics and open formats"]
    R08["5. AI-enabled and agentic architecture"]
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
    click R04 "#1-requirements-and-end-to-end-flows"
    click R05 "#2-security-compliance-and-continuity"
    click R06 "#3-performance-and-tool-selection"
    click R07 "#4-sharing-semantics-and-open-formats"
    click R08 "#5-ai-enabled-and-agentic-architecture"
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
4. [1. Requirements and end-to-end flows](#1-requirements-and-end-to-end-flows)
5. [2. Security, compliance and continuity](#2-security-compliance-and-continuity)
6. [3. Performance and tool selection](#3-performance-and-tool-selection)
7. [4. Sharing, semantics and open formats](#4-sharing-semantics-and-open-formats)
8. [5. AI-enabled and agentic architecture](#5-ai-enabled-and-agentic-architecture)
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

**Version boundary at 2026-12-12:** this is preparation for **upcoming ARA-C02 English (launch December 15)**, not the currently available ARA-C01 exam. ARA-C01 English retires February 28, 2027; Japanese timing differs (expected mid-March C02 launch and C01 retirement). See the [dated overview](README.md#current-versus-upcoming-exam-boundary). Do not apply the following C02 domain weights to C01. Detailed C02 subobjectives remain a source-access gap even though its study guide was scheduled for December 1.

**Verified exam-domain map (official public detail-tab data):** 27% Accounts/Security → stage 2; 27% Snowflake Architecture → stages 1, 4 and 5; 20% Data Engineering → stages 1 and 4; 26% Performance and Cost Optimization → stage 3. The detailed study-guide subobjectives remain inaccessible without its form; this is not a claim that the subobjective inventory has been closed.

## 1. Requirements and end-to-end flows

**Objective map:** Overview outcome: design source-to-consumption data flow.

Write freshness, availability, ownership, residency and cost constraints before selecting ingestion. Identify which system owns each record and where derived copies arise. A dashboard's freshness is limited by the slowest upstream step, so an aggressively sized query warehouse cannot repair stale ingestion.

**Do and check:** A source-to-consumer diagram with latency/ownership budgets on every boundary. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: architecture, ingestion and data pipelines — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Security, compliance and continuity

**Objective map:** Overview outcome: deploy architecture meeting business/security/compliance requirements.

Use account and role boundaries to separate responsibilities and environments. Distinguish user authentication, object grants, row policies and network restrictions. Recovery design includes copies, dependent identities/integrations and failover validation. Cross-cloud availability is not permission to transfer data across a forbidden residency boundary.

**Do and check:** An account/role map and regional-failure runbook with a residency check. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: organization/accounts, security, governance and replication — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Performance and tool selection

**Objective map:** Overview outcome: select Snowflake/third-party tools to optimize architecture performance.

A plan should separate source bottlenecks, warehouse queueing, inefficient scans and external-tool overhead. Choose scale-up, workload isolation, clustering or query redesign only after diagnosing. Include storage, serverless features, transfer and maintenance in cost comparisons; an isolated fast benchmark is not an architecture-wide guarantee.

**Do and check:** A decision tree from observed symptom to tuning experiment and rollback. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: Query Profile, warehouses and cost management — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Sharing, semantics and open formats

**Objective map:** Overview outcome: shared datasets/semantic layers with Marketplace, Data Exchange and open table formats.

Decide whether a consumer needs a governed live dataset, an exported copy or access to an open-format table. Each has different ownership and update/deletion implications. A semantic layer defines business measures so consumers do not implement conflicting revenue formulas; its authorization still depends on underlying data policy.

**Do and check:** A share/copy/open-table comparison and a governed metric definition. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: sharing, Marketplace, Iceberg tables and semantic views — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 5. AI-enabled and agentic architecture

**Objective map:** Overview outcome: Cortex AI services and agentic workloads.

An assistant needs authorized retrieval, consistent semantics and verifiable tool execution in addition to model access. Separate structured-data questions from document search; preserve the caller's role and data permissions. Define evaluation, cost/rate limits, abstention and audit requirements before connecting tools capable of changes.

**Do and check:** A Cortex-enabled flow with retrieval/SQL/tool trust boundaries and an evaluation contract. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Snowflake docs: Cortex AI, search, semantic views and agents — [official documentation](https://docs.snowflake.com/en/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional manufacturer shares daily inventory with partners and offers an internal stock assistant. Keep the partner data product limited to approved product/location fields; internal margin data remains outside that share. Define 'available stock' once in a governed semantic layer.

The assistant should answer internal questions using the same definition and caller permissions, not scrape the partner view and guess missing values. If the ingestion pipeline is 12 hours late, faster model serving cannot make the answer current. Expose data freshness and abstain when the business threshold is breached.

## Changed-condition retry

The company requires regional disaster recovery but a partner contract forbids copying a field outside its jurisdiction. Design an eligible replication scope, remove the restricted field from the recoverable product or document the unmet requirement. Do not label cross-region failover compliant without checking copies and dependent policies.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Why select ARA-C02 rather than ARA-C01? [Answer](#a1)
<a id="q2"></a>
**Q2.** Can sharing and exporting be treated identically? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does a fast AI endpoint solve stale data? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** The live official page identifies C02 as the replacement; the C01 page is retiring. Study the current AI/semantic/open-format outcomes. [Question](#q1)
<a id="a2"></a>
**A2.** No. Exporting creates separately governed copies and may change update, revocation and residency responsibilities. [Question](#q2)
<a id="a3"></a>
**A3.** No. End-to-end freshness includes ingestion and transformation; display freshness and enforce its acceptance threshold. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — architecture contracts across boundaries

<a id="cq1"></a>
**C1.** A design shares customer data across clouds and feeds it to an AI assistant. A replica satisfies availability goals but a masked field appears unmasked in a derived dataset. Which requirements were not established by “replication succeeded”? [Answer](#ca1)

<a id="cq2"></a>
**C2.** ETL and interactive queries contend; increasing warehouse size lowers one query's runtime but increases total spend without meeting the response target. What evidence should determine the next architectural change? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** availability does not prove access, residency, masking lineage, deletion propagation or AI retrieval permission. Trace the sensitive field through transformations/shares and enforce access at each actual boundary; validate consumer-visible data and recovery objectives independently. Reread stages 1–2 and 4–5. These are upcoming C02 learning outcomes, not a claim about C01 coverage. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** separate queue time, scan/pruning efficiency, spills, join shape and concurrency from raw execution time. Compare workload isolation and SQL/data-layout repairs against scaling with a named latency/cost budget and rollback. A faster individual query can coexist with worse total service. Reread requirements in stage 1 and performance/tool choices in stage 3. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [SnowPro-Data-Engineer](../SnowPro-Data-Engineer/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
