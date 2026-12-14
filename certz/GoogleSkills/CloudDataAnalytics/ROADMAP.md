# Cloud Data Analytics — do not let clean charts hide bad joins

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
    R01["0. Local prerequisite and returning-reader capsule"]
    R02["1. Full public course/module outcome map"]
    R03["2. Supplied original fixture and business contract"]
    R04["3. Changed-condition retry"]
    R05["4. Cumulative exercise with explained answers"]
    R06["5. Days 1/7/30 and readiness"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-local-prerequisite-and-returning-reader-capsule"
    click R02 "#1-full-public-coursemodule-outcome-map"
    click R03 "#2-supplied-original-fixture-and-business-contract"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-exercise-with-explained-answers"
    click R06 "#5-days-1730-and-readiness"
```

**Text route and direct section links:**

1. [0. Local prerequisite and returning-reader capsule](#0-local-prerequisite-and-returning-reader-capsule)
2. [1. Full public course/module outcome map](#1-full-public-coursemodule-outcome-map)
3. [2. Supplied original fixture and business contract](#2-supplied-original-fixture-and-business-contract)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative exercise with explained answers](#4-cumulative-exercise-with-explained-answers)
6. [5. Days 1/7/30 and readiness](#5-days-1730-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite and returning-reader capsule

A **table** contains rows/columns. A **key** identifies a record; a **join** combines rows using matching keys. If one side has duplicate keys, a join may multiply rows. A **schema** defines fields/types; **normalization** separates related entities to reduce duplication, whereas a **star schema** centers measures in a fact table linked to descriptive dimensions.

**Governance** assigns ownership, access, retention and quality rules. **Lineage** traces where data came from and how it changed. **ETL** transforms before loading; **ELT** loads before transforming. A **pipeline** automates these steps. **Null** means missing/unknown, not zero. A **dimension** groups data (region); a **measure** calculates something (count/revenue).

**BigQuery** is Google's analytical data warehouse; **Looker/LookML** support governed modeling/visualization. An **IDE** is a development interface; version control records changes. No installation or cloud account is necessary for the paper SQL below.

**Partitioning** divides a table into segments, often by date. A suitable query filter can let the engine skip irrelevant partitions, reducing data examined and potentially query cost; actual savings depend on layout, query and pricing. A managed **Spark cluster** is a coordinated group of compute resources for data processing; creating/configuring it, controlling access, monitoring jobs and stopping/deleting resources are administration tasks, not merely writing a query.

Warm-up: `(2+8)/(10+10)=50%`; averaging subgroup percentages happens to match only because denominators match. With unequal denominators use the real counts.

## 1. Full public course/module outcome map

Five courses from path420; module boundaries and topic clusters from public course activity cards. Labels below are concise **author summaries** of those modules, not invented official module titles. Sources S2–S7. Every visible teaching module is accounted for; introductory welcome/tips and closing wrap-ups are not additional credential domains.

| Course | Module outcome clusters | Local artifact |
|---|---|---|
| 1 Introduction to Data Analytics in Google Cloud (1295) | M1 cloud/service models, warehouses, BigQuery and AI basics; M2 migration/deployment models, cloud architecture/cost; M3 management/privacy, lifecycle/retention; M4 analyst responsibilities, business requests/access, cloud tools/processes | Business question, lifecycle/ownership/access plan and tool-selection rationale |
| 2 Data Management and Storage in the Cloud (1304) | M1 storage, data types, lakehouse/warehouse, schemas/nested structures; M2 normalization/denormalization, governance/catalogs/metadata/master data; M3 discovery/lineage, sharing/curation; M4 schemas/SQL, partitioning and partition-filter query performance/cost optimization, creating/managing Managed Service for Apache Spark clusters, and cloud ML/notebook access | Schema, uniqueness checks, catalog/lineage, partition-filter/cost rationale, cluster lifecycle/access plan and allowed-access table |
| 3 Data Transformation in the Cloud (1296) | M1 journey/collection, transformation/storage/SQL; M2 pipeline stages, ingestion, ETL/ELT, mapping/profiling/cleaning; M3 transformation plan, nulls/duplicates/aggregation/joins/derivation and customer segmentation | Repeatable cleaning/join/aggregate with known expected totals |
| 4 The Power of Storytelling: How to Visualize Data in the Cloud (1297) | M1 visualization workflow/design/accessibility; M2 data-type/chart choice, dashboards/scorecards/stakeholder questions/wireframes; M3 exploration/reports/dimensions/measures/modeling; M4 governed enterprise/self-service exploration, filters/drill/collaboration; M5 IDE/LookML/version control/dashboard-as-code | Audience-fit chart, denominator/filters, governed measure and versioned model sketch |
| 5 Put It All Together: Prepare for a Cloud Data Analyst Job (1298) | M1 hiring, portfolio/resume/interviews and truthful skill evidence; M2 capstone data journey, collect/process/store in BigQuery then analyze/activate with Looker | Cumulative data lifecycle package and honestly scoped portfolio explanation |

Published tool labels and lab versions can change. This is a complete map of public module/outcome clusters, not hidden assessment instructions or a copy of the proprietary syllabus.

## 2. Supplied original fixture and business contract

```text
Question: compare completed-order rates by region for June, using one row per order.
Owner: Lin. Policy P1: publish aggregates only; customer IDs/emails stay private.
P2: missing status is unknown, not completed and not silently dropped.
P3: regional decisions need regional evidence; overall rate cannot substitute.
Orders raw:
o1,North,completed,100
o2,North,cancelled,40
o2,North,cancelled,40  [duplicate delivery, identical order]
o3,South,completed,80
o4,South,NULL,20
Region dimension:
North,Northern
South,Southern
South,Southern  [duplicate dimension record]
```

### Worked intermediate stages

1. **Lifecycle plan:** ingest private raw data → validate/order-key deduplicate → join a unique dimension → compute regional aggregates → Lin reviews public output → retention follows the owner-approved policy, whose duration is not supplied. Do not invent a retention deadline.
2. **Schema/quality checks:** `order_id` must be unique after deduplication; amount numeric; status in completed/cancelled/unknown. Deduplicate identical o2, leaving **four orders** and amount sum **240**. Keep the missing status visible.
3. **Join:** deduplicate identical South dimension row **before** the join. A raw join against duplicated South would multiply o3/o4 and produce wrong totals. Expected post-join rows remain four, each with a single label. Conflicting dimension values would need resolution, not arbitrary “keep first.”
4. **Aggregate:** North total2/completed1/unknown0 → **50%** completed. South total2/completed1/unknown1 → **50%** completed with **50% unknown status**. Overall completed2/total4 →50%; completed amounts100+80=180. Amount sum240 includes other statuses and is not completed revenue.
5. **SQL sketch, not an instruction to create a cloud project:**

```sql
SELECT region,
       COUNT(*) AS all_orders,
       SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) AS completed,
       SUM(CASE WHEN status IS NULL THEN 1 ELSE 0 END) AS unknown_status
FROM validated_one_row_per_order
GROUP BY region;
```

6. **Governed visualization:** two regional bars/rows, each labeled completed/total plus unknown count. State June, one row per order, fixture-only sample. Do not rank regional operational quality from equal rates while South has unresolved status quality.
7. **Portfolio:** explain fictional input, duplicate checks, null policy, validated totals and limitations. Do not claim real customer impact or enterprise deployment.

**Course1304 module4 paper check:** suppose these June orders belong to a larger date-partitioned table containing other months. A June-only request should include an appropriate June partition-key filter rather than scan all months and filter only a displayed chart. Verify the estimated/actual data examined before claiming a cost saving; adding the filter must preserve the four June orders and all P1–P3 rules. If a separate authorized task needs Spark processing, the administration plan must specify cluster purpose/configuration, least-privilege access, job/health monitoring and approved shutdown/deletion with output retention. “Create a cluster and leave it running” is incomplete; no cluster is created by this guide.

## 3. Changed-condition retry

**Authorized new source fact:** o4 is confirmed `cancelled`; P1/P2/P3 unchanged.

Expected: four unique orders, North50%, South50%, overall50%; South unknown count becomes0. Completed amount remains180. This fixes uncertainty without creating more completed orders.

**Second retry — conflicting update:** duplicate o2 now arrives with `completed`, but no timestamp/version/source authority tells which is current. Expected: quarantine the conflict for owner resolution; do not arbitrarily pick the favorable status. Report the affected regional result as provisional rather than preserving a falsely precise50%.

**Third retry — explicit new business rule:** owner requests completed rate **among known statuses** instead of all orders, on the **original** null-containing fixture. Label this changed denominator. North1/2=50%; South1/1=100%; overall2/3≈66.7%, with excluded unknown count1 disclosed. Do not mix this new metric into the original chart without relabeling.

## 4. Cumulative exercise with explained answers

1. A dashboard uses the raw duplicated dimension and shows six rows after joining the four unique orders. Is that acceptable? **No:** two South orders each match twice. Validate join cardinality; expected four.
2. Can overall66.7% under the changed known-status rule justify South performance? **No:** use South's actual denominator1 and disclose unknown/excluded records; tiny incomplete evidence cannot justify a strong regional decision.
3. Can NULL be converted to zero and counted as cancelled? **No:** P2 says unknown; the retry's new source fact, not a cleaning convenience, can resolve status.
4. What makes this an architecture artifact rather than a pretty chart? **Answer:** ownership, lifecycle, access/retention, schema/key constraints, lineage, pipeline/retry semantics and governed metric definitions accompany the chart.

## 5. Days 1/7/30 and readiness

- **Day 1:** recompute four rows/240 amount/180 completed amount; define null, join and denominator.
- **Day 7:** redo all three retries without looking; explain unchanged privacy/authority versus explicitly changed metric rule.
- **Day 30:** create a second fictional dataset with unequal regional denominators and a duplicate key; produce a source-to-chart lineage explanation and delayed retest.

Track mistakes and corrections. Ready for official labs when you can predict join row counts and defend every numerator, denominator and excluded record. Actual issuer labs/assessments, access and certificate issuance remain separate. Continue to Data Engineer study only after these invariants are reliable.
