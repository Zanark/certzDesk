# Learning roadmap — MCP Course - Fundamentals certificate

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
    R04["Stage 1 — Integration problem and component roles"]
    R05["Stage 2 — Tools, resources and prompts"]
    R06["Stage 3 — Protocol lifecycle"]
    R07["Stage 4 — SDKs, clients and integrations"]
    R08["Stage 5 — Quiz and operational boundary"]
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
    click R04 "#stage-1--integration-problem-and-component-roles"
    click R05 "#stage-2--tools-resources-and-prompts"
    click R06 "#stage-3--protocol-lifecycle"
    click R07 "#stage-4--sdks-clients-and-integrations"
    click R08 "#stage-5--quiz-and-operational-boundary"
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
4. [Stage 1 — Integration problem and component roles](#stage-1--integration-problem-and-component-roles)
5. [Stage 2 — Tools, resources and prompts](#stage-2--tools-resources-and-prompts)
6. [Stage 3 — Protocol lifecycle](#stage-3--protocol-lifecycle)
7. [Stage 4 — SDKs, clients and integrations](#stage-4--sdks-clients-and-integrations)
8. [Stage 5 — Quiz and operational boundary](#stage-5--quiz-and-operational-boundary)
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

Recommended: basic AI/LLM concepts, software-development/API familiarity and a programming language. An API is an agreed request/response interface; JSON is a text representation for structured values.

- **Host:** the user-facing AI application.
- **Client:** one host-side connection to an MCP server.
- **Server:** a capability provider.
- **JSON-RPC:** structured requests, results, errors and notifications.
- **Capability negotiation:** agreeing which optional features both sides support.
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
| Integration problem and component roles | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/unit0/introduction) |
| Tools, resources and prompts | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/unit0/introduction) |
| Protocol lifecycle | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/unit0/introduction) |
| SDKs, clients and integrations | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/unit0/introduction) |
| Quiz and operational boundary | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/unit0/introduction) |

## Stage 1 — Integration problem and component roles

**Why it works:** M custom hosts and N custom tools can require many pair-specific adapters. A shared protocol reduces repeated wiring, while each host and server still implements security and behavior.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** For three hosts and four tools, compare twelve pairings with three client-side and four server-side integration points.

**Expected evidence and feedback:** Explain that fewer adapters does not eliminate per-tool authorization.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Tools, resources and prompts

**Why it works:** Tools perform operations, resources provide context and prompts package a user-selected workflow. Their distinct control roles help prevent an innocent read from becoming a hidden write.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Classify a calculator, a read-only policy and a report template.

**Expected evidence and feedback:** The calculator is a tool; the policy is a resource; the template is a prompt.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Protocol lifecycle

**Why it works:** Initialization and capability negotiation precede ordinary operations. Requests carry IDs; notifications do not require a result. Error responses should be explicit enough to avoid fabricated success.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Draw initialization, discovery, one call, an error and shutdown.

**Expected evidence and feedback:** A failed tool call is returned as failure, not silently converted to an empty successful answer.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — SDKs, clients and integrations

**Why it works:** SDKs reduce message boilerplate; clients still need controlled credentials and result handling. Gradio and the Hugging Face MCP server are examples, not mandatory brands for every deployment.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Specify the same simple tool contract for two hypothetical clients.

**Expected evidence and feedback:** Both agree on argument names, types and errors rather than relying on prompt wording alone.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Quiz and operational boundary

**Why it works:** The Unit 1 quiz recognizes fundamentals knowledge. A completed certificate does not show that the learner deployed, secured or load-tested an MCP service.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/unit0/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** List what a quiz demonstrates versus what an end-to-end integration test demonstrates.

**Expected evidence and feedback:** Keep theory evidence separate from deployment evidence.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

A fictional company has a policy lookup used by three internal AI applications. Expose one read-only policy resource with a documented URI and connect through each host's MCP client. The host authorizes the user and supplies returned policy text as data. The standardized interface removes duplicated adapters; it does not make all employees entitled to every policy.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Change the policy to tenant-specific confidential text. Include tenant authorization in server-side lookup and make caches tenant-scoped. Reject a request for another tenant even when the requested URI is syntactically valid. Protocol conformance and schema validity cannot substitute for authorization.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Is the host identical to the client?

**Explained answer:** No. The host orchestrates the user-facing application; a client is its protocol component for a particular server connection.

### Question 2

Does an HTTP success code prove an authorized MCP result?

**Explained answer:** No. Inspect the protocol result and application authorization decision. A transport success can carry an application error.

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

Complete Unit 1 and its certificate quiz. The public certificate page embeds the official quiz Space; the introduction explicitly says the certification process is completely free.

Next: [MCP Course completion](../MCPCompletion/README.md); refresh protocol implementation with [Anthropic MCP](../../Anthropic/MCPIntroduction/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
