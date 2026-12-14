# SC-200 — credential-specific learning roadmap

[Identity and status](README.md) · [Complete objective map](SOURCES.md) · [Shared revision](../REVISION_SYSTEM.md)

Evidence cutoff: **2026-12-13**. The following teaching sequence is authored, not an issuer-mandated prerequisite chain.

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
    R01["Entry bridge: re-establish the prerequisite concepts"]
    R02["1. Build the security operations evidence plane"]
    R03["2. Turn detections into manageable incidents"]
    R04["3. Investigate and contain an incident"]
    R05["4. Hunt with a testable hypothesis"]
    R06["5. Close the feedback loop"]
    R07["Short-memory revision and final gap review"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> R07
    R07 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#entry-bridge-re-establish-the-prerequisite-concepts"
    click R02 "#1-build-the-security-operations-evidence-plane"
    click R03 "#2-turn-detections-into-manageable-incidents"
    click R04 "#3-investigate-and-contain-an-incident"
    click R05 "#4-hunt-with-a-testable-hypothesis"
    click R06 "#5-close-the-feedback-loop"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Build the security operations evidence plane](#1-build-the-security-operations-evidence-plane)
3. [2. Turn detections into manageable incidents](#2-turn-detections-into-manageable-incidents)
4. [3. Investigate and contain an incident](#3-investigate-and-contain-an-incident)
5. [4. Hunt with a testable hypothesis](#4-hunt-with-a-testable-hypothesis)
6. [5. Close the feedback loop](#5-close-the-feedback-loop)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Build the security operations evidence plane

Map Microsoft Defender XDR and Sentinel data sources, permissions, retention and ingestion. Explain what each source can observe and what cannot be inferred when a connector or table is missing.

**Practical check (offline):** An alert stops firing after connector changes. Distinguish no attack from no telemetry. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A silent alert after connector changes is inconclusive until ingestion and rule execution are verified. Check recent records, timestamps and rule state before declaring the environment safe.

## 2. Turn detections into manageable incidents

Design analytic rules, entity mapping, automation and alert grouping. Use synthetic sign-in and endpoint events to explain correlation, severity, suppression and false-positive tuning without suppressing an entire attack class.

**Practical check (offline):** One account produces hundreds of alerts. Explain grouping while preserving the underlying evidence. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Group related signals around an incident while retaining their raw events and entities. Blanket suppression loses evidence about later attack stages.

## 3. Investigate and contain an incident

Create a timeline linking account, device, mailbox and cloud evidence. Separate initial triage, scope expansion, containment and remediation; make response reversible and appropriately authorized.

**Practical check (offline):** A suspected administrator account supports a critical application. Describe containment trade-offs and evidence preservation. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Containment should reduce attacker access while preserving essential service and investigation evidence. Document the risk, approval and reversible action rather than deleting the account blindly.

## 4. Hunt with a testable hypothesis

Write KQL-style questions over synthetic events: suspicious sign-ins, persistence or unusual data access. Define time window, joins, entities and baseline; distinguish a hunt hypothesis from a proven compromise.

**Practical check (offline):** A geographic anomaly matches normal travel. Identify corroborating evidence rather than declaring malicious activity. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Travel is a plausible benign explanation, not proof. Corroborate device, sign-in risk, authentication changes and subsequent actions within the same timeline.

## 5. Close the feedback loop

Prepare incident findings, detection improvement, response automation safeguards and effectiveness measures. Revisit the entire environment, incident and hunting objective map, not just memorized query syntax.

**Practical check (offline):** A true-positive attack was contained but the rule missed its first step. Explain the missing data or logic and a validation plan. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A containment success does not validate the earliest detection. Identify the missing source or rule predicate and test it with a synthetic attack sequence.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
