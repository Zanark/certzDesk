# Learning roadmap — MCP Course - Certificate of completion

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
    R04["Stage 1 — Unit 2 server and sentiment tool"]
    R05["Stage 2 — Python/JavaScript client integration"]
    R06["Stage 3 — Spaces deployment and debugging"]
    R07["Stage 4 — Unit 3 PR workflow, prompts and events"]
    R08["Stage 5 — Slack integration, safety and award boundary"]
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
    click R04 "#stage-1--unit-2-server-and-sentiment-tool"
    click R05 "#stage-2--pythonjavascript-client-integration"
    click R06 "#stage-3--spaces-deployment-and-debugging"
    click R07 "#stage-4--unit-3-pr-workflow-prompts-and-events"
    click R08 "#stage-5--slack-integration-safety-and-award-boundary"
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
4. [Stage 1 — Unit 2 server and sentiment tool](#stage-1--unit-2-server-and-sentiment-tool)
5. [Stage 2 — Python/JavaScript client integration](#stage-2--pythonjavascript-client-integration)
6. [Stage 3 — Spaces deployment and debugging](#stage-3--spaces-deployment-and-debugging)
7. [Stage 4 — Unit 3 PR workflow, prompts and events](#stage-4--unit-3-pr-workflow-prompts-and-events)
8. [Stage 5 — Slack integration, safety and award boundary](#stage-5--slack-integration-safety-and-award-boundary)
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

Unit 2 expects MCP basics, Python 3.10+, Node.js 18+, APIs and a Hugging Face account. Unit 3 additionally expects Units 1/2, GitHub Actions/webhooks, repository access, Slack webhook capability and Claude Code.

- **Deployment:** making a service reachable in its intended environment.
- **Webhook:** an incoming event delivered to a configured endpoint.
- **Tunnel:** a route exposing a local service to remote traffic.
- **Secret:** an authentication value that must not enter source or logs.
- **Idempotency:** processing a repeated event without repeating its side effect.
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
| Unit 2 server and sentiment tool | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/en/unit2/introduction) |
| Python/JavaScript client integration | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/en/unit2/introduction) |
| Spaces deployment and debugging | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/en/unit2/introduction) |
| Unit 3 PR workflow, prompts and events | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/en/unit3/introduction) |
| Slack integration, safety and award boundary | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://huggingface.co/learn/mcp-course/en/unit3/introduction) |

## Stage 1 — Unit 2 server and sentiment tool

**Why it works:** The current end-to-end unit builds a Gradio-backed MCP sentiment server. A tool should distinguish valid output from language errors and unsupported input rather than promising sentiment is objective truth.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/en/unit2/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Specify a fictional analyze_text tool with text length, language and failure cases.

**Expected evidence and feedback:** An empty string or unsupported language produces a defined result, not a misleading high-confidence score.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Python/JavaScript client integration

**Why it works:** The course offers HuggingFace.js or smolagents client routes. Shared tool schemas make interoperability possible; client-side validation and server-side authorization remain necessary.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/en/unit2/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Trace a typed text argument from either client to the same server and back.

**Expected evidence and feedback:** Client differences do not change the tool's documented result meaning.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Spaces deployment and debugging

**Why it works:** The unit deploys to Spaces and tests the complete system. Local-only success cannot demonstrate network reachability, authentication or resource limits of the hosted route.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/en/unit2/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Write separate checks for tool logic, MCP discovery, network failure and hosted timeout.

**Expected evidence and feedback:** You can identify which layer failed without placing secrets in public logs.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Unit 3 PR workflow, prompts and events

**Why it works:** The current Unit 3 is a Claude Code workflow server: PR template tools, GitHub Actions monitoring, Cloudflare Tunnel and standardized prompts. This differs from older examples; follow the current unit rather than assuming an unchanged project.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/en/unit3/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Design a mock event with repository, run ID and status; verify its source and deduplicate by run ID.

**Expected evidence and feedback:** Repeated delivery updates one logical event instead of triggering duplicate notifications.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Slack integration, safety and award boundary

**Why it works:** Slack notifications and cross-system workflows introduce real side effects. Keep test workspaces separate and require approval for public writes. This guide supplies design practice, not a deployment or substitute completion claim.

**Primary study:** [Issuer learning route / relevant official manual](https://huggingface.co/learn/mcp-course/en/unit3/introduction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** List permissions and zero-spend confirmations needed before each real integration.

**Expected evidence and feedback:** Pause real integrations when Claude Code access, tunnel policy or provider quotas cannot be confirmed. Separately locate the issuer's certificate quiz; its fee and login conditions are not the same as tutorial runtime costs.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

Design a fictional PR helper. A read-only tool selects a review template from changed-file metadata. An Actions event updates a job-status record; a prompt formats a review summary; a separately approved notification sends it to a test channel. Correlating repository and run ID prevents a success from one job being attached to another review.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now a webhook repeats the same event three times and a different job fails. Deduplicate by event/run identity, preserve the failed job's result and notify only once per intended transition. Never infer all checks passed from one successful event. For no-spend preparation, replay those events on paper; do not open a tunnel, deploy a Space or send a Slack message here.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does a free certificate mean every demonstrated integration is free?

**Explained answer:** No. The issuer says the assessment/certificate process is
free and explicitly provides a certificate quiz. Unit 3's practical walkthrough
requires Claude Code and external integrations, whose total no-spend execution
was not verified. Those learning dependencies must not be silently promoted into
a proven paid issuance gate. The catalogue classifies award fees as `always_free`,
while retaining the separate runtime and untested signed-in-eligibility caveats.

### Question 2

Can a local mock or a reachable quiz landing prove the award was earned?

**Explained answer:** No. A mock teaches design decisions; a public landing only
shows access instructions. Follow the issuer's Unit 2/3 and assessment instructions,
and claim the certificate only after the issuer actually issues it. Public pages
did not establish an enforced deployment-artifact or payment gate; hidden
signed-in checks were not tested, so neither their presence nor absence is invented.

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

### Locate the actual assessment, not just the tutorial

The [issuer's Unit 3 certificate page](https://huggingface.co/learn/mcp-course/unit3/certificate)
explicitly says to take the exam/quiz for the certificate after Unit 3. Its
embedded quiz URL returned **404** in this source check. Use its own
[direct Hub fallback](https://huggingface.co/spaces/mcp-course/unit_3_quiz),
which redirects to [context-course/unit_3_quiz](https://huggingface.co/spaces/context-course/unit_3_quiz).
The [replacement application](https://context-course-unit-3-quiz.hf.space)
rendered the MCP Unit 3 quiz welcome and **Login Required** certificate notice;
the public Space metadata reported RUNNING.

**Before proceeding:** understand that the app says submitting publishes results
to the Hub. No login, Start, quiz attempt or publication was performed here.
No numeric pass mark, retake rule, hidden completion check or successful issuance
is inferred from the public landing. If the fallback fails, consult the issuer's
Space Community/support links rather than assuming a third party can sell access.

**Fee decision:** the issuer explicitly calls the certificate process completely
free. This entry is `always_free` for assessment/issuance, not a promise that all
Claude Code/Slack/repository/tunnel practice costs zero. An integration purchase
or deployment submission was not established as an enforced issuance gate.
Continue to follow the Unit 2/3 completion instructions and verify signed-in
requirements before claiming anything; a reachable page alone earns no award.

For a lower-dependency award start with [MCP fundamentals](../MCPFundamentals/README.md); apply transport/state analysis from [advanced MCP](../../Anthropic/MCPAdvanced/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
