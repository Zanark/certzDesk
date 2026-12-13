# Omnichannel candidate: preserve the fulfillment promise

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

**Excluded research - outside the reviewed catalogue.** Unverified award candidate: current individual credential, fees and eligibility are not established; excluded from reviewed-current and FREE counts.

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
    R01["0. Prerequisite capsule and currentness warning"]
    R02["1. Actual public module map and outcomes"]
    R03["2. Worked fulfillment fixture"]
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
    click R01 "#0-prerequisite-capsule-and-currentness-warning"
    click R02 "#1-actual-public-module-map-and-outcomes"
    click R03 "#2-worked-fulfillment-fixture"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-and-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Prerequisite capsule and currentness warning](#0-prerequisite-capsule-and-currentness-warning)
2. [1. Actual public module map and outcomes](#1-actual-public-module-map-and-outcomes)
3. [2. Worked fulfillment fixture](#2-worked-fulfillment-fixture)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions and explained answers](#4-cumulative-questions-and-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Prerequisite capsule and currentness warning

**Omnichannel** coordinates online/offline journeys. **O2O** means online-to-offline. **Pickup** is a fulfillment promise: an available product, a location and a ready time must agree. **Sellable stock** excludes reserved/unavailable items. **Store visits** are not the same as completed paid orders. A **service-level promise** states what the customer can reasonably expect, not an advertising optimizer's estimate.

This 2022 public course is a **candidate**, not verified current product guidance. No account, store, campaign or assessment is launched. The business fixture below is original, not Google's assessment.

## 1. Actual public module map and outcomes

The overview covers customer journey factors, experience impacts, omnichannel/offline strategies, local product information, pickup, local campaign approaches, offline measurement and combined value.

| Stage | Required public modules |
|---|---|
| A: Shared customer promise | Introduction: Grow Offline Sales with Google |
| B: Product/location/fulfillment truth | Module 1: Local Inventory Ads; Module 2: Store Pick up Solutions |
| C: Campaign and measurement rationale | Module 3: Local Campaigns/ Performance Max for store goals; Module 4: Measuring Offline Impact; Module 5: Optimizing to Omnichannel Value |
| Required assessment | O2O Assessment |

The Local Campaigns label is retained as a **source title**, not a claim that its 2022 product workflow remains available. Actual lesson bodies and assessment content are unaccessed.

## 2. Worked fulfillment fixture

Fictional **Oak Tools** offers paid pickup within **two hours** only where an open store has sellable inventory and a confirmed preparation slot. This rule is the authority for the fixture.

| Store | Physical stock | Reserved | Open now? | Next preparation slot |
|---|---:|---:|---|---|
| East | 5 | 4 | yes | in 1 hour |
| West | 8 | 8 | yes | in 30 minutes |
| South | 6 | 0 | no | tomorrow |

**A:** advertising must communicate a promise fulfillment can keep. Marketing, store operations and inventory teams need the same definition of availability.

**B intermediate outputs:** sellable stock East **1**, West **0**, South **6**. Only **East** satisfies the original two-hour rule. Physical stock alone would misleadingly qualify all three; a fast preparation slot alone would misleadingly qualify West.

**C measured order fixture:**

```text
R1 online reserved 50 -> East paid-and-collected 50
R2 online reserved 80 -> cancelled 0
R3 online paid-and-delivered 100
R4 store walk-in paid 30
```

Final unique paid value = **50+100+30 = 180**, **three orders**. Reservations total 130 is not additional revenue. A combined value strategy must reconcile the pickup order across systems; store-visit estimates cannot be added to transaction counts as if they were another order. No real data ingestion or bidding is performed.

## 3. Changed-condition retry

**Explicit new service rule:** the owner changes the offer to “pickup **next business day**”, with confirmed reservations and an opening time shown. Today's open status and an available slot in one hour do **not** establish next-business-day availability. Neither East nor South has a confirmed next-day opening time, preparation capacity or reservation in the supplied records. Expected result: **East and South pending confirmation; West unavailable because its sellable stock is zero**. Do not promise next-day fulfillment at either pending store until those facts are supplied. East's earlier two-hour eligibility does not carry over automatically to the new service promise.

## 4. Cumulative questions and explained answers

1. Why does West fail despite eight physical units? **All eight are already reserved; sellable inventory is zero.**
2. Is R1 two sales because web/store both record it? **No. One final order with multiple journey records.**
3. Does next-day wording guarantee East or South can fulfill? **No. Neither has next-day opening, preparation capacity and reservation confirmed. Today's East slot proves only the original two-hour case.**
4. Does the public “Award For Completion” label prove a presently free certification? **No. It establishes an advertised award path, not every current completion/fee/eligibility condition.**
5. May Ads/GMP/GA one-year renewal rules be applied here? **No. This Other Topics programme needs its own verified award terms.**

## 5. Revision and handoff

**Day 1:** rebuild sellable stock and unique paid value. **Day 7:** solve the changed service promise without inventing capacity. **Day 30:** verify current programme/fee/award availability before any credential plan; retain uncertainty if still gated.

Readiness evidence here means an understandable fulfillment/measurement contract, not exam readiness. The current [Grow Offline Sales](../OfflineSales/README.md) and [Shopping](../ShoppingAds/README.md) guides cover related public certifications but are **not replacements or prerequisites asserted by this course**.
