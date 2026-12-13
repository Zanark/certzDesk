# Learning roadmap — Data Fundamentals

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
    R04["Stage 1 — Analytics, data science and methodology"]
    R05["Stage 2 — Databases, tools and languages"]
    R06["Stage 3 — Clean and refine"]
    R07["Stage 4 — Analysis and visualizations"]
    R08["Stage 5 — Watson Studio concepts and data roles"]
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
    click R04 "#stage-1--analytics-data-science-and-methodology"
    click R05 "#stage-2--databases-tools-and-languages"
    click R06 "#stage-3--clean-and-refine"
    click R07 "#stage-4--analysis-and-visualizations"
    click R08 "#stage-5--watson-studio-concepts-and-data-roles"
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
4. [Stage 1 — Analytics, data science and methodology](#stage-1--analytics-data-science-and-methodology)
5. [Stage 2 — Databases, tools and languages](#stage-2--databases-tools-and-languages)
6. [Stage 3 — Clean and refine](#stage-3--clean-and-refine)
7. [Stage 4 — Analysis and visualizations](#stage-4--analysis-and-visualizations)
8. [Stage 5 — Watson Studio concepts and data roles](#stage-5--watson-studio-concepts-and-data-roles)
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

The adult route is for registered learners age 18+; no formal prerequisite badge is stated. A row is one observation; a column is one attribute; a database stores related records under a defined structure.

- **Data quality:** fitness for a stated use, including accuracy and completeness.
- **Cleaning:** correcting or marking known data problems.
- **Refinement:** transforming data into a useful representation.
- **Visualization:** encoding values visually to support a question.
- **Methodology:** a repeatable sequence linking a question to evidence and conclusions.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

Work with this fictional table: ticket 1 = password, 10 minutes; ticket 2 = billing, 20 minutes; ticket 3 = password, unknown minutes. Each row is a case, each field has a type and meaning, and unknown is not a measured zero. A model learns from examples; an analysis summarizes observations; a security control constrains access or behavior. They solve different problems and may be combined, but none removes the need to check the source and consequence of a decision.

```text
Question and permitted data -> quality/security checks -> analysis or model -> evaluation -> accountable use
```

**Teach-back:** Should the three-ticket average be (10+20+0)/3 = 10 minutes?

**Feedback:** Not without a justified imputation rule. The observed mean is 15 minutes for two known cases, with one missing case. Report the coverage and investigate why it is missing.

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
| Analytics, data science and methodology | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439) |
| Databases, tools and languages | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439) |
| Clean and refine | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439) |
| Analysis and visualizations | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439) |
| Watson Studio concepts and data roles | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439) |

## Stage 1 — Analytics, data science and methodology

**Why it works:** Start with a decision and a measurable question, then identify the data needed. Analytics describes evidence; data science may build predictive models; neither makes a poorly defined business target meaningful.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Turn 'improve support' into a question about median time to first useful response.

**Expected evidence and feedback:** The chosen metric measures the desired outcome rather than only counting messages.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Databases, tools and languages

**Why it works:** Operational storage, analytical queries and notebooks serve different roles. Learn what data types and keys mean before choosing a tool by its interface.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Sketch a ticket table with ticket_id, opened_at, category and response_minutes.

**Expected evidence and feedback:** One ticket ID identifies one intended observation; dates and elapsed minutes are not interchangeable.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Clean and refine

**Why it works:** Check missing values, duplicates, types, units and contradictory records. Preserve raw input and document transformations so a later correction can be traced.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Clean times [10, 12, missing, 600] where the last value is seconds rather than minutes.

**Expected evidence and feedback:** Convert 600 seconds to 10 minutes, keep missingness explicit and record the conversion rather than deleting an inconvenient high value.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Analysis and visualizations

**Why it works:** Compare distributions and relevant groups, not only a single average. Choose a chart whose axis, denominator and time window match the question.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Describe response times [1, 2, 3, 100] with median 2.5 and mean 26.5 minutes.

**Expected evidence and feedback:** Explain that the mean is strongly affected by the outlier; neither statistic alone describes every user's experience.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Watson Studio concepts and data roles

**Why it works:** The issuer names conceptual cleaning, refinement and visualization in Watson Studio and awareness of data careers. Reproduce the sequence with fictional rows, then complete the actual issuer simulations separately.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/PLAN-BC0FAEE8E439).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Write a data-quality note, transformation list, chart caption and role/owner handoff.

**Expected evidence and feedback:** A returning analyst can tell what was changed, why, and which questions remain unresolved.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

A fictional architect compares support queues. Queue A's raw records mix seconds and minutes; queue B uses minutes only. Computing averages immediately would make A look slower for a unit-formatting reason. Preserve raw values, normalize units, mark missing values and compare the same time window. The changed conclusion is justified by measurement correction, not selective deletion.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now a source system stops recording the slowest requests. Cleaning visible records cannot reconstruct missing failures. Report the coverage gap, compare ingestion counts with source counts and avoid claiming service improvement. Good data practice includes recognizing when a dataset cannot answer the question.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Should every missing numeric value become zero?

**Explained answer:** No. Zero is a measurement; missing means unknown or absent. Substitution can bias summaries and must be justified by the measurement process.

### Question 2

Why preserve raw input after cleaning?

**Explained answer:** It enables audit, reversal and changed-condition analysis when a conversion rule or source assumption is corrected.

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

Complete the prescribed IBM course set, graded quizzes, final assessments and practice simulations. The public issuer page lists the award as a free learning badge, not a professional data-engineering certification.

Next: [IBM AI Fundamentals](../AIFundamentals/README.md), [Cisco data introduction](../../Cisco/IntroductionDataScience/README.md), or [Neo4j GDS](../../Neo4j/GraphDataScience/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
