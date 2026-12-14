# Offline sales: connect channels without counting the same sale twice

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
    R01["0. Local prerequisite capsule"]
    R02["1. Official outcome/module map"]
    R03["2. Worked fixture"]
    R04["3. Changed-condition retry"]
    R05["4. Cumulative questions and explained answers"]
    R06["5. Revision and handoff"]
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
    click R01 "#0-local-prerequisite-capsule"
    click R02 "#1-official-outcomemodule-map"
    click R03 "#2-worked-fixture"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-and-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Local prerequisite capsule](#0-local-prerequisite-capsule)
2. [1. Official outcome/module map](#1-official-outcomemodule-map)
3. [2. Worked fixture](#2-worked-fixture)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions and explained answers](#4-cumulative-questions-and-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite capsule

**Omnichannel** means coordinated online and offline customer experiences. **O2O** means online-to-offline. A **location data source** describes stores accurately; a **local inventory ad** concerns product availability at a location. A **store visit estimate** is not a receipt for a verified sale. **Omnichannel bidding** considers defined online/offline value signals; those definitions must be comparable and permitted.

Refresher: draw an online reservation collected and paid for in a store. How many final sales occurred? **One**, even though two systems may report activity.

## 1. Official outcome/module map

Course 8542: create an offline-sales strategy aligned with goals, build omnichannel/offline-only solutions including Performance Max for store goals, and measure impact.

| Stage | Actual optional public modules |
|---|---|
| A: Strategy and organization | Grow Offline Sales with Google; Identify and Align Teams on O2O Goals |
| B: Truthful local inputs | Prepare Your Location Data Source; Enable Local Inventory Ads in Merchant Center |
| C: Measurement and execution plan | Measure Your Online-to-Offline Ad Impact; Grow Total Sales Using Omnichannel Bidding; Launch Your Local Inventory Ads Strategy; Grow Offline Sales with Performance Max |
| D: Evaluate | Test the effectiveness of your O2O solutions |
| Required award section | Disclaimer - Grow Offline Sales Assessment; Grow Offline Sales Assessment |

## 2. Worked fixture

Fictional **Elm Cycles** values completed sales, with order ID as the reconciliation key. Online reservations are not revenue until payment/collection. Store staff and the web team share the same rule.

```text
web:   O1 reserved 100; O2 paid-and-delivered 200; O3 reserved 150
store: O1 paid-and-collected 100; S4 paid 80; O3 cancelled 0
locations: L1 open, stock bike-A=2; L2 closed, stock bike-A=4
```

**A intermediate result:** accepted final sales are **O1, O2, S4**, totaling **380**. O3 contributes zero. Summing reservations plus store receipts would double count O1 and include a cancellation.

**B:** a local offer for bike-A at L1 can proceed to further eligibility checks; L2 is closed, so its physical stock does not justify sending customers there. Correct location/opening data before considering a local campaign. This fixture is not a complete Merchant Center approval checklist.

**C annotated plan:** keep online order identity, collection/payment state, location identity, lag and permitted advertising use explicit. Assign consistent value units before combined bidding. Do not treat 100 store visits as 100 sales or convert them into a made-up revenue figure.

**D paper test:** comparable treated/control areas each have **1,000 eligible customers**. Treated has **70 completed unique sales**, control **60**. Point estimate: **7% versus 6%**, **10 additional sales per 1,000 treated**. Need uncertainty, contamination and area-comparability checks before causal confidence.

## 3. Changed-condition retry

**Changed evidence:** the control area's sales export includes **10 duplicate receipt copies**, leaving **50 unique sales**, while treatment remains 70. Under the unchanged unique-sale contract, control rate = **5%** and point estimate = **20 additional sales per 1,000**. Correct the data and disclose the revision. Do not claim the campaign suddenly improved; evidence quality changed, not the underlying intervention.

## 4. Cumulative questions and explained answers

1. Should O1 count once online and once offline? **No. It is one paid order with two journey stages.**
2. Is the stock at closed L2 sufficient for a local ad? **No. Location/service truth matters alongside stock.**
3. Do modeled visits replace transaction validation? **No. Visits are a different, possibly modeled outcome.**
4. Did the retry authorize a larger budget? **No. A corrected estimate is evidence for review, not spending authority.**

## 5. Revision and handoff

**Day 1:** reconcile the 380 total and three unique sales. **Day 7:** redo the duplicate-control retry and write the uncertainty caveat. **Day 30:** change the objective explicitly to store visits and explain which previous “sales” claims must no longer be made.

Readiness: shared business contract across teams, location/inventory validation, value reconciliation and cautious test interpretation for A–D. Optional [Shopping](../ShoppingAds/README.md) and [Measurement](../AdsMeasurement/README.md). No store campaign, integration, paid feature entitlement or readiness claim.
