# Claude Associate Foundations: from a task to a checked workflow

**Target:** CCAO-F, official July 2026 blueprint. This is an original study route,
not official training, recalled exam material or a guarantee of passing.
Partner eligibility and theUSD 99 examination are separate from free learning.
No account, assessment or paid model use was performed while authoring.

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
    R01["0. Start here, including when you have forgotten everything"]
    R02["1. Frame the request and decompose the work"]
    R03["2. Validate and adapt the output"]
    R04["3. Choose product, model and context deliberately"]
    R05["4. Integrate and maintain the workflow"]
    R06["5. Apply governance and diagnose failures"]
    R07["6. Blueprint-to-evidence map"]
    R08["7. Original practice and returning-reader revision"]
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
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-including-when-you-have-forgotten-everything"
    click R02 "#1-frame-the-request-and-decompose-the-work"
    click R03 "#2-validate-and-adapt-the-output"
    click R04 "#3-choose-product-model-and-context-deliberately"
    click R05 "#4-integrate-and-maintain-the-workflow"
    click R06 "#5-apply-governance-and-diagnose-failures"
    click R07 "#6-blueprint-to-evidence-map"
    click R08 "#7-original-practice-and-returning-reader-revision"
```

**Text route and direct section links:**

1. [0. Start here, including when you have forgotten everything](#0-start-here-including-when-you-have-forgotten-everything)
2. [1. Frame the request and decompose the work](#1-frame-the-request-and-decompose-the-work)
3. [2. Validate and adapt the output](#2-validate-and-adapt-the-output)
4. [3. Choose product, model and context deliberately](#3-choose-product-model-and-context-deliberately)
5. [4. Integrate and maintain the workflow](#4-integrate-and-maintain-the-workflow)
6. [5. Apply governance and diagnose failures](#5-apply-governance-and-diagnose-failures)
7. [6. Blueprint-to-evidence map](#6-blueprint-to-evidence-map)
8. [7. Original practice and returning-reader revision](#7-original-practice-and-returning-reader-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Start here, including when you have forgotten everything

A **prompt** is the request and instructions you give the model. A **model**
generates a response; it is not an authoritative database. **Context** is the
information available for this response, not an assurance of permanent memory.
A **Project** groups instructions and reference knowledge. An **Artifact** is
a separate working output such as a document. A **connector** provides an
authorized route to another system. **Validation** checks a claim against
evidence. **Governance** is the policy deciding what the workflow may do.

Rebuild this small chain on paper before each study session:

`business need -> allowed source -> bounded request -> checked draft -> owner approval`

The arrow after a draft is essential. Fluent writing is not proof of accuracy.
If you cannot explain the chain, repeat the next paper task before advancing.

## 1. Frame the request and decompose the work

Start with a fictional event: a workshop is on 18 December at 14:00, has 20 places,
and registration closes 16 December. The task is an 80-word announcement for
colleagues. Identify the audience, supplied facts, length, output format and
missing information before writing a prompt. Do not invent a registration URL.

For a larger job, separate gathering approved facts, drafting and checking.
Each step has an input and a visible result. Brainstorming can deliberately
produce speculative options; research and a final announcement must distinguish
facts from suggestions. An analysis request should ask for comparisons and
evidence, not only polished prose.

**Checkpoint:** produce two prompts, one vague and one with facts, boundaries
and acceptance checks. Explain why adding adjectives such as"excellent" does
not replace an exact date check. Revise a failed prompt by naming its specific
failure, not by asking the model to"try harder."

## 2. Validate and adapt the output

Create a claim ledger with columns for the draft's claim, its source, its
status and the needed action. Compare dates and numbers with the timetable.
A plausible invented URL is a hallucination even if the rest is correct.
Two sources disagreeing is an unresolved conflict, not permission to pick the
more convenient value.

Check completeness as well as correctness: a draft can contain no false
sentences yet omit the deadline. Examine whether language excludes an audience
or makes unsupported assumptions. Then rewrite the same checked facts for a
new starter and for an organizer. Keep source facts stable while changing
vocabulary and detail.

Use inline text for a short answer, an Artifact for a document being iterated,
and a table or structured data when values must be compared. A different
format does not validate its contents.

**Checkpoint:** explain why self-reported model confidence, nicer formatting
and asking the same ungrounded question twice are not independent fact checks.
Sensitive legal, medical or consequential decisions require appropriate human
expertise and organizational policy, not autonomous reliance on a draft.

## 3. Choose product, model and context deliberately

Chat suits a small conversation. A Project can hold reusable instructions and
approved references. Research and connectors may help acquire evidence when
access and organizational rules allow it. They do not automatically make every
retrieved statement trustworthy. Check current feature and plan availability
rather than assuming every paid feature is included in free preparation.

Compare Haiku, Sonnet and Opus through the task's quality, speed and cost
requirements, using the current documentation rather than a permanent ranking.
Measure a representative task before increasing model cost. A simple draft may
not need the most expensive reasoning; a difficult task still requires evidence
and review on the strongest model.

When a conversation grows, preserve the exact facts and outstanding questions
in a short handoff. Restart when stale or contradictory context outweighs its
benefit. A summary is useful only if it preserves important dates, constraints
and source links. Do not assume a new conversation remembers the old one.

**Checkpoint:** summarize the fictional event in five lines, close the original
notes, and reconstruct the task. If the deadline is lost, repair the handoff.

## 4. Integrate and maintain the workflow

Draw the current manual process first: who supplies facts, who drafts, who checks
and who publishes. Choose a measurable improvement such as fewer missing
deadlines, not"add AI." Place Claude where it helps and keep an accountable owner
at the publishing boundary. Explain to stakeholders both the time saved and
the remaining validation work.

Configure Project instructions for the audience, permitted knowledge and output
checks. Keep a source register with an owner and last-checked date. Updating a
policy document requires revisiting dependent instructions and examples; storing
an old document successfully does not make it current. A connector's access
should be limited to what this workflow actually needs.

**Changed-condition retry:** the event moves to 19 December, but an uploaded
draft still says 18 December. Identify the authoritative update, replace the stale
reference and regenerate only after the conflict is resolved. Preserve the
change in the source register. Merely adding"be accurate" leaves the cause intact.

## 5. Apply governance and diagnose failures

Classify information before entering it into a product. Public fictional event
details are different from personal account records or confidential contracts.
Follow approved handling, access and retention rules. Removing a name alone
may not make a record anonymous. If the use is prohibited, neither a connector
nor a prompt requesting secrecy creates permission.

Separate a poor result into missing facts, conflicting instructions, unsuitable
feature/model, context loss or an inappropriate use case. Repair the identified
cause and compare the changed result with the same checks. Track both effort
and outcome quality; a faster unchecked answer is not a successful optimization.

**Escalation exercise:** an organizer asks for a binding interpretation of a new
regulation. Draft the question for the qualified policy owner and attach the
verified source and uncertainty. The correct action is not to convert the
model's confidence into legal authority.

## 6. Blueprint-to-evidence map

| Official domain | Weight | Evidence to produce in this route |
|---|---:|---|
| Prompting and Task Execution |14%|Section 1: structured prompts, decomposition, iteration and task-specific prompting|
| Output Evaluation and Validation |21%|Section 2: accuracy/completeness ledger, hallucination/bias checks, independent verification, human review, audience adaptation and output formats|
| Product and Model Selection |12%|Section 3: product/model comparison and context restart/summary decision|
| Workflow Integration and Solution Design |16%|Section 4: requirements, research/planning, redesigned process, iteration and stakeholder explanation|
| Configuration and Knowledge Management |12%|Section 4: Project instructions, uploads/connectors, instruction placement and maintained references|
| Governance, Risk, and Responsible Use |15%|Section 5: allowed-use decision, privacy/policy controls and ethical considerations|
| Troubleshooting and Optimization |10%|Section 5: cause-specific correction and measured feedback loop|

Use the full official objective list linked in [SOURCES](SOURCES.md) as the final
self-assessment. This map is a teaching index, not proof that reading equals
competence or that a professional workplace workflow has been executed.

## 7. Original practice and returning-reader revision

**Question:** a checked announcement becomes inaccurate after an organizer changes
the time. Should you switch to a larger model, preserve the old draft, or repair
the source and rerun validation?

**Answer:** repair the source and rerun validation. Model capability does not
resolve contradictory event facts. Confirm the new time with the accountable
owner, update the reference and check every dependent sentence.

**Question:** the draft accurately includes every fact but is incomprehensible
to a new colleague. Is the task complete?

**Answer:** no. Validation includes suitability for the intended audience.
Rewrite and check that the simpler wording has not changed the facts.

Suggested revision, not an official timetable: at the end of day 0, reproduce
the five-stage chain without notes. On day 1, rebuild the claim ledger. On day 3,
repeat the changed-date task from scratch. On day 7, diagnose one failure from
each cause in section 5. On day 14, explain all seven domains to someone unfamiliar
with Claude, then revisit the weakest evidence rather than rereading everything.

Before booking, recheck partner eligibility, current blueprint, fee, identification,
delivery and source conflicts. Passing this project's exercises is not an award.
