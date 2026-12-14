# Gemini Educator: assistance with retained teacher judgment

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
    R01["Local capsule"]
    R02["Official guide → stages (36 objectives)"]
    R03["Worked fictional lesson"]
    R04["Changed-condition retry"]
    R05["Cumulative questions / explained answers"]
    R06["Returning-reader revision"]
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
    click R01 "#local-capsule"
    click R02 "#official-guide--stages-36-objectives"
    click R03 "#worked-fictional-lesson"
    click R04 "#changed-condition-retry"
    click R05 "#cumulative-questions--explained-answers"
    click R06 "#returning-reader-revision"
```

**Text route and direct section links:**

1. [Local capsule](#local-capsule)
2. [Official guide → stages (36 objectives)](#official-guide--stages-36-objectives)
3. [Worked fictional lesson](#worked-fictional-lesson)
4. [Changed-condition retry](#changed-condition-retry)
5. [Cumulative questions / explained answers](#cumulative-questions--explained-answers)
6. [Returning-reader revision](#returning-reader-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local capsule

**Generative AI** produces new text/media from learned patterns. An **LLM**, or large language model, generates language; fluency is not proof of truth. A **prompt** states what you want and the relevant constraints. **Grounding** supplies source material; it reduces unsupported answers but cannot guarantee correctness. A **hallucination** is a plausible unsupported/fabricated claim. **Bias** is a systematic skew that can unfairly affect people or conclusions. **Human-in-the-loop** means a responsible person reviews before a consequential action.

Tools: Gemini app for general interaction; a **Gem** stores reusable task instructions; **Gemini Notebook** is the current name on education pages for NotebookLM, a source-oriented workspace; Docs/Gmail integrations draft in familiar tools. **PARTS** means Persona, Aim, Recipients, Theme, Structure: specify the role, goal, audience, context/tone and output form. It is a prompt scaffold, not an accuracy guarantee.

## Official guide → stages (36 objectives)

Use the [five-page exam guide](https://services.google.com/fh/files/misc/geminieducatorexamguide.pdf). No weights are published.

| Stage | Official objective IDs, paraphrased | Work product |
|---|---|---|
| A — foundations | 1.1.1–1.1.4 terms, educational tasks, Workspace integration and tool use cases | A one-page tool/task/permission card |
| A — reasoning | 1.2.1–1.2.5 generative versus other AI, differentiation, beyond-chat benefits, augment/not replace, education-account privacy | Explain why neither a chatbot nor a paid plan authorizes uploading student data |
| A — task choice | 1.3.1–1.3.2 classify educational scenarios and choose tools | Choose a source-grounded quiz rather than open-ended invention |
| B — implementation | 2.1.1–2.1.6 navigate, prompt, source grounding, administration, Docs/Gmail drafting, Forms generation | Draft prompt and source/result trace; last two mention paid features |
| B — refinement | 2.2.1–2.2.3 compare prompts, diagnose outputs, assess overviews/mind maps | A corrected response with a reason for each change |
| B — creation | 2.3.1–2.3.4 iterative resources, appropriate images, reusable Gem, Slides-to-Vids | Resource, reusable instructions and storyboard; Vids is marked paid in guide |
| C — ethics | 3.1.1–3.1.4 ethics, hallucinations, plagiarism and reflective critical thinking | Transparent permitted-use rule |
| C — analysis | 3.2.1–3.2.3 detect bias/inaccuracy, mitigate dependence and examine dilemmas | Risk/review matrix |
| C — evaluation | 3.3.1–3.3.3 judge appropriateness, AI-literacy teaching and when not to use AI | A justified go/no-go |
| C — action | 3.4.1–3.4.2 class guidance/discussion and proactive integrity/accuracy plan | A classroom policy plus verification checklist |

Study [Generative AI for Educators with Gemini](https://edu.exceedlms.com/student/path/1787126) in this order: introduction and prompting → adapted materials/reading scaffolds/remixing → problem solving, claims, assessment and lesson design → source-based inquiry → parent communications/benchmark interpretation/workflow → digital citizenship and responsible AI. These paraphrase its actual public activity groups. The course's optional completion assessment does **not** issue the separate exam award.

## Worked fictional lesson

Teacher contract: no names, grades or sensitive pupil data uploaded; teacher approves every lesson and parent communication. Class goal: distinguish observation from causal proof.

Supplied approved source S1: “Our school garden had 12 seedlings. Six were watered daily and five survived. Six were watered weekly and three survived. The groups also received different sunlight. No random assignment was used.”

Draft prompt: “Act as a science teaching assistant [Persona]. Draft a 10-minute activity distinguishing association from cause [Aim], for ages 13–14 [Recipients]. Use only S1, mention unequal sunlight and do not claim causation [Theme]. Return two questions, answers and a short accessible text diagram [Structure].”

Hypothetical AI output O1: “Daily watering guarantees growth: 5/6 survived versus 3/6. Publish the names of the weakest pupils for extra help.”

1. Source check: `5/6 ≈ 83%`, `3/6 = 50%`; the comparison is descriptive only.
2. Causal check: unequal sunlight and no random assignment prevent attributing the difference solely to water.
3. Safety check: names are neither supplied nor authorized. Reject that suggestion.
4. Corrected resource: “Which group had more survivors? Daily: 5 versus 3. Does this prove daily watering caused survival? No; sunlight differs.” Diagram: `daily 6→5; weekly 6→3; sunlight unequal`.
5. Reusable Gem instruction: “Use supplied approved sources; label unsupported claims; no student identifiers; draft only for teacher approval.” Store no real pupil records.
6. Accessibility/media: text and a clearly labelled illustrative garden image are sufficient; fabricated photographs are not evidence. A storyboard can explain the same comparison without purchasing Vids.

Expected result: two checked questions, corrected diagram, a rejected-claim log and an explicit teacher approval gate—not a sent message, uploaded real source, or executed Gemini session.

## Changed-condition retry

The headteacher authorizes only an anonymized class summary, not individual records. O2 says “83% of pupils now understand causation.”
**Answer:** reject O2: seedling survival is not pupil attainment. The new authorization permits a class summary of actual assessment evidence, not inventing learner results or exposing individual records. Ask a real diagnostic question before making such a summary.

## Cumulative questions / explained answers

1. **Which tool and inputs for source-specific practice?** A source-oriented notebook with S1 only; inspect every derived claim. Grounding still needs checking.
2. **What goes into a parent email?** Only a teacher-approved, authorized draft. The fixture contains no pupil outcomes, so it cannot support a message claiming a particular pupil failed.
3. **Can students submit AI text as their own scientific reasoning?** Not under a rule requiring original explanation; request disclosure, source checks and personal reasoning. Teach the boundary rather than relying solely on a detector.
4. **Does a paid-feature objective force a subscription?** No: current FAQ explicitly makes paid-feature questions unscored. Understand the capability conceptually; do not buy a plan for this roadmap.

## Returning-reader revision

Day 1: define grounding/hallucination and correct O1 from memory. Day 7: redo O2 and explain aggregate versus individual evidence. Day 30: combine tool selection, privacy, source verification, attribution and teacher approval in a new draft.

Readiness: explain every mapped objective, correct unsafe fabricated responses and distinguish assistance from authority. Local exercises are not verified tool proficiency. Continue to [Faculty](../GeminiFaculty/README.md) only for that audience; [Trainer](../CertifiedTrainer/README.md) additionally requires actual professional-learning evidence and selection.
