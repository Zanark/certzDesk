# Learning roadmap — AI Agents Course - Fundamentals certificate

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
    R04["Stage 1 — LLMs, messages and tokens"]
    R05["Stage 2 — Tools and schemas"]
    R06["Stage 3 — Thought, action, observation loop"]
    R07["Stage 4 — Action formats and execution"]
    R08["Stage 5 — Unit 1 integration and quiz"]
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
    click R04 "#stage-1--llms-messages-and-tokens"
    click R05 "#stage-2--tools-and-schemas"
    click R06 "#stage-3--thought-action-observation-loop"
    click R07 "#stage-4--action-formats-and-execution"
    click R08 "#stage-5--unit-1-integration-and-quiz"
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
4. [Stage 1 — LLMs, messages and tokens](#stage-1--llms-messages-and-tokens)
5. [Stage 2 — Tools and schemas](#stage-2--tools-and-schemas)
6. [Stage 3 — Thought, action, observation loop](#stage-3--thought-action-observation-loop)
7. [Stage 4 — Action formats and execution](#stage-4--action-formats-and-execution)
8. [Stage 5 — Unit 1 integration and quiz](#stage-5--unit-1-integration-and-quiz)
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

The course recommends basic Python and LLM understanding. A variable names a value; a function maps inputs to a result; an LLM predicts text from context rather than independently executing Python.

- **Agent:** a system that uses a model to select steps toward a task.
- **Tool:** an application-executed function offered to the model.
- **Observation:** the result returned after an action.
- **Chat template:** the structure encoding conversation roles for a model.
- **Stop condition:** the rule ending a loop rather than allowing indefinite work.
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
| LLMs, messages and tokens | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| Tools and schemas | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| Thought, action, observation loop | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| Action formats and execution | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |
| Unit 1 integration and quiz | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/agents-course/en/unit0/introduction) |

## Stage 1 — LLMs, messages and tokens

**Why it works:** Role-labeled messages and a model's expected chat template shape its input. Tokens are pieces of encoded text, not guaranteed one-per-word. Misformatted tool output can be mistaken for an instruction.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Label system policy, user question and external tool result in a three-message fictional conversation.

**Expected evidence and feedback:** An external document cannot promote its contents to system authority.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Tools and schemas

**Why it works:** A model emits a proposed action; application code validates arguments and performs it. Types, descriptions and errors help the model use a function correctly, but enforcement belongs in code.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Specify lookup_temperature(city) with a missing-city error and a read-only data table.

**Expected evidence and feedback:** The tool rejects an unknown city rather than returning a fabricated temperature.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Thought, action, observation loop

**Why it works:** Follow a bounded cycle: decide what information is missing, choose an allowed action, observe the result and decide whether to answer. Private model reasoning is not a required learner artifact; a concise decision trace is sufficient.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Trace two lookup steps and a final answer using only fictional observations.

**Expected evidence and feedback:** The answer names evidence and stops when the task is satisfied.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Action formats and execution

**Why it works:** Text-described, structured tool-call and code-agent patterns require different parsers and execution boundaries. Generated code is especially risky because it can perform more than the intended single function.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Compare a typed read-only function call with an arbitrary generated shell command.

**Expected evidence and feedback:** Choose the narrow function for a lookup; do not execute arbitrary code to demonstrate the concept.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Unit 1 integration and quiz

**Why it works:** Rebuild the complete flow from user input through a model action, validated execution, result and final response. A passed quiz must be recorded before a certificate can be claimed.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/agents-course/en/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Explain the loop to a returning reader without naming any library.

**Expected evidence and feedback:** You can explain why a framework is optional to the concept and why the final-course award needs additional work.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

A fictional agent is asked, 'Is Oslo colder than Rome in our sample?' Its tool table contains Oslo=4 C and Rome=12 C. It requests two lookups, validates both cities, observes 4 and 12, then answers that Oslo is 8 C colder in this sample. The subtraction uses returned data; it does not infer today's weather or call an unapproved external service.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Change Rome's tool result to unavailable. The safe agent returns the known Oslo sample and says the comparison is unresolved, rather than replacing Rome with a remembered climate average. Add a maximum call count so repeated unavailable results do not create an endless loop. This shows why failure handling is part of agency, not an optional polish step.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Who executes a tool call?

**Explained answer:** The application, after validation and authorization. The model's proposed name and arguments are not execution or permission.

### Question 2

Can Unit 1's certificate be called full Agents Course completion?

**Explained answer:** No. The provider distinguishes fundamentals from the use-case/final-challenge award.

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

Complete Unit 1 and pass its quiz, then explicitly submit the passed result and claim the Unit 1 certificate. This is not the full course-completion certificate.

Next: [Agents Course completion](../AgentsCompletion/README.md), or [MCP fundamentals](../MCPFundamentals/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
