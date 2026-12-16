# Claude Architect Foundations: make the boundaries executable

**Target:** CCAR-F, July 2026 official blueprint. Five domains, a scenario-based
examination and a USD 125 list fee. Access is restricted to Anthropic partners.
The examples below are original teaching, not official or recalled exam
questions. No deployment, paid API or exam was run.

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
    R01["0. Start with one complete mental model"]
    R02["1. Design the agent loop and coordinator"]
    R03["2. Make tools and MCP contracts understandable"]
    R04["3. Configure team coding workflows"]
    R05["4. Produce structured results and useful reviews"]
    R06["5. Preserve context, errors and provenance"]
    R07["6. Objective map and a complete changed-condition retry"]
    R08["7. Spaced revision and readiness"]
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
    click R01 "#0-start-with-one-complete-mental-model"
    click R02 "#1-design-the-agent-loop-and-coordinator"
    click R03 "#2-make-tools-and-mcp-contracts-understandable"
    click R04 "#3-configure-team-coding-workflows"
    click R05 "#4-produce-structured-results-and-useful-reviews"
    click R06 "#5-preserve-context-errors-and-provenance"
    click R07 "#6-objective-map-and-a-complete-changed-condition-retry"
    click R08 "#7-spaced-revision-and-readiness"
```

**Text route and direct section links:**

1. [0. Start with one complete mental model](#0-start-with-one-complete-mental-model)
2. [1. Design the agent loop and coordinator](#1-design-the-agent-loop-and-coordinator)
3. [2. Make tools and MCP contracts understandable](#2-make-tools-and-mcp-contracts-understandable)
4. [3. Configure team coding workflows](#3-configure-team-coding-workflows)
5. [4. Produce structured results and useful reviews](#4-produce-structured-results-and-useful-reviews)
6. [5. Preserve context, errors and provenance](#5-preserve-context-errors-and-provenance)
7. [6. Objective map and a complete changed-condition retry](#6-objective-map-and-a-complete-changed-condition-retry)
8. [7. Spaced revision and readiness](#7-spaced-revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Start with one complete mental model

An **agent** chooses actions toward a goal. A **coordinator** divides work and
combines results. A **subagent** receives a bounded task and its own context.
A **tool executor** runs permitted operations requested by the model.
**MCP** is a protocol connecting applications to servers exposing tools,
resources and prompts. A **schema** describes allowed data shape.
**Provenance** links a claim to its source. A **hook** is code invoked at a
specific event. A **checkpoint** records enough state to resume safely.
**CI** is automated checking of proposed code changes.

Use a fictional public-records archive throughout this route:

`question -> permitted search -> sourced findings -> validated answer -> human publication`

The model may propose an action. Application code decides whether it may execute.
Rebuild this sentence and the chain when returning after a break; do not rely
on remembering the Developer or MCP course.

## 1. Design the agent loop and coordinator

For task 1.1, draw each request, model response, requested tool call, tool result
and continuation. In the guide's API pattern,`tool_use` means process requested
tools and return their correlated results;`end_turn` indicates the model has
ended its turn. Also handle errors, refusal and resource limits explicitly.
A fluent sentence is not a reliable control signal, and hitting a safety cap
is an incomplete stop, not successful task completion.

For 1.2-1.3, split the archive task only when parallel work helps: one worker
finds dated records, another checks relevant clauses, and a coordinator combines
them. Give each worker its scope, sources, output contract and allowed tools.
Pass source dates/locations along with findings. In the guide's SDK vocabulary,
study `AgentDefinition`, agent descriptions/instructions/tool restrictions,
the Task invocation capability and forked sessions against current documentation.
Do not assume a child's memory includes its parent's conversation.

For 1.4-1.5, implement the permission boundary in the design. Before a record
is read, the executor validates scope. Before publication, a human approves.
A hook can normalize timestamps or block an out-of-policy operation; merely
asking the model to obey does not enforce the rule.

For 1.6-1.7, use a fixed sequence for predictable checking and dynamic
decomposition for findings that change the investigation. Save exact findings,
open questions, source versions and completed actions. Resume a session only
when its evidence remains current; otherwise start with a verified handoff.
Forking is useful for independent design alternatives, not shared mutable state.

**Checkpoint:** interrupt your diagram after a failed search. Resume without
claiming the search succeeded or redoing an already-approved publication.
Explain when a larger agent hierarchy would add cost but no useful coverage.

## 2. Make tools and MCP contracts understandable

For 2.1, separate `search_public_records` from `load_public_record`.
Document accepted IDs, scope, return fields, typical use and important limits.
Two vaguely named"analyze" tools invite misrouting. Give each operation a
clear description and concrete example.

For 2.2, return distinct outcomes: success with no matches; invalid input;
permission denied; a retryable timeout; and a policy refusal. Include useful
error category, retryability and attempted-operation context. A generic empty
array must not disguise a failed connection. Retry transient failures locally
when appropriate; propagate unresolved failures and partial results honestly.

For 2.3, give each worker only the tools its task requires. Study automatic,
any-tool and specifically forced tool selection. Forcing a tool requests its
use; the executor still validates permissions and arguments. Removing unused
write tools reduces the chance of a harmful request more reliably than a warning.

For 2.4, distinguish project-scoped `.mcp.json` from personal server configuration.
Reference credentials through approved environment/secret handling, never literal
secrets in a repository. Use resources to expose a useful catalog rather than
repeated blind exploration. Check transport and discovery behavior for the
actual installed client/server version; a July exam guide is not timeless API
documentation.

For 2.5, distinguish file-name search, content search, whole-file reads and a
targeted edit. A text match is not proof of a resolved caller relationship;
where available, semantic/symbol tools can supply better evidence. For an edit
with a non-unique match, inspect context and choose an unambiguous change rather
than replacing every occurrence blindly.

**Checkpoint:** write two tool schemas and examples of all five outcomes.
Let a new reader choose the right tool from descriptions alone. If both tools
seem interchangeable, repair the interfaces before adding another agent.

## 3. Configure team coding workflows

For 3.1-3.3, identify user, project and directory instruction scopes. Personal
instructions are not team configuration. Keep universal standards concise,
split topic rules where appropriate, and scope cross-directory conventions by
file pattern. Explain the guide's `@import`,`.claude/rules/`, project/personal
commands and `SKILL.md` conventions using the current product documentation.
Check the loaded instructions rather than assuming a filename means activation.

An on-demand Skill can carry a task-specific workflow; always-loaded instructions
are better for common constraints. Study isolation through `context: fork`,
tool limits through `allowed-tools` and argument hints. These are configuration
concepts, not permission to change a real shared environment.

For 3.4-3.5, plan multi-file or ambiguous changes before execution. A clear
single-function correction needs less ceremony. Provide representative
input/output examples and tests, group interacting failures and fix independent
ones separately. Resolve a real missing requirement rather than guessing it.

For 3.6, design a non-interactive CI review with machine-parseable findings,
project standards, existing tests and prior unresolved findings. Study the
guide's `-p`, JSON output and JSON-schema controls against current CLI docs.
Keep review separate from write permissions and avoid posting the same finding
on every rerun. No unattended publication is authorized by this exercise.

**Checkpoint:** a teammate lacks your personal rules. Show which shared
configuration must change and how a disposable CI run would verify it.

## 4. Produce structured results and useful reviews

For 4.1-4.2, define what counts as a finding and what should be ignored.
For the archive assistant, report claims unsupported by the cited record,
not merely prose you would phrase differently. Use representative examples
of a real error and an acceptable variant to calibrate the boundary.

For 4.3-4.4, define required and nullable fields, allowed categories and a
review-needed outcome. Structured output/schema constraints help with shape;
they do not guarantee factual correctness. Check record IDs, date relationships
and supporting excerpts separately. Return specific validation errors for
repairable formatting problems. Do not retry until a missing fact is invented.

For 4.5, distinguish a blocking query from a delay-tolerant audit. Learn the
Message Batches API's current processing window, price and interaction limits
from current documentation. Correlate results with stable request IDs and retry
only suitable failed items. A batch request is not an interactive tool-use
conversation executed midway through that same request.

For 4.6, separate generation from independent review and combine local checks
with an integration pass. Self-review can retain a generator's assumptions.
A second model is not independent evidence that a source fact is true:
review must still inspect sources and explicit criteria.

**Worked example:** two fictional records state opening dates of 1841 and 1843,
but refer to different buildings. A valid JSON answer containing one date can
still be wrong. Preserve record identity, attach both citations, state the
distinction and ask for review if the requested building is unclear.

## 5. Preserve context, errors and provenance

For 5.1, maintain exact record IDs, dates and disputed claims outside lossy
summaries. Trim irrelevant tool fields but retain evidence needed downstream.
Place a short finding summary before detailed source-backed results.

For 5.2-5.3, define escalation triggers: explicit request for a human, ambiguous
authority, unresolved identity, policy gaps and inability to progress.
Never choose between multiple people or records solely because one seems likely.
Return a structured failure with attempted work, partial findings and an
appropriate next action. Neither abandoning every task after one failure nor
silently converting failure to an empty success is reliable.

For 5.4, preserve a manifest of analyzed files/source versions and remaining
questions for crash recovery. Revalidate changed files when resuming.
Compaction and scratch notes preserve useful work only if their contents are
accurate and dated.

For 5.5, examine quality by field/document type, not just one overall percentage.
Sample apparently high-confidence answers as well as uncertain ones.
Calibrate model confidence against labeled outcomes before using it to route
review; a model saying"99% sure" does not establish a 1% error rate.

For 5.6, keep claim-source mappings through every worker handoff. Preserve
conflicting values with their dates and methods instead of averaging them.
Report which parts were verified, disputed or blocked by an unavailable source.

## 6. Objective map and a complete changed-condition retry

| Domain | Weight | Detailed task coverage |
|---|---:|---|
|Agentic Architecture and Orchestration|27%|Section 1:1.1 loop; 1.2 coordinator; 1.3 invocation/context; 1.4 enforced handoff; 1.5 hooks; 1.6 decomposition; 1.7 sessions/forks|
|Tool Design and MCP Integration|18%|Section 2:2.1 interfaces; 2.2 errors; 2.3 scope/choice; 2.4 MCP integration; 2.5 built-in file tools|
|Claude Code Configuration and Workflows|20%|Section 3:3.1 hierarchy; 3.2 commands/Skills; 3.3 path rules; 3.4 planning; 3.5 iteration; 3.6 CI|
|Prompt Engineering and Structured Output|20%|Section 4:4.1 criteria; 4.2 examples; 4.3 schemas; 4.4 validation; 4.5 batch; 4.6 review passes|
|Context Management and Reliability|15%|Section 5:5.1 facts; 5.2 escalation; 5.3 error propagation; 5.4 recovery; 5.5 calibration; 5.6 provenance|

**Retry:** the archive source is replaced while a worker is running, and a tool
times out. Keep the source version on each completed finding. Retry only the
transient failed request, invalidate conclusions that depend on replaced
evidence, and tell the coordinator which findings remain usable. Resume with
the updated manifest, not an undated"everything checked" summary.

**Original question:** should a required but absent construction date become
an estimated year just to satisfy the output schema?

**Answer:** no. Allow unknown/review-needed and explain the missing evidence.
A schema that forces fabrication is the design bug.

**Original question:** does a successful script posting a review prove that
the review identified a real bug?

**Answer:** no. Delivery, schema validity and semantic correctness are separate
checks. Verify a finding against the actual code and stated behavior.

## 7. Spaced revision and readiness

Suggested schedule: day 0 redraw the archive loop and permission boundary;
day 1 reconstruct the error taxonomy and source handoff; day 3 recreate the
two-tool interface; day 7 diagnose the missing team configuration and CI
review scenario; day 14 repeat the changed-source retry without notes.

Finally explain the same principles in all six official scenario families:
customer support, coding, research, developer tools, CI and data extraction.
Use original cases, never recalled confidential items. Find an artifact for
each task 1.1-5.6 and revisit gaps. Paper design is preparation, not a substitute
for the practical experience recommended by the issuer. Recheck the current
blueprint, eligibility, policies and fee before booking.
