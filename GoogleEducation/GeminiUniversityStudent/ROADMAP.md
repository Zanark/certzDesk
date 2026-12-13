# University student: retain ownership of the argument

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
    R01["Refresher"]
    R02["Official map: 41 objectives"]
    R03["Worked fictional project"]
    R04["Changed-condition retry"]
    R05["Cumulative exercise and answers"]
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
    click R01 "#refresher"
    click R02 "#official-map-41-objectives"
    click R03 "#worked-fictional-project"
    click R04 "#changed-condition-retry"
    click R05 "#cumulative-exercise-and-answers"
    click R06 "#revision-and-readiness"
```

**Text route and direct section links:**

1. [Refresher](#refresher)
2. [Official map: 41 objectives](#official-map-41-objectives)
3. [Worked fictional project](#worked-fictional-project)
4. [Changed-condition retry](#changed-condition-retry)
5. [Cumulative exercise and answers](#cumulative-exercise-and-answers)
6. [Revision and readiness](#revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Refresher

Generative AI produces new content; an LLM generates language from learned patterns. Prompts are instructions; grounding supplies sources; hallucinations are unsupported generated claims. Bias can skew conclusions or unfairly affect people. Attribution acknowledges assistance/sources; it does not excuse a prohibited use. Version history records how drafts and decisions changed.

Gemini app supports general interaction, Gemini Notebook/NotebookLM organizes supplied sources, Gems store repeated instructions and Guided Learning supports explanation. PARTS: Persona, Aim, Recipients, Theme, Structure. Always preserve your instructor's actual policy.

## Official map: 41 objectives

The [five-page guide](https://services.google.com/fh/files/misc/geminicertunistudent.pdf) covers standard/renewal exams; weights not given.

| Stage | IDs and paraphrased objectives | Evidence |
|---|---|---|
| A — toolkit | 1.1.1–1.1.4 terminology, academic support, Workspace integration and tool uses | Tool/task card |
| A — understanding | 1.2.1–1.2.5 generative distinction, personalization, deeper learning, assistance versus replacement, institution-account privacy | Two justified boundaries |
| A — application | 1.3.1–1.3.4 scenario/tool choice, PARTS prompts and response verification | Prompt and source-check log |
| B — use | 2.1.1–2.1.4 access, learning-resource prompts, document grounding and school organization | Study prompt and schedule |
| B — critique | 2.2.1–2.2.3 prompt quality, output refinement and format usefulness | Compare outline with audio/mind-map options |
| B — create | 2.3.1–2.3.5 iterative resource, appropriate image, Gem, synthesis and collaborative workflow | Checked study aid and contribution log |
| C — integrity | 3.1.1–3.1.6 ethics, prompt engineering, plagiarism prevention, critical thinking, version documentation and model limitations | Attribution/version record |
| C — analysis | 3.2.1–3.2.3 bias, dependence and ethical/privacy/IP risks | Risk and permitted-use check |
| C — evaluate | 3.3.1–3.3.3 ethical content, literacy strategies and whether to use AI | Defended go/no-go |
| C — create guidance | 3.4.1–3.4.4 scholarly best practice, evidence-backed argument, equitable collaborative proposal and peer learning artifact | A source-backed argument and peer checklist |

Use the [official student training](https://grow.google/students/) for prompts, source-based notes, quizzes, resume drafts and study planning. The guide labels AI Essentials optional. Do not equate taking that separate course with passing this exam.

## Worked fictional project

Course rule: AI can brainstorm and make practice aids; the final argument must be yours with disclosed assistance. Only the following public fictional notes are approved; no private participant interviews may be uploaded.

U1: “Library opening changed from 8 to 10 hours daily in term B.” U2: “Visits: term A 100/day, term B 130/day. Term B also introduced free printing.” U3: “Team roles: Sam verifies sources; Jo writes the argument; Lee reviews accessibility.”

Prompt: “As a study partner, use U1–U3 only to outline two possible explanations for increased visits for a first-year seminar. Label evidence and uncertainty. Return a table, not a finished submission.”

Hypothetical draft: “A controlled experiment proves longer opening caused a 30% improvement in learning. Everyone contributed equally.”

Checks and result:

1. Visits increased `(130−100)/100=30%`; **learning** was not measured.
2. Printing also changed; no controlled experiment is described. Longer hours and free printing are possible explanations, not proven causes.
3. Roles show assigned tasks, not actual equal contributions. Preserve actual completion records.
4. Corrected outline: observation 100→130 visits/day; competing explanations hours/printing; limitation uncontrolled change; next evidence comparable counts and a better design.
5. Version record: v1 unsafe draft → v2 checked outline, U1/U2 labels, AI assistance disclosed; Jo writes the original argument. Sam checks citations, Lee supplies a readable text table instead of an image-only chart.
6. Reusable Gem may ask for uncertainty/source labels. It cannot authorize private uploads or replace Jo's thinking.

## Changed-condition retry

Term C had 9 opening hours and 140 visits/day; printing remained free. Can we infer every extra hour produces 15 visits?
**Answer:** no. Three uncontrolled term observations do not support a stable per-hour causal rule. Preserve all observations, inspect other changes and avoid inventing a model. A smoother AI chart cannot fix missing experimental control.

## Cumulative exercise and answers

- **What can enter the notebook?** U1–U3, not prohibited interviews. “Remove names” does not override the explicit no-upload rule.
- **What peer resource would help?** A checklist: quote source → identify measured variable → compute change → identify confounder → write your own conclusion → disclose assistance.
- **How ensure equitable team credit?** Record who actually produced/reviewed each artifact, agree the policy, and do not infer equality from a role assignment.
- **What if instructor changes policy to no AI for final assessment?** Stop AI assistance for that assessed work. Earlier practice permission is not permanent authority.

## Revision and readiness

Day 1: compute 30% and explain why it is not learning improvement. Day 7: replay term C and the private-interview boundary. Day 30: produce the complete source/prompt/critique/original-argument/version/attribution chain.

Use each objective to find a weak area; this is documentary practice, not observed student performance. Handoff to architecture foundations only if relevant; no education badge is a substitute for engineering-system design evidence.
