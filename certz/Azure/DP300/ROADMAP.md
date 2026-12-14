# DP-300 — credential-specific learning roadmap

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
    R02["1. Choose the SQL deployment and migration boundary"]
    R03["2. Implement identity and data protection"]
    R04["3. Read performance evidence before tuning"]
    R05["4. Automate operations with observable results"]
    R06["5. Design and test database recovery"]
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
    click R02 "#1-choose-the-sql-deployment-and-migration-boundary"
    click R03 "#2-implement-identity-and-data-protection"
    click R04 "#3-read-performance-evidence-before-tuning"
    click R05 "#4-automate-operations-with-observable-results"
    click R06 "#5-design-and-test-database-recovery"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Choose the SQL deployment and migration boundary](#1-choose-the-sql-deployment-and-migration-boundary)
3. [2. Implement identity and data protection](#2-implement-identity-and-data-protection)
4. [3. Read performance evidence before tuning](#3-read-performance-evidence-before-tuning)
5. [4. Automate operations with observable results](#4-automate-operations-with-observable-results)
6. [5. Design and test database recovery](#5-design-and-test-database-recovery)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Choose the SQL deployment and migration boundary

Compare SQL Server on Azure VMs, Azure SQL Managed Instance and Azure SQL Database by compatibility, administrative responsibility, availability and migration requirements.

**Practical check (offline):** A workload depends on an instance-level feature. Explain how that changes platform choice rather than assuming all SQL offerings are interchangeable. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Instance-level dependencies constrain the deployment model. Assess supported features and migration implications before replacing a SQL Server instance with a database-only service.

## 2. Implement identity and data protection

Separate Entra authentication, SQL authorization, encryption, auditing and network access. Design least-privilege administration and a recovery-safe key strategy.

**Practical check (offline):** A valid database user connects from a blocked network. Distinguish network policy from database permissions. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Authentication and network policy are independent gates. Fix the intended network path or rule; increasing database permissions does not make a blocked endpoint reachable.

## 3. Read performance evidence before tuning

Use execution plans, Query Store, waits and resource measurements to distinguish expensive query shape, blocking and service limits. Compare indexing and configuration changes with explicit side effects.

**Practical check (offline):** An index improves reads but doubles write latency. Explain the trade-off and the measurements required before keeping it. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Indexes consume write work and storage while accelerating selected reads. Keep the change only if the measured workload trade-off meets the service objective.

## 4. Automate operations with observable results

Plan recurring jobs, deployment automation, notifications and remediation. Specify permissions, retries, idempotency and logs; distinguish scheduling capabilities across deployment models.

**Practical check (offline):** A maintenance job reruns after timeout. Explain how to avoid duplicate actions and confirm the original execution. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A timeout may occur after the job completed. Read execution state and use idempotent operations or a completion marker before retrying.

## 5. Design and test database recovery

Separate backups, point-in-time restore, replication, failover groups and SQL Server availability options. Set RPO/RTO, client redirection and validation criteria.

**Practical check (offline):** A deleted table replicates successfully to the secondary. Explain why high availability does not replace historical restore. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Replication faithfully propagates many logical mistakes. A historical backup/point-in-time restore addresses deletion recovery, while HA addresses service continuity.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
