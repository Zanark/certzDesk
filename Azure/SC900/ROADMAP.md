# SC-900 — credential-specific learning roadmap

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
    R02["1. Security is a shared responsibility"]
    R03["2. Identity is not permission"]
    R04["3. Choose the appropriate protection surface"]
    R05["4. Protect data without confusing compliance controls"]
    R06["5. Explain one complete security decision"]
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
    click R02 "#1-security-is-a-shared-responsibility"
    click R03 "#2-identity-is-not-permission"
    click R04 "#3-choose-the-appropriate-protection-surface"
    click R05 "#4-protect-data-without-confusing-compliance-controls"
    click R06 "#5-explain-one-complete-security-decision"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Security is a shared responsibility](#1-security-is-a-shared-responsibility)
3. [2. Identity is not permission](#2-identity-is-not-permission)
4. [3. Choose the appropriate protection surface](#3-choose-the-appropriate-protection-surface)
5. [4. Protect data without confusing compliance controls](#4-protect-data-without-confusing-compliance-controls)
6. [5. Explain one complete security decision](#5-explain-one-complete-security-decision)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Security is a shared responsibility

Separate confidentiality, integrity and availability; connect Zero Trust, defense in depth and shared responsibility to a stolen-password scenario. Decide what Microsoft operates and what the customer must configure.

**Practical check (offline):** A managed database replaces a VM. Which security responsibilities move, and which remain? Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Managed database hosting transfers host maintenance, not the customer's data classification, identities or access configuration. The decisive evidence is the service responsibility model plus the customer's actual settings.

## 2. Identity is not permission

Distinguish authentication, authorization and identity providers. Trace a user from Microsoft Entra sign-in through MFA and Conditional Access to resource authorization; explain why successful MFA does not grant a storage role.

**Practical check (offline):** An authenticated contractor lacks access. Identify whether the missing control is identity, policy or authorization. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** MFA establishes stronger authentication; a resource permission still determines the operation allowed. A token can be valid while a storage request is correctly denied.

## 3. Choose the appropriate protection surface

Compare Defender for Cloud posture and workload protection, Defender XDR incident correlation and Microsoft Sentinel SIEM/SOAR. Place each on a drawing of cloud assets, endpoints and security logs.

**Practical check (offline):** A posture recommendation and an active endpoint incident arrive together. Explain their different investigation owners. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A posture finding describes configuration risk; an incident describes observed suspicious activity. Correlate them when evidence supports it, but do not mark the incident resolved merely because a recommendation is closed.

## 4. Protect data without confusing compliance controls

Separate Purview information protection, data loss prevention, retention and audit. Classify a document, identify its sharing risk and explain which control prevents leakage versus preserves evidence.

**Practical check (offline):** The document must be retained but must not be sent externally. Explain why one policy does not replace the other. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Retention preserves records; DLP governs prohibited disclosure. A retained document can still be overshared if access and leakage controls are missing.

## 5. Explain one complete security decision

Prepare a one-page design for a school sharing sensitive records: identity checks, least privilege, endpoint protection, monitoring and data controls. Match every official objective group in SOURCES to an explanation.

**Practical check (offline):** A partner needs temporary access. Revise the plan without disabling existing protections. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Temporary partner access needs an identity, scoped entitlement and expiry/review. A tenant-wide exception removes controls for unrelated users and is not a justified shortcut.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
