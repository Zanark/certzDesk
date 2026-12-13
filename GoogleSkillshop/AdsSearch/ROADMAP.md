# Search: from business outcome to measured plan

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
    R02["1. Official objective and subordinate module map"]
    R03["2. Changed-condition retry"]
    R04["3. Cumulative retrieval with explained answers"]
    R05["4. Revision and handoff"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-local-prerequisite-capsule"
    click R02 "#1-official-objective-and-subordinate-module-map"
    click R03 "#2-changed-condition-retry"
    click R04 "#3-cumulative-retrieval-with-explained-answers"
    click R05 "#4-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Local prerequisite capsule](#0-local-prerequisite-capsule)
2. [1. Official objective and subordinate module map](#1-official-objective-and-subordinate-module-map)
3. [2. Changed-condition retry](#2-changed-condition-retry)
4. [3. Cumulative retrieval with explained answers](#3-cumulative-retrieval-with-explained-answers)
5. [4. Revision and handoff](#4-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite capsule

A **search query** is what a person types; a **keyword** is an advertiser's targeting input, not a promise of exact wording. An **impression** is an ad display, a **click** an interaction, and a **conversion** a defined business action. A lead is not automatically a qualified lead. **CPA** = cost / conversions; **ROAS** = attributed conversion value / ad cost, not profit. **Smart Bidding** automates auction bids using the outcome signals supplied to it. Incorrect signals can make automation efficiently pursue the wrong outcome.

Returning reader: explain those six distinctions aloud before opening lessons. No account, ad, tag or real customer data is needed.

## 1. Official objective and subordinate module map

Source: current course 18616, public overview and module metadata, 2026-12-13. Stages below paraphrase its objectives; module titles identify the actual public map, not a weighted exam blueprint.

| Stage / official outcome | Public modules | Local evidence |
|---|---|---|
| A: Translate marketing vision into a coherent strategy; connect Search to wider plans | The New Search Landscape; Unlock Search Excellence with the Search Four Framework | Separate the business result from an ad-interaction proxy. |
| B: Plan Search growth and align budget | Aligning Bidding to Business Truth; Activate Performance with Smart Bidding; Optimize Smart Bidding and Performance Metrics; Fuel Growth in Search with Demand-Driven Budgets; Engage the Right Users in Search with AI Targeting and Creatives | Write the conversion contract, budget ceiling and targeting rationale. |
| C: Execute, optimize and measure the plan | Manage and Optimize your Search Campaign; Use Data and Measurement to Boost Performance | Check conversion quality and measurement before proposing scale. |
| D: Required certification section | Skillshop Certification Program Privacy Notice; Google Ads Search Certification Exam | Read actual assessment rules; practice below is not the exam. |

### A. Choose the decision before the metric

Fictional **Cedar Repair** accepts only completed paid repair bookings. Its owner authorizes a paper planning ceiling of **600 currency units/week**, not real spend. Queries “book same-day repair” express service intent; “repair technician jobs” does not. A negative keyword can exclude unwanted intent, but broad exclusions can also remove useful traffic: write the reason and an example before applying one.

### B. Work the supplied records

| Paper segment | Cost | Clicks | Forms | Confirmed paid bookings |
|---|---:|---:|---:|---:|
| Repair intent | 300 | 100 | 12 | 6 |
| General information | 300 | 200 | 30 | 2 |

Expected intermediate output: **42 forms**, **8 confirmed bookings**, total cost **600**. Form CPA = 600/42 = **14.29**, but accepted-booking CPA = 600/8 = **75**. Segment booking CPAs are **50** and **150**. Treating every form as a primary outcome rewards the wrong segment. Specify the accepted-booking event, duplicate handling, attribution window and lag before discussing automated bidding. The CPA difference alone does not establish that reallocating money will reproduce historical performance.

### C. Annotated decision

Propose a controlled paper comparison favoring repair intent, with a 600 ceiling, stable booking definition and a lag-aware review date. Keep job intent excluded and review queries/creative relevance. A budget forecast is an estimate, not permission to spend or a guarantee. Evaluate outcome quality, not just clicks or an optimization recommendation.

## 2. Changed-condition retry

**Changed evidence, not a changed business rule:** four of the six repair-intent bookings were duplicate imports. The accepted outcome remains one unique paid booking. Recompute: repair = **2**, general = **2**, total **4**, overall CPA **150**; each segment CPA **150**. The previous “repair is cheaper” conclusion disappears. Fix deduplication and re-evaluate; do not lower the target CPA on corrupted history.

## 3. Cumulative retrieval with explained answers

1. Why not optimize to the 42 forms? **Only eight initially met the owner's paid-booking contract; a cheap proxy can diverge from value.**
2. Is the information segment necessarily worthless? **No. Intent, assisted journeys, small samples and delayed bookings need investigation; last-period CPA is not causal proof.**
3. After the retry, should automation continue with unchanged conversion imports? **No. Correct the duplicate signal before trusting bid learning. The 600 ceiling remains unchanged.**
4. Does passing this paper exercise confer certification? **No. Only passing Google's required assessment under its rules earns the award.**

## 4. Revision and handoff

- **Day 1:** rebuild both CPA calculations and the conversion contract without looking.
- **Day 7:** explain why the duplicate retry reverses the segment conclusion; map each decision back to A–C.
- **Day 30:** repeat with a 900 paper ceiling but unchanged acceptance rule. A larger ceiling alone cannot predict extra bookings; state the missing evidence.

Read [Ads Measurement](../AdsMeasurement/README.md) for attribution versus incremental impact. That is an optional refresher, not a formal prerequisite. Readiness evidence: an error log, correct retry, explanations of every module's decision purpose, and honest gaps in hands-on work. No learner mastery or live campaign competence is asserted.
