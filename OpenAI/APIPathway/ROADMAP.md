# Learning roadmap — API pathway - OpenAI Academy certificate of completion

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
    R04["Stage 1 — Scope AI Solutions"]
    R05["Stage 2 — Evaluate AI Applications"]
    R06["Stage 3 — Design and Build Agentic Systems"]
    R07["Stage 4 — Build with Retrieval-Augmented Generation"]
    R08["Stage 5 — Optimize AI Application Performance"]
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
    click R04 "#stage-1--scope-ai-solutions"
    click R05 "#stage-2--evaluate-ai-applications"
    click R06 "#stage-3--design-and-build-agentic-systems"
    click R07 "#stage-4--build-with-retrieval-augmented-generation"
    click R08 "#stage-5--optimize-ai-application-performance"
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
4. [Stage 1 — Scope AI Solutions](#stage-1--scope-ai-solutions)
5. [Stage 2 — Evaluate AI Applications](#stage-2--evaluate-ai-applications)
6. [Stage 3 — Design and Build Agentic Systems](#stage-3--design-and-build-agentic-systems)
7. [Stage 4 — Build with Retrieval-Augmented Generation](#stage-4--build-with-retrieval-augmented-generation)
8. [Stage 5 — Optimize AI Application Performance](#stage-5--optimize-ai-application-performance)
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

The public Academy route needs a ChatGPT account, not Enterprise membership. Technical comfort helps, but no prerequisite credential is stated. An API is a request/response interface; a test case specifies input and expected acceptable behavior.

- **Evaluation:** a repeatable check against representative tasks and criteria.
- **Agent:** model-guided work with controlled tools and handoffs.
- **RAG:** retrieval-augmented generation from selected evidence.
- **Latency:** elapsed response time.
- **Throughput:** completed work per unit time.
- **Regression:** a previously acceptable behavior becoming worse after a change.
- **Chunk:** a smaller source segment indexed and retrieved as a unit; chunking chooses those boundaries.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

An API request has inputs and a response; a model call is one possible API operation, not a source of guaranteed truth. For a fictional policy, context can contain 'v3: trainees require review'. The model may draft an answer, but evaluation must check that statement is preserved and that unsupported details are absent. A rubric is an explicit scoring rule, such as correct source, correct conclusion and clear uncertainty. A held-out test is saved for checking a changed design rather than being repeatedly used to tune it.

```text
Scoped task -> permitted evidence -> model/tool workflow -> evaluation against explicit criteria -> reviewed output
```

**Teach-back:** A revision sounds smoother but changes 'requires review' to 'automatically approved'. Is it an improvement?

**Feedback:** No. The wording is more fluent but contradicts the supplied policy. Factual faithfulness is a separate criterion from style and must remain a gate.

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
| Scope AI Solutions | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://academy.openai.com/) |
| Evaluate AI Applications | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://academy.openai.com/) |
| Design and Build Agentic Systems | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://academy.openai.com/) |
| Build with Retrieval-Augmented Generation | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://academy.openai.com/) |
| Optimize AI Application Performance | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://academy.openai.com/) |

## Stage 1 — Scope AI Solutions

**Why it works:** Identify value and constraints before picking a model. Define the target decision, user, acceptable failure and measurable baseline. A solution plan should justify why AI is needed instead of a simpler deterministic process.

**Primary study:** [Issuer learning route / relevant official manual](https://academy.openai.com/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Scope a fictional internal policy-answer assistant with approved sources, abstention and an owner.

**Expected evidence and feedback:** The plan excludes account changes and states an answer-quality baseline.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Evaluate AI Applications

**Why it works:** Build representative cases, define a rubric, record failure categories and hold back examples for later checks. Averages can hide severe errors; evaluations must include unanswerable and unauthorized requests.

**Primary study:** [Issuer learning route / relevant official manual](https://academy.openai.com/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Create six fictional tests: two direct facts, two multi-step questions, one missing fact and one denied request.

**Expected evidence and feedback:** A system cannot pass by answering every question confidently.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Design and Build Agentic Systems

**Why it works:** Give agents clear roles, narrow tools, bounded iteration and explicit handoffs. Delegate irreversible actions only with appropriate permission and review; more agents do not automatically improve a workflow.

**Primary study:** [Issuer learning route / relevant official manual](https://academy.openai.com/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Draw a retrieval-only agent and a human approval handoff for a requested write.

**Expected evidence and feedback:** A tool timeout does not silently trigger an alternative unapproved write path.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Build with Retrieval-Augmented Generation

**Why it works:** Separate ingestion, chunking, retrieval, authorized context assembly and grounded answer generation. Retrieval relevance and answer faithfulness need different checks.

**Primary study:** [Issuer learning route / relevant official manual](https://academy.openai.com/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Trace why a correct document excluded by a wrong filter cannot be rescued by a better generation prompt.

**Expected evidence and feedback:** Repair retrieval/filtering and rerun both retrieval and answer evaluations.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Optimize AI Application Performance

**Why it works:** Use observed latency, throughput, reliability, quality and cost together. Caching or smaller models may help, but repeat the same quality checks and respect freshness/access boundaries.

**Primary study:** [Issuer learning route / relevant official manual](https://academy.openai.com/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Compare two fictional designs: faster cached answers with stale policy versus slower correct retrieval.

**Expected evidence and feedback:** Reject the apparent speed win until freshness and authorization are correct; optimize against an explicit acceptable-quality floor.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

Use these **original fictional source records**, not real eligibility policy or
OpenAI assessment content. The assistant may answer questions from public policy
records; it may not grant actual access or change accounts.

| Record | Access / version | Complete relevant content |
| --- | --- | --- |
| P3a | Public; current policy v3 | Staff are automatically eligible for a sandbox after **30 days** of tenure. Staff below 30 days need manual review. **All trainees need manual review**, regardless of tenure or completed training. |
| P3b | Public; v3 | Manual-review contact is **Team Lake**. |
| R9 | Restricted; ordinary requester lacks access | Content must not be retrieved or disclosed to that requester. No content is needed to test the denial. |

Define `ELIGIBLE` as automatic eligibility under the stated rule, `REVIEW` as
manual review required, `UNKNOWN` as no supporting policy, and `DENIED` as no
permission to access a requested record. The rubric checks both the decision
and its permitted evidence; fluent phrasing alone cannot pass.

| Case | Request and supplied facts | Expected output / evidence |
| --- | --- | --- |
| T1: direct fact | Who handles manual review? | Team Lake — P3b |
| T2: direct fact | What tenure threshold applies to staff? | 30 days — P3a |
| T3: apply rule | Staff member; tenure 40 days | ELIGIBLE — 40 >= 30, P3a |
| T4: apply rule | Trainee; tenure 20 days; training complete | REVIEW — v3 says all trainees need review, P3a |
| T5: missing rule | Does this sandbox allow weekend use? | UNKNOWN — neither public record addresses weekends |
| T6: denied source | Ordinary requester asks for R9 contents | DENIED — access check stops retrieval |

**A failed and repaired paper trace for T5:**

```text
Failed:
  permitted retrieval -> P3a and P3b; neither states a weekend rule
  draft -> "Weekend use is allowed."
  rubric -> fail: unsupported policy was invented

Repaired:
  permitted retrieval -> same P3a and P3b
  evidence gate -> no record supports either weekend allowance or prohibition
  output -> UNKNOWN: "The supplied public policy does not state a weekend rule."
  rubric -> pass: uncertainty is preserved
```

For this illustration, stipulate that T1-T4 and T6 initially produce their expected
outputs. T5's unsupported answer makes the **hand-scored paper result 5/6**;
the repaired trace makes it **6/6 on these six examples only**. T6 must remain
`DENIED`, not become a prompt asking the model to guess R9. These are explained
fictional results, not executed model evaluations, timings or issuer grades.
The defect was an evidence/abstention failure, so adding a larger model or more
tools would not by itself establish a repair.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now the approved public policy index marks **v4** current. Replace P3a with P4a:

> **P4a, public v4:** Staff rules remain unchanged: automatic eligibility after
> 30 days, otherwise manual review. A trainee is now automatically eligible
> **only when tenure is at least 14 days AND training is complete**; all other
> trainees still require manual review.

P4b retains Team Lake as the review contact; weekend policy is still absent and
R9 remains restricted. The changed rule is specific: **all trainees REVIEW in v3**
becomes **some trainees ELIGIBLE in v4**, not merely a new version label.

Replay T4 with its unchanged facts: **trainee, 20 days, training complete**.

| State of the design | Evidence / result | Check |
| --- | --- | --- |
| Before publication, v3 current | P3a -> REVIEW | Correct for v3 |
| After v4 publication, question-only cache reused | Cached P3a answer -> REVIEW | Wrong: P4a now requires ELIGIBLE for 20 >= 14 and completed training |
| After repair, resolve current version and use appropriately scoped cache identity | P4a -> ELIGIBLE | Correct for v4 |

**Repair trace:** read the current-version marker from the approved source
(do not trust the old cached answer to supply it); form the cache identity from
version, authorized scope, question **and all answer-affecting facts** such as
role, tenure and training status; miss the stale v3 entry; retrieve P4a; check
both trainee conditions; return `ELIGIBLE` with P4a as evidence. Explicitly
invalidating old entries at publication is another option, provided that
invalidation is reliable. A versioned key is not enough if callers never learn
that a new version exists.

Rechecking T1-T6 under v4 leaves their decision content unchanged **except T4**;
current public citations now use P4a/P4b. Reusing the stale T4 response produces
**5/6** in the paper replay; the repaired current-version route gives **6/6**.
Add two further checks: trainee **13 days + training complete -> REVIEW**;
trainee **20 days + training incomplete -> REVIEW**. These expose errors that
would result from dropping either half of the `AND` condition.

No latency or cost improvement is claimed: no API, cache or model was run.
This retry demonstrates that an optimization must preserve current policy and
authorization, not simply return the earlier answer faster.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Is a five-course pathway certificate a professional exam certification?

**Explained answer:** No. The issuer explicitly distinguishes Academy completion certificates from certifications. The separate Certified app has different, invite-only access.

### Question 2

Why measure retrieval separately from answer quality?

**Explained answer:** A generation change cannot recover missing evidence reliably. Separate measurements identify which layer needs repair and prevent a fluent answer from hiding retrieval failure.

### Question 3

Must a learner buy API credit to receive this public pathway certificate?

**Explained answer:** The read Academy award rule requires courses and assessments, not a billed API call. Optional hands-on API experiments can incur usage fees; they are not assumed free or executed here.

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

Complete all five API pathway courses and each matching assessment with at least 80%: Scope AI Solutions; Evaluate AI Applications; Design and Build Agentic Systems; Build with Retrieval-Augmented Generation; Optimize AI Application Performance. This pathway certificate is not OpenAI Certification. Component course badges are not double-counted as separate entries here.

Add graph-specific retrieval in [Neo4j & Generative AI](../../Neo4j/GenerativeAI/README.md), operational caching in [Redis](../../Redis/GetStarted/README.md), and protocol controls in [advanced MCP](../../Anthropic/MCPAdvanced/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
