# Level 2: personalize without leaking or over-automating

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
    R01["Local refresher"]
    R02["Exact published objective inventory → stages"]
    R03["Supplied scenario and intermediate results"]
    R04["Changed-condition retry"]
    R05["Cumulative questions and explained answers"]
    R06["Retrieval and handoff"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#local-refresher"
    click R02 "#exact-published-objective-inventory--stages"
    click R03 "#supplied-scenario-and-intermediate-results"
    click R04 "#changed-condition-retry"
    click R05 "#cumulative-questions-and-explained-answers"
    click R06 "#retrieval-and-handoff"
```

**Text route and direct section links:**

1. [Local refresher](#local-refresher)
2. [Exact published objective inventory → stages](#exact-published-objective-inventory--stages)
3. [Supplied scenario and intermediate results](#supplied-scenario-and-intermediate-results)
4. [Changed-condition retry](#changed-condition-retry)
5. [Cumulative questions and explained answers](#cumulative-questions-and-explained-answers)
6. [Retrieval and handoff](#retrieval-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local refresher

Drive stores files; Docs/Slides make documents/presentations; Forms collects answers; Sheets analyzes rows; Classroom distributes and collects work; Meet handles live learning. **Differentiation** changes support to meet learner needs without abandoning the learning goal. **Formative assessment** checks understanding during learning. **Flipped** learning moves initial explanation before class, leaving class time for application; **blended** combines online and other instruction. **Automation** repeats a rule; it does not decide whether the rule is appropriate.

Do not assume remembering L1: viewer reads, commenter suggests, editor changes. For this roadmap, only the teacher may change assessment answers and final feedback.

## Exact published objective inventory → stages

The official four-page guide has **13 objectives**. It skips **1.04**; this roadmap does not invent a missing objective.

**Coverage boundary:** this is the published **exam-objective map**, not a complete crosswalk of the Intermediate preparation course. That course also names add-ons and smart canvas, which are not fully taught or individually crosswalked here. Its linked curriculum remains broader than this local exercise.

| Stage | Official IDs and paraphrased skills | Evidence to produce |
|---|---|---|
| A — learning design | Create 1.01 teaching-efficiency features; 1.02 interactive Slides; 1.03 personalized learning models | A lesson branch diagram with explicit learner choices |
| B — feedback | Create 1.05 Forms/Classroom understanding and feedback; 1.06 flipped/blended instruction | A diagnostic-to-feedback table and before/during-class plan |
| C — communication | 2.01 personalized/automated updates; 2.02 organized automated school communication | Recipient/rule table plus an unsent exception queue |
| D — collaboration | 3.01 Drive/Docs/Slides school collaboration; 3.02 Meet beyond classroom | Authorized roles and a remote-participation alternative |
| E — organization | 4.01 Forms/Sheets communication; 4.02 projects and reflection; 4.03 search/understand/organize; 4.04 visualize data for differentiation | Clean rows, subgroup chart, revision log and project checkpoint |

Primary study: [Intermediate course](https://edu.exceedlms.com/student/path/1717663), [guide](https://services.google.com/fh/files/misc/en_level2_certified_educator_exam_guide.pdf), and [task cards](https://services.google.com/fh/files/misc/google_certified_educator_level_2_task_cards.pdf). Work through a stage over 1–2 sittings; revisit basic sharing before building automation.

## Supplied scenario and intermediate results

Fictional school policy: final feedback needs teacher approval; each family sees only its own learner; a missing answer is not zero attainment. Common goal: explain equivalent fractions.

| ID | diagnostic /4 | connection | preferred support |
|---|---:|---|---|
| A | 4 | reliable | extension question |
| B | 1 | reliable | worked visual example |
| C | missing | unreliable | printed explanation |
| D | 3 | reliable | short practice |

### Supplied lesson, diagnostic and actual answers

A **numerator** counts selected equal parts; a **denominator** counts all equal parts of the same whole. Equivalent fractions describe the same amount using different-sized equal parts. Multiplying both numbers by the same nonzero number preserves that amount; adding the same number does not generally do so.

Worked diagram: each cell below is one eighth of the **same-sized whole**; `X` is shaded.

```text
one half:     [XXXX....]  one of two equal groups of four cells
two quarters: [XXXX....]  two of four equal groups of two cells
four eighths: [XXXX....]  four of eight equal groups of one cell
```

Thus `1/2 = 2/4 = 4/8`; the shaded amount stays four cells while the part size and number change. For an accessible text alternative: “The same eight-cell bar has four shaded cells in each representation.”

Give these four diagnostic questions, one point each. Score only the supplied criterion, not writing fluency:

1. Complete `1/2 = ?/4`. **Answer: 2**, because both numerator and denominator double.
2. Is `2/3 = 4/6`? Explain. **Answer: yes**, both numbers multiply by two.
3. A learner says `1/2 = 2/3` because they added one to both numbers. Correct them. **Answer: false**; for example, `1/2=3/6`, while `2/3=4/6`. Adding changes the shaded amount.
4. Explain `3/4 = 6/8` using the same whole. **Answer:** divide each quarter into two equal parts; three selected quarters become six selected eighths, with the amount unchanged.

Actual initial fictional responses:

| Learner | Q1 | Q2 | Q3 | Q4 | Teacher's evidence-based decision |
|---|---|---|---|---|---|
| A | “2; double both” | “Yes; double both” | “No: 3/6 differs from 4/6” | “Split each quarter in two; same whole and shaded amount” | 4/4; extension: explain an unfamiliar equivalent fraction |
| B | “2” | “No, denominators differ” | “Yes, add one” | “6/8 is bigger because 6 is bigger” | 1/4; use the same-whole bar model to address part-size and add-versus-multiply errors |
| C | No responses | No responses | No responses | No responses | Missing evidence, not zero understanding; offer an offline diagnostic before choosing conceptual support |
| D | “2” | “Yes; multiply by two” | “No: 3/6 differs from 4/6” | “They just look equal” | 3/4; short explanation task about splitting parts, not a full restart |

1. **Design:** an interactive Slides branch links “need a model” to a worked fraction diagram and “ready” to an explanation task. Different support, same common goal.
2. **Assess:** valid scores are 4,1,3; mean `8/3 ≈ 2.67/4`. Exclude missing C from that calculation, but keep C in the follow-up queue. A high overall mean cannot justify placing B in the extension group.
3. **Personalize:** B receives the visual example; A extension; D short practice; C an offline diagnostic before a support decision.
4. **Communicate:** Forms/Sheets can assemble draft updates, but row-to-recipient mapping must be checked and the teacher approves. Expected queue has four drafts, C flagged “insufficient evidence,” **zero automatically sent messages** under the unchanged approval rule.
5. **Collaborate:** co-teacher may edit the lesson, not every learner's final grade record. Invite a remote guest through an approved Meet; provide C with an accessible text alternative.
6. **Organize:** preserve diagnostic version, feedback draft, approval and learner reflection. A project folder is useful only if you can retrieve the correct learner/version.

## Changed-condition retry

B's revised responses after the model are Q1 “2; double both,” Q2 “yes; double both,” Q3 “no: 3/6 differs from 4/6,” and Q4 “because 6 is larger.” C's first paper responses are Q1 “2; double both,” Q2 “yes; multiply by two,” Q3 “yes, add one,” and Q4 “6/8 must be bigger.” What changes?

**Answer:** B now earns 3/4 and C 2/4; new valid results are 4,3,2,3, mean `12/4 = 3`. B has corrected the unequal-denominator and additive-rule errors, but still needs to explain why the same amount can have a larger numerator. Give B the Q4 bar-splitting explanation task, not automatic mastery. C shows multiplication knowledge on Q1/Q2 but retains the additive-rule and part-size misconceptions: give the Q3 counterexample followed by the same-whole diagram. C's paper format should remain available. Retain the initial diagnostic and date the new evidence; do not reinterpret the old aggregate as proof C had mastered it. Teacher approval remains mandatory, and neither before/after scores nor this tiny fixture prove the lesson caused improvement.

## Cumulative questions and explained answers

1. **Can an automation send B's new score to all families because the lesson file is shared?** No. Lesson collaboration and personal-data authority are separate. A recipient filter, draft check and teacher approval remain necessary.
2. **How can C participate in flipped learning without internet?** Supply an accessible printed explanation before the shared application task and collect a later reflection. “Watch the video or fail” confuses a delivery method with the goal.
3. **A chart shows class mean 3/4; may every learner skip practice?** No. A and C differ; the mean does not settle subgroup or individual readiness. Check the actual objective-level answers and learner explanations.
4. **What proves the interactive branch taught the concept?** Not clicks alone. Compare explanations before/after, inspect errors and ask transfer questions. This tiny fictional example cannot establish causal effectiveness.

## Retrieval and handoff

Day 1: recalculate both means and redraw the unsent approval queue. Day 7: replay the C offline retry with no notes. Day 30: combine permissions, diagnostic interpretation and parent drafts in one fresh case; check every numbered objective.

Readiness requires explainable learning design plus permitted hands-on task fluency, not merely this arithmetic or course attendance. For AI use continue to [Gemini Educator](../GeminiEducator/README.md); for one-to-many professional learning see [Trainer](../CertifiedTrainer/README.md), which has additional experience and selection gates.
