# Trainer assessment: teaching skill before the application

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
    R01["Capsule"]
    R02["Actual public Trainer Course map"]
    R03["Supplied worked training case"]
    R04["Retry and cumulative answers"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#capsule"
    click R02 "#actual-public-trainer-course-map"
    click R03 "#supplied-worked-training-case"
    click R04 "#retry-and-cumulative-answers"
```

**Text route and direct section links:**

1. [Capsule](#capsule)
2. [Actual public Trainer Course map](#actual-public-trainer-course-map)
3. [Supplied worked training case](#supplied-worked-training-case)
4. [Retry and cumulative answers](#retry-and-cumulative-answers)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Capsule

A **learning objective** states what participants can do after training. An **agenda** allocates time; a **formative check** tests understanding during it. A **rubric** explains evidence/quality criteria. Training one-to-many differs from coaching one teacher over time. **Feedback** should identify a specific action and next improvement, not merely praise.

## Actual public Trainer Course map

[Course](https://edu.exceedlms.com/student/path/1716947) modules map to these stages; this is a course/outcome map, not an invented weighted assessment blueprint.

| Stage | Published activity topics | Local evidence |
|---|---|---|
| A | Leadership; shared school vision | Goal and success measure |
| B | Align professional development; delivery method; training plan | Audience analysis and agenda |
| C | Rapport/trust; model technology integration; effective feedback | A worked demonstration with a retry |
| D | Learner-goal agenda; audience engagement; evaluate training | Checkpoint and exit task |
| E | Learning materials; clear delivery; interactive activities | Accessible handout and short storyboard |
| F | Basic/intermediate Workspace courses | Permission-aware task demonstration |
| G | Education-domain setup; privacy/trust; common questions; product resources | Explain administrator versus trainer authority without creating a domain |

Current course header says 20.3h, while help says about 8h and embedded basic/intermediate activities have different estimates. Treat them as inconsistent estimates, not a guaranteed total.

## Supplied worked training case

School policy: only administrators change domain settings; workshop attendees may practice on fictional files only. Three teachers: Al knows Drive but not comments; Bea knows comments; Cam needs keyboard-accessible instructions.

Goal: each can assign view/comment/edit appropriately. Agenda: 3-minute problem, 5-minute model, 7-minute pair task, 3-minute correction, 2-minute exit check = **20 minutes**.

Scenario file `rubric`: teacher owner editor, peer reviewer commenter, class viewer. Bad demonstration grants everyone edit.

Worked response: show how edit permits unwanted content changes; replace with role-appropriate permissions; provide numbered keyboard-friendly text, not a silent screencast alone. Exit task: “A reviewer suggests changes without rewriting; which permission?” Expected answer **comment** with explanation. Record results `Al correct; Bea correct; Cam pending accessible task`. Do not report 3/3 mastery from attendance; observed check is 2 correct / 3 enrolled, one not yet assessed.

## Retry and cumulative answers

Changed condition: school blocks sharing outside its domain. **Answer:** keep the boundary, use authorized internal peers or offline role cards; do not ask the trainer to disable policy.

Q1. Which delivery change addresses Cam? **Answer:** keyboard-accessible numbered instructions and a usable response method; more decorative slides do not resolve access.

Q2. Does 2/3 observed success justify applying as an experienced trainer? **Answer:** this is fictional practice, not professional experience. Real application evidence must come from actual authorized events.

Q3. Can passing this assessment confer Trainer status? **Answer:** no; course, L1/L2/Gemini certificates, real learning events, video, application and selection remain separate.

Day 1: redraw the 20-minute agenda and permission answer. Day 7: redo the blocked-sharing retry. Day 30: run a paper micro-workshop, inspect evidence and identify remaining unassessed people. Handoff to [Trainer](../CertifiedTrainer/README.md); do not claim readiness based only on course duration or these answers.
