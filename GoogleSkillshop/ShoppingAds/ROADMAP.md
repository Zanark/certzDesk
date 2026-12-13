# Shopping: an eligible product feed comes before optimization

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
    R02["1. Official objective/module map"]
    R03["2. Supplied feed and worked outputs"]
    R04["3. Changed-condition retry"]
    R05["4. Cumulative questions with explained answers"]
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
    click R02 "#1-official-objectivemodule-map"
    click R03 "#2-supplied-feed-and-worked-outputs"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-with-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Prerequisite capsule](#0-prerequisite-capsule)
2. [1. Official objective/module map](#1-official-objectivemodule-map)
3. [2. Supplied feed and worked outputs](#2-supplied-feed-and-worked-outputs)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions with explained answers](#4-cumulative-questions-with-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Prerequisite capsule

**Merchant Center** manages merchant/product information used by Google's shopping services. A **product feed** is structured product data, not a visual advertisement alone. A **landing page** is the destination shown when the product is opened. Stable product IDs support updates; price/availability must remain consistent with actual offers and policy.

**Shopping campaigns** and **Performance Max** are campaign choices; Performance Max can optimize across channels against supplied goals. Neither can turn an unavailable or policy-ineligible product into an acceptable offer.

Refresher: distinguish “product exists”, “feed is accurate” and “product is eligible”. This paper exercise creates no merchant or advertising account.

## 1. Official objective/module map

Course 9348 publicly lists retail basics, how Shopping works, policy importance/core components, Merchant Center/product feeds, campaign choice and Performance Max for Retail.

| Stage | Actual public module titles / local result |
|---|---|
| A: Retail and policy | Grow Your Retail Business with Google; Know How Shopping Ads Work; Identify Key Shopping Ad Requirements → eligibility checklist |
| B: Product data and campaign choice | Launch Your Retail Strategy; Identify the Right Shopping Campaign Type → corrected feed and goal rationale |
| C: Cross-channel scale | Unlock the Power of Performance Max → staged validation and measurement plan |
| Assessment/preparation | Knowledge Check Assessment (optional); Disclaimer; Shopping Ads Assessment |

## 2. Supplied feed and worked outputs

Fictional **Fern Goods** has an authorized paper goal of completed orders on available products. The following validation rules are **local fixture rules**, not a claimed complete Google policy: unique stable ID; feed price equals landing price; availability equals sellable stock; no fabricated claims.

| ID | Feed price | Landing price | Feed says | Sellable stock |
|---|---:|---:|---|---:|
| mug-1 | 20 | 20 | in stock | 10 |
| pot-2 | 30 | 35 | in stock | 5 |
| bag-3 | 40 | 40 | in stock | 0 |

**A output:** only **mug-1** passes all supplied checks. This is **not full Google approval**: other policy/account/product requirements remain outside this fixture.

**B corrected rows:** pot-2 price becomes **35**; bag-3 availability becomes **out of stock**. Keep product IDs unchanged; do not generate new IDs merely to conceal a data defect. Source-of-truth price/stock synchronization should prevent stale offers. Choose campaign type only after clarifying retail outcomes, channel scope, control requirements and measurement; “AI” in a name is not a sufficient selection reason.

**C annotated decision:** review product eligibility/data health before evaluating reach or conversion results. A hypothetical Performance Max plan must state goals, assets, feed quality, permitted data, budget ceiling and review rules. Running it is not part of certification preparation here.

## 3. Changed-condition retry

**New inventory evidence:** bag-3 has 12 units physically present, but all 12 are reserved. Sellable stock stays **0**. Expected availability remains **out of stock**, not “in stock because warehouse count is 12.” If two reservations later cancel, sellable stock becomes **2**; only then would this local fixture's availability check permit an update. The business rule remains sellable stock, not physical count.

## 4. Cumulative questions with explained answers

1. Would a higher bidding target fix pot-2's mismatch? **No. Bidding cannot reconcile product data or eligibility.**
2. Should bag-3 be removed and re-added with a new ID? **Not to evade the defect; maintain identity and correct the authorized source fields.**
3. Is passing these four local checks equivalent to Merchant Center approval? **No. Real policy has additional requirements and contextual reviews.**
4. Can Performance Max manufacture sellable inventory? **No. Automation depends on truthful input and cannot override reservations or product policy.**

## 5. Revision and handoff

**Day 1:** reconstruct corrected feed rows. **Day 7:** redo the reserved-stock retry. **Day 30:** introduce a discount ending tonight: explain why feed, landing page, checkout and effective times need reconciliation rather than treating the old price as permanently valid.

Readiness: an error-by-row table, stable identity explanation, goal-to-campaign rationale and awareness of policy limits across A–C. Optional [Offline Sales](../OfflineSales/README.md) for store inventory and [AI Performance](../AIPerformanceAds/README.md) for signal/budget judgment. No feed upload, policy approval or exam mastery asserted.
