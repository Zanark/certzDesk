# AI-103 — credential-specific learning roadmap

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
    R02["1. Plan a bounded Foundry AI solution"]
    R03["2. Develop grounded generation and agent actions"]
    R04["3. Implement vision with appropriate evidence"]
    R05["4. Implement text analysis and language workflows"]
    R06["5. Extract information into a validated schema"]
    R07["6. Evaluate and operate the complete AI application"]
    R08["Short-memory revision and final gap review"]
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
    R07 --> R08
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#entry-bridge-re-establish-the-prerequisite-concepts"
    click R02 "#1-plan-a-bounded-foundry-ai-solution"
    click R03 "#2-develop-grounded-generation-and-agent-actions"
    click R04 "#3-implement-vision-with-appropriate-evidence"
    click R05 "#4-implement-text-analysis-and-language-workflows"
    click R06 "#5-extract-information-into-a-validated-schema"
    click R07 "#6-evaluate-and-operate-the-complete-ai-application"
    click R08 "#short-memory-revision-and-final-gap-review"
```

**Text route and direct section links:**

1. [Entry bridge: re-establish the prerequisite concepts](#entry-bridge-re-establish-the-prerequisite-concepts)
2. [1. Plan a bounded Foundry AI solution](#1-plan-a-bounded-foundry-ai-solution)
3. [2. Develop grounded generation and agent actions](#2-develop-grounded-generation-and-agent-actions)
4. [3. Implement vision with appropriate evidence](#3-implement-vision-with-appropriate-evidence)
5. [4. Implement text analysis and language workflows](#4-implement-text-analysis-and-language-workflows)
6. [5. Extract information into a validated schema](#5-extract-information-into-a-validated-schema)
7. [6. Evaluate and operate the complete AI application](#6-evaluate-and-operate-the-complete-ai-application)
8. [Short-memory revision and final gap review](#short-memory-revision-and-final-gap-review)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Entry bridge: re-establish the prerequisite concepts

Before the main sequence, explain an identity, permission, request, failure and recovery in the first competency's system. Use [AZ-900](../AZ900/ROADMAP.md) for unfamiliar cloud words; data routes can revisit [DP-900](../DP900/ROADMAP.md), and programming/agent routes should rehearse request/response and state with synthetic examples. These are refreshers, not required exam purchases. Do not proceed by memorizing service names while the underlying request path is unclear.

**Programming recovery:** use the existing
[Stage 1 computing/Python lesson](../AI102/ROADMAP.md#stage-1---computing-python-and-requests),
then trace its [Python example on paper](../AI102/ROADMAP.md#python-example---trace-on-paper)
and read the [HTTP/JSON exchange](../AI102/ROADMAP.md#http-and-json---read-an-exchange-before-drawing-one).
Those reusable beginner lessons are retained in the historical archive;
AI103 remains the distinct current credential route. Stage 1 links the
official [Python fundamentals](https://learn.microsoft.com/en-us/training/paths/get-started-with-python-fundamentals/)
and [Python programs](https://learn.microsoft.com/en-us/training/paths/get-started-with-python-programs/)
paths for concepts you cannot yet explain.

A **function** groups reusable instructions; **state** is retained information,
such as a conversation's earlier turns. An **API** defines a program-to-program
contract; **HTTP** carries messages, **JSON** represents structured data, and an
**SDK** helps construct service calls in Python. Before competency 1, trace the
example's inputs, validation, output and failure; then explain the request,
response and retained state without notes. If you cannot, revisit the linked
lesson and keep the programming bridge incomplete. Reading a lesson does not
establish the Python application experience expected by the credential.

## 1. Plan a bounded Foundry AI solution

Choose resources, model deployment, SDK access, responsible-use controls and evaluation criteria from application requirements. Separate data access, model access and application identity.

**Practical check (offline):** A model is available but the application cannot call it. Diagnose deployment, endpoint, token and permission boundaries. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Catalog availability, deployment existence, endpoint selection and token authorization are separate checks. Confirm the actual application request path.

## 2. Develop grounded generation and agent actions

Design prompts, retrieval, chat history, tool contracts and agent orchestration. Compare grounded text generation with executable actions and define explicit stopping, escalation and authorization rules.

**Practical check (offline):** An agent proposes a database change without permission. Enforce the tool boundary even if its explanation is convincing. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** The tool implementation validates caller authority before effects. An eloquent agent explanation does not authorize a database mutation.

## 3. Implement vision with appropriate evidence

Match image analysis and other current vision objectives to input and output contracts. Distinguish detected labels, recognized text and interpreted meaning; evaluate failures using synthetic cases and confidence limits.

**Practical check (offline):** Low-quality images change accuracy. Explain data-quality checks and fallback rather than claiming certainty. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Input quality changes the reliability of the analysis. Define confidence/review thresholds and retain the original input for validation.

## 4. Implement text analysis and language workflows

Compare language detection, sentiment, entity extraction and other guide-listed text capabilities. Define an application pipeline that preserves source text, confidence and error handling.

**Practical check (offline):** A mixed-language document produces ambiguous entities. Preserve uncertainty and test language handling. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Language detection and entity extraction may be uncertain on mixed text. Preserve source spans and confidence instead of merging ambiguous identities.

## 5. Extract information into a validated schema

Design document/content extraction with structured fields, validation and human review for uncertain values. Connect extraction to downstream use without treating generated text as authoritative records.

**Practical check (offline):** A total and line-item sum disagree. Flag validation failure instead of automatically accepting the model output. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** A schema-valid extraction can still be semantically inconsistent. Apply arithmetic and business validation and require review for discrepancies.

## 6. Evaluate and operate the complete AI application

Create a test set spanning retrieval, agent tools, vision, text and extraction. Measure task success, grounding, safety, latency and dependency failures; plan monitored release and rollback.

**Practical check (offline):** A prompt update improves chat but breaks extraction schema. Add cross-capability regression checks. Produce a diagram, decision table, synthetic trace or configuration review showing your reasoning. State the observation that would confirm success and one that would disprove it. Do not substitute a screenshot of a resource's existence for functional evidence.

**Learning gate:** explain the decision without notes, resolve the changed case, and revisit every relevant child objective in [the issuer map](SOURCES.md#official-objective-map). If a term is unfamiliar, stop and read its linked official resource before continuing.

**Worked reasoning after attempting the check:** Evaluate the complete application contract after a prompt change. Improvements in conversation fluency do not justify a broken structured extraction output.

## Short-memory revision and final gap review

Keep one small card per competency: **decision → mechanism → failure signal → safe recovery**. At the next session, redraw that competency's request/data/control path without notes. After a few days, repeat its changed-condition check and explain why the rejected alternative fails. If you cannot reconstruct it, reread only that competency and its objective group rather than restarting the whole course.

After a week, mix two competencies: a successful identity with a failed data path, or a healthy component with an unhealthy end-to-end task. Mark each official objective **explain / simulate / not yet practiced** in your own private notes. Resolve unmapped or weak bullets through the source guide. These retrieval intervals are a suggested memory aid, not a measured guarantee.

The finish line is a source-backed explanation and a reproducible reasoning artifact for each domain. It is not certification, booking readiness or independent practical proficiency. Recheck current/announced objective dates, prerequisites and issuer assessment status before making a separate exam decision.
