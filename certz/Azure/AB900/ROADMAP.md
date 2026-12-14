# AB-900 — credential-specific learning roadmap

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
    R02["1. Understand Microsoft 365 tenant objects"]
    R03["2. Govern data before enabling Copilot"]
    R04["3. Administer Copilot and agents safely"]
    R05["4. Explain the administrator's evidence"]
    R06["Short-memory revision and final gap review"]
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
    click R01 "#entry-bridge-re-establish-the-prerequisite-concepts"
    click R02 "#1-understand-microsoft-365-tenant-objects"
    click R03 "#2-govern-data-before-enabling-copilot"
    click R04 "#3-administer-copilot-and-agents-safely"
    click R05 "#4-explain-the-administrators-evidence"
    click R06 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Understand Microsoft 365 tenant objects](#1-understand-microsoft-365-tenant-objects)
3. [2. Govern data before enabling Copilot](#2-govern-data-before-enabling-copilot)
4. [3. Administer Copilot and agents safely](#3-administer-copilot-and-agents-safely)
5. [4. Explain the administrator's evidence](#4-explain-the-administrators-evidence)
6. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Understand Microsoft 365 tenant objects

Identify users, groups, licenses, roles and the core collaboration services. Trace what a tenant administrator configures versus what a Copilot user does.

**Practical check (offline):** A user is licensed but a service is unavailable. Separate licensing, role and service-configuration causes. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Licensing, service enablement and authorization are separate requirements. Compare the user with a working scoped account and identify which requirement differs.

## 2. Govern data before enabling Copilot

Explain labels, permissions, data protection, compliance and governance in the Microsoft 365 environment. Compare source access with AI output handling; overshared source data remains a risk.

**Practical check (offline):** Copilot summarizes an overshared document. Correct source permissions rather than assuming the assistant creates an independent security boundary. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Copilot can surface information already accessible to its user. Repair source sharing and data governance; do not assume an AI assistant hides overexposed documents.

## 3. Administer Copilot and agents safely

Describe deployment, access, policy and basic management tasks for Copilot and agents. Distinguish tenant-wide controls from app- or agent-specific configuration and verify intended user access.

**Practical check (offline):** A team needs one agent, not tenant-wide availability. Explain scoped rollout and validation. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Use a reviewed audience and agent-specific deployment controls. Tenant-wide availability changes the exposure and is not needed for a limited team pilot.

## 4. Explain the administrator's evidence

Prepare a synthetic change record: affected users, license/policy requirements, protected data, expected behavior and reversal. Use all three blueprint domains to explain the change to a nontechnical owner.

**Practical check (offline):** The pilot works for one account but fails for a guest. Identify the access and governance differences. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Guests differ in identity, permissions and policy behavior. A successful internal account does not validate the external-user experience.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
