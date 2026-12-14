# Task roadmap — Microsoft Applied Skills: Configure and migrate to Azure Database for PostgreSQL

[Identity/status](README.md) · [Full assessed subtasks](SOURCES.md) · [Shared revision](../REVISION_SYSTEM.md)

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
    R01["Entry diagnostic: locate the task boundary"]
    R02["1. Migrate a database to Azure Database for PostgreSQL"]
    R03["2. Configure high availability, replication, and disaster recovery"]
    R04["3. Configure and optimize database performance"]
    R05["4. Configure identity and access"]
    R06["Worked task-chain rehearsal"]
    R07["Short-memory revision"]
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
    click R01 "#entry-diagnostic-locate-the-task-boundary"
    click R02 "#1-migrate-a-database-to-azure-database-for-postgresql"
    click R03 "#2-configure-high-availability-replication-and-disaster-recovery"
    click R04 "#3-configure-and-optimize-database-performance"
    click R05 "#4-configure-identity-and-access"
    click R06 "#worked-task-chain-rehearsal"
    click R07 "#short-memory-revision"
```

**Text route and direct section links:**

1. [Entry diagnostic: locate the task boundary](#entry-diagnostic-locate-the-task-boundary)
2. [1. Migrate a database to Azure Database for PostgreSQL](#1-migrate-a-database-to-azure-database-for-postgresql)
3. [2. Configure high availability, replication, and disaster recovery](#2-configure-high-availability-replication-and-disaster-recovery)
4. [3. Configure and optimize database performance](#3-configure-and-optimize-database-performance)
5. [4. Configure identity and access](#4-configure-identity-and-access)
6. [Worked task-chain rehearsal](#worked-task-chain-rehearsal)
7. [Short-memory revision](#short-memory-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry diagnostic: locate the task boundary

Name the resource, identity, data or request this credential changes. Explain its input, expected output and a failure. Review the issuer's background expectations in README; if these words are unfamiliar, revisit the relevant Azure foundations before simulating configuration. This task-based sequence follows the evaluated task order, not an invented certification prerequisite chain.

## 1. Migrate a database to Azure Database for PostgreSQL

**Learn and reason:** Assess source compatibility, migration mode, connectivity and cutover; define row/count and application validation.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-3021) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 2. Configure high availability, replication, and disaster recovery

**Learn and reason:** Separate HA, read replicas, backups and restore; state which failure each mechanism addresses.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-3021) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 3. Configure and optimize database performance

**Learn and reason:** Read query/connection/resource evidence before tuning; compare indexing and configuration effects on reads and writes.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-3021) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 4. Configure identity and access

**Learn and reason:** Separate Entra authentication, PostgreSQL roles and network authorization; test a denied least-privilege operation.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-3021) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## Worked task-chain rehearsal

The database migration passes row checks but the app cannot sign in. Verify cutover connection settings, network access and database roles; HA replicas do not correct application authentication.

Attempt this case before reading its reasoning. Draw the task chain and identify the earliest disproven assumption. Retry with the opposite failure: reachable but unauthorized, correct output but wrong source, or a healthy component with a failed integration. Your result should explain the changed condition, not repeat the original answer.

## Short-memory revision

Put these evaluated tasks on separate cards. On each card record the resource/input, intended change, prerequisite dependency, success evidence and one failure. Next session, redraw the chain from memory; a few days later inject the failure from a different card. Reread only the forgotten task and its assessed subtasks. After a week, explain the entire task chain to an imaginary reviewer without claiming that simulated evidence is a completed lab.

Before a separately authorized assessment, check current issuer status and instructions again. A retired task remains historical. An active listing does not establish personal access, readiness, successful launch or an earned credential. No fees or duration are inferred from missing UI fields.
