# A usable flow needs evidence, not just attractive screens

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
    R02["Actual course-to-outcome map"]
    R03["Starter fixture: fictional report-download prototype"]
    R04["Worked example with intermediate results"]
    R05["Changed-condition retry"]
    R06["Cumulative mixed-stage exercise"]
    R07["Days 1/7/30 and readiness"]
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
    R07 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#local-prerequisite-capsule"
    click R02 "#actual-course-to-outcome-map"
    click R03 "#starter-fixture-fictional-report-download-prototype"
    click R04 "#worked-example-with-intermediate-results"
    click R05 "#changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#days-1730-and-readiness"
```

**Text route and direct section links:**

1. [Local prerequisite capsule](#local-prerequisite-capsule)
2. [Actual course-to-outcome map](#actual-course-to-outcome-map)
3. [Starter fixture: fictional report-download prototype](#starter-fixture-fictional-report-download-prototype)
4. [Worked example with intermediate results](#worked-example-with-intermediate-results)
5. [Changed-condition retry](#changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Days 1/7/30 and readiness](#days-1730-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local prerequisite capsule

**UX** means user experience: how a person experiences a product while trying to achieve a goal. **UI** is the interface they interact with. A **research question** is what you want to understand; an **interview** elicits accounts; a **usability test** observes someone attempting a task.

A **wireframe** sketches structure; a **prototype** simulates behavior; **low fidelity** emphasizes rough structure, **high fidelity** adds detailed visual/interaction design. **Accessibility** concerns use by people with different abilities and assistive methods, not merely a good average score. **Keyboard focus** identifies where keyboard actions apply. A **denominator** defines the number of attempts/people behind a rate. **Assisted completion** differs from independent completion.

Returning reader: if a facilitator clicks the final button, the participant did not independently finish. A completion definition must be set before comparing designs.

## Actual course-to-outcome map

[Eight displayed courses](https://www.coursera.org/professional-certificates/google-ux-design), checked 2026-12-13. Public course-level mapping, original evidence checks.

| Course | Learning outcome | Evidence |
|---|---|---|
| 1. [Foundations of User Experience (UX) Design](https://www.coursera.org/learn/foundations-user-experience-design) | User-centered, accessible and equitable design | Distinguish user goal, designer preference and evidence |
| 2. [Start the UX Design Process: Empathize, Define, and Ideate](https://www.coursera.org/learn/start-ux-design-process) | Understand users, define problems, generate alternatives | Convert mobile difficulty into a researchable problem, not an assumed feature |
| 3. [Build Wireframes and Low-Fidelity Prototypes](https://www.coursera.org/learn/wireframes-low-fidelity-prototypes) | Model task flow before visual polish | Draw select → review → confirm with back/cancel/error states |
| 4. [Conduct UX Research and Test Early Concepts](https://www.coursera.org/learn/conduct-ux-research) | Plan tests, observe behavior and synthesize findings | Apply the supplied independent-completion rule to each participant |
| 5. [Create High-Fidelity Designs and Prototypes in Figma](https://www.coursera.org/learn/high-fidelity-designs-prototype) | Detailed interactive design and iteration | Specify a visible/focusable confirmation action without an account |
| 6. [Build Dynamic User Interfaces (UI) for Websites](https://www.coursera.org/learn/responsive-web-design-adobe-xd) | Adapt website interfaces and interactions | Describe responsive layout, focus order and error recovery |
| 7. [Design a User Experience for Social Good & Prepare for Jobs](https://www.coursera.org/learn/ux-design-jobs) | Integrate inclusive design and present a portfolio | Produce a case study with limits and next research needs |
| 8. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional applications, skills/resume and interview work | Present synthetic research honestly |

Old URL slugs are identifiers, not current software requirements. Actual platform tool/access requirements must be checked before subscribing.

## Starter fixture: fictional report-download prototype

Task: download a report with a chosen date range. No real participants or research data.

```csv
participant,device,completed,assisted,observed_problem
D1,desktop,true,false,none
D2,desktop,true,false,none
D3,desktop,true,false,none
D4,desktop,true,false,none
D5,desktop,true,false,none
M1,mobile,true,false,none
M2,mobile,true,false,none
M3,mobile,true,false,none
M4,mobile,false,false,confirm action below visible area
M5,mobile,false,false,unclear validation message
```

Contract: pilot gate is **at least 80% independent completion in each device group**, not overall only. Independent means completed=true and assisted=false. Researcher may propose/test a prototype but the product owner authorizes release. This small convenience sample does not establish population success rates or accessibility certification. Never infer a disability from a device label.

## Worked example with intermediate results

1. **Define the problem:** two mobile attempts fail; observations suggest visibility and error communication. They do not prove all mobile users share the same cause.
2. **Calculate correctly:** desktop=5/5=**100%**; mobile=3/5=**60%**; overall=8/10=**80%**.
3. **Intermediate decision:** aggregate passes 80%, but the required mobile group fails. **Do not release under this gate.**
4. **Propose changes:** make the confirmation action discoverable without obscuring content, retain meaningful focus order, show the error adjacent to the relevant field and explain how to fix it. Draw review/back/cancel and invalid-date states, not only the happy path.
5. **Plan evidence:** retest the affected tasks with appropriate participants and input methods; observe, do not lead. Preserve original failures and distinguish hypothesis from measured improvement.

The next version is a proposal until tested. A polished mock-up is not evidence that the revised workflow is usable.

## Changed-condition retry

**Only new observation:** in a repeat attempt, M4 reaches confirmation after a facilitator points to it; record `completed=true, assisted=true`. M5 still fails. Other rows and the pilot gate remain.

**Try:** Has mobile independent completion improved?

**Explained answer:** no. Mobile *raw* completion is 4/5=80%, but independent completion remains **3/5=60%**. Overall raw completion is 9/10=90%; neither aggregate establishes the required subgroup result. Assistance is useful diagnostic evidence, not permission to change the success definition after seeing results.

## Cumulative mixed-stage exercise

Prepare a one-page design case: user goal, problem statement, two alternative wireframes, chosen rationale, test script, results and release decision. Include keyboard navigation, understandable error text and a no-download/cancel recovery path. Can you claim screen-reader support from these device-only records?

**Expected answer:** no assistive-technology evidence was supplied. Describe it as a new test need, not a pass or inferred failure. Keep the mobile gate failed for the supplied results. The case study should explicitly label observations, hypotheses and untested changes. A useful script says “download the December report” rather than “tap the hidden button at the bottom,” which would contaminate independent completion.

## Days 1/7/30 and readiness

- **Day 1:** draw the task and error states from memory; compute the three baseline rates.
- **Day 7:** solve the assistance retry blind and explain why raw and independent completion differ.
- **Day 30:** rebuild the case study and identify one missing accessibility test without pretending it ran.
- **Question:** Does 80% overall authorize this pilot release? **Answer:** no; the stated gate applies separately to each device group.
- **Question:** Is a high-fidelity prototype proof of usability? **Answer:** no; it is an artifact to test.

Keep original sketches, findings and revisions. Progress means another reader can follow evidence → design hypothesis → test → decision, not a platform award, professional accessibility audit or user acceptance.
