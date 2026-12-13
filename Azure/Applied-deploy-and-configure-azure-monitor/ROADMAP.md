# Task roadmap — Microsoft Applied Skills: Deploy and configure Azure Monitor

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
    R02["1. Create and configure a Log Analytics workspace"]
    R03["2. Configure change analysis"]
    R04["3. Configure monitoring for applications"]
    R05["4. Configure monitoring for virtual machines (VMs)"]
    R06["5. Configure monitoring for virtual networks"]
    R07["6. Configure alerts and responses"]
    R08["Worked task-chain rehearsal"]
    R09["Short-memory revision"]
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
    R07 --> R08
    R08 --> R09
    R09 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#entry-diagnostic-locate-the-task-boundary"
    click R02 "#1-create-and-configure-a-log-analytics-workspace"
    click R03 "#2-configure-change-analysis"
    click R04 "#3-configure-monitoring-for-applications"
    click R05 "#4-configure-monitoring-for-virtual-machines-vms"
    click R06 "#5-configure-monitoring-for-virtual-networks"
    click R07 "#6-configure-alerts-and-responses"
    click R08 "#worked-task-chain-rehearsal"
    click R09 "#short-memory-revision"
```

**Text route and direct section links:**

1. [Entry diagnostic: locate the task boundary](#entry-diagnostic-locate-the-task-boundary)
2. [1. Create and configure a Log Analytics workspace](#1-create-and-configure-a-log-analytics-workspace)
3. [2. Configure change analysis](#2-configure-change-analysis)
4. [3. Configure monitoring for applications](#3-configure-monitoring-for-applications)
5. [4. Configure monitoring for virtual machines (VMs)](#4-configure-monitoring-for-virtual-machines-vms)
6. [5. Configure monitoring for virtual networks](#5-configure-monitoring-for-virtual-networks)
7. [6. Configure alerts and responses](#6-configure-alerts-and-responses)
8. [Worked task-chain rehearsal](#worked-task-chain-rehearsal)
9. [Short-memory revision](#short-memory-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry diagnostic: locate the task boundary

Name the resource, identity, data or request this credential changes. Explain its input, expected output and a failure. Review the issuer's background expectations in README; if these words are unfamiliar, revisit the relevant Azure foundations before simulating configuration. This task-based sequence follows the evaluated task order, not an invented certification prerequisite chain.

## 1. Create and configure a Log Analytics workspace

**Learn and reason:** Choose workspace data sources, retention and access; identify evidence of ingestion rather than only workspace existence.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-1004) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 2. Configure change analysis

**Learn and reason:** Correlate a configuration change with a failure timeline without assuming correlation proves causation.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate — unresolved source coverage:** the credential page lists
**Configure change analysis**, but the fetched
[assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-1004)
has five task groups and no containing change-analysis section. The
[recorded source difference](SOURCES.md#mapping-contract) preserves the
six-task page summary and five-group guide. Do not search the local map for
a nonexistent section or invent assessed subtasks. Keep this task's detailed
subtask verification **unresolved** until the issuer supplies or clarifies its
scope; do not mark full assessment coverage complete. The offline timeline
check above remains learning evidence, not verified lab or subtask completion.

## 3. Configure monitoring for applications

**Learn and reason:** Link application requests, dependencies, exceptions and correlation IDs; isolate a failing downstream call.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-1004) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 4. Configure monitoring for virtual machines (VMs)

**Learn and reason:** Distinguish guest telemetry from platform metrics and specify the data collection needed for each.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-1004) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 5. Configure monitoring for virtual networks

**Learn and reason:** Choose virtual-network monitoring signals and show the path whose connectivity is being tested.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-1004) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 6. Configure alerts and responses

**Learn and reason:** Write an alert condition, action group and response; prevent duplicate noisy actions and verify the specific triggering signal.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-1004) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## Worked task-chain rehearsal

A VM alert never fires. Confirm guest/platform signal source, ingestion, rule window and action group in that order. An existing workspace and rule do not prove collected telemetry or response delivery.

Attempt this case before reading its reasoning. Draw the task chain and identify the earliest disproven assumption. Retry with the opposite failure: reachable but unauthorized, correct output but wrong source, or a healthy component with a failed integration. Your result should explain the changed condition, not repeat the original answer.

## Short-memory revision

Put these evaluated tasks on separate cards. On each card record the resource/input, intended change, prerequisite dependency, success evidence and one failure. Next session, redraw the chain from memory; a few days later inject the failure from a different card. Reread only the forgotten task and its assessed subtasks. After a week, explain the entire task chain to an imaginary reviewer without claiming that simulated evidence is a completed lab.

Before a separately authorized assessment, check current issuer status and instructions again. A retired task remains historical. An active listing does not establish personal access, readiness, successful launch or an earned credential. No fees or duration are inferred from missing UI fields.
