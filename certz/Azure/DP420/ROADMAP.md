# DP-420 — credential-specific learning roadmap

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
    R02["1. Model documents around access and partitioning"]
    R03["2. Develop consistent, resilient data operations"]
    R04["3. Secure and tune the data path"]
    R05["4. Deploy and integrate reproducibly"]
    R06["5. Add AI retrieval and analytics capabilities"]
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
    click R02 "#1-model-documents-around-access-and-partitioning"
    click R03 "#2-develop-consistent-resilient-data-operations"
    click R04 "#3-secure-and-tune-the-data-path"
    click R05 "#4-deploy-and-integrate-reproducibly"
    click R06 "#5-add-ai-retrieval-and-analytics-capabilities"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Model documents around access and partitioning](#1-model-documents-around-access-and-partitioning)
3. [2. Develop consistent, resilient data operations](#2-develop-consistent-resilient-data-operations)
4. [3. Secure and tune the data path](#3-secure-and-tune-the-data-path)
5. [4. Deploy and integrate reproducibly](#4-deploy-and-integrate-reproducibly)
6. [5. Add AI retrieval and analytics capabilities](#5-add-ai-retrieval-and-analytics-capabilities)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Model documents around access and partitioning

Choose document shape and partition key from reads, writes, cardinality and hot-key risks. Explain why a logical partition is not an arbitrary folder and why cross-partition queries change cost.

**Practical check (offline):** A single customer produces most traffic. Evaluate partition-key skew before simply increasing throughput. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A hot logical key concentrates traffic even when account capacity rises. Revisit the key and access pattern, preserving business query and transaction requirements.

## 2. Develop consistent, resilient data operations

Compare SDK operations, consistency, optimistic concurrency, transactional scope and change feed. Design idempotent writes and continuation handling using synthetic documents.

**Practical check (offline):** Two clients update the same document. Use version evidence and conflict handling instead of last-writer assumptions. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Use concurrency/version checks to detect lost-update risk. A rejected stale write should be handled explicitly instead of silently overwriting newer data.

## 3. Secure and tune the data path

Explain identities, authorization, networking, indexing and request units. Read query and throughput evidence; distinguish a hot partition, inefficient query and exhausted overall budget.

**Practical check (offline):** A throttled request retries successfully but latency is unacceptable. Diagnose cumulative retries and partition distribution. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Throttling and retries can hide poor latency behind eventual success. Inspect partition and request-unit evidence across the entire request.

## 4. Deploy and integrate reproducibly

Design account/database/container provisioning, schema evolution and integration with application events or analytics. Include connection and credential lifecycle, monitoring and recovery boundaries.

**Practical check (offline):** A change-feed consumer replays events. Explain exactly-once business effects through idempotency, not an unsupported delivery guarantee. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A change-feed consumer may process an item again. Use a stable event/business identity so repeated delivery does not duplicate its external effect.

## 5. Add AI retrieval and analytics capabilities

Compare vector storage/indexing, semantic retrieval and analytical integrations as listed in the current blueprint. Combine vector results with tenant filters and expected similarity behavior.

**Practical check (offline):** A nearest-neighbor result is relevant but unauthorized. Show the authorization filter that must still apply. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Similarity is a ranking criterion, not an access grant. Apply tenant and resource permissions before using retrieved documents in generation.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
