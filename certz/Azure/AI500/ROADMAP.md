# AI-500 — credential-specific learning roadmap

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
    R02["1. Prove that multiple agents are necessary"]
    R03["2. Develop orchestration and tool contracts"]
    R04["3. Ground and evaluate the whole system"]
    R05["4. Optimize under reliability constraints"]
    R06["5. Secure and deploy governed agent systems"]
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
    click R02 "#1-prove-that-multiple-agents-are-necessary"
    click R03 "#2-develop-orchestration-and-tool-contracts"
    click R04 "#3-ground-and-evaluate-the-whole-system"
    click R05 "#4-optimize-under-reliability-constraints"
    click R06 "#5-secure-and-deploy-governed-agent-systems"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Prove that multiple agents are necessary](#1-prove-that-multiple-agents-are-necessary)
3. [2. Develop orchestration and tool contracts](#2-develop-orchestration-and-tool-contracts)
4. [3. Ground and evaluate the whole system](#3-ground-and-evaluate-the-whole-system)
5. [4. Optimize under reliability constraints](#4-optimize-under-reliability-constraints)
6. [5. Secure and deploy governed agent systems](#5-secure-and-deploy-governed-agent-systems)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Prove that multiple agents are necessary

Compare a deterministic workflow, one agent and multi-agent orchestration. Define roles, task boundaries, shared state and termination; justify additional coordination against reliability and observability costs.

**Practical check (offline):** Two agents repeatedly delegate the same task. Add bounded stopping and ownership rather than increasing their token budgets. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Repeated delegation means the orchestration lacks ownership or termination. Add a maximum hand-off/run bound and an explicit unresolved result; extra tokens can merely prolong the loop.

## 2. Develop orchestration and tool contracts

Design Foundry-based agent collaboration, routing, hand-offs, memory and tool interfaces. Describe timeouts, partial failures and structured results; isolate tool authorization from model-generated arguments.

**Practical check (offline):** One agent reports success while a dependent tool failed. Explain the evidence contract that prevents false completion. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A tool result should carry structured state and evidence that downstream agents must inspect. Generated success prose cannot override a failed authorized operation.

## 3. Ground and evaluate the whole system

Separate retrieval quality, agent reasoning, tool correctness and end-to-end task success. Create synthetic test cases with expected traces, failure outcomes and human review criteria.

**Practical check (offline):** Every individual agent passes its tests but their hand-off loses a constraint. Add an integration evaluation. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A constraint lost at hand-off is an integration defect. Include it in the shared schema and evaluate the complete trajectory, not only isolated agent outputs.

## 4. Optimize under reliability constraints

Compare latency, model choice, caching, parallel execution and resource cost while preserving state and evaluation quality. Diagnose loops and bottlenecks from traces rather than output fluency.

**Practical check (offline):** A cheaper model reduces cost but increases tool retries. Evaluate total task-level behavior. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Compare total task cost, latency and success including retries. A cheaper per-call model can be worse when it requires many more calls or fails completion.

## 5. Secure and deploy governed agent systems

Map identity, least privilege, sensitive-data boundaries, content safety and supply-chain controls. Design versioned releases, staged rollout, monitoring and rollback with human approval for consequential actions.

**Practical check (offline):** A prompt requests a tool outside the user's authority. Explain where access is enforced even if the model agrees. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Backend identity and permissions decide tool authority. A model's agreement with a prompt cannot grant access to a resource the caller may not change.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
