# DP-900: understand data before choosing a service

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
    R01["Stage 0: a ten-word local refresher"]
    R02["Stage 1: shapes, storage, workloads and people"]
    R03["Stage 2: relational design and Azure choices"]
    R04["Stage 3: non-relational stores"]
    R05["Stage 4: analytics from ingestion to a decision"]
    R06["Blueprint-to-teaching map"]
    R07["Worked example: why revenue doubled"]
    R08["Revision and evidence gates"]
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
    click R01 "#stage-0-a-ten-word-local-refresher"
    click R02 "#stage-1-shapes-storage-workloads-and-people"
    click R03 "#stage-2-relational-design-and-azure-choices"
    click R04 "#stage-3-non-relational-stores"
    click R05 "#stage-4-analytics-from-ingestion-to-a-decision"
    click R06 "#blueprint-to-teaching-map"
    click R07 "#worked-example-why-revenue-doubled"
    click R08 "#revision-and-evidence-gates"
```

**Text route and direct section links:**

1. [Stage 0: a ten-word local refresher](#stage-0-a-ten-word-local-refresher)
2. [Stage 1: shapes, storage, workloads and people](#stage-1-shapes-storage-workloads-and-people)
3. [Stage 2: relational design and Azure choices](#stage-2-relational-design-and-azure-choices)
4. [Stage 3: non-relational stores](#stage-3-non-relational-stores)
5. [Stage 4: analytics from ingestion to a decision](#stage-4-analytics-from-ingestion-to-a-decision)
6. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
7. [Worked example: why revenue doubled](#worked-example-why-revenue-doubled)
8. [Revision and evidence gates](#revision-and-evidence-gates)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Stage 0: a ten-word local refresher

**Data** records observations. A **record** describes one thing/event. A **field** stores one property. A **table** organizes rows/columns. A **key** identifies a row. A **database** manages stored data and queries. A **query** asks for selected data. A **transaction** groups changes that must succeed or fail together. **Analytics** summarizes/interprets data. A **schema** describes expected structure.

Returning reader: write one record and identify its fields and key without notes. Two orders can belong to the same customer; customer name alone is not a safe order key.

Use the [DP-900 official course outline](https://learn.microsoft.com/en-us/training/courses/dp-900t00) and the [current study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-900), including its official study-resource links. Read concepts before any exercise asking for a cloud resource.

## Stage 1: shapes, storage, workloads and people

Primary learning path: [core data concepts](https://learn.microsoft.com/en-us/training/paths/azure-data-fundamentals-explore-core-data-concepts/). Then use [relational data in Azure](https://learn.microsoft.com/en-us/training/paths/azure-data-fundamentals-explore-relational-data/) alongside Stage 2. Read module explanations; replace cloud exercises with the fictional tables below when staying no-spend.

Structured data follows a consistent schema, such as order rows. Semi-structured JSON has named fields but records can differ. Unstructured files include photographs or audio; they can still have metadata. CSV is a delimited text format; JSON represents nested named values; columnar analytical formats organize data differently for efficient analytical reading. File format and database service are separate choices.

Match a store to reads/writes, relationships, volume, latency, protection and access control. A transactional workload records operational events reliably; an analytical workload combines many events for questions such as monthly revenue. A single system may support both, but resource isolation/freshness trade-offs remain.

Database administrators operate/protect databases, data engineers prepare/move data, and analysts model/interpret it. In a small organization one person can hold multiple responsibilities; the responsibilities do not disappear.

Exercise: identify a product photo, flexible product description and completed payment record. **Answer:** photo is unstructured binary data; a variable-attribute description can be semi-structured; the payment is naturally structured transactional data. These are useful fits, not a law that a given format permits only one storage engine.

## Stage 2: relational design and Azure choices

Normalization reduces update anomalies by separating repeated facts. Keep `Customer(customer_id, name)` and `Order(order_id, customer_id, amount)`; the customer key connects them. A primary key uniquely identifies a row; a foreign key references a related row. A view presents a query result; an index speeds selected access patterns at a write/storage cost; a stored procedure packages server-side operations.

SQL, Structured Query Language, includes `SELECT` to read, `INSERT` to add, `UPDATE` to change and `DELETE` to remove records. DDL defines structure, DML changes/queries records, and permission statements control access. Do not execute destructive commands against real data for this lesson.

Trace this fictional query on paper:

```sql
SELECT customer_id, SUM(amount) AS total
FROM Orders
GROUP BY customer_id;
```

For rows `(A, 20), (A, 30), (B, 10)`, output is `A:50, B:10`. Grouping changes the unit from order to customer; that matters when interpreting totals.

### A join and its row grain, before the reporting exercise

A **join** combines rows by matching a chosen key. **Grain** means what one row represents. Use these complete fictional inputs:

```text
Customers(customer_id, name): (A, Ada), (B, Bo)
Orders(order_id, customer_id, amount): (1, A, 50), (2, B, 30)
```

Joining Orders to Customers on equal `customer_id` gives `(1,A,Ada,50)` and `(2,B,Bo,30)`. Because each customer key occurs once in Customers, each order matches one customer row; the result remains one row per order. Its amount total is **80**.

Now introduce line items:

```text
Items(order_id, item_id, item_amount):
(1, 11, 20), (1, 12, 30), (2, 21, 10), (2, 22, 20)
```

Joining Orders to Items on equal `order_id` matches order 1 twice and order 2 twice:

| order_id | item_id | order amount | item amount |
|---|---|---|---|
| 1 | 11 | 50 | 20 |
| 1 | 12 | 50 | 30 |
| 2 | 21 | 30 | 10 |
| 2 | 22 | 30 | 20 |

The result is now **one row per item**. Summing `order amount` repeats each order and gives 50 + 50 + 30 + 30 = **160**. Summing `item amount` gives 20 + 30 + 10 + 20 = **80**, the correct revenue for these inputs. Alternatively, total the original two Orders rows directly.

**Tiny check and answer:** add item `(2,23,5)` and update order 2's amount to 35. The true total is now **85**. The joined order amounts sum to `50 + 50 + 35 + 35 + 35 = 205`, not 85. Dividing by a fixed two would no longer work because orders have different item counts. Choose the correct grain; do not repair accidental duplicates with an arbitrary divisor.

Compare Azure SQL Database, SQL Managed Instance and SQL Server on Azure VMs by compatibility and operational responsibility, not their shared “SQL” label. Managed options remove some server administration; a VM offers OS-level control but requires more maintenance. Azure database options for open-source engines serve different compatibility needs; validate current supported engines/features rather than assuming all SQL dialects are interchangeable.

## Stage 3: non-relational stores

Blob Storage manages objects such as documents or images. Azure Files provides managed file shares for file-oriented access. Azure Table storage uses key-oriented entities, not a relational database with arbitrary joins. Choose from access protocol, lookup pattern, schema and sharing needs.

Cosmos DB supports distributed non-relational patterns and multiple APIs; an API is the interface used to access data, not a guarantee of identical engine behavior to every similarly named database. Partition-key choice groups/routes data, affecting hot spots and query scope. For a beginner, first identify the common query and its key; detailed consistency/partition design belongs in the later architecture route.

Question: does JSON automatically mean Cosmos DB is required? **Explained answer:** no. JSON is a representation. Consider queries, relationships, scale and transaction requirements before selecting the store.

## Stage 4: analytics from ingestion to a decision

**Ingestion** brings data in; **transformation** cleans/reshapes it; an analytical store holds it for queries; a semantic model gives shared business meaning; a visual communicates results. Batch processes bounded groups on a schedule; streaming processes ongoing events. Streaming still has delay, ordering and late-arrival considerations.

Microsoft Fabric combines analytical experiences; Azure Databricks supports data engineering/analytics scenarios. They are platforms, not synonyms for a database table. Compare required engines, governance, skills and operating model. Real-time services ingest/process ongoing events; decide how fresh a result must be before choosing the processing style.

Power BI supports models and reports. Relationships connect tables; measures define calculations. A line chart suits a time trend; a bar chart compares categories. A visual that sums duplicated order rows tells a convincing but incorrect story.

Deliverable: draw source → ingestion → cleaning → store → model → report, annotating freshness, owner and one quality check at every step.

## Blueprint-to-teaching map

Snapshot **July 21, 2026**; all 11 subskill groups are mapped with paraphrased bullet scope.

| Official domain / group | Stage and evidence |
|---|---|
| Core concepts, 25–30%: data representation | Stage 1: structured/semi/unstructured examples; shape classification |
| Storage options | Stage 1: file formats, stores/databases, Azure use-case matching; store rationale |
| Workloads | Stage 1: transactional versus analytical; read/write comparison |
| Roles | Stage 1: DBA, engineer, analyst responsibilities; ownership table |
| Relational, 20–25%: concepts | Stage 2: relational features, normalization, SQL statements and database objects; normalized schema/query trace |
| Azure relational services | Stage 2: SQL Database/Managed Instance/VM and open-source compatibility; service comparison |
| Non-relational, 15–20%: Azure Storage | Stage 3: Blob, Files, Table capabilities; access-pattern table |
| Cosmos DB | Stage 3: use cases and APIs; keyed query example |
| Analytics, 25–30%: large-scale elements | Stage 4: ingestion/processing, analytical stores, Databricks/Fabric; data-flow drawing |
| Real-time analytics | Stage 4: batch/stream differences and service-selection considerations; freshness rationale |
| Power BI visualization | Stage 4: capabilities, models, visual choice; explained chart sketch |

### Individual-objective traceability

There are **30 measured-objective bullets** across the 11 groups above, excluding audience, summaries and changes. G01 is the first table group and suffixes follow source order. Every ordinal in each inclusive range maps to this local teaching and the referenced primary learning resource. Read [D2](SOURCES.md) for the original wording.

| Group / objective identifiers | Teaching / evidence | Primary continuation |
|---|---|---|
| G01.01–G01.03 | [Stage 1](#stage-1-shapes-storage-workloads-and-people): data shapes | D2, D3, D5 |
| G02.01–G02.03 | [Stage 1](#stage-1-shapes-storage-workloads-and-people): formats/store rationale | D2, D3, D5 |
| G03.01–G03.02 | [Stage 1](#stage-1-shapes-storage-workloads-and-people): workload comparison | D2, D3, D5 |
| G04.01–G04.03 | [Stage 1](#stage-1-shapes-storage-workloads-and-people): ownership table | D2, D3, D5 |
| G05.01–G05.04 | [Stage 2](#stage-2-relational-design-and-azure-choices): schema and SQL | D2, D3, D6 |
| G06.01–G06.02 | [Stage 2](#stage-2-relational-design-and-azure-choices): service comparison | D2, D3, D6 |
| G07.01–G07.03 | [Stage 3](#stage-3-non-relational-stores): Storage access patterns | D2, D3 |
| G08.01–G08.02 | [Stage 3](#stage-3-non-relational-stores): Cosmos DB/API choice | D2, D3 |
| G09.01–G09.03 | [Stage 4](#stage-4-analytics-from-ingestion-to-a-decision): analytics data flow | D2, D3 |
| G10.01–G10.02 | [Stage 4](#stage-4-analytics-from-ingestion-to-a-decision): batch/stream rationale | D2, D3 |
| G11.01–G11.03 | [Stage 4](#stage-4-analytics-from-ingestion-to-a-decision): Power BI/model/chart sketch | D2, D3 |

## Worked example: why revenue doubled

Use the **original**, pre-change Orders and Items rows from Stage 2: orders `(1,A,50)` and `(2,B,30)` have items `(1,11,20)`, `(1,12,30)`, `(2,21,10)`, `(2,22,20)`. A report joins orders to items and then sums the **order-level** amount, yielding 160 instead of 80. The Stage 2 expanded table shows exactly where each repeated amount comes from.

1. State the grain: one row per order in Orders; one row per item in Items.
2. The join repeats each order once per matching item. The database did not randomly duplicate money; the query changed row count.
3. Aggregate item-level amounts or calculate order-level revenue at the order grain before combining with other results.
4. Validate total orders = 2 and revenue = 80 independently. A colorful chart does not validate its model.

**Retry:** now partial refunds occur on individual line items. A one-row-per-order revenue rule is insufficient for net item revenue. Model charges and refunds at the correct event/item grain and define timing explicitly. Recalculate a worked order: charge 50, refund 10 → net 40; do not remove the whole order.

**Exercise:** should stock reservation and payment state always be updated by unrelated best-effort writes? **Answer:** requirements determine the transaction boundary. If the business demands both changes together, design an atomic transaction where supported or an explicit coordinated/compensating process; two successful-looking API calls are not automatically atomic.

## Revision and evidence gates

At the end of each session, close notes and explain one shape, one key and one workload. Next session, a week later and a month later, redraw the schema and recompute the revenue retry. Forgotten terminology sends you to Stage 0 locally, not to an unexplained advanced course.

Evidence: data-shape sheet, normalized schema, SQL trace, Azure store comparisons, analytical pipeline and a justified chart. Track each live-guide bullet as explain/simulate/implemented; paper traces do not prove cloud implementation. Use current official practice assessments diagnostically, then explain each wrong answer.

Safe route: handwritten tables or an already available editor/spreadsheet, fictional data only. No database install, cloud subscription, Fabric trial, account, purchase or live query is required. Continue to [DP600](../DP600/README.md) for semantic models, [DP700](../DP700/README.md) for pipelines, or [AZ305](../AZ305/README.md) for cross-service choices; none requires earning DP-900 first.
