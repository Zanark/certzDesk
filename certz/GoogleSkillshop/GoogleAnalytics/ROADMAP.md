# Analytics: events become useful only with meaning, scope and permission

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
    R01["0. Beginner and returning-reader capsule"]
    R02["1. Official outcomes and complete public module map"]
    R03["2. Worked event fixture"]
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
    click R01 "#0-beginner-and-returning-reader-capsule"
    click R02 "#1-official-outcomes-and-complete-public-module-map"
    click R03 "#2-worked-event-fixture"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-cumulative-questions-and-explained-answers"
    click R06 "#5-revision-and-handoff"
```

**Text route and direct section links:**

1. [0. Beginner and returning-reader capsule](#0-beginner-and-returning-reader-capsule)
2. [1. Official outcomes and complete public module map](#1-official-outcomes-and-complete-public-module-map)
3. [2. Worked event fixture](#2-worked-event-fixture)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Cumulative questions and explained answers](#4-cumulative-questions-and-explained-answers)
6. [5. Revision and handoff](#5-revision-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Beginner and returning-reader capsule

An **account** groups administrative access; a **property** collects a defined business's app/web data; a **data stream** is an input source. An **event** describes an action; **parameters** add context. A **user** can generate multiple **sessions** (visits), each containing multiple events. A **dimension** categorizes data, while a **metric** measures a quantity.

A **key event** is an event important to the business; an advertising **conversion** is a separately configured measurement/optimization concept linked to appropriate events. Naming something important does not mean every occurrence is a distinct purchase. **Scope** means the entity a field describes: user, session or event. **UTM parameters** label campaign source/medium/etc. in URLs; automatic tagging uses platform-added identifiers. **Attribution** allocates credit, not proof of cause.

**Sampling** estimates from a subset; **cardinality** counts distinct dimension values, which can affect reporting limits. **Segments** isolate analysis populations; **audiences** define groups for permitted use/activation. **BigQuery** is a data warehouse whose use can incur charges. An **API** is a programmatic interface, not a way around permissions. **Analytics 360** is a commercial tier, not another award in this guide.

Refresher: draw two users, three sessions and five events, labeling scopes. No actual property, tag, app or warehouse is created.

## 1. Official outcomes and complete public module map

Course 18609 covers property/event/privacy configuration; Reports/Explore/Advertising workspaces; objectives→key events/conversions/audiences; attribution/sampling/explorations; and activation/integrations/first-party data.

| Stage | Actual subordinate modules |
|---|---|
| A: Get Started Using Google Analytics (GA) | Understand Google Analytics and Its Role in Business Growth; Learn How Google Analytics Handles Data; Create Your Google Analytics Account and Property; Set Up Your Website for Data Collection; Set Up Your App for Data Collection; Confirm Data Is Being Collected; Power Your Reports with Dimensions and Metrics; Understand Key Events and Conversions; Manage Account Access and Settings |
| B: Manage GA Data and Learn to read reports | Navigate Your Google Analytics Account; Manage Your Google Analytics Events; Manage and Filter the Data You Collect; Understand Google Analytics Reports; Get to Know the Predefined Reports; Filter and Compare Data in Reports; Use Explore for Advanced Analysis; Navigate the Major Workspaces; Understand Scopes in Google Analytics; Understand Data Differences Between Reports; Understand Attribution Models in Google Analytics |
| C: Dive Deeper into GA Data and Reports | Answer Business Questions with Standard Reports; Visualize Your User Journeys in Explore; Customize the Reports in Your Property; Create Collections for Your Business; Group Users with Segments and Audiences; Pair Google Analytics with Google Ads; Understand Auto-Tagging and UTM for Campaign Tracking; Analyze Your Marketing Data in the Advertising section; Use Cross-Channel Insights for Budgeting; Understand Cardinality and Data Limits in Google Analytics |
| D: Use GA with other Tools and Data Sources | Control How Data Is Used in Google Analytics; Connect Google Analytics with Other Tools; Combine Business Data in Google Analytics; Export Google Analytics Data to BigQuery; Discover Google Analytics APIs; Get Enterprise Features with Google Analytics 360 |
| Required assessment | Disclaimer; Google Analytics Certification Exam |

These are recommended module titles, not a guaranteed exhaustive/weighted exam blueprint or lesson-body audit.

## 2. Worked event fixture

Fictional **Orchid Books** accepts one completed purchase per `order_id`. Revenue comes from the order ledger; analytics reports must be reconciled, not treated as unquestionable truth.

```text
id user session session_source event       order value ads_permission
e1 U1   S1      email          page_view   -     0     yes
e2 U1   S1      email          purchase    O10   40    yes
e3 U1   S1      email          purchase    O10   40    yes
e4 U2   S2      search         page_view   -     0     no
e5 U2   S2      search         purchase    O11   60    no
e6 U1   S3      direct         page_view   -     0     yes
```

The event window alone does **not** prove first-user acquisition. Supply that separately as an explicit fictional history, with **no earlier sessions** for these two users:

| User | First-ever session | First-user acquisition source | Sessions in chronological order |
|---|---|---|---|
| U1 | S1 | email | S1, then S3 |
| U2 | S2 | search | S2 |

`session_source` above is a supplied session-scoped label, not a deduction from an event-scoped `source` field or a promise to reproduce all GA attribution processing. The first-user history is an additional input, not something inferred from the first row visible in a reporting window.

### A. Define and validate collection

Expected counts: **2 users, 3 sessions, 6 received events**, **3 raw purchase events** but **2 unique accepted orders**, value **100**. e3 is duplicate delivery for O10, not an extra sale. These are local reconciliation outputs, not a claim GA automatically deduplicates every event type or report exactly this way.

Define property purpose, permitted collection, access roles, event/parameter schema and validation evidence. Least-privilege access means the analyst gets only the permissions needed; it does not mean sharing an administrator login.

### B. Answer a question with the correct scope

“How many purchase orders came from sessions labeled email?” → **one unique order, 40**. “How many total sessions did the email-acquired user generate in this fixture?” → using the **separate first-user history**, U1 has **two total sessions: S1 and S3**. “How many subsequent sessions after acquisition?” → **one: S3**, not two. Without the history table, calling U1 “email-acquired” would be unsupported: an earlier session outside the window could have acquired the user.

The user-scoped first-user acquisition label remains email for U1; the supplied session labels differ between S1 and S3. Do not copy first-user source into every session-source row. [Official scope guidance](https://support.google.com/analytics/answer/11080067?hl=en) distinguishes first-user, session and event scopes; actual reporting attribution must still be checked separately.

If Reports and Explore disagree, check date range, scope, filters, identity, attribution settings, sampling/limits and processing before accusing either tool of being broken. Public course titles establish those topics; this fixture does not reproduce all GA reporting semantics.

### C. Explore and report honestly

The fictional observed path for U1 is email visit/purchase, later direct visit. It does not show that the later direct visit caused the earlier purchase. For a dashboard use users, sessions, unique accepted orders and a clear value definition. Do not sum user counts across overlapping segments. A high-cardinality unique identifier should not casually become a general reporting dimension.

### D. Activation and integration boundary

U2's sale remains in the financial truth, but the supplied rule forbids advertising activation of that user's record. Only O10's **40** is eligible for this fixture's ad-use set. An export or API does not waive that rule. A warehouse join must use an agreed unique key and avoid multiplying one order by every event; BigQuery access is unnecessary for this paper exercise.

## 3. Changed-condition retry

**Changed input, unchanged business/permission rules:** e5's value was mistakenly sent in minor units as **6000**, while the ledger still says **60**. Raw event-value total becomes **6080**, not trusted revenue. Reconcile e2/e3 by order and e5 by units: final unique-order revenue stays **100**, permitted ad-use value stays **40**. A high aggregate revenue total cannot justify increasing the search subgroup's budget.

## 4. Cumulative questions and explained answers

1. Are users+sessions+events additive measures? **No. They count different entities; 2+3+6 has no useful business meaning.**
2. Is email revenue 80 because e2/e3 both exist? **No under the supplied unique-order contract; duplicates do not create a second order.**
3. Can Ads linkage authorize U2 activation? **No. Integration is technical capability, not a change to permission.**
4. Does exporting more data automatically explain report discrepancies? **No. First align definitions, scopes and processing; raw exports can differ from processed reports.**
5. Does an audience with good overall conversion rate establish each subgroup performs well? **No. Review subgroup denominators, outcomes, permissions and uncertainty separately.**
6. Would the original event rows alone prove email acquisition or two later sessions? **Neither. Acquisition requires the supplied first-user history; U1 has two total sessions but only one subsequent session after S1.**

## 5. Revision and handoff

**Day 1:** rebuild all six entity/revenue outputs, define each scope, and distinguish two total U1 sessions from one subsequent session. **Day 7:** solve the currency-unit retry and write a discrepancy checklist. **Day 30:** hide the first-user history and explain why acquisition is now unknown; then design a retention question requiring a later observation window. This tiny fixture cannot establish retention.

Readiness evidence: schema, scope-correct queries in plain language, privacy/access decisions, reconciliation and a gap list for every A–D section. Optional [Ads Measurement](../AdsMeasurement/README.md) deepens causal interpretation. No property implementation, paid warehouse use, human comprehension or issuer readiness asserted.
