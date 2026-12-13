# DP-600: build trustworthy analytical meaning

[Entry](README.md) · [Sources](SOURCES.md)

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
    R01["Stage 0: rebuilding data-model prerequisites"]
    R02["Stage 1: maintain security, governance and lifecycle"]
    R03["Stage 2: get, transform and query data"]
    R04["Stage 3: semantic model design"]
    R05["Stage 4: optimization and operational behavior"]
    R06["Blueprint-to-teaching map"]
    R07["Worked model and retry"]
    R08["Revision and readiness"]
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
    click R01 "#stage-0-rebuilding-data-model-prerequisites"
    click R02 "#stage-1-maintain-security-governance-and-lifecycle"
    click R03 "#stage-2-get-transform-and-query-data"
    click R04 "#stage-3-semantic-model-design"
    click R05 "#stage-4-optimization-and-operational-behavior"
    click R06 "#blueprint-to-teaching-map"
    click R07 "#worked-model-and-retry"
    click R08 "#revision-and-readiness"
```

**Text route and direct section links:**

1. [Stage 0: rebuilding data-model prerequisites](#stage-0-rebuilding-data-model-prerequisites)
2. [Stage 1: maintain security, governance and lifecycle](#stage-1-maintain-security-governance-and-lifecycle)
3. [Stage 2: get, transform and query data](#stage-2-get-transform-and-query-data)
4. [Stage 3: semantic model design](#stage-3-semantic-model-design)
5. [Stage 4: optimization and operational behavior](#stage-4-optimization-and-operational-behavior)
6. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
7. [Worked model and retry](#worked-model-and-retry)
8. [Revision and readiness](#revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Stage 0: rebuilding data-model prerequisites

A **fact** records an event/measurement, such as a sale. A **dimension** supplies descriptive context, such as product or date. **Grain** means what one row represents. A **star schema** puts facts at the center connected to dimensions. A **measure** calculates a result in the current selection context; a **relationship** determines how tables filter each other.

A **workspace** groups Fabric collaboration/assets; an **item** is an asset such as a lakehouse or semantic model. A **lakehouse** combines lake storage with analytical table capabilities; a **warehouse** supports structured analytical querying. A **semantic model** defines shared analytical relationships/calculations for consumers.

SQL queries relational/tabular data, KQL queries event/log-oriented analytical data, and DAX expresses analytical model calculations. Similar-looking sums can differ because their context differs. Do not copy syntax between these languages and assume it works.

Returning-reader gate: for two orders with three line items, explain whether the fact grain is order or item. If uncertain, redo this stage and [DP900](../DP900/README.md) locally.

Follow the [official course outline](https://learn.microsoft.com/en-us/training/courses/dp-600t00) and [live study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-600), including its official product learning resources.

## Stage 1: maintain security, governance and lifecycle

Workspace permission is not identical to item permission. Row-level security restricts records, column/object security protects fields/objects, and file-level controls protect underlying files. Define consumer, engineer and administrator access separately; test what each can reach through every relevant path, not only a report visual.

Sensitivity labels communicate and enforce applicable information protection behavior; endorsement communicates organizational trust/status. Neither automatically verifies data correctness. Give each certified/recommended asset an accountable owner and quality contract.

Version control tracks reviewable changes. A Power BI project (`.pbip`) supports project-oriented development; deployment pipelines promote assets through environments. Impact analysis follows downstream dependencies before changes. XMLA endpoints support eligible model management operations; permissions/licensing/capability need current verification. Templates (`.pbit`), connection files (`.pbids`) and shared semantic models reuse different things, so document which includes structure, connection details or common business meaning.

Deliverable: access matrix and change plan with downstream impact, approval, validation and rollback. This route does not create repositories or connect real workspaces.

## Stage 2: get, transform and query data

Create a connection design specifying source identity, allowed data, refresh/freshness and failure owner. Discovery in OneLake catalog or Real-Time hub helps find assets; discovery is not authorization. Choose the appropriate store and ingestion/access pattern, including OneLake integration for Eventhouse and semantic models.

Before transforming, state grain and quality rules. Join only on deliberate keys; identify duplicates by business key and event/version rules, not by deleting arbitrary repeated rows. Distinguish missing from zero. Convert types explicitly; filter with a documented business rule; aggregate only when the retained grain can answer downstream questions.

Views reuse queries; functions package reusable calculations; stored procedures package server-side operations. Build dimensions and facts; denormalize when it supports analytical access, documenting refresh/update responsibility.

### Worked operations: one question, four interfaces

Use this complete fictional `Sales` table for this exercise. Its grain is **one sale per row**; `sale_id` uniquely identifies a sale. This is separate from the three-row worked-model example later.

| sale_id | product_id | amount |
|---|---|---|
| 1 | P1 | 20 |
| 2 | P1 | 30 |
| 3 | P2 | 10 |
| 4 | P2 | 25 |

Question: **for individual sales of at least 20, what is the total per product?** Filtering before aggregation removes sale 3. P1 retains 20 + 30 = **50**; P2 retains 25 = **25**. The resulting grain is one row per product, not per sale.

1. **Visual query editor:** choose `Sales`; add a row filter `amount >= 20`; group by `product_id`; add a sum of `amount` named `Total`; return `product_id` and `Total`. These are logical operations, not a promise of unchanged button labels.
2. **SQL:** `WHERE` filters source rows before `GROUP BY` forms product groups.

```sql
SELECT product_id, SUM(amount) AS Total
FROM Sales
WHERE amount >= 20
GROUP BY product_id;
```

3. **KQL:** the pipe sends the preceding result into the next operator; `where` filters and `summarize` groups.

```kusto
Sales
| where amount >= 20
| summarize Total = sum(amount) by product_id
| project product_id, Total
```

4. **DAX query:** assume `Sales` is already a table in a semantic model. `EVALUATE` returns a table; `SUMMARIZECOLUMNS` groups by product, applies the supplied filtered table, and evaluates the named sum in each group's context.

```dax
EVALUATE
SUMMARIZECOLUMNS(
    Sales[product_id],
    FILTER(Sales, Sales[amount] >= 20),
    "Total", SUM(Sales[amount])
)
```

All four should yield `{P1: 50, P2: 25}`, irrespective of display order. These are different engines/interfaces, not interchangeable syntax. Trace them on paper; no Fabric workspace or installation is required.

**Retry and answer:** change sale 3 from 10 to 22. It now passes the filter, so the expected result becomes `{P1: 50, P2: 47}`. Filtering *product totals* instead of individual sales would answer a different question: on the original rows, P2's unfiltered total is 35, not 25.

Paper exercise: `(sale=1, amount=20)` appears twice because a file was retried. **Answer:** use the stable sale/event identity and the loading contract to deduplicate. Two legitimate different sales of the same amount must remain separate.

## Stage 3: semantic model design

Primary reading: [star schema guidance](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema), including grain, relationships and measures. For Stage 4 use [Direct Lake overview](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview), including storage-mode comparisons, capacity requirements and limitations. Do not start a capacity/trial to read it.

Storage mode controls where/how model data is accessed. Import stores a model copy, DirectQuery queries a source, and Direct Lake uses supported lake-backed behavior. Choose from freshness, scale, supported features, permissions and operational limits, not the assumption that one mode is always fastest.

Use a star schema and explicit cardinality. A many-to-many relationship can require a bridge table and a carefully reasoned filter direction. Ambiguous filter paths can silently change totals.

DAX variables name intermediate results; iterators evaluate an expression over rows; filtering functions change filter context. Window and information functions solve different calculation tasks. A calculation group centralizes reusable calculation behavior; dynamic format strings change presentation without turning every number into text; field parameters expose controlled analytical choices. Large-model storage format and composite models address specific scale/integration requirements.

Deliverable: model drawing, relationship directions, three measures and a set of totals under different filters. If you cannot compute the tiny example by hand, a larger model will not fix the reasoning.

## Stage 4: optimization and operational behavior

Measure the slow layer: source query, data transfer, model calculation, or visual rendering. Improve DAX only after identifying the bottleneck; reducing report visuals may help rendering but not fix an inefficient join upstream.

Direct Lake has supported refresh/framing and fallback behavior; distinguish Direct Lake on OneLake from Direct Lake on the SQL analytics endpoint. Do not generalize one mode's fallback behavior to the other. Check the current product resources for the precise mode, permissions and supported behavior before implementation.

Incremental refresh processes relevant partitions/windows instead of always reprocessing everything. Define late-arriving corrections and the refresh range; otherwise an old correction can remain invisible. Document failure/rollback and freshness checks, not just expected faster refresh.

## Blueprint-to-teaching map

Snapshot **October 19, 2026**. All seven official subskill groups map to teaching and a portfolio artifact; paraphrases avoid copying the full objective list.

| Domain / official group | Teaching evidence |
|---|---|
| Maintain, 25–30%: security/governance | Stage 1: workspace/item, row/column/object/file rights, labels and endorsement; multi-path access matrix |
| Development lifecycle | Stage 1: workspace version control, PBIP, deployment pipelines, downstream impact, XMLA, PBIT/PBIDS/shared models; reviewed promotion plan |
| Prepare, 45–50%: get data | Stage 2: connections, OneLake catalog/Real-Time hub, ingestion/access, store choice, Eventhouse/model OneLake integration; connection contract |
| Transform | Stage 2: views/functions/procedures, enrichment, star schema/denormalization, aggregates/joins, duplicates/nulls/types/filtering; transformation trace |
| Query/analyze | Stage 2: select/filter/group using visual editor, SQL, KQL and DAX; four-language operation comparison |
| Models, 25–30%: design/build | Stage 3: storage mode, star schema, bridge/many-to-many, variables/iterators/filter/window/information functions, calculation groups/formats/parameters, large models/composite; model proof |
| Optimize enterprise models | Stage 4: query/visual/DAX performance, Direct Lake refresh/fallback and OneLake versus SQL endpoint distinctions, incremental refresh; bottleneck and refresh worksheet |

### Individual-objective traceability

There are **41 measured-objective bullets** across the seven groups above, excluding audience, summaries and changes. G01 is the first group; suffixes follow original bullet order. Every ordinal in an inclusive range maps to the linked section/artifact and primary continuation below. [F2](SOURCES.md) holds the official wording; the syllabus is not reproduced here.

| Group / objective identifiers | Teaching / evidence | Primary continuation |
|---|---|---|
| G01.01–G01.05 | [Stage 1](#stage-1-maintain-security-governance-and-lifecycle): access/governance matrix | F2, F3 |
| G02.01–G02.06 | [Stage 1](#stage-1-maintain-security-governance-and-lifecycle): lifecycle/impact/promotion plan | F2, F3 |
| G03.01–G03.05 | [Stage 2](#stage-2-get-transform-and-query-data): source/connection/store contract | F2, F3 |
| G04.01–G04.09 | [Stage 2](#stage-2-get-transform-and-query-data): quality/transformation trace | F2, F3, F5 |
| G05.01–G05.04 | [Stage 2](#stage-2-get-transform-and-query-data): four-language operation comparison | F2, F3 |
| G06.01–G06.07 | [Stage 3](#stage-3-semantic-model-design): relationships/measures/model test | F2, F3, F5 |
| G07.01–G07.05 | [Stage 4](#stage-4-optimization-and-operational-behavior): performance/refresh diagnosis | F2, F3, F6 |

Conceptual descriptions do not establish that the specific configuration or DAX/SQL/KQL objective has been implemented correctly; retain those gaps in the evidence ledger.

## Worked model and retry

A shop reports sales using `Sales(product_id, sale_date, amount)` and `Product(product_id, category)`. Synthetic rows are `(P1, Dec1, 20)`, `(P1, Dec2, 30)`, `(P2, Dec2, 10)`.

1. Define one sale row as grain; define revenue as the sum of sale amounts before refunds for this scenario.
2. Relate unique product keys to many sales. Category filters propagate from Product to Sales.
3. Total is 60; P1 is 50; Dec2 is 40. These hand-calculated expectations become tests.
4. A DAX measure such as `Revenue = SUM(Sales[amount])` calculates under current filter context; a stored constant 60 would fail category/date filters.
5. Restrict store managers' rows at the appropriate data/model layer and test source access as well as report access.

### Bridge retry with rows and expected totals

**Changed condition:** a product can belong to multiple marketing categories. Keep the three original sales above, naming them S1 `(P1,20)`, S2 `(P1,30)` and S3 `(P2,10)`. Store membership separately in a **bridge**: a table with one row per product/category pairing.

| product_id | category |
|---|---|
| P1 | Core |
| P1 | Promotion |
| P2 | Core |

A join matches every sale to every bridge row with the same product key. Its expanded rows are:

| sale_id | product_id | category | amount |
|---|---|---|---|
| S1 | P1 | Core | 20 |
| S1 | P1 | Promotion | 20 |
| S2 | P1 | Core | 30 |
| S2 | P1 | Promotion | 30 |
| S3 | P2 | Core | 10 |

Summing this flattened table gives **110**, although only **60** was sold. P1 sales repeat because each has two memberships; the sales were not new events.

Choose and state the business rule. Here a category shows the **full sales of its member products**: Core selects products `{P1,P2}` and returns **60**; Promotion selects `{P1}` and returns **50**. With both categories selected, form the distinct product set `{P1,P2}` and filter the original Sales table once: the total is **60**, not 110. Category totals are deliberately **non-additive**: adding overlapping categories double-counts shared sales.

The model must implement that intended category → membership → distinct product → sales filter path without accidentally multiplying fact rows. Do not enable every relationship direction indiscriminately; test the three selections above. If the business instead demands additive category allocations, agree an allocation rule first—for example, equal shares put P1's 50 half in each category, producing Core **35**, Promotion **25**, grand total **60**. That is a different metric, not a hidden technical fix.

**Exercise:** incremental refresh ignores a correction two years old. Is “refresh succeeded” enough? **Explained answer:** no. Expand the correction/reprocessing strategy or run a targeted historical refresh. Success describes execution, not completeness against the business data contract.

## Revision and readiness

After each stage, explain grain, filter context and one security boundary without notes. Revisit next session, about a week later and a month later using altered rows. Return locally to Stage 0/3 when a total is wrong. Split each stage into multiple sessions if SQL/KQL/DAX are new; course duration is not a readiness promise.

Portfolio: grain definition, connection contract, transformation trace, security matrix, model/measure tests, promotion plan and performance/refresh diagnosis. Mark each live objective explain/simulate/implemented/diagnosed; paper work does not establish XMLA, Direct Lake or Fabric operating experience. Use official current practice assessment feedback to identify gaps.

No-spend practice uses handwritten tables or an already available editor/spreadsheet, no tenant, Fabric capacity/trial, Power BI install, account or live source. Future real validation requires separate authorization, supported licensing/capacity, permissions, synthetic data and a cost/cleanup plan; no sandbox or zero-bill promise is made.
