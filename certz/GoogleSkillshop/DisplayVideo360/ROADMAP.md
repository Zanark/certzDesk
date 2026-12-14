# DV360: planned inventory is not delivered inventory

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
    R02["1. Official objectives and subordinate map"]
    R03["2. Worked fictional campaign"]
    R04["3. Changed-condition retry"]
    R05["4. Cumulative questions and explained answers"]
    R06["5. Revision"]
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
    click R02 "#1-official-objectives-and-subordinate-map"
    click R03 "#2-worked-fictional-campaign"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-and-explained-answers"
    click R06 "#5-revision"
```

**Text route and direct section links:**

1. [0. Local prerequisite capsule](#0-local-prerequisite-capsule)
2. [1. Official objectives and subordinate map](#1-official-objectives-and-subordinate-map)
3. [2. Worked fictional campaign](#2-worked-fictional-campaign)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions and explained answers](#4-cumulative-questions-and-explained-answers)
6. [5. Revision](#5-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite capsule

**Programmatic buying** uses automated systems to buy ad inventory. An **advertiser** is the business buying media; a **campaign** holds a goal; an **insertion order (IO)** groups budget/pacing decisions; a **line item** describes a purchasable delivery strategy. A **creative** is the advertisement. A **deal** specifies negotiated inventory terms; **Programmatic Guaranteed** is distinct from an open auction. **CTV (connected TV)** means internet-connected television delivery.

**Pacing** controls delivery over time. **Reach** is distinct people exposed; it cannot safely be summed across overlapping channels. **Custom Bidding** uses defined signals/rules for bidding; **optimized targeting** expands delivery using signals, not unlimited authorization. **Floodlight** is GMP's conversion-measurement framework. **Brand suitability** is the advertiser's contextual acceptability beyond baseline safety.

Refresher: draw advertiser→campaign→IO→line item→creative and mark budget, eligibility, measurement. No real product access or inventory negotiation.

## 1. Official objectives and subordinate map

Course 18611 publicly covers end-to-end media planning/reach across digital/linear TV/CTV, complex deals, first-party audiences, AI bidding/targeting, troubleshooting, cross-channel measurement and brand suitability.

| Stage | Public modules |
|---|---|
| A: Product/roles | Get to Know Google Marketing Platform; Get to Know Display & Video 360; Navigate the Interface and Add Creative Users |
| B: Plan | Plan Campaigns in Display & Video 360; Understand DV360 Offerings and Inventory; Programmatic Guaranteed deals in Display & Video 360; Navigating the Audio Ads Landscape; Choose Where to Run Your Audio Campaigns; Understand Auction Dynamics; Implement Automated Bidding |
| C: Execute/diagnose | Execute Campaigns in Display & Video 360; Get Started in the Creative Module; Get Started in the Inventory Module; Get Started in the Audiences Module; Explore On-Target Reach Solutions; Use Optimized Targeting with Display & Video 360; Create Responsive and Data Driven Ads; Use Bulk Functions for Creatives; Optimize Your Creatives; Set Up Audio Creatives in Display & Video 360; Troubleshoot Display & Video 360 Campaigns |
| D: Measure/protect | Track Conversions with Floodlight & Google Tag; Create Attribution Models; Build Reports and Manage Brand Quality |
| Required assessment | Disclaimer; Display & Video 360 Certification Exam |

## 2. Worked fictional campaign

**Willow Museum** authorizes an offline plan with a 10,000-unit ceiling. It requires approved creatives, allowed placement contexts and a specified geo area. The table is a **simplified local eligibility model**, not an exact reproduction of DV360's delivery engine.

| Line | Planned eligible impressions | Creative approved? | Geo allowed? | Context suitable? |
|---|---:|---|---|---|
| L1 | 100,000 | yes | yes | yes |
| L2 | 80,000 | no | yes | yes |
| L3 | 60,000 | yes | no | yes |
| L4 | 40,000 | yes | yes | no |

**A/B intermediate output:** 280,000 planned impressions, but only L1's **100,000** pass every supplied gate. Forecast volume is not delivered volume. Write IO budget/pacing and line-level purpose; selecting a deal does not guarantee every creative/context/geo combination qualifies.

**C annotated diagnosis:** inspect approval for L2, scope for L3 and suitability for L4 before increasing bids. Do not broaden geography or relax the museum's suitability contract to hit a delivery number. First-party audience activation needs permitted use and product eligibility. Bulk edits require a preview and targeted scope because they can multiply mistakes.

**D reach fixture:** digital reaches 600 people, CTV 500, with 200 overlapping. Combined distinct reach = **600+500−200 = 900**, not 1,100. An attributed conversion report describes credit, not independently measured incrementality. Document identity/overlap assumptions; not all cross-channel reach is perfectly observable.

## 3. Changed-condition retry

**Changed evidence:** L2 creative approval arrives; all its other gates stay valid. Eligible planned volume becomes **180,000**. Budget ceiling stays **10,000**, geo/context restrictions stay unchanged. Do not claim delivery is guaranteed or allocate 18,000 because eligible volume increased 80%.

## 4. Cumulative questions and explained answers

1. Does underspend prove bids are too low? **No. Approval, inventory, targeting, pacing and suitability can constrain delivery first.**
2. Can optimized targeting override a forbidden geography? **Not under the supplied authorization contract. Expansion is not business-policy authority.**
3. Why not add digital and CTV reach? **The same person can appear in both; overlap must be accounted for.**
4. Does free exam access grant guaranteed inventory? **No. Commercial product/deal access is separate.**

## 5. Revision

**Day 1:** rebuild eligibility and 900 reach. **Day 7:** solve the approval retry and list unchanged constraints. **Day 30:** add an audio line with an incompatible creative, explaining why a format-specific asset matters.

Readiness: hierarchy diagram, stage-by-stage diagnosis, value/permission contract and honest direct-product experience gap. Optional [Campaign Manager 360](../CampaignManager360/README.md) measurement handoff. No live execution, trading competence or readiness clearance.
