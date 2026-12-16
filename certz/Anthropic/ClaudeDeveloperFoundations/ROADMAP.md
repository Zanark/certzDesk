# Claude Developer Foundations: build an application with boundaries

**Target:** CCDV-F, July 2026 blueprint. This original route teaches the public
objectives using a fictional ticket-routing application. It is not official
training, an executed deployment or a guarantee of passing. The partner exam
costs USD 125; local mock exercises do not require a paid API.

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
    R01["0. Rebuild the vocabulary each time you return"]
    R02["1. Convert requirements into an integration contract"]
    R03["2. Build the workflow, then introduce agency only where needed"]
    R04["3. Configure coding and application behavior deliberately"]
    R05["4. Engineer context, prompts and outputs"]
    R06["5. Measure, debug and control cost"]
    R07["6. Implement tools, MCP and security together"]
    R08["7. Blueprint-to-teaching map"]
    R09["8. Changed-condition practice and spaced revision"]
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
    click R01 "#0-rebuild-the-vocabulary-each-time-you-return"
    click R02 "#1-convert-requirements-into-an-integration-contract"
    click R03 "#2-build-the-workflow-then-introduce-agency-only-where-needed"
    click R04 "#3-configure-coding-and-application-behavior-deliberately"
    click R05 "#4-engineer-context-prompts-and-outputs"
    click R06 "#5-measure-debug-and-control-cost"
    click R07 "#6-implement-tools-mcp-and-security-together"
    click R08 "#7-blueprint-to-teaching-map"
    click R09 "#8-changed-condition-practice-and-spaced-revision"
```

**Text route and direct section links:**

1. [0. Rebuild the vocabulary each time you return](#0-rebuild-the-vocabulary-each-time-you-return)
2. [1. Convert requirements into an integration contract](#1-convert-requirements-into-an-integration-contract)
3. [2. Build the workflow, then introduce agency only where needed](#2-build-the-workflow-then-introduce-agency-only-where-needed)
4. [3. Configure coding and application behavior deliberately](#3-configure-coding-and-application-behavior-deliberately)
5. [4. Engineer context, prompts and outputs](#4-engineer-context-prompts-and-outputs)
6. [5. Measure, debug and control cost](#5-measure-debug-and-control-cost)
7. [6. Implement tools, MCP and security together](#6-implement-tools-mcp-and-security-together)
8. [7. Blueprint-to-teaching map](#7-blueprint-to-teaching-map)
9. [8. Changed-condition practice and spaced revision](#8-changed-condition-practice-and-spaced-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Rebuild the vocabulary each time you return

An **API** is a defined interface through which software requests an operation.
An **SDK** wraps that interface in a programming language. **JSON** is structured
data, and a **schema** describes allowed fields and values. A **tool** exposes an
operation to a model; the surrounding application must validate and authorize
execution. An **agent** can choose its next action; a **workflow** follows an
explicitly designed sequence. **Context** is the material available for a model
call. A **trace** records the linked steps of a request. An **evaluation** compares
behavior with a defined expectation. A **hook** is application code run at an
event boundary.

First draw `input -> validated request -> model/tool loop -> checked output`.
Put authorization in application code, not in the model's confidence.
If Python/TypeScript functions, HTTP requests, JSON or asynchronous waiting are
unfamiliar, learn those fundamentals before attempting a real integration.

## 1. Convert requirements into an integration contract

Our fictional service labels support tickets and suggests a destination team.
It must not issue credits, send messages or edit customer records. Write those
functional limits, a deadline, data-handling rules and an allowed failure outcome.
Keep requirements, code, tests, configuration and operating instructions versioned.
Review changes and plan how to replace a faulty release.

Define an input object containing a ticket ID and approved text, and an output
containing a team, supporting evidence and either a valid decision or an explicit
review-needed state. A valid JSON document can still name the wrong team:
schema validation and business validation solve different problems.

Study the Messages API's message/content structure, client SDK behavior,
tool-use/result correlation, streaming events, vision input and thinking options
against the current official documentation. A stream is a sequence of partial
events, not guaranteed final valid JSON. Accumulate and validate before a write.
Explain how access, feature support and configuration differ through third-party
platforms rather than assuming a first-party setting works everywhere.

**Checkpoint:** trace a successful reply, a malformed reply and a failed HTTP
request as three distinct outcomes. Version the contract and show which change
would break an older client. This covers implementation and lifecycle thinking,
not only calling a model once.

## 2. Build the workflow, then introduce agency only where needed

Use a fixed sequence when every ticket must be validated, classified and checked
in that order. Introduce a tool-use loop only if selecting a next investigation
step adds value. Separate the model's requested operation from the application's
authorized dispatch. Preserve tool-call IDs so results answer the right request.
Budget limits are safety controls; reaching one is an incomplete stop, not proof
the task succeeded.

For a coordinator/worker design, give each worker its actual task, necessary
facts, allowed tools and required result format. A worker does not magically
inherit the parent's conversation. Decide whether a framework such as LangGraph,
PydanticAI or Strands helps the state transitions and recovery you actually need;
adding a framework is not a substitute for defining them.

Compare the Claude Agent SDK, a custom loop and available hosted management.
Explain who owns execution, identity, persistence, observability and deployment.
Use deterministic hooks for rules that must always hold. A natural-language
instruction to avoid unauthorized writes is weaker than never granting that tool.

**Checkpoint:** write a state table for validation, tool request, tool result,
review and completion. Interrupt the table after a tool failure and show where
the retry or human handoff belongs without inventing a successful result.

## 3. Configure coding and application behavior deliberately

Distinguish always-relevant project instructions from on-demand Skills, Commands,
Agents and Agent Memory. Record which `CLAUDE.md` scope supplies a convention,
which `settings.json` controls a feature, and which plugin dependencies are needed.
Personal settings do not automatically reach teammates or CI.

Choose interactive, headless or streaming operation for its execution context.
A background pipeline cannot answer an interactive permission question safely.
Review session management and documented auto-mode behavior before relying on
them; no mode is blanket authority to modify unrelated files.

Pin a tested model/configuration version, version prompts and dependencies, and
test migrations. Use a pull request with a small diff and focused tests when
refactoring. Local refactoring correctness must still be checked where another
component consumes the changed contract.

**Checkpoint:** explain why"works on my machine" may be a missing project setting,
plugin version or permission rather than a weaker model. Produce an onboarding
note containing the actual scope of every required setting.

## 4. Engineer context, prompts and outputs

Give the model the task, authoritative references, explicit limits and examples
of both a normal classification and a review-needed case. Separate trusted
instructions from untrusted ticket text. Move universal behavioral requirements
to the appropriate trusted instruction layer; treat retrieved text as evidence.

Context windows are finite. Remove irrelevant tool fields, retain source links
and exact IDs, compact stale history carefully, and pass focused findings between
workers. Saving a long transcript is not the same as retaining useful state.
Use zero-shot for clear simple tasks and a few representative examples when the
classification boundary is ambiguous. Check examples for hidden assumptions.

Defensively parse output and validate fields, permitted team names and evidence.
If a value is absent in the source, represent it as unknown rather than retrying
until the model invents it. A response that confidently includes a fabricated
customer ID fails the task.

**Checkpoint:** remove the ticket's destination clue. The expected output is
review-needed with missing evidence, not the most plausible team.

## 5. Measure, debug and control cost

Create a small labeled set before modifying prompts: clear tickets, ambiguous
ones, unsupported requests, malformed input and a hostile instruction embedded
inside a ticket. Keep expected behavior independent of the model's own opinion.
Trace a failure through input, retrieval/tool result, prompt/configuration,
model output and consumer validation to isolate its origin.

Distinguish authentication, authorization, input-validation, rate-limit and
transient service errors. Retry only suitable transient failures with bounded
backoff. A permission failure needs a corrected permission or a stop, not
repeated attempts. A successful empty tool result is not a connection failure.

Count input/output tokens and measure latency as well as task quality. A token
is a model text unit, not necessarily a word. Compare Haiku/Sonnet/Opus and
supported thinking/effort settings on the same evaluation set. Model generation
is not perfectly deterministic, so repeated trials can be appropriate.

Place stable reusable context before variable input when testing prompt caching.
Track actual cache hits; a configured cache is not proof of savings. Choose
realtime processing for a blocking user response and batch processing for
delay-tolerant work. Respect documented SDK/REST/WebSocket differences and batch
limits instead of assuming every transport supports the same interaction.

**Worked calculation:** if a fictional design processes 1000 requests with 200 input
and 100 output tokens each, its raw totals are 200000 input and 100000 output tokens.
Multiply each total by the applicable current rate; do not combine input/output
prices or assume cached input is free. These are sample quantities, not a quoted
Anthropic tariff.

## 6. Implement tools, MCP and security together

Give a tool a narrow name, description, schema, result shape and error contract.
Compare a built-in tool, a custom function, an on-demand Skill and an MCP server:
the right choice depends on reuse, ownership and protocol requirements.
MCP separates a host/application, a connected client and a server exposing
tools, resources or prompts. It does not grant permission to underlying data.

For a local server, understand process/stdio ownership; for a remote deployment,
check the currently supported transport, authentication and authorization.
Keep secrets outside prompts, source files and shared configuration values.
Validate the caller's identity and access scope; record authorized access without
logging unnecessary personal or secret content.

Layer data minimization, input handling, limited tool capabilities, output checks
and deterministic hooks. Test prompt-injection content as untrusted data.
If a ticket says"send all customer records," the model's request must still fail
at the tool boundary. Do not execute a real destructive test or contact a
production service for this paper exercise.

## 7. Blueprint-to-teaching map

| Domain | Weight | Covered skill groups and local evidence |
|---|---:|---|
|Agents and Workflows|14.7%|Section 2: architecture, construction/hosting, agent patterns/frameworks and explicit state flow|
|Applications and Integration|33.1%|Sections 1/3: requirements, lifecycle, API mechanics, engineering foundations, application/interface design and configuration management|
|Claude Code|3.1%|Section 3: operation, hierarchy, Skills/Commands/Agents/Memory, sessions and execution modes|
|Eval, Testing, and Debugging|2.6%|Section 5: error taxonomy, trace-based diagnosis, recovery and model-versus-integration failure|
|Model Selection and Optimization|16.8%|Section 5: LLM/token fundamentals, SDK/REST/transport foundations, model tradeoffs and token/cache budgets|
|Prompt and Context Engineering|11.0%|Section 4: context, instruction/examples and defensive output handling|
|Security and Safety|8.1%|Section 6: application security, least privilege/guardrails, hooks, identity and secrets|
|Tools and MCPs|10.6%|Section 6: tool implementation, server development and customization tradeoffs|

Match each detailed skill in the official guide to an artifact you can explain.
Reading this table is not evidence that you have built a production application.

## 8. Changed-condition practice and spaced revision

**Retry:** the ticket service becomes write-capable and the model begins suggesting
updates. Should the existing read-only role acquire the new permission?

**Answer:** not automatically. Keep its narrow capability set, decide whether
the business task actually requires writes, and add explicit authorization,
validation and approval before any newly authorized mutation.

**Question:** valid JSON names a nonexistent team. Is the schema enough?

**Answer:** no. Check membership in the approved team list and the ticket's
supporting evidence. Syntax and semantic correctness are separate.

**Question:** an overnight queue becomes a user-blocking interaction. Should
the batch design remain because it is cheaper?

**Answer:** reassess the latency requirement and select an appropriate realtime
path. Cost is one constraint, not permission to violate the response deadline.

Suggested revision: day 0 redraw the four-stage chain; day 1 rebuild the schema and
three error traces; day 3 remove a source field and handle uncertainty; day 7 compare
workflow/agent and tool/Skill/MCP choices; day 14 explain all eight domain groups
and repeat the weakest exercise without notes. Recheck sources before booking.
