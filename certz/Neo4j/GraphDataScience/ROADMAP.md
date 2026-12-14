# Learning roadmap — Neo4j Graph Data Science Certification

[Award, price and access](README.md) | [Source register](SOURCES.md)

> Award type: **professional_certification**. This is an original teaching route based on the public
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
    R04["Stage 1 — GDS library and workflow"]
    R05["Stage 2 — Projection design and orientation"]
    R06["Stage 3 — Algorithm selection and interpretation"]
    R07["Stage 4 — Execution modes and results"]
    R08["Stage 5 — Memory, cleanup and reproducibility"]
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
    click R04 "#stage-1--gds-library-and-workflow"
    click R05 "#stage-2--projection-design-and-orientation"
    click R06 "#stage-3--algorithm-selection-and-interpretation"
    click R07 "#stage-4--execution-modes-and-results"
    click R08 "#stage-5--memory-cleanup-and-reproducibility"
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
4. [Stage 1 — GDS library and workflow](#stage-1--gds-library-and-workflow)
5. [Stage 2 — Projection design and orientation](#stage-2--projection-design-and-orientation)
6. [Stage 3 — Algorithm selection and interpretation](#stage-3--algorithm-selection-and-interpretation)
7. [Stage 4 — Execution modes and results](#stage-4--execution-modes-and-results)
8. [Stage 5 — Memory, cleanup and reproducibility](#stage-5--memory-cleanup-and-reproducibility)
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

Learn nodes, relationships, direction and properties first. Refresh Cypher MATCH/RETURN and numeric averages. Recommended courses are not formal requirements. Algorithms are repeatable procedures; a projection is the analytic graph selected from stored data.

- **Projection:** an in-memory analytic view with selected nodes, relationships and properties.
- **Centrality:** a family of measures of structural importance.
- **Community:** a set of nodes grouped by a structural criterion.
- **Path finding:** finding routes under stated direction/weight rules.
- **Graph catalog:** the managed collection of analytic graph projections.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

Start with a paper graph: Service A DEPENDS_ON Service B; Service B OWNED_BY Team T. Nodes are A, B and T; relationship types tell you what each arrow means; properties hold IDs or names. MATCH (a:Service)-[:DEPENDS_ON]->(b:Service) describes a directed pattern, and RETURN b.name asks for the matched dependency's name. This is a reading exercise: no database is installed or queried. For analytics or retrieval, choosing the wrong direction or source version can make a syntactically valid answer wrong.

```text
Business question -> stable entity identities -> correctly directed graph -> query/projection/retrieval -> checked interpretation
```

**Teach-back:** In the paper graph, does B depend on A simply because A depends on B?

**Feedback:** No. Direction is part of the fact. Follow the stored meaning; do not make a dependency undirected merely because a path would then exist.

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
| GDS library and workflow | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/gds-fundamentals) |
| Projection design and orientation | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://neo4j.com/docs/graph-data-science/current/management-ops/) |
| Algorithm selection and interpretation | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://neo4j.com/docs/graph-data-science/current/algorithms/) |
| Execution modes and results | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://neo4j.com/docs/graph-data-science/current/common-usage/) |
| Memory, cleanup and reproducibility | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://neo4j.com/docs/graph-data-science/current/production-deployment/) |

## Stage 1 — GDS library and workflow

**Why it works:** Separate stored graph data from a projected analytic graph. Select the question first, project necessary properties, estimate resources, run an algorithm, inspect results and clean up.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/gds-fundamentals).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Draw a dependency graph and identify which node and relationship types are needed for an outage-impact question.

**Expected evidence and feedback:** Exclude irrelevant personal attributes and explain the resource/scope benefit.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Projection design and orientation

**Why it works:** Directed and undirected projections answer different questions. Filters, weights and missing-property defaults can change results even when the algorithm name stays the same.

**Primary study:** [Issuer learning route / relevant official manual](https://neo4j.com/docs/graph-data-science/current/management-ops/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Compare A -> B -> C with its undirected version for a route from C to A.

**Expected evidence and feedback:** The directed path does not exist; making it undirected invents reverse reachability.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Algorithm selection and interpretation

**Why it works:** Use centrality for structural influence, community detection for grouping, similarity for comparable neighborhoods and path finding for routes. A high score is a structural measurement, not causation or moral importance.

**Primary study:** [Issuer learning route / relevant official manual](https://neo4j.com/docs/graph-data-science/current/algorithms/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Choose between a shortest-path question and 'which service connects many dependency chains?'.

**Expected evidence and feedback:** Choose a path method for the first and justify a centrality measure for the second.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Execution modes and results

**Why it works:** Statistics summarize a run; streaming inspects outputs; mutate stores properties in the projected graph; write persists results to the database. Check the actual algorithm's supported modes.

**Primary study:** [Issuer learning route / relevant official manual](https://neo4j.com/docs/graph-data-science/current/common-usage/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Choose an inspection mode before persisting a newly computed service-risk score.

**Expected evidence and feedback:** Exploratory results are reviewed before a write changes durable data.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Memory, cleanup and reproducibility

**Why it works:** Large projections and algorithms consume memory; stale projections may omit new data. Record filters, orientation, versions and timestamps; drop projections after their intended use.

**Primary study:** [Issuer learning route / relevant official manual](https://neo4j.com/docs/graph-data-science/current/production-deployment/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Document a projection built before a newly added dependency and predict the resulting analysis gap.

**Expected evidence and feedback:** Rebuild or update the projection as supported, and label the old result with its snapshot time.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

Use this complete fictional directed route graph. Each arrow is a permitted
forward route; its number is **latency in milliseconds (ms)**, not distance in
metres or a count of connections.

```text
             10 ms
         A ----------> D
          \            ^
        2 ms\          | 2 ms
             v         |
              B -------+
```

The edge records are `A -> D: 10`, `A -> B: 2`, `B -> D: 2`. There are no other
edges and no implied reverse connections. To answer "reach D from A using the
fewest hops," ignore the latency values and count arrows:

| Candidate route | Hop count | Total recorded latency |
| --- | --- | --- |
| A -> D | 1 | 10 ms |
| A -> B -> D | 2 | 2 + 2 = 4 ms |

**Worked result:** a minimum-hop search returns **A -> D**, since one hop is
fewer than two. The 10 ms label is not a reason to reject it under that objective.
Project the directed edges and inspect this expected result before interpreting
a larger graph's output. Direction, included edges and objective are part of the
question; a syntactically valid algorithm call cannot decide them for you.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Keep **exactly the same graph**, but change the objective to "reach D from A with
the minimum total latency." Try adding the weights before reading the result.

**Explained retry:** A -> D costs **10 ms**; A -> B -> D costs **2 + 2 = 4 ms**.
The weighted result is therefore **A -> B -> D**, despite its two hops. The
minimum-hop answer is still correct for the earlier question, but wrong for this
new one. A weighted shortest-path method appropriate for nonnegative weights,
such as Dijkstra's algorithm, would optimize the latency sum in this fixture.
Do not silently treat an absent latency as zero or reverse the arrows.

**One further check:** if only `B -> D` changes to **20 ms**, the two-hop route
costs **22 ms**, so the weighted winner becomes **A -> D at 10 ms**. Weighted
search does not mean "prefer more hops"; it means minimize the stated cost.
Missing or negative weights require checking the selected algorithm's assumptions
and handling the input deliberately. This arithmetic is paper practice, not an
executed GDS projection or an issuer assessment result.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does a high centrality score prove a service caused an incident?

**Explained answer:** No. It identifies structural position under a chosen projection and algorithm. Causation needs operational evidence.

### Question 2

Why can a fresh database contain a stale GDS result?

**Explained answer:** The analytic projection may be an older snapshot. Record construction time and refresh behavior separately from database update time.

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

Official vendor certification exam: 50 questions, 60 minutes, 80% pass threshold on the public card. The hub's common exam/retake rules apply; no separate prerequisite certification was stated.

Refresh [Cypher/modeling](../CertifiedProfessional/README.md); connect analytics to retrieval with [GraphRAG](../GenerativeAI/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
