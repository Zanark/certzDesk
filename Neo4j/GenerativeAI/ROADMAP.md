# Learning roadmap — Neo4j & Generative AI Certification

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
    R04["Stage 1 — RAG and failure decomposition"]
    R05["Stage 2 — Embeddings and vector indexes"]
    R06["Stage 3 — Knowledge graphs and construction"]
    R07["Stage 4 — neo4j-graphrag pipeline and retrieval"]
    R08["Stage 5 — MCP tools and evaluation"]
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
    click R04 "#stage-1--rag-and-failure-decomposition"
    click R05 "#stage-2--embeddings-and-vector-indexes"
    click R06 "#stage-3--knowledge-graphs-and-construction"
    click R07 "#stage-4--neo4j-graphrag-pipeline-and-retrieval"
    click R08 "#stage-5--mcp-tools-and-evaluation"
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
4. [Stage 1 — RAG and failure decomposition](#stage-1--rag-and-failure-decomposition)
5. [Stage 2 — Embeddings and vector indexes](#stage-2--embeddings-and-vector-indexes)
6. [Stage 3 — Knowledge graphs and construction](#stage-3--knowledge-graphs-and-construction)
7. [Stage 4 — neo4j-graphrag pipeline and retrieval](#stage-4--neo4j-graphrag-pipeline-and-retrieval)
8. [Stage 5 — MCP tools and evaluation](#stage-5--mcp-tools-and-evaluation)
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

Start with graph nodes/relationships, basic Cypher and Python functions. A token is a model input/output fragment; an embedding is a numerical representation used for similarity; retrieval supplies evidence without retraining the model.

- **RAG:** retrieve relevant evidence, then generate an answer from it.
- **Knowledge graph:** entities and relationships representing stated facts.
- **Vector search:** finding nearby embeddings under a chosen similarity measure.
- **GraphRAG:** retrieval using graph structure, often with vector/text search.
- **Grounding:** linking claims to supplied evidence.
- **Retriever:** the component selecting evidence.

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
| RAG and failure decomposition | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/genai-fundamentals) |
| Embeddings and vector indexes | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/llm-vectors-unstructured) |
| Knowledge graphs and construction | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/llm-knowledge-graph-construction) |
| neo4j-graphrag pipeline and retrieval | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/genai-graphrag-python) |
| MCP tools and evaluation | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://graphacademy.neo4j.com/courses/genai-mcp-neo4j-tools) |

## Stage 1 — RAG and failure decomposition

**Why it works:** An answer can fail because evidence is absent, retrieval misses it, context construction drops it or generation misstates it. Diagnose the layer before changing model size or prompt length.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/genai-fundamentals).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Classify a missing document, a low-ranked relevant chunk and a contradicted answer into those layers.

**Expected evidence and feedback:** Choose ingestion repair, retrieval adjustment or generation/evaluation repair respectively.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Embeddings and vector indexes

**Why it works:** Index dimensions must match embedding output; query and stored embeddings need compatible models and preprocessing. Similarity indicates related representation, not truth or authorization.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/llm-vectors-unstructured).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Explain why a 384-dimensional query cannot be meaningfully compared in an incompatible 1536-dimensional index.

**Expected evidence and feedback:** Use a compatible embedding/index setup and keep access filtering separate from similarity.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Knowledge graphs and construction

**Why it works:** Extract entities, resolve identity and preserve provenance. An LLM-proposed relationship is a candidate fact until checked; graph storage does not make it reliable.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/llm-knowledge-graph-construction).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Represent two fictional service documents disagreeing about ownership, each with a date and source.

**Expected evidence and feedback:** Preserve both claims and their provenance instead of overwriting one with an unsupported merged fact.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — neo4j-graphrag pipeline and retrieval

**Why it works:** Separate ingestion, indexes, retriever, evidence assembly and model call. The official package provides graph/vector retrieval components, but configuration and evaluation remain the architect's work.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/genai-graphrag-python).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Draw a vector seed retrieval followed by a bounded graph expansion for dependency context.

**Expected evidence and feedback:** Bound expansion so high-degree nodes do not flood context with irrelevant or unauthorized data.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — MCP tools and evaluation

**Why it works:** An MCP tool exposes controlled retrieval capability; it is not a reason to grant arbitrary write queries. Evaluate citation correctness, answerability, access isolation and retrieval coverage.

**Primary study:** [Issuer learning route / relevant official manual](https://graphacademy.neo4j.com/courses/genai-mcp-neo4j-tools).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Specify a read-only lookup tool and three tests: supported answer, absent answer and wrong-tenant request.

**Expected evidence and feedback:** The tool cites known evidence, abstains on absence and rejects cross-tenant access.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

A fictional runbook asks which team owns the database used by Service A. Vector retrieval finds A's runbook, then a bounded graph traversal follows A -> USES -> Database B -> OWNED_BY -> Team T. Return that chain with source/version evidence. A plain semantic match to a similar service name would not establish the ownership relationship.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now the graph contains an old Team T claim and a newer approved Team U claim. Add valid-time/provenance handling and retrieve the applicable claim; do not assume the highest-similarity chunk is current. If approval status is missing, present the conflict rather than silently choosing a team. GraphRAG adds structure, not guaranteed truth.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Is high vector similarity sufficient for a cited ownership answer?

**Explained answer:** No. It finds related content; ownership needs the correct entity, relationship, current source and access scope.

### Question 2

Does GraphRAG remove the need for evaluations?

**Explained answer:** No. Extraction, entity resolution, retrieval and generation can each fail. Test them separately and end to end.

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

Official vendor certification exam: 50 questions, 60 minutes, 80% pass threshold. Public card names RAG, vector search, knowledge graphs, neo4j-graphrag and MCP tools; common hub exam rules apply.

Compare [OpenAI API pathway](../../OpenAI/APIPathway/README.md); learn integration protocol separately in [MCP fundamentals](../../HuggingFace/MCPFundamentals/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
