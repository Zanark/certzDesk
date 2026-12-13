# A dashboard begins with the row contract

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
    R01["Local capsule and returning-reader refresher"]
    R02["Actual course-to-outcome map"]
    R03["Starter fixture: fictional orders and events"]
    R04["Worked example: detect and fix multiplication"]
    R05["Changed-condition retry"]
    R06["Cumulative mixed-stage exercise"]
    R07["Days 1/7/30 and explained checks"]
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
    click R01 "#local-capsule-and-returning-reader-refresher"
    click R02 "#actual-course-to-outcome-map"
    click R03 "#starter-fixture-fictional-orders-and-events"
    click R04 "#worked-example-detect-and-fix-multiplication"
    click R05 "#changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#days-1730-and-explained-checks"
```

**Text route and direct section links:**

1. [Local capsule and returning-reader refresher](#local-capsule-and-returning-reader-refresher)
2. [Actual course-to-outcome map](#actual-course-to-outcome-map)
3. [Starter fixture: fictional orders and events](#starter-fixture-fictional-orders-and-events)
4. [Worked example: detect and fix multiplication](#worked-example-detect-and-fix-multiplication)
5. [Changed-condition retry](#changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Days 1/7/30 and explained checks](#days-1730-and-explained-checks)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local capsule and returning-reader refresher

**Business intelligence (BI)** supplies repeatable information for decisions. A **metric** is a defined measurement with scope, unit and rules. A **grain** says what one table row represents. A **primary key** uniquely identifies that row; a **join** combines tables using related keys. Joining one order to multiple events can multiply its money value.

A **fact table** stores measurable events; a **dimension** supplies descriptive context. **ETL** = extract, transform, load: collect data, apply explicit rules and place the result where it is used. A **pipeline** repeats those steps. **Freshness** describes how recent the inputs are, not whether they are correct. A **semantic definition** gives a metric one shared meaning. A **dashboard** exposes that definition to users; its chart cannot repair a wrong grain.

Returning reader: an order worth 100 has two clicks. Joining order to clicks gives two rows worth 100 each; summing afterward returns 200. Explain why the two clicks are not two orders.

## Actual course-to-outcome map

[Four displayed courses](https://www.coursera.org/professional-certificates/google-business-intelligence), checked 2026-12-13. This is a course-level outcome map, not an exhaustive lesson inventory.

| Course | Learning outcome | Evidence |
|---|---|---|
| 1. [Foundations of Business Intelligence](https://www.coursera.org/learn/foundations-of-business-intelligence) | BI roles, stakeholder requirements and useful data products | Write metric owner, audience, decision, grain, exclusions and refresh contract |
| 2. [The Path to Insights: Data Models and Pipelines](https://www.coursera.org/learn/the-path-to-insights-data-models-and-pipelines) | Data modeling and ETL processes meeting organisational goals | Correct the one-to-many join; reconcile source and report totals |
| 3. [Decisions, Decisions: Dashboards and Reports](https://www.coursera.org/learn/decisions-decisions-dashboards-and-reports) | Design visualizations/dashboards that answer stakeholder questions | Show gross and net separately, with freshness and drill-down scope |
| 4. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional skills, applications, resume and interview work | Present the contract/defect/fix, not a fabricated commercial deployment |

Official programme mentions SQL, BigQuery and Tableau. Understand the concepts first; no public upload, account, cloud query or paid tool is needed for these fixtures.

## Starter fixture: fictional orders and events

```csv
orders: order_id,channel,settled_amount
O1,web,100
O2,store,200
```

```csv
events: event_id,order_id,event_type
E1,O1,view
E2,O1,purchase
E3,O2,purchase
```

```csv
refunds: refund_id,order_id,amount
R1,O2,50
```

Contract: values are fictional **credits**, not a currency quotation. Order grain is one settled order. **Gross settled sales** sums settled amounts once per order; **net settled sales** subtracts approved refunds once per refund. R1 is approved by Finance. Events are engagement observations, not revenue authority. Finance owns the metric and any definition change; analyst can propose a dashboard, not alter accounting records. All three tables are supplied as one complete batch at 12:00 UTC.

## Worked example: detect and fix multiplication

1. **Inspect keys:** orders unique by order_id; events unique by event_id but O1 repeats. Refunds unique by refund_id.
2. **Unsafe intermediate join:**

```text
O1 E1 100
O1 E2 100
O2 E3 200
```

Naive sum = **400**, but source orders sum = **300**. This is a grain mismatch, not extra revenue.

3. **Correct aggregation:** use orders as revenue authority. Aggregate events by order before joining if engagement counts are needed: O1=2 events, O2=1. Aggregate refunds by order independently: O2=50.
4. **Expected output:**

```text
web:   orders=1, gross=100, refunds=0,  net=100, events=2
store: orders=1, gross=200, refunds=50, net=150, events=1
total: orders=2, gross=300, refunds=50, net=250, events=3
```

5. **Publishable design:** label gross/net separately and show “supplied batch as of 12:00 UTC.” A fresh chart with 400 remains wrong. A current timestamp without source coverage is not a freshness proof.

## Changed-condition retry

**Only change:** a second approved refund `R2,O2,25` arrives at 13:00 UTC. Source orders/events and Finance's metric definition remain unchanged.

**Try:** What breaks if refunds are joined as raw rows?

**Explained answer:** O2 now has two refund rows. Joining before aggregating can repeat O2's settled amount; aggregate refunds to O2=75 first. Gross stays **300**, refunds become **75**, net becomes **225**; store net=125, web net=100. Update the source-watermark/freshness note. Never call reduced net “lost orders”; order count remains two.

## Cumulative mixed-stage exercise

Use the changed batch. Write a stakeholder brief, table grains, transformation plan, three data-quality assertions and a dashboard wireframe on paper. Then the marketing stakeholder asks, “Attribute all revenue to the final event's channel.” The supplied events have no channel or ordering timestamp. Can you comply?

**Expected answer:** no; do not invent attribution fields or replace Finance's revenue authority. Preserve the existing channel contract from orders and separately request an approved attribution definition/data source. Assertions should include unique order/refund IDs, known refund order IDs and reconciliation `300−75=225`. Show two order-channel bars with gross/net legend, source watermark and definition owner. If a third refund is an exact duplicate R2, deduplicate by authoritative refund identity; do not subtract twice.

## Days 1/7/30 and explained checks

- **Day 1:** define grain and ETL; reproduce the 400-versus-300 defect.
- **Day 7:** solve the two-refund retry without looking, including unchanged order count.
- **Day 30:** rebuild the cumulative brief and reject unsupported attribution while offering a clear data request.
- **Question:** Why not simply sum distinct amounts? **Answer:** two legitimate orders may have the same amount; uniqueness belongs to the order key, not money values.
- **Question:** Does recent refresh mean accurate data? **Answer:** no; freshness, completeness and correctness are separate checks.

Save artifacts and revisions. Move on when another reader can reproduce every displayed number from the named source grain and definition. That is local evidence, not proof of platform completion or production data-governance qualification.
