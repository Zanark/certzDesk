# AZ-802 — credential-specific learning roadmap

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
    R02["1. Establish the directory and name-resolution foundation"]
    R03["2. Manage Windows Server across hybrid boundaries"]
    R04["3. Operate virtualization without losing the workload"]
    R05["4. Connect and secure hybrid networks"]
    R06["5. Preserve storage and file-service integrity"]
    R07["6. Harden and troubleshoot the server estate"]
    R08["Short-memory revision and final gap review"]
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
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#entry-bridge-re-establish-the-prerequisite-concepts"
    click R02 "#1-establish-the-directory-and-name-resolution-foundation"
    click R03 "#2-manage-windows-server-across-hybrid-boundaries"
    click R04 "#3-operate-virtualization-without-losing-the-workload"
    click R05 "#4-connect-and-secure-hybrid-networks"
    click R06 "#5-preserve-storage-and-file-service-integrity"
    click R07 "#6-harden-and-troubleshoot-the-server-estate"
    click R08 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Establish the directory and name-resolution foundation](#1-establish-the-directory-and-name-resolution-foundation)
3. [2. Manage Windows Server across hybrid boundaries](#2-manage-windows-server-across-hybrid-boundaries)
4. [3. Operate virtualization without losing the workload](#3-operate-virtualization-without-losing-the-workload)
5. [4. Connect and secure hybrid networks](#4-connect-and-secure-hybrid-networks)
6. [5. Preserve storage and file-service integrity](#5-preserve-storage-and-file-service-integrity)
7. [6. Harden and troubleshoot the server estate](#6-harden-and-troubleshoot-the-server-estate)
8. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Establish the directory and name-resolution foundation

Trace AD DS domains, forests, replication, domain-controller placement, DNS and Group Policy. Explain the difference between an Entra identity and a domain-joined server's AD DS dependency.

**Practical check (offline):** A branch domain controller is unavailable. Predict authentication and DNS effects before proposing replication changes. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Cached credentials, replication topology and DNS availability determine branch behavior. A domain-controller outage cannot be understood from server power state alone.

## 2. Manage Windows Server across hybrid boundaries

Compare local administration, Windows Admin Center, Azure Arc and policy-driven management. Build a patching and inventory plan that preserves connectivity, privileges and change evidence.

**Practical check (offline):** An Arc-connected server is offline. Explain what management visibility is lost versus whether its workloads stop. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** An offline Arc connection removes remote management visibility; it does not necessarily stop the on-premises workload. Confirm local service health independently.

## 3. Operate virtualization without losing the workload

Explain Hyper-V hosts, VM configuration, virtual networking and migration requirements. Match CPU, memory, storage and checkpoint behavior to a workload; separate a checkpoint from a tested backup.

**Practical check (offline):** A VM migration succeeds but its application fails. Trace network identity, storage and guest-service checks. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A moved VM can boot with the wrong network path or unavailable storage dependency. Test a representative guest application operation, not just the Hyper-V state.

## 4. Connect and secure hybrid networks

Design addressing, DNS, routing, remote access and network services. Diagnose a domain join across a routed boundary by following resolution, reachability and authentication in order.

**Practical check (offline):** DNS resolves to an unreachable address. Explain why changing credentials cannot repair routing. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** An unreachable resolved address indicates a routing or endpoint problem. Credential resets cannot create a missing packet path.

## 5. Preserve storage and file-service integrity

Compare volumes, storage pools, file permissions, SMB shares and hybrid synchronization. Explain share versus NTFS permission evaluation and storage resiliency or replication boundaries.

**Practical check (offline):** A user can list a share but cannot open a file. Calculate effective access instead of granting administrator rights. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Effective access considers both share and file-system permissions. Permission to list the directory does not imply permission to read every file.

## 6. Harden and troubleshoot the server estate

Connect security baselines, privileged administration, backup/recovery and Windows event/performance evidence. Diagnose one directory, VM, network and file-service failure before final objective-map review.

**Practical check (offline):** A slow application coincides with high disk latency. Explain which counters and logs distinguish storage from memory or network pressure. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Disk latency, queue and workload timing are evidence for storage pressure. Compare memory, CPU and network signals before selecting a remediation; one high counter alone is not the cause.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
