# A schedule is a model of promises and constraints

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
    R01["Local prerequisite and refresher"]
    R02["Actual course-to-outcome map"]
    R03["Starter fixture: a fictional reporting pilot"]
    R04["Annotated worked example"]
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
    click R01 "#local-prerequisite-and-refresher"
    click R02 "#actual-course-to-outcome-map"
    click R03 "#starter-fixture-a-fictional-reporting-pilot"
    click R04 "#annotated-worked-example"
    click R05 "#changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#days-1730-and-readiness"
```

**Text route and direct section links:**

1. [Local prerequisite and refresher](#local-prerequisite-and-refresher)
2. [Actual course-to-outcome map](#actual-course-to-outcome-map)
3. [Starter fixture: a fictional reporting pilot](#starter-fixture-a-fictional-reporting-pilot)
4. [Annotated worked example](#annotated-worked-example)
5. [Changed-condition retry](#changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Days 1/7/30 and readiness](#days-1730-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local prerequisite and refresher

A **project** is bounded work producing a defined outcome; **operations** keep an ongoing service running. **Scope** defines included work and exclusions. A **stakeholder** is affected by or can affect the project; the **sponsor** authorizes major business decisions. A **deliverable** is an output; an **acceptance criterion** says how it is approved.

A **dependency** says one activity needs another completed. A **critical path** is the longest duration dependency path under the supplied assumptions; delaying it delays the earliest finish. **Slack** is allowed delay without moving that finish. **Risk** is uncertainty with potential impact; an **issue** has already occurred. **Agile** favors iterative delivery and learning; **Scrum** provides roles, events and artifacts for a particular iterative approach. Neither word removes approvals or makes capacity unlimited.

Returning reader: two three-day tasks can take three days in parallel only if dependencies and resources permit. A diagram without staffing assumptions is not a trustworthy schedule.

## Actual course-to-outcome map

[Seven displayed courses](https://www.coursera.org/professional-certificates/google-project-management), 2026-12-13; course-level map and original artifacts.

| Course | Outcome | Local artifact |
|---|---|---|
| 1. [Foundations of Project Management](https://www.coursera.org/learn/project-management-foundations) | Project lifecycle, roles and delivery approaches | State goal, sponsor and what the pilot excludes |
| 2. [Project Initiation: Starting a Successful Project](https://www.coursera.org/learn/project-initiation-google) | Charter, goals, stakeholders and scope | Define acceptance and the sponsor's decision rights |
| 3. [Project Planning: Putting It All Together](https://www.coursera.org/learn/project-planning-google) | Tasks, schedule, dependencies, resources and risk | Calculate earliest finish and risk response |
| 4. [Project Execution: Running the Project](https://www.coursera.org/learn/project-execution-google) | Track progress, quality, communication and change | Write the changed-condition escalation and decision log |
| 5. [Agile Project Management](https://www.coursera.org/learn/agile-project-management) | Agile/Scrum roles, events and artifacts | Break feedback into a prioritized backlog without relabeling mandatory acceptance as optional |
| 6. [Capstone: Applying Project Management in the Real World](https://www.coursera.org/learn/applying-project-management) | Integrate charter, planning, execution and closeout | Produce the cumulative sponsor handoff |
| 7. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional applications, skills, resume and interviews | Describe this fictional planning exercise honestly |

## Starter fixture: a fictional reporting pilot

```csv
task,duration_workdays,predecessors,owner
A,2,none,Analyst
B,3,A,Engineer
C,2,A,Reviewer
D,1,B+C,Sponsor
```

Contract: duration is working time, task starts only when predecessors finish, Engineer and Reviewer are separate available people, no holidays, no overtime, no partial overlap with D. Start is time 0. Sponsor wants approval at time 6. Scope is one pilot report; production deployment is excluded. D is acceptance, not optional administration. Sponsor alone can approve a scope/date change; the planner may propose options.

## Annotated worked example

1. **Initiate:** goal is an accepted pilot report, not a production launch. Acceptance requires B and C evidence and sponsor review D.
2. **Forward pass:** A starts 0, finishes 2. B starts 2, finishes 5. C starts 2, finishes 4. D starts max(5,4)=5, finishes **6**.
3. **Intermediate path table:** A→B→D = 2+3+1=**6**; A→C→D = 2+2+1=**5**. Critical path is A–B–D; C has one day of slack under these assumptions.
4. **Risk register:** if the reviewer is unavailable, C can consume slack and then delay acceptance. Record owner, trigger, impact and response; do not pretend parallelism solves missing capacity.
5. **Communication:** “Earliest modeled acceptance is day 6, conditional on staffing/durations. No contingency remains on the critical path.” A plan is not a guaranteed promise.

## Changed-condition retry

**Only change:** C now requires **4** workdays because review scope increased. Staffing, dependencies, no-overtime rule and sponsor date request remain unchanged.

**Try:** Can the planner still commit to day 6?

**Explained answer:** C now finishes at 6, D starts at 6 and ends **7**. A→C→D becomes critical at 7; B finishes at 5 with one day slack. Escalate a one-day conflict. Present options: sponsor-approved date movement, approved reduction of review scope if lawful/acceptable, or an explicitly resourced alternative whose feasibility is checked. Do not remove D, overlap it secretly or declare overtime without approval.

## Cumulative mixed-stage exercise

Use the changed case. Prepare a short charter, dependency schedule, two-entry risk log, change request and closeout checklist. The sponsor asks for a production rollout as well, “without moving the date.” What should a Scrum backlog do here?

**Expected answer:** record production as a new requested deliverable with dependencies, acceptance and risk; assess it, do not silently include it. A backlog can expose scope and prioritize authorized increments, but cannot make the added work costless or override the sponsor's original pilot boundary. The current model already needs day 7. Closeout needs actual acceptance evidence, outstanding issues/owners and handoff, not only tasks marked complete.

Two useful risk entries: review availability/duration; unclear production acceptance. An issue entry is the already-known review increase. Keep those different.

## Days 1/7/30 and readiness

- **Day 1:** redraw dependencies and calculate the two baseline paths without looking.
- **Day 7:** solve C=4 and explain why the critical path changes.
- **Day 30:** rebuild the cumulative change request, separating requested date from feasible estimate and authorized commitment.
- **Question:** Is a critical path always the same? **Answer:** no; durations/dependencies/resources can change it.
- **Question:** Can Agile remove required acceptance? **Answer:** no; delivery method does not confer authority to remove a control.

Keep first estimates and corrected assumptions. Move on when a reader can reproduce the schedule and identify who may change which promise. This is not a real project delivery, platform completion or external professional certification.
