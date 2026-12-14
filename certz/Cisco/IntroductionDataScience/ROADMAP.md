# Learning roadmap — Introduction to Data Science

[Award, price and access](README.md) | [Source register](SOURCES.md)

> Award type: **digital_badge**. This is an original teaching route based on the public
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
    R04["Stage 1 — Data questions and roles"]
    R05["Stage 2 — Collection and representativeness"]
    R06["Stage 3 — Validation and quality"]
    R07["Stage 4 — Analysis and interpretation"]
    R08["Stage 5 — Data/AI opportunities and assessment"]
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
    click R04 "#stage-1--data-questions-and-roles"
    click R05 "#stage-2--collection-and-representativeness"
    click R06 "#stage-3--validation-and-quality"
    click R07 "#stage-4--analysis-and-interpretation"
    click R08 "#stage-5--dataai-opportunities-and-assessment"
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
4. [Stage 1 — Data questions and roles](#stage-1--data-questions-and-roles)
5. [Stage 2 — Collection and representativeness](#stage-2--collection-and-representativeness)
6. [Stage 3 — Validation and quality](#stage-3--validation-and-quality)
7. [Stage 4 — Analysis and interpretation](#stage-4--analysis-and-interpretation)
8. [Stage 5 — Data/AI opportunities and assessment](#stage-5--dataai-opportunities-and-assessment)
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

No formal credential prerequisite is stated on the public issuer page. A record is one case; an attribute describes it; a sample is a subset of a population. Start with fictional rows rather than uploading personal data.

- **Data collection:** recording observations through a defined process.
- **Validation:** checking data against intended rules and meaning.
- **Analysis:** using evidence to answer a question.
- **Data engineering:** building reliable data movement/storage/processing.
- **Data science:** using data and models to investigate or predict.
- **AI/ML:** AI methods including models learned from examples.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

Use a fictional portal with user, document and action as three separate inputs. Authentication checks the user; authorization checks whether that user may read that document or perform that action. For a data question, a record describes one case and a sample contains only some cases. Both security and analysis need explicit scope: an authorized view may omit other users' data, and a sampled view may omit failures. Do not infer universal access or a population-wide conclusion from one successful example.

```text
Question or request -> identity and scope -> validated relevant evidence -> bounded conclusion/action
```

**Teach-back:** If one user can log in, have you proven every user can access every document?

**Feedback:** No. Login demonstrates one authentication case. Authorization differs by document/action, and availability may differ by user, region or time.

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
| Data questions and roles | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/introduction-data-science) |
| Collection and representativeness | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/introduction-data-science) |
| Validation and quality | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/introduction-data-science) |
| Analysis and interpretation | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/introduction-data-science) |
| Data/AI opportunities and assessment | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/introduction-data-science) |

## Stage 1 — Data questions and roles

**Why it works:** Analysts, engineers and data scientists contribute different parts of a data system. A prediction request may actually need a better measurement pipeline before it needs machine learning.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/introduction-data-science).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Assign source ingestion, dashboard interpretation and prediction evaluation to appropriate roles.

**Expected evidence and feedback:** Explain handoffs and shared responsibilities instead of treating job titles as rigid permission boundaries.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Collection and representativeness

**Why it works:** How observations are collected determines which questions they can answer. A voluntary response sample may omit people with no access or strongly different experiences.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/introduction-data-science).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Review a fictional survey answered only by users who successfully logged in.

**Expected evidence and feedback:** Do not use it to estimate login failure rates for all attempted users.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Validation and quality

**Why it works:** Check schema, types, ranges, uniqueness and meaningful units before analysis. Syntactically valid numbers can still represent the wrong measurement.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/introduction-data-science).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Validate records with response_time=120 where some sources use seconds and others minutes.

**Expected evidence and feedback:** Identify unit metadata as necessary; do not simply accept every nonnegative number.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Analysis and interpretation

**Why it works:** Compare like populations and time windows; distinguish correlation from causation. A changed average can reflect a changed mix of cases rather than improvement within each group.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/introduction-data-science).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Explain why more easy tickets this week could lower average handling time without any process change.

**Expected evidence and feedback:** Request grouped/time-window evidence before crediting a new AI assistant.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Data/AI opportunities and assessment

**Why it works:** Map the learned concepts to a data pipeline and identify where an AI model would help, where a deterministic rule suffices and where evidence is missing.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/introduction-data-science).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Write a one-page fictional pipeline with collection, validation, storage, analysis and optional model evaluation.

**Expected evidence and feedback:** Every stage has an input, output and quality check; take the issuer's exam rather than treating this exercise as the badge.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

A fictional team says an AI helper reduced support time from 20 to 10 minutes. Inspect collection first: the earlier data includes escalations while the new data includes only simple questions. Validate the groups and time definitions, then compare similar ticket types. The observed difference may be real but cannot yet be attributed to the helper.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now both groups contain the same ticket types, but one source measures seconds. Normalize units with documented metadata before calculating rates. If unit labels are missing, mark the comparison unresolved. More sophisticated charts do not repair an untrustworthy measurement definition.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does a valid schema guarantee representative data?

**Explained answer:** No. Schema checks formatting and allowed values; sampling can still exclude important populations.

### Question 2

Is the 70% condition a CCNA exam threshold?

**Explained answer:** No. It belongs to this particular introductory course badge's comprehensive exam, not unrelated Cisco certifications.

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

Pass Cisco Networking Academy's comprehensive exam with 70%. Cisco's issuer page explicitly labels this foundational learning badge Cost Free.

Deepen data preparation in [IBM Data Fundamentals](../../IBM/DataFundamentals/README.md), then use graphs in [Neo4j GDS](../../Neo4j/GraphDataScience/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
