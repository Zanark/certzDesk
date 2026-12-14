# SA360: consistent measurement before cross-account automation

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
    R01["0. Prerequisite capsule"]
    R02["1. Official outcome/module map"]
    R03["2. Worked cross-engine fixture"]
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
    click R01 "#0-prerequisite-capsule"
    click R02 "#1-official-outcomemodule-map"
    click R03 "#2-worked-cross-engine-fixture"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-and-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Prerequisite capsule](#0-prerequisite-capsule)
2. [1. Official outcome/module map](#1-official-outcomemodule-map)
3. [2. Worked cross-engine fixture](#2-worked-cross-engine-fixture)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions and explained answers](#4-cumulative-questions-and-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Prerequisite capsule

A **manager/sub-manager hierarchy** organizes accounts and permissions. An **engine** is an advertising platform whose campaigns SA360 can manage/integrate. **Floodlight** tracks configured conversion activities; a **custom Floodlight variable** adds a dimension/value context, not a new sale by itself. **Enhanced conversions** improve eligible matching, not permission to collect forbidden data.

A **bid strategy** pursues a defined objective across its scope; **auction-time bidding** acts at individual auction opportunities. A **template** creates repeatable structures from rules/data; **bulk actions** change multiple objects. **Custom columns/dimensions** define reporting calculations/categories. **Attribution** allocates conversion credit; it is not incremental effect. **AI Spotlight** is a listed product topic, not a general AI-engineering credential.

Refresher: draw manager→sub-manager→engine account→campaign and mark who may change what. No live account or bulk action.

## 1. Official outcome/module map

Course 18610 covers the new SA360 experience, multi-engine management, hierarchy, AI bidding/insights, Floodlight/enhanced measurement, scaling/templates/cross-account operations and reporting/integrations.

| Stage | Actual public modules |
|---|---|
| A: Product/hierarchy | Get to Know Search Ads 360; Navigate Search Ads 360 |
| B: Measurement | Measure Search Campaign Performance; Gain Insights with Custom Floodlight Variables; Use Search Ads 360 and Google Analytics; Use Data-Driven Attribution in Search Ads 360 |
| C: Inventory/bidding | Inventory on Search Ads 360; Meet Your Goals with SA360 Bid Strategies; Activate SA360 Bid Strategies with Auction-Time Bidding; Maximize Performance with Bid Strategies; Measure Bid Performance in Search Ads 360; Explore Search Ads 360 Planning |
| D: Productivity | Harness Cross Account Campaign Management; Use Custom Columns in Search Ads 360; Use Templates in Search Ads 360; Use Custom Dimensions in Search Ads 360 |
| E: Reporting/AI | Optimize SA360 Campaigns with AI Spotlight; Use Report Editor for Data Storytelling; Build Strategic Dashboards |
| Required assessment | Disclaimer; Search Ads 360 Certification Exam |

## 2. Worked cross-engine fixture

Fictional **River College** wants accepted enrollment applications, not every form submission. Manager scope contains sub-managers **Domestic** and **International**. Analyst authority covers Domestic only. Both rows below belong to Domestic.

| Engine | Cost | Submitted forms | Accepted applications |
|---|---:|---:|---:|
| Alpha | 600 | 60 | 12 |
| Beta | 400 | 80 | 4 |

**A/B outputs:** total cost **1,000**, forms **140**, accepted **16**. Form CPA **7.14** versus accepted CPA **62.50**. Alpha accepted CPA **50**, Beta **100**; form CPAs **10** and **5** reverse the apparent ranking. Use a consistent qualified-outcome definition across engines before aggregating or bidding. A custom column is only as meaningful as its formula/underlying event.

**C annotated plan:** verify event imports, lag, value units, attribution differences and cross-engine comparability before proposing a bid strategy. Historical CPA does not establish marginal return or justify treating engine APIs as identical.

**D template fixture:** input rows are `(D1, budget 600, Domestic)`, `(D2, 400, Domestic)`, `(I1, 900, International)`. A bulk plan to raise every row 10% is unauthorized for I1. Expected preview: **D1 660, D2 440; I1 untouched 900**. Even the authorized rows still need the owner's budget approval; technical access does not create financial authority.

**E:** dashboard should show accepted/form counts separately, scope, time window and lag. AI suggestions are hypotheses for review, not independent evidence that International edits are authorized.

## 3. Changed-condition retry

**Changed measurement maturity:** Beta has **eight additional accepted applications** arriving late in the same agreed window. Beta accepted count becomes **12**, CPA **33.33**; combined accepted **24**, CPA **41.67**. Historical segment ranking reverses. Reconcile equally mature windows before choosing strategy; do not redefine “accepted” or alter International access to explain the change.

## 4. Cumulative questions and explained answers

1. Should a template maximize the 140 forms automatically? **Not for the stated accepted-application objective.**
2. Can manager-level visibility justify editing I1? **No. Visibility, technical capability and delegated authority differ.**
3. Does data-driven attribution establish how many enrollments advertising caused? **No; it allocates observed credit.**
4. Why did Beta change rank? **Late qualified outcomes, not a magically better optimizer; the evidence window matured.**

## 5. Revision and handoff

**Day 1:** reproduce both CPA definitions. **Day 7:** redo the lag retry and safe bulk preview. **Day 30:** add a second currency and explain why conversion basis/date and value contracts must align before aggregation; no made-up FX rate.

Readiness: hierarchy/authority map, consistent event dictionary, scoped template preview, bid/measurement rationale and experience gaps across A–E. Optional [Search](../AdsSearch/README.md) refresher and [Campaign Manager 360](../CampaignManager360/README.md) for Floodlight context. No live engine or exam competence claim.
