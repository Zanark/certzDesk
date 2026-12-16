# Claude Architect Professional: design the whole operating system

**Target:** CCAR-P, July 2026 public blueprint; USD 175 list examination,
restricted to Anthropic partners. These are original teaching exercises,
not official training, recalled examination material or executed production work.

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
    R01["0. Returning-reader reset"]
    R02["1. Discover the problem and compare architectures"]
    R03["2. Choose models, prompts and context policies"]
    R04["3. Integrate and ground knowledge"]
    R05["4. Design evaluation and controlled optimization"]
    R06["5. Govern risk and human decisions"]
    R07["6. Hand off and operate the design"]
    R08["7. Blueprint map and changed-condition retry"]
    R09["8. Revision and readiness"]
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
    R08 --> R09
    R09 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-returning-reader-reset"
    click R02 "#1-discover-the-problem-and-compare-architectures"
    click R03 "#2-choose-models-prompts-and-context-policies"
    click R04 "#3-integrate-and-ground-knowledge"
    click R05 "#4-design-evaluation-and-controlled-optimization"
    click R06 "#5-govern-risk-and-human-decisions"
    click R07 "#6-hand-off-and-operate-the-design"
    click R08 "#7-blueprint-map-and-changed-condition-retry"
    click R09 "#8-revision-and-readiness"
```

**Text route and direct section links:**

1. [0. Returning-reader reset](#0-returning-reader-reset)
2. [1. Discover the problem and compare architectures](#1-discover-the-problem-and-compare-architectures)
3. [2. Choose models, prompts and context policies](#2-choose-models-prompts-and-context-policies)
4. [3. Integrate and ground knowledge](#3-integrate-and-ground-knowledge)
5. [4. Design evaluation and controlled optimization](#4-design-evaluation-and-controlled-optimization)
6. [5. Govern risk and human decisions](#5-govern-risk-and-human-decisions)
7. [6. Hand off and operate the design](#6-hand-off-and-operate-the-design)
8. [7. Blueprint map and changed-condition retry](#7-blueprint-map-and-changed-condition-retry)
9. [8. Revision and readiness](#8-revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Returning-reader reset

An **architecture** explains components, boundaries and why they meet a need.
A **workflow** follows planned steps; an **agent** selects some next actions.
**RAG**, retrieval-augmented generation, supplies relevant source material to
a model before it answers. **Authentication** establishes an identity;
**authorization** decides its permissions. An **SLA** is a service commitment;
an **SLO** is a target used to manage a service. An **evaluation dataset**
contains representative cases with defined expected behavior. **Observability**
uses traces, logs and measurements to understand operation.

Reconstruct this chain before each session:

`business problem -> requirements -> bounded design -> evidence -> controlled operation`

Our fictional example suggests park-maintenance work from approved inspection
records. It may draft recommendations but cannot issue work orders. The exercise
uses invented data and can be completed without a model account.

## 1. Discover the problem and compare architectures

Identify users, current process, ownership, desired benefit and unacceptable
outcomes before choosing a model. Is the need faster triage, a redesigned
process, fewer mistakes or lower operating cost? Express it as a measurable
requirement. Separate a user wanting"instant" from an agreed response deadline.

Draw input, validation, approved record access, processing, draft output, review
and feedback. Compare three options: ordinary code for a fully specified rule,
an augmented model for summarizing a provided record, and a tool-using agent for
an investigation whose next step depends on findings. A more autonomous system
adds failure modes as well as capability.

Decompose complex work and introduce multiple agents only where independent
tasks justify them. Assign a coordinator, state ownership, evidence contracts
and error handling. Parallel workers do not automatically improve source
coverage or know one another's findings.

**Checkpoint:** produce a one-page design decision explaining the selected
pattern, a rejected alternative, expected business value, quality/latency/cost
constraints and how a person can stop or correct the workflow.

## 2. Choose models, prompts and context policies

Compare supported Claude models on representative tasks instead of memorizing
a permanent"best model" hierarchy. A small fast model can suit a constrained
classification; a complex synthesis may need more capability. Neither choice
removes the need for evidence and permission checks.

Design reusable trusted instructions, task-specific input and source boundaries.
Use clear constraints and representative examples. Request concise decision
justifications and checkable intermediate artifacts, not unverifiable private
reasoning. Tune prompts using observed errors rather than increasingly forceful
adjectives.

Budget the context window and output allowance. Keep exact record IDs, dates
and sources in stable structured state; summarize expendable conversational
detail. For repeated inputs, test reusable modular prompts, on-demand Skills
and cacheable stable prefixes. Log actual token/cache behavior before claiming
a cost improvement.

**Checkpoint:** compare two configurations on the same small labeled cases.
Record quality, response time, tokens and failure classes. A cheaper run that
misses a safety requirement is not the winning architecture.

## 3. Integrate and ground knowledge

Start with the capabilities the task needs. Remove unnecessary tools and
overlapping descriptions before expanding context or agent count. Place
authentication, per-user/tenant authorization and write approval outside the
model's discretion. A source text cannot grant itself access to another record.

For RAG, explain each stage separately: approved ingestion, chunking,
indexing, retrieval, optional reranking, context assembly and cited generation.
A chunk is a retrievable portion of a document. Choose boundaries that preserve
meaning and metadata; arbitrary splitting can separate an exception from its
rule. Match retrieval to the data and query: exact IDs, terminology and semantic
questions have different needs. Enforce access filtering before protected
content reaches the model.

Choose an API/CLI, MCP connection or agent-to-agent boundary based on the
integration contract, lifecycle and actual interoperability requirements.
MCP is not a synonym for all communication or authorization. Progressive
discovery loads the needed capabilities when relevant instead of placing
every tool and source in every prompt.

**Worked failure:** a fictional policy page is updated, but the index still
contains the old exception. Trace the document version through ingestion,
chunking, index and retrieved evidence before blaming the model.
Measure retrieval and generation separately: an eloquent answer cannot repair
the absence of the correct source.

**Checkpoint:** produce a data-flow diagram, two representative queries,
an access-denied case and a stale-source diagnostic. Explain accuracy/latency
tradeoffs and how traces correlate requests across components at scale.

## 4. Design evaluation and controlled optimization

Build a labeled set with ordinary, ambiguous, missing-data, outdated-source and
unauthorized-action cases. Define correctness, grounding, safety, latency and
cost measures before comparing prompts. Use deterministic checks where possible,
human judgment where necessary and model-based evaluation only with calibration.

For a fictional set of 40 requests, 36 correct answers give 90% aggregate accuracy.
If all 4 failures belong to an 8-case rare category, that category is only 50%
correct. The aggregate must not hide an unacceptable failure group.
The quantities are teaching examples, not measured system performance.

Test a candidate against a stable baseline. Use controlled A/B comparisons
when authorized, and account for traffic differences and stochastic outputs.
Distinguish prompt failure, retrieval failure, wrong model choice, tool errors
and validation defects. Change one relevant cause and rerun affected cases.
Monitor production signals after a release; a one-time offline pass does not
prove continued quality.

**Checkpoint:** define a release gate, a rollback trigger and a monitoring
dashboard. Include task outcomes, error classes and resource use, not only
request counts. Logs should support diagnosis without leaking private content.

## 5. Govern risk and human decisions

Threat-model untrusted input, broad tools, source poisoning and data leakage.
Combine data minimization, scoped permissions, sandboxing where appropriate,
deterministic policy checks, output validation and human approvals.
Do not treat a strongly worded prompt as an enforcement mechanism.

Determine which regulations and organizational policies actually apply.
Mentioning GDPR, HIPAA or FedRAMP is not proof of compliance, certification
or suitability for a deployment. Work with the responsible legal/security
owners on data handling, region, retention, access and audit requirements.

Define who reviews uncertain outputs, policy exceptions and consequential
actions. Consider fairness: an apparently accurate system may perform poorly
for one user group or document style. Explain limitations transparently and
provide a correction path.

**Checkpoint:** deny a fictional unauthorized work-order request in the tool
executor even if the model recommends it. Record the permitted escalation,
not a fabricated successful action.

## 6. Hand off and operate the design

Turn stakeholder discovery into an owned requirements register. Document
decisions, interfaces, assumptions, limits and implementation guidance.
Close feedback loops: the owner of a policy change must know which prompts,
indexes, tests and instructions depend on it.

Cover discovery, design, implementation handoff, monitoring and iteration.
Explain tradeoffs in the audience's language; a business owner needs risks and
outcomes, while an implementer also needs schemas and recovery details.
Set expectations about response targets, unavailable sources and human review.

Configure team tools and coding environments with versioned project rules,
scoped access and reproducible settings. Compare AI-assisted development
against actual tests and code review, not code volume. Support debugging with
traces, source/configuration versions and a concise incident handoff.

**Checkpoint:** give a new operator the design without the original chat.
They must be able to identify the current model/prompt/index versions, diagnose
a failure, disable unsafe capabilities and find the rollback procedure.

## 7. Blueprint map and changed-condition retry

| Official domain | Weight | Teaching and evidence |
|---|---:|---|
|Solution Design and Architecture|17%|Section 1: business translation, end-to-end patterns, decomposition/multi-agent orchestration and value/SLA tradeoffs|
|Claude Models, Prompting and Context Engineering|13%|Section 2: model selection, prompt/guardrail design, examples, context/token budgets, caching/modular prompts/Skills|
|Integration|19%|Section 3: tool bloat, authentication/authorization, accuracy/latency, observability, RAG/chunking/indexing/retrieval, protocol choice and progressive discovery|
|Evaluation, Testing and Optimization|16%|Section 4: metrics/datasets/mixed methods, A/B iteration, failure diagnosis, token/latency/cost optimization and monitoring|
|Governance, Safety and Risk Management|14%|Section 5: controls, failure modes, human validation, applicable compliance, fairness/transparency|
|Stakeholder Communication and Lifecycle Management|14%|Sections 1/6: structured discovery, decisions, feedback/SLAs, implementation guidance and lifecycle|
|Developer Productivity and Operational Enablement|7%|Section 6: team configuration, assisted workflows, debugging and operational support|

**Retry:** the business changes from next-day recommendations to interactive
triage, while some records remain slow to retrieve. Revisit the latency
requirement, interaction pattern, queue/fallback behavior and quality gates.
Do not claim the old batch design still meets the new requirement because its
accuracy was good yesterday. Preserve authorization and evidence quality during
the redesign.

**Original question:** should the assistant issue a work order when the
recommendation score is high but no authorized reviewer is available?

**Answer:** no. High confidence does not grant write authority. Keep the
recommendation pending and follow the approved escalation.

**Original question:** can a new embedding/index configuration be deployed
solely because its average response time is faster?

**Answer:** no. Check retrieval relevance, access filtering, cited-answer
quality and failure groups alongside latency. A faster wrong source is not
a successful optimization.

## 8. Revision and readiness

Suggested schedule: day 0 redraw the full chain; day 1 reconstruct requirements
and rejected alternatives; day 3 rebuild retrieval stages and the stale-source
diagnostic; day 7 reproduce the 40-case calculation and risk controls; day 14
hand the design to a new reader and repeat the interactive-triage redesign.

For every domain, produce a checkable artifact and explain a failure and retry.
Use the full official objectives as the final checklist, not this table alone.
Paper artifacts do not establish the production experience recommended by the
issuer. Recheck current eligibility, blueprint, fee and booking terms.
