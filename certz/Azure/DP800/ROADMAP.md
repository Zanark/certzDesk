# DP-800 — credential-specific learning roadmap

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
    R02["1. Design a relational model and query contract"]
    R03["2. Develop programmable database interfaces"]
    R04["3. Secure and optimize the database solution"]
    R05["4. Deploy reproducibly with a recovery path"]
    R06["5. Add AI to the data boundary deliberately"]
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
    click R02 "#1-design-a-relational-model-and-query-contract"
    click R03 "#2-develop-programmable-database-interfaces"
    click R04 "#3-secure-and-optimize-the-database-solution"
    click R05 "#4-deploy-reproducibly-with-a-recovery-path"
    click R06 "#5-add-ai-to-the-data-boundary-deliberately"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Design a relational model and query contract](#1-design-a-relational-model-and-query-contract)
3. [2. Develop programmable database interfaces](#2-develop-programmable-database-interfaces)
4. [3. Secure and optimize the database solution](#3-secure-and-optimize-the-database-solution)
5. [4. Deploy reproducibly with a recovery path](#4-deploy-reproducibly-with-a-recovery-path)
6. [5. Add AI to the data boundary deliberately](#5-add-ai-to-the-data-boundary-deliberately)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

## 1. Design a relational model and query contract

Start with keys, constraints, normalization and transactions. Model orders and line items, then write a query's inputs, expected rows and consistency requirements before considering AI features.

**Practical check (offline):** A duplicate payment arrives during a retry. Explain the database constraint and transaction boundary that prevent duplicate effects. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A unique business key prevents duplicate payment records; the transaction groups related writes. Retry logic must reuse the same business identity rather than generate a new payment each time.

## 2. Develop programmable database interfaces

Compare views, stored procedures, functions and application-side logic. Review T-SQL joins, windowing and error handling; design an interface that limits callers to intended operations.

**Practical check (offline):** A bulk update partially fails. Explain rollback, retry and idempotency instead of silently rerunning the whole batch. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Define whether the batch is atomic or resumable. Preserve a transaction or per-item completion record so a retry can distinguish completed effects from pending work.

## 3. Secure and optimize the database solution

Separate identity, object permissions and data protection. Read query plans and index trade-offs; compare SQL security controls and explain the performance cost of an unsuitable index or query shape.

**Practical check (offline):** A fast administrative query times out for the application. Check permissions, parameters, plans and workload separately. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Administrative and application execution can differ in permissions, parameters and query plans. Compare their evidence before assuming the database needs more capacity.

## 4. Deploy reproducibly with a recovery path

Describe database project/version control, schema changes and environment promotion. Prepare pre-deployment checks, compatibility handling and rollback or forward-fix decisions; include database API integration where listed in the blueprint.

**Practical check (offline):** A new non-null column breaks an older client. Design an expand-and-contract change rather than an abrupt destructive migration. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Introduce a compatible nullable/defaulted field, deploy clients that tolerate both schemas, migrate data, then enforce stricter constraints. Removing compatibility first breaks old clients.

## 5. Add AI to the data boundary deliberately

Explain embeddings, vector storage and similarity retrieval, then connect retrieved rows to grounded generation. Separate relational filtering, vector similarity and model output; account for permissions and external-service failures.

**Practical check (offline):** Two semantically similar rows belong to different tenants. Explain why vector similarity never overrides the tenant filter. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Apply the tenant authorization predicate in retrieval. A semantically close row remains inaccessible when the caller is not authorized; model relevance is not a permission check.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
