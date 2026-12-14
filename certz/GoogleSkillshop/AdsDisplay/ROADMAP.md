# Display: audience, objective and delivery are different decisions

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
    R01["0. Beginner capsule"]
    R02["1. Official map"]
    R03["2. Worked case"]
    R04["3. Changed-condition retry"]
    R05["4. Cumulative questions with explained answers"]
    R06["5. Retrieval plan and handoff"]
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
    click R01 "#0-beginner-capsule"
    click R02 "#1-official-map"
    click R03 "#2-worked-case"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-with-explained-answers"
    click R06 "#5-retrieval-plan-and-handoff"
```

**Text route and direct section links:**

1. [0. Beginner capsule](#0-beginner-capsule)
2. [1. Official map](#1-official-map)
3. [2. Worked case](#2-worked-case)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions with explained answers](#4-cumulative-questions-with-explained-answers)
6. [5. Retrieval plan and handoff](#5-retrieval-plan-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Beginner capsule

**Display ads** appear in visual inventory rather than solely in response to a search query. **Prospecting** seeks potential new customers; **remarketing** addresses previous visitors/customers under applicable consent and policy. An **audience** is a targeting group, not proof of purchase intent. **CTR** = clicks/impressions; **conversion rate** must name its denominator. **CPA** = spend/accepted outcomes. A **responsive display ad** combines supplied assets into eligible layouts; review assets rather than assuming every combination communicates correctly.

Refresher: say why “high click rate” and “low cost per paying customer” can disagree. Do this locally; no real targeting list or campaign.

## 1. Official map

Public course 8696 describes coherent strategy, alignment with wider marketing, awareness/consideration/action/retention, new/existing audiences and budget alignment.

| Stage | Actual public modules / local result |
|---|---|
| A: Business strategy and campaign type | Grow Your Business with Google Ads; Identify Campaign Types on Google Display Ads → one outcome contract |
| B: Reach appropriate people | Reach Users on Google Display Ads → distinguish new/existing audiences and permissions |
| C: Bid and communicate | Increase Efficiency with Automated Bidding; Deliver the Right Message on Google Display Ads → bidding metric plus asset checklist |
| D: Plan budget and evaluate | Increase Conversions with Performance Planner → conditional forecast and observed metrics |
| Assessment/preparation | Knowledge Check Assessment (optional); Disclaimer; Google Ads Display Assessment (required award path) |

The overview contains an old-looking “Performance Planner ... soon” note. We do not treat that note as verified present feature availability; the title is mapped because it is actually listed. Check current product help before operational use.

## 2. Worked case

Fictional **Pine Workshop** wants **new paying customers**, not clicks or repeat purchases. Business rule: returning customers are valuable but do not count toward this particular acquisition objective.

| Paper segment | Cost | Impressions | Clicks | Paying customers | Of whom new |
|---|---:|---:|---:|---:|---:|
| New-interest group | 240 | 20,000 | 200 | 8 | 6 |
| Past visitors | 160 | 5,000 | 150 | 10 | 2 |

**A/B intermediate output:** clicks total **350**, paying customers **18**, new customers **8**. CTRs are **1%** and **3%**. Total-purchase CPAs are **30** and **16**, but new-customer CPAs are **40** and **80**. If the second audience wins on clicks or all purchases, it still does not win on the agreed acquisition metric.

**C:** A paper plan should supply clear product/value assets, an audience permission check and a bidding signal reflecting the agreed outcome. Do not upload customer data or imply consent from membership in an old list. Automation cannot infer the owner's definition of a “new” customer unless the measurement design provides it.

**D annotated decision:** favor a controlled acquisition test of the first segment, retaining the **400** total paper ceiling. This is not a promise that another 240 will acquire six more people. Review reach, frequency, overlap, delayed conversions and quality before changing budget.

## 3. Changed-condition retry

**Changed evidence:** identity reconciliation shows three of the six “new” customers in the first segment had prior purchases. The objective stays new customers. New counts become **3** and **2**; CPAs **80** and **80**. The prior segment-efficiency advantage disappears. Fix the new-customer definition rather than choosing an audience from the aggregate CTR.

## 4. Cumulative questions with explained answers

1. Why is the past-visitor CTR not sufficient? **It measures interaction, not the contracted new-paying-customer result.**
2. Can historical membership alone authorize remarketing? **No. Policy, permissions and applicable privacy requirements still govern activation.**
3. Does Performance Planner guarantee the retry outcome? **No. A forecast depends on assumptions; it does not repair corrupted customer identity or prove causality.**
4. Should the total 400 ceiling change after a data correction? **Not without a separate business decision. Fixing evidence does not grant spending authority.**

## 5. Retrieval plan and handoff

**Day 1:** calculate both CPA definitions. **Day 7:** redo the identity correction and explain why CTR does not change. **Day 30:** write an awareness version of the plan with reach/frequency, explicitly labeling the changed objective.

Readiness: explain each A–D decision, complete a different input table and log remaining interface gaps. Optional [Measurement](../AdsMeasurement/README.md) handoff; [Creative](../AdsCreative/README.md) covers testing assets. Paper success is not live competence or issuer certification.
