# SC-300 — credential-specific learning roadmap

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
    R02["1. Manage the identity lifecycle"]
    R03["2. Control authentication and access"]
    R04["3. Give workloads identities, not shared passwords"]
    R05["4. Govern privilege and entitlement"]
    R06["5. Audit and troubleshoot access decisions"]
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
    click R02 "#1-manage-the-identity-lifecycle"
    click R03 "#2-control-authentication-and-access"
    click R04 "#3-give-workloads-identities-not-shared-passwords"
    click R05 "#4-govern-privilege-and-entitlement"
    click R06 "#5-audit-and-troubleshoot-access-decisions"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Manage the identity lifecycle](#1-manage-the-identity-lifecycle)
3. [2. Control authentication and access](#2-control-authentication-and-access)
4. [3. Give workloads identities, not shared passwords](#3-give-workloads-identities-not-shared-passwords)
5. [4. Govern privilege and entitlement](#4-govern-privilege-and-entitlement)
6. [5. Audit and troubleshoot access decisions](#5-audit-and-troubleshoot-access-decisions)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Manage the identity lifecycle

Explain tenants, users, groups, external identities and hybrid synchronization. Design joiner/mover/leaver handling and distinguish synchronization source authority from cloud-side configuration.

**Practical check (offline):** A synchronized account is deleted in the wrong directory. Predict the next synchronization and recovery implications. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** The authoritative synchronization source can recreate or remove cloud state on the next cycle. Restore or change the source intentionally and check synchronization outcomes.

## 2. Control authentication and access

Compare passwordless methods, MFA, Conditional Access and identity risk responses. Draft a policy with exclusions, staged evaluation and a recovery path for administrators.

**Practical check (offline):** A new policy locks out the emergency administrator. Explain prevention, validation and recovery rather than broadly disabling MFA. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Stage Conditional Access with a protected recovery path and reviewed exclusions. Verify expected deny and emergency access before enforcing a broad policy.

## 3. Give workloads identities, not shared passwords

Separate applications, service principals, managed identities and workload federation. Trace token audience, permissions and consent; choose credentials and lifecycle appropriate to the environment.

**Practical check (offline):** A workload has a valid token for the wrong resource. Explain why adding permissions does not correct the audience. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A token audience names its intended resource. Acquire the appropriate token; additional permissions on an unrelated audience do not correct it.

## 4. Govern privilege and entitlement

Use access reviews, entitlement management, lifecycle workflows and privileged identity management to make access time-bound and auditable. Distinguish an eligible role from an active assignment.

**Practical check (offline):** A contractor's project ends but group membership remains. Design expiration and review with an accountable owner. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Entitlement expiry, access review and lifecycle processing address stale access with an owner. Merely disabling one account may leave other grants unreviewed.

## 5. Audit and troubleshoot access decisions

Read synthetic sign-in, audit and provisioning records. Build a troubleshooting sequence covering identity state, authentication, policy, token and resource authorization, then reconcile every blueprint group.

**Practical check (offline):** Provisioning succeeds but the SaaS app denies access. Identify application assignment and downstream authorization checks. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Provisioning proves account synchronization, not application entitlement. Check assignment, token claims and the application's local authorization.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
