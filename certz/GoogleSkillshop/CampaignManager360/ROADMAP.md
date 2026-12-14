# CM360: traffic the intended ad and reconcile the intended event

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
    R02["1. Official outcomes and module map"]
    R03["2. Worked trafficking fixture"]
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
    click R02 "#1-official-outcomes-and-module-map"
    click R03 "#2-worked-trafficking-fixture"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-and-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Prerequisite capsule](#0-prerequisite-capsule)
2. [1. Official outcomes and module map](#1-official-outcomes-and-module-map)
3. [2. Worked trafficking fixture](#2-worked-trafficking-fixture)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions and explained answers](#4-cumulative-questions-and-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Prerequisite capsule

**Ad trafficking** configures where, when and how ads serve. An **account** contains organizational settings; a **campaign** groups work; a **placement** describes purchased publisher inventory; an **ad** connects serving behavior to **creative** assets. A valid asset file does not prove a valid schedule or compatible placement.

**Google Tag** is a tagging mechanism; **Floodlight** defines GMP measurement activities. A **first-party** record comes from a direct relationship, not unlimited use rights. **VAST** is a video-ad serving XML specification; **VPAID** is an interactive video-ad interface carried as an additional media asset type within a VAST tag, not a synonym for VAST. Its mention is not a recommendation to deploy it without confirming current publisher/player compatibility. **Data Manager** connects external offline data to Floodlight conversions; it does not grant permission to import any customer data.

Refresher: draw account→campaign→placement/ad→creative, with dates, format and measurement key. No tags, assets, campaigns or integrations are deployed.

## 1. Official outcomes and module map

Course 18608 covers account/placement hierarchy, first-party tracking/Google Tag, advanced video workflows, delivery conflict diagnosis, DV360 integration and offline ingestion.

| Stage | Actual public modules |
|---|---|
| A: Product and hierarchy | Get to Know Google Marketing Platform; Get to Know Campaign Manager 360 |
| B: Plan/traffic | Explore Account and Campaign Essentials; Build Your First Campaign; Set Up Your Audience Strategy; Plan Your Video Campaigns; Execute Your Video Campaign |
| C: Measure/reconcile | Gather Insights with Floodlight; Measure Campaign Performance; Measure and Report on Your Video Campaigns; Measure and Report on Your Social Campaign |
| Required assessment | Disclaimer; Campaign manager 360 Certification Exam |

Public objectives mention Data Manager and VAST/VPAID, but no separately named modules for them are exposed. These topics remain in the objective map with **internal detail unaccessed**, not invented lesson coverage.

The primary-help-backed §2A/§2B below now supply substantive instruction and paper practice for those topics. They supplement the public map; they do not prove access to internal lessons, a complete weighted blueprint or a working account integration.

## 2. Worked trafficking fixture

Fictional **Maple Theatre** authorizes a paper campaign for **1–10 December**, approved assets only, placement-compatible formats. The checks below are simplified local rules, not a complete CM360 serving algorithm.

| Ad | Placement format | Creative format | Ad schedule | Approved? |
|---|---|---|---|---|
| A1 | display | display | Dec 1–10 | yes |
| A2 | video | display | Dec 1–10 | yes |
| A3 | video | video | Dec 11–20 | yes |
| A4 | video | video | Dec 1–10 | no |

**A/B intermediate output:** only **A1** satisfies all supplied conditions during the authorized dates. A2 has incompatible format; A3 has no overlap with the campaign period; A4 lacks approval. Diagnosis comes before increasing bids or relaxing constraints. A compatible video asset needs a current supported serving workflow, not merely a filename ending in `.mp4`.

**C offline measurement fixture:**

```text
import  ticket_order  state       amount  allowed_for_ads
i1      T10           completed   100     yes
i2      T10           completed   100     yes
i3      T11           refunded    120     yes
i4      T12           completed   80      no
```

Business rule: unique completed non-refunded orders. Expected ledger truth: **T10+T12 = 180**, **2 orders**. Permitted ad-use set: **T10 = 100**, **1 order**. i2 is duplicate delivery; T11 is refunded; T12's business existence does not permit advertising activation. Configure identity, time, refund state, value units and permission deliberately. A successful Data Manager import would not itself validate those meanings.

### 2A. Data Manager: connection → filter/mapping → one Floodlight conversion

[Current CM360 Data Manager help](https://support.google.com/campaignmanager/answer/16665033?hl=en) describes a guided connection to external sources such as BigQuery, filtering and field mapping, association with a specific Floodlight conversion, and imports on the filter's configured schedule. The profile needs **Insert offline conversions** permission; a Floodlight conversion can be associated with **one filter**.

Each imported conversion needs a timestamp, an ordinal (e.g. Order ID, for deduplication) and **at least one** of `gclid`, `dclid`, `matchId`, `mobileDeviceId`, `impression_id`. An order ID alone is not the required matching identifier. Matching eligibility is also not consent or business validity. Keep mapping, event-time semantics and allowed use as separate checks.

**Additional fictional technical inputs**, not new accepted theatre sales: a paper BigQuery-style staging view exposes `sale_time_utc`, `ticket_order`, `match_key`, state and permission. `match_key` values below are dummy tokens, not real identifiers. Profile P has the required permission. Target **FL20** has no online Floodlight tag, no CM360 API importer, no other connected source and no filter. Proposed mapping: `sale_time_utc` → conversion timestamp; `ticket_order` → ordinal; `match_key` → `matchId`. These are semantic mappings, not a claim about exact UI/API field labels or an executable import schema.

| Staged row | Order | UTC conversion time | match_key | Business/use state | Local preparation result |
|---|---|---|---|---|---|
| d1 | T10 | 2026-12-05T12:00:00Z | demo-m10 | completed / allowed | candidate |
| d2 | T10 | 2026-12-05T12:00:00Z | demo-m10 | identical redelivery | deduplicate with d1 |
| d3 | T11 | 2026-12-05T12:05:00Z | demo-m11 | refunded / allowed | exclude |
| d4 | T12 | 2026-12-05T12:10:00Z | demo-m12 | completed / not allowed | exclude from ad use |
| d5 | T13 | missing | demo-m13 | unvalidated staging row | quarantine: timestamp missing |
| d6 | T14 | 2026-12-05T12:20:00Z | missing | unvalidated staging row; no alternative supported identifier | quarantine: matching identifier missing |

**Worked plan, not executed setup:**

1. Check profile permission and source access; stop if either is absent. Confirm the conversion is offline-only with one intended import path. Google's current help says **do not set up a Floodlight tag for a conversion configured to receive offline data**, and **do not simultaneously import the same conversion through CM360 API and Data Manager**.
2. Plan one source connection in the Floodlight configuration's Data Manager tab. Prepare a filtered/mapped dataset of eligible, unique, schema-valid rows; the local table leaves **one prepared event, T10**, with its supplied timestamp, ordinal and dummy match identifier. Retain exclusions/quarantine for audit. This does not claim that a UI filter alone performs every validation or that prepared events must match/attribute.
3. Associate that filter with FL20 in its Import Data section, with a proposed **daily** schedule. Daily is a fictional choice, not a Google-mandated interval. Reconcile source rows, prepared events, import results and attributed conversions separately. Matching windows/account configuration and actual attribution remain untested.
4. Expected business outputs remain **2 orders / 180 ledger units**, but only **1 order / 100 units permitted for advertising**. Technical staging errors T13/T14 do not create extra accepted sales; fixing their schema would still require business and permission validation.

**Changed-condition Data Manager retry:** an inventory check discovers FL20 is already receiving the same conversion through the CM360 API. **Stop the proposed Data Manager association**; require an explicitly approved single-path migration/reconciliation before resuming. Do not assume order-ID deduplication makes simultaneous ingestion safe. The help specifically warns that dual API/Data Manager ingestion can lose measurement signals, with “only the latest conversion” counted; its displayed multi-source warning separately says the record with the earliest event date is kept. Those are different source statements, **not a reliable universal conflict-resolution algorithm**. Avoid the conflict rather than choosing an unsupported winner. A profile losing Insert offline conversions permission is another stop, not permission to work around access.

### 2B. VAST versus VPAID: choose a compatible serving path, then diagnose it

[Video creatives overview](https://support.google.com/campaignmanager/answer/3311603?hl=en) distinguishes:

- **VAST:** an XML envelope that communicates serving files, companion assets and tracking information to a compatible player. It is not the MP4 video itself. CM360 documents VAST 2.0/3.0/4.0 placement tags; confirm the publisher's agreed version, file format, resolution and dimensions rather than choosing on the filename alone.
- **In-stream video:** uploaded/publisher-hosted video assets, usually non-interactive. Transcodes are alternate versions of the same content; enabled serving files must suit the publisher.
- **In-stream video redirect:** no assets in that creative; points to a specified VAST URL on another serving path. A redirect is not proof that the downstream media/player combination works.
- **VPAID:** an interactive media type inside VAST; the publisher must support it. Google describes interactive creatives made in Studio and synced to CM360. VAST support **does not by itself prove VPAID support**, and a VAST version number is not an interactivity capability test.

**Separate paper compatibility fixture:** the publisher confirms **VAST 3.0**, **MP4, 1280×720**, non-interactive video, **no VPAID**, and no confirmed IMA SDK/Active View support. Rights/approval, active ad/creative/placement linkage and test-time targeting are supplied as valid. The fixture evaluates a candidate package; it does not override Maple's original date or approval gates.

| Package | Supplied state | Expected diagnosis |
|---|---|---|
| P1 | Matching MP4; all serving files OFF; tag generated 2 minutes ago | Not ready: enable an appropriate serving file in an authorized implementation, and allow propagation before diagnosing delivery. |
| P2 | Interactive Studio VPAID creative carried by a VAST 3 tag | Block: the envelope version matches, but the publisher expressly lacks the interactive interface. Supply a separately approved compatible non-interactive creative, not a renamed VPAID file. |
| P3 | In-stream redirect to a third-party VAST URL; downstream media/player behavior unknown | Pending: inspect/test the downstream chain and publisher specifications. A valid-looking URL is not successful playback. |

[Official tag testing guidance](https://support.google.com/campaignmanager/answer/4348135?hl=en) says to test with Video Suite Inspector after propagation (allow **15 minutes**), with at least one main serving file enabled, an active creative→active ad→placement chain and eligible targeting. Review playback quality, tracking event sequence and companions. **No real tag is generated or tested here.** For P1, the paper repair is a matching enabled MP4, propagated tag and compatible VAST 3 delivery; it becomes **ready for an actual test**, not “verified working.” If Inspector succeeds but the publisher fails, investigate publisher implementation/player support with its team.

**Changed-condition video retry:** a compatible non-interactive P1 plays, but Active View is absent. Do not infer either no viewable impressions or a failed sale from a missing metric. Check site and placement Active View settings and the publisher's relevant VPAID/IMA serving support described in the help. This publisher has expressly denied VPAID and has not confirmed IMA support, so measurement availability is **unverified**, not fixed by relabeling the creative. Playback compatibility and measurement capability are different gates.

## 3. Changed-condition retry

**Explicit new authorization:** campaign dates are extended through **20 December**; creative approval/format rules do not change. A3 now qualifies under the local date rule, so eligible ads are **A1 and A3**. A2/A4 remain blocked. An authorized date extension does not authorize unapproved creative, new audience use or altered conversion counting.

## 4. Cumulative questions and explained answers

1. Is every zero-delivery problem a media-price problem? **No. Format, schedule and approval already explain three blocked rows.**
2. Is an imported row necessarily a new business event? **No. i1/i2 describe one order, delivered twice.**
3. Does a Floodlight-attributed order prove incremental ticket demand? **No. Attribution allocates observed credit; a causal estimate needs a counterfactual.**
4. Can T12 be uploaded because it helps the aggregate return? **No. Its explicit permission boundary cannot be overridden by aggregate performance.**
5. Does an order ID make d6 import-ready? **No. An ordinal supports deduplication but does not replace a timestamp and at least one supported matching identifier; business validity/allowed use still need checking.**
6. Should a discovered API importer be left running alongside Data Manager? **No. The current help warns against simultaneous ingestion of the same conversion; stop and agree a single-path migration rather than guessing conflict resolution.**
7. Can a VAST 3 publisher necessarily play P2? **No. It explicitly lacks VPAID; the XML envelope and interactive media capability are distinct.**
8. Does fixing P1 prove deployment or Active View works? **No. It produces a testable paper plan. Actual rendering, event sequence and publisher measurement capabilities remain separate unperformed checks.**

## 5. Revision and handoff

**Day 1:** rebuild eligibility, both order totals and d1–d6 preparation results; explain VAST versus VPAID. **Day 7:** solve the date-extension, API-conflict and missing-metric retries, listing unchanged gates. **Day 30:** reconstruct permission→connection→filter/mapping→conversion association, then a publisher compatibility/test plan. Explain why CM360/DV360 reconciliation must not sum the same ticket twice.

Readiness evidence: hierarchy diagram, compatibility/date/approval diagnostic table, event contract, staged-import reconciliation and VAST/VPAID compatibility/test plan. Internal lessons, live interfaces and deployment remain untested. Optional [DV360](../DisplayVideo360/README.md) and [Measurement](../AdsMeasurement/README.md). No trafficking implementation, platform access, actual exam or direct experience demonstrated.
