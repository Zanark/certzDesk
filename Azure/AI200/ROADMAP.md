# AI-200 — credential-specific learning roadmap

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
    R02["1. Prepare the Python and cloud application boundary"]
    R03["2. Develop and release containerized solutions"]
    R04["3. Use Azure data services for AI workloads"]
    R05["4. Connect events, APIs and service dependencies"]
    R06["5. Secure, observe and troubleshoot the backend"]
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
    click R02 "#1-prepare-the-python-and-cloud-application-boundary"
    click R03 "#2-develop-and-release-containerized-solutions"
    click R04 "#3-use-azure-data-services-for-ai-workloads"
    click R05 "#4-connect-events-apis-and-service-dependencies"
    click R06 "#5-secure-observe-and-troubleshoot-the-backend"
    click R07 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Prepare the Python and cloud application boundary](#1-prepare-the-python-and-cloud-application-boundary)
3. [2. Develop and release containerized solutions](#2-develop-and-release-containerized-solutions)
4. [3. Use Azure data services for AI workloads](#3-use-azure-data-services-for-ai-workloads)
5. [4. Connect events, APIs and service dependencies](#4-connect-events-apis-and-service-dependencies)
6. [5. Secure, observe and troubleshoot the backend](#5-secure-observe-and-troubleshoot-the-backend)
7. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

**Programming recovery:** if those concepts are unfamiliar, first read the
reusable [B0 vocabulary lesson](../AZ204/ROADMAP.md#b0-rebuild-the-basics), then
[B1: programming, HTTP, Git and tests](../AZ204/ROADMAP.md#b1-programming-http-git-and-tests).
These beginner lessons remain in the historical archive; they do not make
AZ204 the current credential route. B1 links the official
[Python fundamentals path](https://learn.microsoft.com/en-us/training/paths/get-started-with-python-fundamentals/).
For functions, data collections and failure handling, continue with the
existing [Python/request lesson](../AI102/ROADMAP.md#stage-1---computing-python-and-requests),
including its linked
[Python programs path](https://learn.microsoft.com/en-us/training/paths/get-started-with-python-programs/).

A **function** is a reusable set of instructions; **state** is information
retained between steps. **HTTP** carries a request and response; **JSON** is
a structured data representation; an **SDK** is a language library wrapping
service operations. **Asynchronous** work can remain pending while a caller
waits or does something else. Before competency 1, trace the beginner example
on paper, distinguish input from retained state, and explain its invalid-input
and failed-request outcomes without notes. If you cannot, return to the linked
lesson; the programming bridge remains incomplete, not passed by reading links.

## 1. Prepare the Python and cloud application boundary

Explain SDK clients, HTTP requests, asynchronous work, configuration and container lifecycle. Sketch an AI backend with an API, data store, worker and model service, keeping model inference separate from orchestration.

**Practical check (offline):** A request exceeds the client timeout while work continues. Define cancellation and asynchronous status behavior. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A client timeout does not necessarily cancel backend work. Use a stable operation identity and explicit pending/completed/cancelled state to avoid duplicate requests.

## 2. Develop and release containerized solutions

Compare container images, registry access, Azure hosting configuration, revisions and scale. Design an immutable image release with health checks, identity, secrets and rollback.

**Practical check (offline):** A new revision starts but fails readiness. Explain why traffic should remain on the healthy revision. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Readiness protects traffic from an unhealthy candidate revision. Confirm the healthy revision and rollback path rather than forcing all traffic onto the newest image.

## 3. Use Azure data services for AI workloads

Separate transactional state, object storage and vector similarity. Design documents, partitioning, embeddings, retrieval and lifecycle boundaries around the current data-domain objectives.

**Practical check (offline):** A model changes embedding dimensions. Plan a compatible re-index strategy rather than mixing incompatible vectors. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Embedding dimensions and model version define index compatibility. Rebuild or version the index and switch readers only after compatible data is available.

## 4. Connect events, APIs and service dependencies

Compare messaging, events, SDK calls and managed service integration. Specify retries, duplicate handling, ordering assumptions and failed-message observation for an asynchronous AI request.

**Practical check (offline):** An event is delivered twice after a transient failure. Design idempotent business effects. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Repeated event delivery must not repeat a business effect. Use idempotent processing with an operation key and observable completion state.

## 5. Secure, observe and troubleshoot the backend

Trace managed identity, resource authorization, secret access and monitoring through one request. Identify correlation IDs, latency, error and throttling observations; design recovery from unavailable dependencies.

**Practical check (offline):** The model is healthy but the API fails. Follow container, identity, data and messaging evidence rather than changing the prompt. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A healthy model endpoint does not prove the API's container, identity, data or message path. Correlate one failed request across these dependencies.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
