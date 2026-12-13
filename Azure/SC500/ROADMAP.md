# SC-500 — credential-specific learning roadmap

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
    R02["1. Map identities, privileges and governance"]
    R03["2. Secure storage, databases and network paths"]
    R04["3. Harden compute and application hosting"]
    R05["4. Protect AI platforms and data flows"]
    R06["5. Measure and improve security posture"]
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
    click R02 "#1-map-identities-privileges-and-governance"
    click R03 "#2-secure-storage-databases-and-network-paths"
    click R04 "#3-harden-compute-and-application-hosting"
    click R05 "#4-protect-ai-platforms-and-data-flows"
    click R06 "#5-measure-and-improve-security-posture"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Map identities, privileges and governance](#1-map-identities-privileges-and-governance)
3. [2. Secure storage, databases and network paths](#2-secure-storage-databases-and-network-paths)
4. [3. Harden compute and application hosting](#3-harden-compute-and-application-hosting)
5. [4. Protect AI platforms and data flows](#4-protect-ai-platforms-and-data-flows)
6. [5. Measure and improve security posture](#5-measure-and-improve-security-posture)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Map identities, privileges and governance

Draw human and workload access to cloud resources, Key Vault and AI services. Explain RBAC, managed identity, policy and privileged access with separate control-plane and data-plane permissions.

**Practical check (offline):** A developer can deploy a service but cannot read its secrets. Explain why these authorities should remain separate. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Deployment authority and secret-reading authority are separate permissions. Preserve the boundary unless a specific workload identity requires the data-plane operation.

## 2. Secure storage, databases and network paths

Connect encryption, key ownership, network isolation, private endpoints, firewalls and database controls. Trace both access authorization and packet flow for a sensitive AI data source.

**Practical check (offline):** Private DNS points to a public endpoint. Explain the exposure and why encryption alone does not repair network isolation. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Verify DNS resolution and actual routing to the private endpoint alongside authorization. TLS encrypts traffic but does not establish the intended network boundary.

## 3. Harden compute and application hosting

Compare VM, container and application-service security: image provenance, secrets, runtime privileges, patching and workload protection. Design a least-privilege deployment and a diagnostic rollback.

**Practical check (offline):** A container image is patched but its runtime identity is overprivileged. Identify the unresolved risk. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** An updated image does not narrow runtime permissions. Review the identity, token scope, host privileges and accessible resources independently.

## 4. Protect AI platforms and data flows

Place AI guardrails, model access, retrieval authorization and sensitive-data protection inside the cloud design. Separate prompt filtering from access enforcement and use synthetic malicious-input cases.

**Practical check (offline):** A harmless-looking prompt asks for another tenant's documents. Enforce data authorization rather than relying on content filtering. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Retrieval must filter by the caller's authorization even when content is harmless. Content guardrails address different risks and cannot enforce tenant ownership.

## 5. Measure and improve security posture

Use Defender for Cloud recommendations, regulatory controls, alerts and monitoring to prioritize remediation. Distinguish compliant configuration from incident-free operation and document verification evidence.

**Practical check (offline):** A compliance score improves but an exposed endpoint remains. Explain the separate evidence and action needed. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A compliance score summarizes assessed controls; it is not proof that every exposure is removed. Verify the specific endpoint and its access path.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
