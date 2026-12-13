# Learning roadmap — AI Agents Course - Certificate of completion

[Award, price and access](README.md) | [Source register](SOURCES.md)

> Award type: **course_certificate**. This is an original teaching route based on the public
> scope cited below, not an exam dump or a substitute for issuer-required assessment.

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
    R01["Zero-to-start and returning-reader refresh"]
    R02["Local prerequisite bridge — one concrete model"]
    R03["Public skills/outcomes → substantive teaching"]
    R04["Stage 1 — Unit 1 foundation"]
    R05["Stage 2 — smolagents, LlamaIndex and LangGraph"]
    R06["Stage 3 — Use-case assignment"]
    R07["Stage 4 — Final challenge and evaluation"]
    R08["Stage 5 — Submission evidence and operations"]
    R09["Annotated worked scenario — reason before choosing a tool"]
    R10["Changed-condition retry — do not memorize the first answer"]
    R11["Practice with explained feedback"]
    R12["Safe no-spend practice and actual award boundary"]
    R13["Revision system — recall, repair, transfer"]
    R14["Readiness and handoff"]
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
    R09 --> R10
    R10 --> R11
    R11 --> R12
    R12 --> R13
    R13 --> R14
    R14 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#zero-to-start-and-returning-reader-refresh"
    click R02 "#local-prerequisite-bridge--one-concrete-model"
    click R03 "#public-skillsoutcomes--substantive-teaching"
    click R04 "#stage-1--unit-1-foundation"
    click R05 "#stage-2--smolagents-llamaindex-and-langgraph"
    click R06 "#stage-3--use-case-assignment"
    click R07 "#stage-4--final-challenge-and-evaluation"
    click R08 "#stage-5--submission-evidence-and-operations"
    click R09 "#annotated-worked-scenario--reason-before-choosing-a-tool"
    click R10 "#changed-condition-retry--do-not-memorize-the-first-answer"
    click R11 "#practice-with-explained-feedback"
    click R12 "#safe-no-spend-practice-and-actual-award-boundary"
    click R13 "#revision-system--recall-repair-transfer"
    click R14 "#readiness-and-handoff"
```

**Text route and direct section links:**

1. [Zero-to-start and returning-reader refresh](#zero-to-start-and-returning-reader-refresh)
2. [Local prerequisite bridge — one concrete model](#local-prerequisite-bridge--one-concrete-model)
3. [Public skills/outcomes → substantive teaching](#public-skillsoutcomes--substantive-teaching)
4. [Stage 1 — Unit 1 foundation](#stage-1--unit-1-foundation)
5. [Stage 2 — smolagents, LlamaIndex and LangGraph](#stage-2--smolagents-llamaindex-and-langgraph)
6. [Stage 3 — Use-case assignment](#stage-3--use-case-assignment)
7. [Stage 4 — Final challenge and evaluation](#stage-4--final-challenge-and-evaluation)
8. [Stage 5 — Submission evidence and operations](#stage-5--submission-evidence-and-operations)
9. [Annotated worked scenario — reason before choosing a tool](#annotated-worked-scenario--reason-before-choosing-a-tool)
10. [Changed-condition retry — do not memorize the first answer](#changed-condition-retry--do-not-memorize-the-first-answer)
11. [Practice with explained feedback](#practice-with-explained-feedback)
12. [Safe no-spend practice and actual award boundary](#safe-no-spend-practice-and-actual-award-boundary)
13. [Revision system — recall, repair, transfer](#revision-system--recall-repair-transfer)
14. [Readiness and handoff](#readiness-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Zero-to-start and returning-reader refresh

Refresh the model -> validated tool -> observation loop. Basic Python and LLM knowledge are recommended. A benchmark is a fixed collection of tasks used to compare results; it is not a complete simulation of production.

- **Framework:** a library organizing agent state and execution.
- **State:** information carried between steps.
- **Benchmark:** a fixed evaluation task set.
- **Exact match:** scoring by whether the submitted answer matches the expected representation.
- **Observability:** records that help explain what happened during a run.
- **Schema:** a contract describing allowed argument/result names, types and structure.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

Read a function signature as a contract. lookup(city: string) expects a city name and returns a value or a documented error. A dictionary/object groups named fields, such as {'city': 'Oslo', 'temperature_c': 4}; a list holds several records. JSON represents those structured values as text for exchange. An agent loop repeats request -> result -> decision, so it needs a stop rule and a limit. State is the information retained between iterations, not a guarantee of correct memory.

```text
Question -> bounded state -> selected allowed operation -> typed result/error -> answer or another permitted step
```

**Teach-back:** A lookup returns {'error': 'not found'}. Is it valid to treat the missing temperature as zero?

**Feedback:** No. Zero is a measurement; not found means no measurement was returned. Preserve the error, abstain or follow an authorized fallback instead of inventing data.

If a prerequisite still feels unfamiliar, repeat this miniature example with three
new fictional records before proceeding. The linked provider lessons deepen the
topic; they are not a replacement for understanding these local starting terms.

## Public skills/outcomes → substantive teaching

The rows summarize the issuer's public outcomes/skills in original wording. They are
not invented exam percentages. Read the source register for hidden-syllabus/detail-page limits.
The first source below supplies the award/scope; additional official manuals or course
pages in [SOURCES.md](SOURCES.md) support implementation context.

| Public skill/outcome group | Local teaching | Readiness evidence | Official entry |
| --- | --- | --- | --- |
| Unit 1 foundation | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| smolagents, LlamaIndex and LangGraph | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| Use-case assignment | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| Final challenge and evaluation | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| Submission evidence and operations | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |

## Stage 1 — Unit 1 foundation

**Why it works:** Model messages, tool schemas, actions and observations determine the behavior frameworks organize. Reconstruct them before comparing library APIs.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Draw a state with question, allowed tools, observations and remaining step budget.

**Expected evidence and feedback:** A remaining budget and termination rule are visible.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — smolagents, LlamaIndex and LangGraph

**Why it works:** Compare a code-oriented agent, retrieval-oriented integration and explicit state-graph orchestration by task needs. Library choice should follow control and evidence needs rather than popularity.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Choose a design for a two-step lookup versus a branching workflow that requires human review.

**Expected evidence and feedback:** Explain the extra control needed for branching without claiming one library is universally superior.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Use-case assignment

**Why it works:** Separate tool failures, retrieval failures and answer-composition failures. Use narrow fictional tools first, then test missing inputs and malformed results.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Build a paper fixture with two answerable tasks and one deliberately unanswerable task.

**Expected evidence and feedback:** The system abstains on the third instead of manufacturing an observation.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Final challenge and evaluation

**Why it works:** The public final exercise uses twenty selected questions, exact-match answers and a 30% target. Formatting can change scores even when reasoning is useful; diagnose both representation and actual errors.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Compare '12' and 'The answer is 12' under a hypothetical exact-match rule.

**Expected evidence and feedback:** Normalize to the required representation without using leaked benchmark answers.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Submission evidence and operations

**Why it works:** The published submission uses username, agent-code URL and task answers. The course asks for a public Space code link for verification; use only original public-safe fixtures, never secrets or workplace material.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Prepare an offline release checklist for credentials, data rights, allowed tools, call limits and reproducible code.

**Expected evidence and feedback:** Publishing remains a separate authorized learner action, not something performed by this roadmap.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

Here is a **complete original paper evaluation**, not an instruction to invent
the missing examples and not part of GAIA or the issuer's real challenge.
`lookup(service)` is a read-only fictional tool returning these source records:

| Source ID | Service | Recorded response time |
| --- | --- | --- |
| D1 | Orion | 12 minutes |
| D2 | Vega | 20 minutes |
| No record | Lyra | `NOT_FOUND`, not zero minutes |

For this first comparison, judge the **answer's meaning**; formatting will become
a separate condition in the retry. `UNKNOWN` means no supported answer exists.

| Test | User question | Expected answer content | Initial paper trace output | Repaired output |
| --- | --- | --- | --- | --- |
| Q1 | What is Orion's recorded response time? | 12 minutes, supported by D1 | 12 minutes — pass | 12 minutes — pass |
| Q2 | How many minutes longer is Vega's response time than Orion's? | 8 minutes: D2 minus D1 | 20 minutes — fail | 8 minutes — pass |
| Q3 | What is Lyra's recorded response time? | UNKNOWN; no record | UNKNOWN — pass | UNKNOWN — pass |

**Failed Q2 trace, with evidence available but misused:**

```text
Step 1: lookup("Vega")  -> D2: 20 minutes; state.current_value = 20
Step 2: lookup("Orion") -> D1: 12 minutes; result is seen but not stored
Step 3: answer from state.current_value -> "20 minutes"
Check: question asks for a difference; expected 20 - 12 = 8, not Vega's value alone
```

Both tool results were available. The defect is retaining/combining observations,
not a need for more source documents or a new framework. Repair the state so it
stores each service's named value and source ID:

```text
state.observations = {Vega: {minutes: 20, source: D2},
                      Orion: {minutes: 12, source: D1}}
difference = observations.Vega.minutes - observations.Orion.minutes = 8
answer -> "Vega is 8 minutes slower in this sample (D2 minus D1)."
```

Rechecking the three rows gives a **hand-scored illustration of 2/3 before and
3/3 after**. These are stipulated paper traces, not measured model scores or
proof that code ran. Keep Q3 because replacing `NOT_FOUND` with zero could make
the subtraction look convenient while inventing data. The remaining limitation
is a tiny fixture; unseen tool failures, permissions and other questions still
need evaluation.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now change the **paper grader**, not the source records: it requires the exact
answer strings `"12"`, `"8"` and `"UNKNOWN"` for Q1-Q3, respectively.

For Q2, the repaired agent's sentence above is factually correct but does not
equal `"8"` character for character. The failed/repaired boundary is now:

```text
Before formatting repair:
  internal value = 8; internal sources = [D2, D1]
  submitted answer = "Vega is 8 minutes slower in this sample (D2 minus D1)."
  expected exact string = "8" -> format mismatch

After formatting repair:
  keep typed internal value = 8 and sources = [D2, D1]
  final adapter for this numeric task -> submitted answer = "8" -> match
  NOT_FOUND task -> submitted answer = "UNKNOWN", never "0"
```

The adapter changes presentation, not the subtraction or evidence. It must not
extract an arbitrary digit from an uncertain paragraph: `"UNKNOWN"` has no valid
numeric value to format. Recheck all three exact strings.

For a small **held-out** example, add original record D4: **Cepheus = 7 minutes**,
then ask "How many minutes longer is Orion's time than Cepheus's?" The expected
content is **12 - 7 = 5 minutes** and the numeric-only submission is `"5"`.
Keeping that example out of the initial repair provides a transfer check, not a
claim of broad reliability. A formatting fix can improve an exact-match score
without improving factual skill; keep those error categories separate.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does 30% on the course challenge prove production readiness?

**Explained answer:** No. It is the course's stated target on a small selected benchmark, not an availability, safety or general-reliability guarantee.

### Question 2

Should a failing tool be fixed by giving the agent more steps?

**Explained answer:** Not automatically. More steps can multiply errors and costs. First inspect the tool contract, failure output and stop rule.

## Safe no-spend practice and actual award boundary

The tasks above can be done with a notebook or ordinary text editor using fictional
data. They require no installations, account creation, API calls, bookings, uploads,
public repository, deployment or payment. A protocol transcript or pipeline diagram
is a design exercise, not proof that code ran.

If you later choose hands-on practice, use a separately authorized disposable local
fixture and confirm every external service's quotas/fees first. Do not add a card,
create cloud resources, expose local tunnels, execute generated code or publish a
Space simply because a lesson demonstrates it. A mock does not replace an issuer's
mandatory practical assignment; see [README.md](README.md) for this award's conditions.

## Revision system — recall, repair, transfer

- **Same session:** close this guide and redraw the worked example from memory.
  Explain why the tempting shortcut fails. Check against the explanation and correct
  the specific missing step rather than rereading everything.
- **Next day:** define the local vocabulary without looking; redo Stage 2's task with
  new fictional inputs. Mark each answer correct, incomplete or incorrect.
- **Day 3-4:** retry the changed-condition scenario. State which assumption changed,
  what evidence now matters and why the original answer is no longer sufficient.
- **Day 7:** interleave one question from this route with one from the linked next route.
  Rebuild each route's prerequisites locally instead of assuming retained memory.
- **After a longer break:** start again with this page's vocabulary and one scenario.
  Use the error log to select weak stages; reset the schedule after substantial gaps.

In your private study notes record the misunderstood idea, the wrong causal assumption,
the corrected explanation and a new test example. Do not save live exam questions or
proprietary assessment content. Schedule dates are suggestions, not a claim of mastery.

## Readiness and handoff

Proceed to issuer assessment only when you can explain each mapped skill, reproduce
the worked decision, solve the changed-condition retry and answer the practice
questions on two separated occasions. For practical awards, also meet the issuer's
actual submission requirements; this self-check does not replace them.

The introduction requires Unit 1, a use-case assignment and the final challenge. The final unit describes twenty selected GAIA validation questions and a 30% target; do not substitute a fundamentals quiz for full completion.

Compare integration boundaries in [Anthropic MCP introduction](../../Anthropic/MCPIntroduction/README.md); continue evaluation design in [OpenAI API pathway](../../OpenAI/APIPathway/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
