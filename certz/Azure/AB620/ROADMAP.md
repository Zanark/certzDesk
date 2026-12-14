# AB-620 — credential-specific learning roadmap

[Identity and status](README.md) · [Complete objective map](SOURCES.md) · [Shared revision](../REVISION_SYSTEM.md)

Evidence cutoff: **2026-12-13**. The fetched AB-620 guide is headed **December 18, 2026**, future-effective at this cutoff. This map teaches that announced version; do not assume it matches an assessment taken before that date. The following teaching sequence is authored, not an issuer-mandated prerequisite chain.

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
    R02["1. Translate a business process into an agent boundary"]
    R03["2. Configure conversations and knowledge"]
    R04["3. Integrate tools and business systems"]
    R05["4. Test, publish and govern the agent"]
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
    click R02 "#1-translate-a-business-process-into-an-agent-boundary"
    click R03 "#2-configure-conversations-and-knowledge"
    click R04 "#3-integrate-tools-and-business-systems"
    click R05 "#4-test-publish-and-govern-the-agent"
    click R06 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Translate a business process into an agent boundary](#1-translate-a-business-process-into-an-agent-boundary)
3. [2. Configure conversations and knowledge](#2-configure-conversations-and-knowledge)
4. [3. Integrate tools and business systems](#3-integrate-tools-and-business-systems)
5. [4. Test, publish and govern the agent](#4-test-publish-and-govern-the-agent)
6. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Translate a business process into an agent boundary

Define purpose, success criteria, user audience, knowledge sources and actions in Copilot Studio. Decide what should remain deterministic and when the agent must hand off.

**Practical check (offline):** A refund request exceeds a business limit. Keep authorization in the process rather than hoping the instructions enforce it. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** The backend checks business limits and authorization; the agent explains or escalates the request. Instructions alone cannot protect a consequential action.

## 2. Configure conversations and knowledge

Design agent instructions, topics, generative orchestration and grounding. Separate knowledge retrieval from executable actions and define fallback behavior for missing information.

**Practical check (offline):** Two policies conflict in the knowledge source. Describe a grounded response and escalation instead of inventing a policy. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Conflicting source policies require attribution and escalation. Inventing a compromise policy creates an unsupported business decision.

## 3. Integrate tools and business systems

Compare connectors, flows and extension points; define schemas, authentication, permissions and error handling. Trace an action from conversation to authorized backend effect.

**Practical check (offline):** A flow times out after submitting an order. Design a status check and idempotent retry. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A timeout leaves submission state uncertain. Query status with the same business key before retrying; otherwise the flow may duplicate an order.

## 4. Test, publish and govern the agent

Build test conversations for normal requests, ambiguity, harmful inputs and failed tools. Compare environments, solutions, publishing channels and analytics; design versioned rollout and rollback.

**Practical check (offline):** An updated topic fixes one case but breaks a published channel. Add channel and regression checks. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Published channels and environments can differ from the authoring test surface. Include them in regression validation before releasing an updated topic.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
