# Level 1: classroom workflow before button memorization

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
    R01["Local prerequisite capsule"]
    R02["Official objective map and learning stages"]
    R03["Supplied worked scenario"]
    R04["Changed-condition retry"]
    R05["Cumulative mixed-stage exercise and explained answers"]
    R06["Revision and readiness"]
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
    click R01 "#local-prerequisite-capsule"
    click R02 "#official-objective-map-and-learning-stages"
    click R03 "#supplied-worked-scenario"
    click R04 "#changed-condition-retry"
    click R05 "#cumulative-mixed-stage-exercise-and-explained-answers"
    click R06 "#revision-and-readiness"
```

**Text route and direct section links:**

1. [Local prerequisite capsule](#local-prerequisite-capsule)
2. [Official objective map and learning stages](#official-objective-map-and-learning-stages)
3. [Supplied worked scenario](#supplied-worked-scenario)
4. [Changed-condition retry](#changed-condition-retry)
5. [Cumulative mixed-stage exercise and explained answers](#cumulative-mixed-stage-exercise-and-explained-answers)
6. [Revision and readiness](#revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local prerequisite capsule

A **file** stores one document; a **folder** groups files. Drive stores them; Docs writes text, Sheets holds rows, Slides presents ideas, Forms gathers responses, Classroom distributes schoolwork, Sites publishes pages, Calendar schedules, Gmail sends messages and Meet supports live meetings. **View/comment/edit** respectively allow reading, feedback without changing the original, or modification. A link does not override its permission settings. **Accessibility** means removing barriers, such as adding captions or readable text alternatives.

Returning after another roadmap? Explain why “anyone with link can edit” is different from “three named learners may comment.” If unclear, redo stage B before sharing anything.

## Official objective map and learning stages

The four-page official guide supplies **15 objectives in five domains**, not domain percentages. Numbers below preserve the guide; descriptions are paraphrased.

**Coverage boundary:** this table maps the published **exam objectives**, not every activity in the linked Basic preparation course. That broader course also includes Chat messaging and Tasks/Keep organization, which are not individually crosswalked or fully taught here. Use the actual course for its complete curriculum; 15 mapped exam objectives do not imply complete preparation-course coverage.

| Stage / official IDs | Learn and demonstrate | Primary study |
|---|---|---|
| A — Create 1.1 | Select a tool from the task, not familiarity | [Basic course](https://edu.exceedlms.com/student/path/1717537) and [guide](https://services.google.com/fh/files/misc/level1_certified_educator_exam_guide.pdf) |
| A — Create 1.2–1.3 | Classroom assignment distribution/collection; create and format Drive files | Same course; draw a template → learner copy → submission trace |
| A — Create 1.4–1.5 | Calendar creation/management and Sites creation/management | Same course; distinguish an event invitation from publishing a site |
| B — Share 2.1–2.2 | Choose access level and sharing method for collaboration/communication | Same course and [task cards](https://services.google.com/fh/files/misc/google_certified_educator_level1_basic_tasks.pdf) |
| C — Communicate 3.1–3.3 | Match stakeholders to communication tools; extend class through Meet; enable accessibility | Basic course; produce an invitation and caption/access plan |
| D — Collaborate 4.1–4.2 | Learner reflection/self-management; digital feedback and Drive-file handling | Task cards; produce comment → revision → reflection |
| E — Organize 5.1–5.3 | Drive organization; collect/analyze information; Gmail search/organization | Basic course; retrieve the right work and analyze the small table below |

Do one stage per sitting, about 30–60 minutes plus optional authorized tool practice. Reading a course listing or doing paper practice is not completion of an exam lab.

## Supplied worked scenario

Fictional school rules: only teacher Mira may change the rubric; learners Ana/Bilal may comment on it; each receives a separate worksheet; parent messages contain only their own learner's result. Nobody may publish identifiable scores.

Starter files: `rubric-v1` owned by Mira; `worksheet-template` owned by Mira; `class-site` contains only the lesson overview. Quiz records:

| learner | correct | total | submission |
|---|---:|---:|---|
| Ana | 3 | 4 | submitted |
| Bilal | 1 | 4 | missing worksheet |

1. **Create:** choose Docs for the rubric, Classroom for separate worksheet copies, Calendar for the due-date event and Sites for the public overview. The public site is not the gradebook.
2. **Share:** Mira remains rubric editor; Ana/Bilal get comment access. Each worksheet has its own learner's authorized access, not a shared answer sheet.
3. **Communicate:** invite the class to Meet with captions; send two separate parent messages. A parent's ability to open one message never grants access to the whole results sheet.
4. **Collaborate:** leave Bilal a specific comment, “Show the step that matches numerator to denominator,” rather than overwriting his answer. Ask him to explain his revision.
5. **Organize:** result calculations are `3/4 = 75%` and `1/4 = 25%`; the class aggregate `4/8 = 50%` does **not** make Ana individually a 50% learner. File names include the learner ID and version; Gmail search narrows sender/subject rather than forwarding an entire mailbox.

Expected artifacts: a permission table, two distinct assignment-copy records, two private message drafts, a caption plan, a feedback/revision pair and the calculated results. No real cloud resources or student records are supplied or needed.

## Changed-condition retry

The guest teacher Noor must suggest rubric changes but not edit it; Bilal cannot join live.
**Answer:** add Noor as commenter, retain Mira as editor and give Bilal an accessible written lesson plus a later feedback route. A public edit link would violate the unchanged rubric-authority rule. Do not assume recording Meet is available or consented to; the alternative need not be a recording.

## Cumulative mixed-stage exercise and explained answers

Q1. Ana needs to reflect on her worksheet while a parent requests a class ranking. What do you create/share?
**Answer:** give Ana a private reflection prompt linked to her own work; give the parent only authorized information about Ana. The public overview/ranking request does not override confidentiality.

Q2. A form response says “submitted,” but the assignment copy is missing. Can the teacher mark the worksheet complete?
**Answer:** no. Form self-report and actual assignment evidence are different records. Retrieve the correct learner copy, resolve the mismatch privately, then update the workflow.

Q3. Why not email the editable rubric attachment to everyone?
**Answer:** copies split the source of truth; each recipient can alter their copy. A permission-controlled source supports consistent feedback. Even then, confirm actual recipient permissions.

## Revision and readiness

- **Day 1:** redraw the tool/permission table without notes; check against the worked result.
- **Day 7:** redo the Noor/Bilal retry and the 75%/25% calculations; explain why the aggregate is insufficient.
- **Day 30:** design a new class workflow and audit every person/file permission; revisit missed official task cards.
- Ready to consider registration only when you can justify every mapped objective, distinguish private from public artifacts, and perform allowed practical tasks without hints. Paper correctness is not verified lab readiness or learner mastery.
- Handoff: [Level 2](../EducatorLevel2/README.md) for more advanced integration; [Gemini Educator](../GeminiEducator/README.md) for responsible educational AI. Neither is compulsory for this award.
