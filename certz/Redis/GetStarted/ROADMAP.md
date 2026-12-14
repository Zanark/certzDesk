# Learning roadmap — Get Started with Redis

[Award, price and access](README.md) | [Source register](SOURCES.md)

> Award type: **course_certificate**. This is an original teaching route based on the public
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
    R04["Stage 1 — Data structure server and keys"]
    R05["Stage 2 — Strings, hashes and simple records"]
    R06["Stage 3 — Lists, sets and sorted sets"]
    R07["Stage 4 — Caching, expiry and correctness"]
    R08["Stage 5 — Operations awareness and assessment"]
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
    click R04 "#stage-1--data-structure-server-and-keys"
    click R05 "#stage-2--strings-hashes-and-simple-records"
    click R06 "#stage-3--lists-sets-and-sorted-sets"
    click R07 "#stage-4--caching-expiry-and-correctness"
    click R08 "#stage-5--operations-awareness-and-assessment"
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
4. [Stage 1 — Data structure server and keys](#stage-1--data-structure-server-and-keys)
5. [Stage 2 — Strings, hashes and simple records](#stage-2--strings-hashes-and-simple-records)
6. [Stage 3 — Lists, sets and sorted sets](#stage-3--lists-sets-and-sorted-sets)
7. [Stage 4 — Caching, expiry and correctness](#stage-4--caching-expiry-and-correctness)
8. [Stage 5 — Operations awareness and assessment](#stage-5--operations-awareness-and-assessment)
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

No formal prerequisite credential is stated on the public University page. A key names a stored value; a data structure defines how values are organized and operated on; a cache is a faster reusable copy, not automatically the authoritative record.

- **Key:** a name identifying stored data.
- **TTL:** time to live before an entry expires.
- **Hash:** a record of named field-value pairs.
- **Set:** a collection of distinct members.
- **Sorted set:** distinct members ordered by score.
- **Persistence:** retaining/recovering data beyond memory loss under a chosen policy.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

A key-value example is public:policy:v3 -> 'approved fictional text'. SET would store a value; GET would read it; a TTL defines expiry. Here those names are only explanatory command vocabulary, not instructions to run a database. The authoritative source remains the approved policy document. A cache miss is absence in the cache, not evidence that the policy itself does not exist. Memory eviction and expiry can remove cached data before a later request, so the read path needs a safe fallback.

```text
Authorized request -> scoped/versioned key -> cache hit or source fallback -> validated response
```

**Teach-back:** A cache GET finds nothing. Does that prove the source document was deleted?

**Feedback:** No. Expiry, eviction, a different key or an unfilled cache can all cause a miss. Consult the authorized source and distinguish source-not-found from cache-not-found.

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
| Data structure server and keys | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://redis.io/docs/latest/develop/data-types/) |
| Strings, hashes and simple records | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://redis.io/docs/latest/develop/data-types/) |
| Lists, sets and sorted sets | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://redis.io/docs/latest/develop/data-types/) |
| Caching, expiry and correctness | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://university.redis.io/learningpath/14q8m6gilfwltm) |
| Operations awareness and assessment | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://university.redis.io/learningpath/14q8m6gilfwltm) |

## Stage 1 — Data structure server and keys

**Why it works:** Redis supports structured operations rather than only opaque strings. Choose a key naming scheme that separates tenants and data versions; a naming convention alone is not an authorization boundary.

**Primary study:** [Issuer learning route / relevant official manual](https://redis.io/docs/latest/develop/data-types/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Name fictional cached answers by tenant, document version and question identity.

**Expected evidence and feedback:** Two tenants asking the same words cannot accidentally reuse private answers.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Strings, hashes and simple records

**Why it works:** Use strings for a single encoded value and hashes for field-oriented records. Understand what an operation changes atomically instead of assuming a multi-command sequence is indivisible.

**Primary study:** [Issuer learning route / relevant official manual](https://redis.io/docs/latest/develop/data-types/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Represent a service status with name, state and last_checked fields.

**Expected evidence and feedback:** Explain whether callers need one snapshot value or individual field updates.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Lists, sets and sorted sets

**Why it works:** Lists preserve sequence, sets enforce uniqueness and sorted sets order by score. The right structure removes application-side bookkeeping but does not define business semantics for you.

**Primary study:** [Issuer learning route / relevant official manual](https://redis.io/docs/latest/develop/data-types/).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Choose structures for recent messages, unique active users and a scored work queue.

**Expected evidence and feedback:** List, set and sorted set respectively, with a stated ordering/uniqueness requirement.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Caching, expiry and correctness

**Why it works:** Cache-aside reads from cache, falls back to the source on miss and stores an expiring copy. A TTL bounds some staleness but does not guarantee immediate invalidation after a source update.

**Primary study:** [Issuer learning route / relevant official manual](https://university.redis.io/learningpath/14q8m6gilfwltm).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Trace miss -> source read -> cache fill -> hit -> source update before TTL.

**Expected evidence and feedback:** Predict the stale hit and propose invalidation/versioning for data that cannot tolerate it.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Operations awareness and assessment

**Why it works:** Memory limits, eviction, persistence and high availability affect whether data survives or is available. These are architecture extensions to the course's public core-concepts summary, not an asserted exhaustive assessment blueprint.

**Primary study:** [Issuer learning route / relevant official manual](https://university.redis.io/learningpath/14q8m6gilfwltm).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Separate a disposable cache from a durable work queue and write different loss/recovery expectations.

**Expected evidence and feedback:** Do not treat an expiring cache as the only copy of an irreplaceable business event.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

A fictional assistant repeatedly answers the same public policy question. Cache the answer with policy version v3 and a short TTL. On a hit, avoid recomputing; on a miss, read the approved source and produce a new answer. Include policy version because identical question text can need a different answer after a policy update. The performance gain comes from reuse; correctness still comes from source and invalidation design.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now answers depend on user entitlements. A global question-only key could disclose another user's information. Partition by authorized scope and version, and recheck authorization before using a cached result. If safe reuse cannot be established, bypass that cache. Faster wrong-tenant answers are a failure, not an optimization.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does a 60-second TTL guarantee a source update appears instantly?

**Explained answer:** No. A cached value can remain until expiry unless explicitly invalidated or versioned. Required freshness determines the strategy.

### Question 2

Does this certificate revive Redis Developer Certification?

**Explained answer:** No. Redis states that certification was deprecated in June 2024 with no planned replacement date. Course certificates continue separately.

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

Pass all required course/learning-path exams and quizzes at 80% or higher for a certificate of completion. The University FAQ says content viewing itself is no longer required. This is not the deprecated Redis Developer Certification.

Continue with [Neo4j modeling](../../Neo4j/CertifiedProfessional/README.md) for relational structure, or [OpenAI API pathway](../../OpenAI/APIPathway/README.md) for measured AI performance.
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
