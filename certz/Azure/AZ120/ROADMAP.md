# AZ-120 — credential-specific learning roadmap

[Identity and status](README.md) · [Complete objective map](SOURCES.md) · [Shared revision](../REVISION_SYSTEM.md)

Evidence cutoff: **2026-12-13**. The fetched AZ-120 guide is headed **January 12, 2027**, a future-effective blueprint at this cutoff. This is an announced-objective learning map, not a claim that the January version is already delivered. The following teaching sequence is authored, not an issuer-mandated prerequisite chain.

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
    R02["1. Understand the SAP workload before Azure sizing"]
    R03["2. Assess and sequence the migration"]
    R04["3. Design supported SAP infrastructure"]
    R05["4. Separate high availability from disaster recovery"]
    R06["5. Operate and recover the complete SAP service"]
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
    click R02 "#1-understand-the-sap-workload-before-azure-sizing"
    click R03 "#2-assess-and-sequence-the-migration"
    click R04 "#3-design-supported-sap-infrastructure"
    click R05 "#4-separate-high-availability-from-disaster-recovery"
    click R06 "#5-operate-and-recover-the-complete-sap-service"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Understand the SAP workload before Azure sizing](#1-understand-the-sap-workload-before-azure-sizing)
3. [2. Assess and sequence the migration](#2-assess-and-sequence-the-migration)
4. [3. Design supported SAP infrastructure](#3-design-supported-sap-infrastructure)
5. [4. Separate high availability from disaster recovery](#4-separate-high-availability-from-disaster-recovery)
6. [5. Operate and recover the complete SAP service](#5-operate-and-recover-the-complete-sap-service)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Understand the SAP workload before Azure sizing

Draw SAP application servers, central services and the database, distinguishing HANA constraints from ordinary application compute. Record dependencies, latency, supported configurations and operational owners before selecting infrastructure.

**Practical check (offline):** The database grows while application demand stays flat. Explain why scaling all tiers identically is unsound. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Database growth changes memory, storage and supported-instance requirements independently of application concurrency. Document per-tier sizing assumptions and SAP support constraints.

## 2. Assess and sequence the migration

Separate discovery, compatibility, sizing, connectivity, migration tooling and cutover. Build a rehearsal plan with data synchronization, downtime tolerance, validation and rollback criteria; classify rehost versus platform changes.

**Practical check (offline):** The allowable outage shrinks from a weekend to two hours. Rework synchronization and cutover rather than merely choosing a larger VM. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Reducing downtime moves more work into pre-cutover synchronization and rehearsal. A larger VM cannot eliminate application compatibility or synchronization requirements.

## 3. Design supported SAP infrastructure

Compare certified compute, storage throughput, availability placement and network dependencies. Write a sizing decision with an explicit measurement that would disprove it; include identity, access and deployment repeatability.

**Practical check (offline):** A proposed disk meets capacity but not throughput. Identify the relevant SAP workload observation and redesign the storage path. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Capacity and throughput are different dimensions. Measure expected database I/O and supported storage behavior; satisfying only capacity leaves the workload bottleneck unresolved.

## 4. Separate high availability from disaster recovery

Draw failure domains for database replication, central services and application servers. Specify failover triggers, fencing or split-brain safeguards, RPO/RTO and regional recovery dependencies; do not treat a backup as a running secondary.

**Practical check (offline):** A zone fails while the regional network remains healthy. Explain the local failover versus regional disaster response. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Local HA handles the configured failure domain; regional DR requires the secondary region's identity, network, data and application dependencies. State the trigger for each instead of treating every outage identically.

## 5. Operate and recover the complete SAP service

Create a maintenance plan connecting monitoring, backup validation, patch coordination, performance baselines and incident diagnosis across SAP and Azure. Prepare a restore rehearsal on paper with functional validation by the SAP owner.

**Practical check (offline):** The database is reachable but business transactions fail. Trace application, identity and dependency checks before declaring recovery. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Database reachability proves one component, not business recovery. Validate application services, central services, authentication and a representative transaction before declaring the SAP service restored.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
