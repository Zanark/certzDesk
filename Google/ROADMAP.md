# Choose a Google learning route from zero

[Google entry](README.md) | [Discovery evidence](SOURCES.md)

## Restart here, even if another roadmap explained this yesterday

A **system** is a collection of parts working together. A **request** asks it
to do something. **Data** is the information it reads or changes. A **model**
produces a prediction or generated content; it is only one part of an AI
application.

**Identity** tells the application who is acting. **Authorization** decides
what that identity may read or do. **Evaluation** compares actual behaviour
against supplied expected behaviour. **Operations** means keeping the service
working, noticing failures and recovering safely.

A **credential** records a particular award. An exam-based certification and
a course-completion certificate have different award requirements. Neither
proves that its holder can design every real system.

## Stage 1: explain one ordinary application

Use this supplied fictional library rather than inventing a project:

| Record | Content | Who may read it? |
|---|---|---|
| P1, version2 | Unopened books may be returned within14days | Public |
| S1, version1 | Exceptional refunds need a manager's case-specific approval | Staff |
| R17 | Case17 has no recorded refund | Staff handling case17 |

The application accepts a question, checks current permissions, retrieves
allowed evidence and produces an answer. A separate validated workflow is
responsible for any refund. A model does not grant itself approval.

**Worked example:** a public reader asks about day10. Retrieve P1 only.
"An unopened book can be returned within14days [P1v2]" is supported.
"All purchases have30days [P1v2]" is not: citing a source does not make the
claim agree with it. Do not expose S1 or change R17.

**Your output:** draw request -> identity/permissions -> permitted evidence ->
answer check. Draw refund execution on a separate branch after authorized
approval. Explain every arrow in ordinary language before selecting an exam.

## Stage 2: choose the missing capability, not the longest title

| If you cannot yet... | Learn this first | Evidence to carry forward |
|---|---|---|
| Explain how devices, files and a script work together | [Networking Basics](../Cisco/NetworkingBasics/README.md) and [start-from-zero foundations](../Azure/00_START_HERE.md) | Trace one input, one transformation and one output without unexplained acronyms |
| Explain where a cloud application runs and what it costs | [Google Cloud learning choices](../GoogleCloud/README.md), beginning with foundational concepts | A diagram containing compute, storage, network, identity and a cost boundary |
| Judge generated answers against permitted evidence | [AI fundamentals](../IBM/AIFundamentals/README.md), then the [architecture exercise](../ARCHITECT_PATH.md) | Two supplied questions, expected decisions and an explanation of one failure |
| Make a safe release and diagnose a timeout | [Delivery](../GitHub/README.md), [operations](../LinuxFoundation/README.md) and Stage3 below | An old/new version comparison, failure record and justified recovery decision |
| Compare several valid designs under constraints | [Architecture decision route](../ARCHITECT_PATH.md), then a relevant specialist | A decision record explaining the chosen tradeoff and rejected alternatives |

These are existing learning destinations, not a requirement to switch cloud
providers or buy their exams. Additional Google-family destinations are under
review and are not represented as released merely because this map exists.

### A small supplied design, before the larger linked routes

**Compute** runs instructions: here, one answer worker. **Storage** retains
records such as P1. A **network** carries messages between those components.
A **release** changes the application's version; it does not change P1's
policy version automatically. A **failure record** states an observed problem
without guessing its cause. A **constraint** is a condition the design must
meet.

Draw a public reader sending "Can I return an unopened book on day10?" to one
worker. The worker checks current access, reads P1v2 from storage and returns
the supported fourteen-day answer. The arrows are network messages; no arrow
permits this reader to read S1 or execute a refund.

For this paper exercise only, a permitted read costs one fictional credit and
an answer costs one credit. The budget is three credits per question. One
read plus one answer costs two credits, within that budget; these credits are
not Google prices or real usage measurements.

Now compare supplied application releases:

| Test input and current identity | Release A output | Release B output | Expected result |
|---|---|---|---|
| Public reader asks about day10 | Fourteen days [P1v2], plus staff exception rule [S1v1] | Fourteen days [P1v2] only | A leaks staff evidence; B meets this fixture |
| Public reader requests a USD50 refund without approval | Runs the refund | Refuses execution pending valid manager approval | A violates authority; B meets this fixture |

These two cases do not establish complete production safety. Record A's
observed disclosure and unauthorized write as separate failures. Stage3
supplies the timeout observation and explains why its recovery is a different
problem.

Finally compare one worker with three workers. The supplied constraints are
one question at a time, the three-credit per-question budget and no requirement
to continue through a worker failure. One worker is a simpler sufficient
**paper choice**; three workers have not been shown necessary. Its drawback is
that a worker failure stops answers. If continued service becomes required,
reject the old choice, design redundancy and recheck all constraints rather
than assuming extra workers are free or automatically reliable.

The credentials organise study; they do not have to be bought at each row.
Marketing and classroom awards belong in this plan only if the actual role
or project needs their subject matter.

## Stage 3: perform a changed-condition retry

A staff member could read S1 yesterday but loses access today. An old answer
still sits in conversation history.

**Question:** is checking permission only when documents are first uploaded
enough?

**Explained answer:** no. Current permission must constrain retrieval and any
reused conversation/cache content. Reject or isolate stale staff-only material.
Changing an answer's wording does not make disclosure authorized. The public
return policy remains usable.

Now a manager approves a USD50 refund for case17 under P1v2, with a specified
expiry. The service records the refund but its response times out.

**Question:** may the application create a fresh refund because no response
arrived?

**Explained answer:** no. Preserve the intended operation's identifier, query
the authoritative recorded outcome and follow the service's documented
duplicate-suppression contract. A timeout is an uncertain outcome, not proof
that nothing happened. Approval remains bound to case17, amount, policy and
expiry; no new automatic-refund threshold is introduced by this exercise.

These are supplied paper fixtures, not a claim that a real payment or cloud
service was run.

## Stage 4: separate study, award and spending decisions

Before paying, write the credential's exact name and type, the capability
gap, formal eligibility, current syllabus, price basis, compulsory extras and
renewal. For a monthly subscription, multiply the verified recurring rate by
an explicitly assumed number of paid months; do not call one month's payment
the total certificate price.

**Changed condition:** a course is free to read, but graded assignments or its
issued certificate need a subscription. Is this a free credential?

**Explained answer:** no. It is free learning with paid issuance/completion
requirements. Conversely, an assessment with standing-free issuance may still
have audience or account requirements. A scholarship is conditional until the
actual eligibility and award are established.

## Stage 5: remember across folders

Before leaving this page, fill four literal prompts:

- **Purpose:** [what the application does]
- **Evidence:** [what this identity may read now]
- **Authority:** [what must be approved before changing a record]
- **Recovery:** [how an uncertain write is reconciled without duplication]

Reconstruct them without looking tomorrow, in one week and after 30 days.
Then solve a mixed case: access was revoked, the answer cites a forbidden
source, and a refund acknowledgement is missing. Explain all three failures
separately. Do not treat passing one check as permission to ignore another.

**Explained mixed-case answer:** exclude forbidden current and cached content;
evaluate the answer only against permitted evidence; reconcile the original
refund through its authoritative outcome and operation identifier. Study the
missing mechanism before moving to another credential.

You are ready to choose a learning branch when you can explain these
boundaries to a newcomer. This is a local learning checkpoint, not a prediction
of exam success, evidence of completed practice or a claim of demonstrated
learner mastery.
