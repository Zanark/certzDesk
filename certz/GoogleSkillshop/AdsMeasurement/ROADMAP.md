# Measurement: counted, credited and caused are different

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
    R02["1. Official objective and module map"]
    R03["2. Worked scenario and intermediate outputs"]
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
    click R02 "#1-official-objective-and-module-map"
    click R03 "#2-worked-scenario-and-intermediate-outputs"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-and-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Local prerequisite capsule](#0-local-prerequisite-capsule)
2. [1. Official objective and module map](#1-official-objective-and-module-map)
3. [2. Worked scenario and intermediate outputs](#2-worked-scenario-and-intermediate-outputs)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions and explained answers](#4-cumulative-questions-and-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite capsule

A **conversion** is a configured business action. A **tag** sends configured website measurements; **sitewide tagging** concerns coverage across the relevant pages. **Enhanced conversions** improve matching using permitted first-party customer information; hashing is not permission or full anonymization. **Consent Mode** communicates consent choices to Google's tags; it does not collect legal consent for you.

**Attribution** allocates credit among observed touchpoints. **Incrementality** asks what extra outcomes happened because of the intervention, compared with a counterfactual. **MMM (marketing mix modeling)** estimates relationships from aggregate histories, assumptions and controls. **Customer Match** uses eligible first-party audience information under policy; a customer record is not automatic activation permission.

Returning reader: give one question answered by each of attribution, an experiment and MMM. No tags, customer uploads or accounts are needed.

## 1. Official objective and module map

Course 18539 covers measurement/audience signals for AI, sales/app/lead conversion tracking, Ads/Analytics integration, attribution versus incrementality/MMM, and AI-powered audience tools.

| Stage | Actual public subordinate modules |
|---|---|
| A: Purpose and measurement contract | Power Your AI with Performance Measurement and Data; Discover Conversion Measurement — External 2024 |
| B: Implement reliable, permitted signals | Adopt Sitewide Tagging — External 2024; Strengthen Measurement with Enhanced Conversions; Obtain User Consent with Consent Mode — External 2024; Recognize the Value of Conversion Modeling — External 2024; Assign Values with Value-Centric Measurement — External 2025 |
| C: Integrate, evaluate and activate | Enhance Measurement with Google Analytics — External 2024; Measure Impact for Awareness and Consideration — External Ads cert; Measure with Attribution, Incrementality, and MMMs - GAds Meas. Cert; Drive Performance with AI-powered Audience Solutions — External 2024 |
| Assessment/surveys | Disclaimer; Google Ads Measurement Certification; Pre Survey: Google Ads Measurement Certification; Post-survey |

Public sections say only passing the assessment awards certification/badge. The pre-survey unlocks optional training; all optional modules plus pre-survey unlock the post-survey. The year suffixes above are real module labels, not a claim they were rewritten in 2026.

## 2. Worked scenario and intermediate outputs

Fictional **Lumen Lamps** accepts one completed, non-refunded order per order ID. All supplied records are synthetic; authority to use real first-party data would require separate checks.

```text
record  order  event              value  permitted_for_ads
r1      A10    purchase           100    yes
r2      A10    purchase_retry     100    yes
r3      A11    purchase           200    no
r4      A12    refunded_purchase  150    yes
```

**A:** The business ledger contains two accepted unique completed orders, **A10 and A11**, worth **300**. A12 is refunded; r2 is a duplicate delivery, not a second order.

**B:** The synthetic policy permits advertising activation for A10 only. Permitted ad-activation value is therefore **100**, not 300 or raw-record sum 550. Keep the financial truth and permitted marketing use distinct: consent restrictions do not mean the underlying sale never happened. Model consent and refunds explicitly rather than backfilling forbidden data.

**C:** A separate randomized fictional study reports:

| Group | Eligible people | Completed orders |
|---|---:|---:|
| Ad treatment | 1,000 | 80 |
| Holdout | 1,000 | 60 |

Rates **8%** and **6%**, absolute difference **2 percentage points**, estimated extra orders **20 per 1,000 treated**. This is a point estimate, not a statistical-confidence claim. Attributing 70 observed orders to ads would still not prove 70 incremental orders. MMM would need a different, longer aggregate dataset and controls.

## 3. Changed-condition retry

**Changed sampling, same order contract:** holdout now has **500 people and 30 orders**. Holdout rate stays **6%**. Expected treatment counterfactual = 1,000 × 6% = **60**, so estimated extra orders remain **20**, not 80−30 = 50. Unequal denominators make raw-count subtraction invalid.

## 4. Cumulative questions and explained answers

1. Why is r2 not a second conversion? **Same accepted order ID and retry delivery; count the business action once.**
2. Can hashing A11 make ad activation permitted? **No. A transformation does not change the supplied permission rule.**
3. Can an aggregate campaign score authorize action on one subgroup? **No. Verify that subgroup's outcomes, denominators, permissions and uncertainty.**
4. Is modeled conversion reporting a ledger of individually observed purchases? **No. Model-based estimates and observed records must remain labeled separately.**
5. Does an attribution model prove the experiment's 20-order effect? **No. Credit allocation and counterfactual estimation are different questions.**

## 5. Revision and handoff

**Day 1:** rebuild deduplication/refund/permission outputs. **Day 7:** solve the unequal-group retry. **Day 30:** describe which additional data would support an MMM analysis and why it would not replace order validation.

Readiness evidence: an event/value/permission dictionary, reconciliation table, causal-measurement explanation and a list of untested integration skills. Optional [Analytics](../GoogleAnalytics/README.md) handoff for scopes and report differences. This work does not establish a deployed measurement system, legal advice or exam readiness.
