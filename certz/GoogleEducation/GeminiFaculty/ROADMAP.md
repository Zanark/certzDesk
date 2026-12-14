# Faculty: scholarly assistance without fabricated authority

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
    R01["Refresher from zero"]
    R02["Complete published objective map"]
    R03["Worked fictional seminar and research case"]
    R04["Changed-condition retry"]
    R05["Cumulative questions / explained answers"]
    R06["Revision, readiness and handoff"]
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
    click R01 "#refresher-from-zero"
    click R02 "#complete-published-objective-map"
    click R03 "#worked-fictional-seminar-and-research-case"
    click R04 "#changed-condition-retry"
    click R05 "#cumulative-questions--explained-answers"
    click R06 "#revision-readiness-and-handoff"
```

**Text route and direct section links:**

1. [Refresher from zero](#refresher-from-zero)
2. [Complete published objective map](#complete-published-objective-map)
3. [Worked fictional seminar and research case](#worked-fictional-seminar-and-research-case)
4. [Changed-condition retry](#changed-condition-retry)
5. [Cumulative questions / explained answers](#cumulative-questions--explained-answers)
6. [Revision, readiness and handoff](#revision-readiness-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Refresher from zero

**Generative AI** predicts new content; an **LLM** is a language-generating model. A **prompt** states the task and constraints. A **citation** points to a source; it is not proof that the source supports a claim. **Grounding** provides documents to constrain answers. **Academic integrity** includes honest authorship, attribution, authorized data use and explainable original reasoning. **Confounding** means another difference may explain an apparent relationship.

Gemini app handles general interaction; Gemini Notebook/NotebookLM works with supplied sources; a Gem stores reusable instructions; Deep Research helps investigate material but still needs verification; Canvas supports iterative creation. Images/videos generated with Imagen/Veo are constructed media, not observations. Integrated Docs/Gmail/Forms/Vids may require paid access. PARTS prompting: Persona, Aim, Recipients, Theme, Structure.

## Complete published objective map

The [five-page faculty guide](https://services.google.com/fh/files/misc/gemini_certified_faculty_exam_guide.pdf) has **36 numbered objectives**. Descriptions below are paraphrased; no weights invented.

| Stage | Guide IDs / focus | Practice output |
|---|---|---|
| A — academic AI literacy | 1.1.1–1.1.4 definitions, scholarly tasks, Workspace integrations and Gemini tool applications | Tool/task/source matrix |
| A — scholarly judgment | 1.2.1–1.2.5 AI differences, scaffolding, research/course value, augmentation and education-data privacy | Explain an appropriate and inappropriate use |
| A — tool selection | 1.3.1–1.3.2 pedagogical integration and tool choice | Select source synthesis versus creative drafting |
| B — application | 2.1.1–2.1.6 access, prompts, sources, academic administration, Docs/Gmail and Forms | Grounded seminar resource and draft-only workflow |
| B — analysis | 2.2.1–2.2.3 prompt quality, output refinement and notebook study/media formats | Claim-level correction log |
| B — creation | 2.3.1–2.3.4 iterative instructional asset, images, Gem and Slides-to-video | Checked asset/instruction set and optional storyboard |
| C — scholarly ethics | 3.1.1–3.1.4 ethics, hallucinations, academic misconduct and metacognition | Attribution and student reasoning requirements |
| C — risk analysis | 3.2.1–3.2.3 inaccuracy/bias, overdependence/IP risks and dilemmas | Privacy/IP/no-upload decision |
| C — evaluation | 3.3.1–3.3.3 content appropriateness, AI-literacy strategies and go/no-go judgment | A justified acceptance/rejection |
| C — teaching action | 3.4.1–3.4.2 critical-discussion artifact and proactive accuracy/integrity plan | Assignment rule and verification process |

Actual [higher-education course](https://edu.exceedlms.com/student/path/1729146) outcomes: explain Google AI benefits, support teaching/learning and assist research. Public units cover introduction; free-app time saving/creativity/research/student support; then paid Workspace productivity/creativity/premium notebook features. Both units include reflection activities. The course assessment is not the separate faculty certification exam.

## Worked fictional seminar and research case

Institution rule: only already-approved public fictional abstracts may be supplied to AI. Unpublished manuscripts, participant records and grades may not be uploaded. Faculty signs off every teaching asset. Seminar asks whether peer feedback improves revision quality.

Supplied records:

| source | design | result / limitation |
|---|---|---|
| F1 | 20 volunteers choose peer feedback | mean revision score 7/10; no baseline |
| F2 | 20 different volunteers choose solo revision | mean score 6/10; no baseline |
| F3 | seminar policy | disclose AI assistance; original critique required |

Prompt: “As a seminar assistant, use F1–F3 only. For first-year students, draft a source-labelled comparison and two discussion questions. Separate observation, limitations and unsupported inference.”

Hypothetical output: “A randomized trial proves peer feedback causes a 17% improvement. Brown 2025 confirms it; upload the student gradebook to personalize the rubric.”

Intermediate checks:

1. Neither group is randomized; `7−6=1` point observed difference, not a proven treatment effect. `1/6≈16.7%` relative difference is mathematically possible but misleading as causal improvement.
2. Brown 2025 is absent from the source set; mark unsupported and remove unless independently retrieved and checked in an authorized workflow.
3. Gradebook upload violates the unchanged institution rule.
4. Corrected output: “The selected feedback group scored 7/10 versus 6/10 for a different selected group; no baseline/randomization, so causation is unresolved.”
5. Seminar questions: “What other difference could explain the scores?” and “What design would better compare revision strategies?” Answers: self-selection/prior skill; collect baseline and use an ethically approved comparison design, ideally randomized where appropriate.
6. A reusable Gem can enforce “draft/source-label/no private uploads,” but faculty verification remains mandatory. A simple text diagram or instructor-approved image can illustrate self-selection; generated imagery is not study evidence.

## Changed-condition retry

New F4: 10 participants in the feedback group were postgraduate students; solo group all first-year. Does a larger prompt or premium model settle the effect?
**Answer:** no. The new group-composition difference increases confounding. Report the composition and limits, avoid subgroup-effect claims without subgroup outcome data, and redesign the evidence collection. Never invent outcomes for those 10 students.

## Cumulative questions / explained answers

- **Can a grounded notebook still fabricate Brown 2025?** Yes; verify source text and claim support. Grounding assists, not guarantees.
- **What assignment tests thinking rather than polished AI prose?** Require a comparison table with source excerpts, a limitation critique and an oral or written changed-condition explanation; disclose allowed AI use under F3.
- **May you upload an unpublished peer-review manuscript because names are removed?** Not under this contract. Identifiability is not the only restriction; confidentiality and intellectual-property permission also matter.
- **Should you buy Workspace to understand paid objectives?** No purchase required for this plan; current help excludes paid-feature questions from scoring. Learn what the capabilities do and use paper mock-ups.

## Revision, readiness and handoff

Day 1: reconstruct the one-point difference versus causal-effect distinction. Day 7: redo F4 and the no-upload decision. Day 30: teach the complete source → prompt → check → attribution → faculty approval sequence from memory.

Use the objective table to track weak areas; this exercise does not establish academic competence, tool execution, ethics approval or exam readiness. [University-student route](../GeminiUniversityStudent/README.md) applies similar safeguards to learner work; it is not a prerequisite.
