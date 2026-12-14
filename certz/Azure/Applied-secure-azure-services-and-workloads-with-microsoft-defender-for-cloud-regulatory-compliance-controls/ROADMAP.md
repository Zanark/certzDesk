# Task roadmap — Microsoft Applied Skills: Secure Azure services and workloads with Microsoft Defender for Cloud regulatory compliance controls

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
    R02["1. Configure Microsoft Defender for Cloud"]
    R03["2. Implement just-in-time (JIT) virtual machine (VM) access"]
    R04["3. Implement a Log Analytics workspace"]
    R05["4. Mitigate network security risks"]
    R06["5. Mitigate data protection risks"]
    R07["6. Mitigate endpoint security risks"]
    R08["7. Mitigate posture and vulnerability management risks"]
    R09["Worked task-chain rehearsal"]
    R10["Short-memory revision"]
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
    R09 --> R10
    R10 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#entry-diagnostic-locate-the-task-boundary"
    click R02 "#1-configure-microsoft-defender-for-cloud"
    click R03 "#2-implement-just-in-time-jit-virtual-machine-vm-access"
    click R04 "#3-implement-a-log-analytics-workspace"
    click R05 "#4-mitigate-network-security-risks"
    click R06 "#5-mitigate-data-protection-risks"
    click R07 "#6-mitigate-endpoint-security-risks"
    click R08 "#7-mitigate-posture-and-vulnerability-management-risks"
    click R09 "#worked-task-chain-rehearsal"
    click R10 "#short-memory-revision"
```

**Text route and direct section links:**

1. [Entry diagnostic: locate the task boundary](#entry-diagnostic-locate-the-task-boundary)
2. [1. Configure Microsoft Defender for Cloud](#1-configure-microsoft-defender-for-cloud)
3. [2. Implement just-in-time (JIT) virtual machine (VM) access](#2-implement-just-in-time-jit-virtual-machine-vm-access)
4. [3. Implement a Log Analytics workspace](#3-implement-a-log-analytics-workspace)
5. [4. Mitigate network security risks](#4-mitigate-network-security-risks)
6. [5. Mitigate data protection risks](#5-mitigate-data-protection-risks)
7. [6. Mitigate endpoint security risks](#6-mitigate-endpoint-security-risks)
8. [7. Mitigate posture and vulnerability management risks](#7-mitigate-posture-and-vulnerability-management-risks)
9. [Worked task-chain rehearsal](#worked-task-chain-rehearsal)
10. [Short-memory revision](#short-memory-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry diagnostic: locate the task boundary

Name the resource, identity, data or request this credential changes. Explain its input, expected output and a failure. Review the issuer's background expectations in README; if these words are unfamiliar, revisit the relevant Azure foundations before simulating configuration. This task-based sequence follows the evaluated task order, not an invented certification prerequisite chain.

## 1. Configure Microsoft Defender for Cloud

**Learn and reason:** Explain Defender plan, scope and regulatory-compliance view; identify which resources are actually assessed.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-5002) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 2. Implement just-in-time (JIT) virtual machine (VM) access

**Learn and reason:** Design a time-bound JIT VM request with source/port limits and a validation of denied access outside the window.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-5002) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 3. Implement a Log Analytics workspace

**Learn and reason:** Identify workspace location, data sources and retention; demonstrate what missing ingestion looks like.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate — unresolved source coverage:** the credential page lists
**Implement a Log Analytics workspace**, but the fetched
[assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-5002)
has six task groups and no separate workspace group. The
[recorded source difference](SOURCES.md#mapping-contract) preserves the
seven-task page summary and six-group guide. Do not invent a containing section
or borrow another credential's subtasks as this assessment's requirements.
Keep this task's detailed subtask verification **unresolved** until the issuer
supplies or clarifies its scope; do not mark full assessment coverage complete.
The offline workspace check above remains learning evidence, not verified lab
or subtask completion.

## 4. Mitigate network security risks

**Learn and reason:** Trace a risky public path and choose a scoped network remediation with before/after reachability expectations.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-5002) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 5. Mitigate data protection risks

**Learn and reason:** Describe encryption, access and data protection findings; validate the relevant resource control rather than the overall score.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-5002) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 6. Mitigate endpoint security risks

**Learn and reason:** Distinguish endpoint agent/protection state from resolved malware or vulnerability findings.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-5002) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## 7. Mitigate posture and vulnerability management risks

**Learn and reason:** Prioritize a posture recommendation with affected assets, remediation owner and evidence that the specific risk is mitigated.

**Practical evidence (offline):** produce a small diagram, synthetic input/output table or reviewed configuration for this exact task. Then change one permission, dependency, input or configuration value and predict the resulting failure. Record both the success observation and deny/error observation; do not make changes to a live environment.

**Subtask gate:** use this task's containing section in [the official assessment guide](https://learn.microsoft.com/en-us/credentials/applied-skills/resources/study-guides/apl-5002) and [local objective map](SOURCES.md#official-objective-map) to review every listed subtask. Explain which checks demonstrate the task and which remain unpracticed.

## Worked task-chain rehearsal

A regulatory-compliance score improves after remediation. Validate the exact network, data or endpoint control and its affected resource; the aggregate score cannot prove all risks are gone.

Attempt this case before reading its reasoning. Draw the task chain and identify the earliest disproven assumption. Retry with the opposite failure: reachable but unauthorized, correct output but wrong source, or a healthy component with a failed integration. Your result should explain the changed condition, not repeat the original answer.

## Short-memory revision

Put these evaluated tasks on separate cards. On each card record the resource/input, intended change, prerequisite dependency, success evidence and one failure. Next session, redraw the chain from memory; a few days later inject the failure from a different card. Reread only the forgotten task and its assessed subtasks. After a week, explain the entire task chain to an imaginary reviewer without claiming that simulated evidence is a completed lab.

Before a separately authorized assessment, check current issuer status and instructions again. A retired task remains historical. An active listing does not establish personal access, readiness, successful launch or an earned credential. No fees or duration are inferred from missing UI fields.
