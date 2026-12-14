# Learning roadmap — Neo4j Certified Professional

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
    R04["Stage 1 — Property graphs and data modeling"]
    R05["Stage 2 — Cypher patterns and query meaning"]
    R06["Stage 3 — Importing and identity"]
    R07["Stage 4 — Indexes, constraints and query behavior"]
    R08["Stage 5 — Driver development and transactions"]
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
    click R04 "#stage-1--property-graphs-and-data-modeling"
    click R05 "#stage-2--cypher-patterns-and-query-meaning"
    click R06 "#stage-3--importing-and-identity"
    click R07 "#stage-4--indexes-constraints-and-query-behavior"
    click R08 "#stage-5--driver-development-and-transactions"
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
4. [Stage 1 — Property graphs and data modeling](#stage-1--property-graphs-and-data-modeling)
5. [Stage 2 — Cypher patterns and query meaning](#stage-2--cypher-patterns-and-query-meaning)
6. [Stage 3 — Importing and identity](#stage-3--importing-and-identity)
7. [Stage 4 — Indexes, constraints and query behavior](#stage-4--indexes-constraints-and-query-behavior)
8. [Stage 5 — Driver development and transactions](#stage-5--driver-development-and-transactions)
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

Recommended courses: Neo4j fundamentals, Cypher, modeling, importing and drivers. The FAQ says prerequisite courses are not mandatory. A graph stores entities as nodes and relationships as connections; both may have properties.

- **Node:** an entity such as a service.
- **Relationship:** a directed typed connection such as DEPENDS_ON.
- **Property:** a stored attribute such as service_id.
- **Cypher:** Neo4j's declarative graph query language.
- **Index:** a structure that accelerates selected lookups.
- **Constraint:** an enforced data rule.
- **MERGE:** a Cypher operation matching a specified pattern or creating the missing pattern; not a general duplicate-cleaning algorithm.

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
| Property graphs and data modeling | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/modeling-fundamentals) |
| Cypher patterns and query meaning | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/cypher-fundamentals) |
| Importing and identity | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/importing-fundamentals) |
| Indexes, constraints and query behavior | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/cypher-indexes-constraints) |
| Driver development and transactions | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/drivers-python) |

## Stage 1 — Property graphs and data modeling

**Why it works:** Model a fact where it belongs. A service's owner is an entity when owners have their own attributes and relationships; a simple label may suffice for a fixed scalar.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/modeling-fundamentals).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Draw Service A -> DEPENDS_ON -> Service B and Team T -> OWNS -> Service B.

**Expected evidence and feedback:** Identify why duplicating team email on every service creates update inconsistency.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Cypher patterns and query meaning

**Why it works:** MATCH describes a pattern to find; WHERE filters; RETURN shapes results. Relationship direction and path length change which facts are returned.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/cypher-fundamentals).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Read MATCH (a:Service)-[:DEPENDS_ON]->(b:Service) RETURN a.name, b.name against the drawn two-service graph.

**Expected evidence and feedback:** Predict one A,B row rather than B,A; do not treat dependency direction as automatically symmetric.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Importing and identity

**Why it works:** Stable identifiers prevent duplicate entities; repeatable ingestion should preserve intended identity. MERGE does not magically clean ambiguous source records without a sound key and constraints.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/importing-fundamentals).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Import the same service_id twice on paper, once with a renamed display name.

**Expected evidence and feedback:** Keep one identity with an updated name, not two nodes accidentally keyed by display text.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Indexes, constraints and query behavior

**Why it works:** Indexes speed appropriate lookups; constraints enforce correctness properties such as unique IDs. An index alone cannot make a mistaken model semantically correct.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/cypher-indexes-constraints).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Explain why finding a service by ID benefits from indexing and why duplicate IDs need an enforced uniqueness rule.

**Expected evidence and feedback:** Distinguish faster access from valid data; inspect a query plan before claiming a speedup.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Driver development and transactions

**Why it works:** Drivers connect application code to the database. Parameters keep query structure separate from user values; transactions define atomic groups of writes and retry boundaries.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/drivers-python).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Design a parameterized service lookup and a two-write ownership update that must commit together.

**Expected evidence and feedback:** An interrupted update cannot leave contradictory ownership records; retries avoid duplicate side effects.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

For a fictional blast-radius query, draw A DEPENDS_ON B and C DEPENDS_ON B. Asking 'what depends on B?' means following incoming dependency relationships, yielding A and C. Key services by stable IDs and parameterize the target. An index can find B efficiently, but it cannot correct a reversed dependency model.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now A is renamed and the import is replayed after an interrupted transaction. Use service_id, not name, for identity and make the write transaction retry-safe. If identity was keyed by name, the replay could create two A nodes and distort blast radius. Correct identity before trying to optimize the query.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does an index prevent duplicate service IDs?

**Explained answer:** Not necessarily. Use an appropriate uniqueness constraint; lookup performance and integrity are distinct concerns.

### Question 2

Does an open-book exam require no preparation?

**Explained answer:** No. The hour is limited. Practice finding relevant documentation and reasoning about patterns before attempting it.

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

Official vendor certification exam: 80 questions, 60 minutes, 80% to pass. The hub describes multiple choice/multi-select plus hands-on Cypher against a demo dataset; official Neo4j docs are permitted. Current hub says online-proctored; registration details remain untested.

Next: [Graph Data Science](../GraphDataScience/README.md) or [Neo4j & Generative AI](../GenerativeAI/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
