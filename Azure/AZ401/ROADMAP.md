# AZ-401 — credential-specific learning roadmap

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
    R02["1. Design the team's delivery and communication model"]
    R03["2. Protect source control and collaboration"]
    R04["3. Build and release reproducible artifacts"]
    R05["4. Enforce security and compliance in delivery"]
    R06["5. Instrument both service and delivery behavior"]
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
    click R02 "#1-design-the-teams-delivery-and-communication-model"
    click R03 "#2-protect-source-control-and-collaboration"
    click R04 "#3-build-and-release-reproducible-artifacts"
    click R05 "#4-enforce-security-and-compliance-in-delivery"
    click R06 "#5-instrument-both-service-and-delivery-behavior"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Design the team's delivery and communication model](#1-design-the-teams-delivery-and-communication-model)
3. [2. Protect source control and collaboration](#2-protect-source-control-and-collaboration)
4. [3. Build and release reproducible artifacts](#3-build-and-release-reproducible-artifacts)
5. [4. Enforce security and compliance in delivery](#4-enforce-security-and-compliance-in-delivery)
6. [5. Instrument both service and delivery behavior](#5-instrument-both-service-and-delivery-behavior)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Design the team's delivery and communication model

Define planning, traceability, metrics and team responsibilities before choosing automation. Separate agent proposals, approvals and authorized engineering changes; connect process evidence to outcomes.

**Practical check (offline):** An agent closes a work item without a validated artifact. Define the completion contract and human ownership. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Completion needs an accepted artifact, checks and traceability to the request. The agent can propose a work-item transition but cannot replace its evidence.

## 2. Protect source control and collaboration

Design repository structure, branching, pull requests and code review. Explain agent-assisted development with provenance, permissions and tests, not unreviewed autonomous merges.

**Practical check (offline):** Generated code passes a unit test but changes an interface. Require consumer and review evidence before promotion. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A passing isolated test says little about consumer compatibility. Review interfaces and run related consumers before promoting an agent-generated change.

## 3. Build and release reproducible artifacts

Map CI/CD stages, dependencies, build agents, artifacts and environment promotion. Compare deployment strategies, IaC, testing, AI assistance and release rollback; retain least privilege for pipeline identities.

**Practical check (offline):** A retry rebuilds a different artifact. Explain immutable promotion and the evidence that identifies the exact deployed version. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Promote the exact tested artifact digest between environments. Rebuilding during a retry can silently deploy unqualified bytes even from the same branch.

## 4. Enforce security and compliance in delivery

Design secret handling, dependency/code checks, policies and gated environments. Bound agent access to repositories and execution environments; treat generated instructions as untrusted inputs.

**Practical check (offline):** A dependency report is clean but credentials leak through logs. Explain why distinct checks and log controls are necessary. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Dependency, code, secret and runtime-policy checks detect different failure modes. Protect logs and credentials even when the dependency scan passes.

## 5. Instrument both service and delivery behavior

Define application telemetry, delivery metrics, alerting and feedback. Evaluate agent-assisted diagnosis against observable incident evidence and safe runbooks; preserve rollback or human escalation.

**Practical check (offline):** An automated recommendation reduces alert noise by hiding real failures. Specify a validation metric that catches the regression. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Noise reduction must preserve detection of real failures. Evaluate missed incidents and service outcomes, not only the falling alert count.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
