# A revision system for readers who forget

[Azure catalogue](README.md) | [Start from zero](00_START_HERE.md)

This is the shared method for every roadmap. You are not expected to carry an
entire previous course in your head. Each new stage should reactivate just the
prerequisites it needs; the roadmaps supply those reminders.

**Revision** means revisiting earlier learning. **Retrieval practice** means
trying to produce an explanation or solution from memory before reopening the
answer. **Spaced practice** means returning after gaps instead of doing all
repetition at once. These ideas have a research basis; this repository's exact
schedule is a practical default, not a clinically assessed memory intervention
or a guarantee of an exam result. [SH-05](SOURCES.md#sh-05)

## The small loop for every session

Use the following as a starting routine. Times are suggestions, not a deadline.
If you have only fifteen minutes, do one small example well rather than
skipping retrieval to race through pages.

| Part | What you do | What you keep |
|---|---|---|
| Recall | Without notes, answer one earlier "why" question and draw one earlier flow | Your actual attempt, including uncertainty |
| Repair | Compare with the explained answer; reread only the missed concept | A short correction in your words |
| Learn | Read one manageable new section and predict the worked example's outcome | Your prediction and reason |
| Apply | Attempt the changed-condition exercise before viewing its solution | A solution or an honest blocked step |
| Schedule | Choose the next delayed check | Topic, due date, and next question |

Do not spend the whole session making attractive notes. Reading an answer and
thinking "that looks familiar" is not the same observation as solving the
question without looking.

## A starting schedule, with an escape hatch

After learning a concept, try it again at the end of the session, about one day
later, then around days 3, 7, 14, and 30. After that, revisit it when another
roadmap depends on it and periodically during use.

Individual roadmaps may suggest a smaller set of intervals or checks at the
next stage. Those are topic-specific reminders, not a second compulsory
calendar. Keep one review queue, combine overlapping reminders, and adjust it
to your actual recall and available study time.

**These exact intervals are an editorial heuristic.** The learning research
supports distributed practice and retrieval; it does not establish one optimum
calendar for every learner, topic, and exam date.

If recall fails, read the explanation, close it, solve a smaller fresh problem,
and check again in the next session. Do not "punish" a missed day by doing a
month of overdue cards in one sitting. Prioritise the prerequisites for your
current stage and move the rest to a manageable queue.

If the example is trivial on several delayed attempts, increase the gap or vary
the scenario. If you can recite a definition but cannot apply it, change the
question rather than adding more identical flashcards.

## Make a memory card that tests a decision

Weak card: "What does RBAC stand for?" A person can answer that and still give
someone far too much access.

Better card:

> A colleague needs to inspect a training resource group's settings but must
> not change them. What permission scope and kind of access would you choose,
> and why is being able to sign in insufficient?

RBAC means role-based access control: permissions are grouped into roles and
assigned to identities at a scope. A defensible answer uses read-only access
at the smallest suitable scope, distinguishes sign-in from authorisation, and
checks the exact role before applying it. This is a reasoning example, not
permission to assign access in a real tenant.

**Changed condition:** now the colleague must read the application's stored
data. Reading resource settings and reading data are different permission
boundaries; inspect the service's data-access permissions. A memorised "Reader"
answer is no longer enough.

## Keep a small evidence record

Use a private notebook of your choice. Do not commit credentials, private tenant
information, or exam questions. This is a suggested format, not a new account
or software requirement:

```text
Topic: identity versus permission
Last attempt: <actual date>
Prompt: signed in, but deletion refused - how is that possible?
My explanation: <write before checking>
Gap: <what was missing, or "none identified in this attempt">
Correction: <your own causal explanation>
Next check: <a realistic date>
Next variation: resource settings versus stored data
Evidence: paper reasoning / guided lab / independent lab
```

A **guided lab** follows supplied steps; an **independent lab** starts from a
goal and requires you to choose the steps. Do not record independent success
when you copied a walkthrough. These are learning observations, not scores for
the reader's ability or predictions of a certification result.

## Weekly cumulative review

Once per study week, mix old and new work:

1. Draw the bookshop request and management flows from memory.
2. Explain one service choice from the current stage and a tempting wrong
   alternative. Name the condition that would change your choice.
3. Diagnose one permission, cost, network, or delivery failure from an earlier
   stage. State what evidence would distinguish your hypotheses.
4. Revisit one mistake from your own record and solve a different version.
5. Check the stage's official objective mapping for anything you have only
   read about but never explained or practised.

Do not reveal all the answers before attempting the questions. Looking up
syntax after choosing the correct approach is different from looking up the
entire reasoning; record the help you used.

## Cross-roadmap handoff

Every time you switch folders, start with the destination roadmap's re-entry
summary and this small diagnostic. **A previous exam pass is not evidence that
you currently remember each prerequisite.**

| Moving to | Reactivate before specialist material | Where to repair a gap |
|---|---|---|
| [AZ-104](AZ104/README.md) | Resource, resource group, subscription, tenant; identity versus permission; region versus zone; basic network and storage purposes | [Shared primer](00_START_HERE.md), then the relevant [AZ-900 stage](AZ900/ROADMAP.md) |
| [AZ-204 / current developer route](AZ204/README.md) | The same cloud basics plus variables, functions, requests/responses, and the difference between an app's code and its stored data | Destination roadmap's programming bridge; do not jump directly to an Azure software library |
| [AI-102 / current AI route](AI102/README.md) | Cloud and programming basics; input/output; data privacy; generated answers versus verified facts | Destination roadmap's programming and AI bridges |
| [AZ-400 / current delivery planning](AZ400/README.md) | Code changes, version history, tests, application hosting, access, and monitoring | Destination roadmap's re-entry bridge; revisit administration and developer examples as needed |

For each prerequisite, say what it does, draw where it sits, and solve one tiny
example. If any of those fail, repair that prerequisite before moving on. You
do not need to retake the whole earlier course.

Create a one-page handoff in your own words with: the six terms you currently
need most, one complete application flow, three previous mistakes, one example
of a safe cleanup decision, and the next delayed-review date. It is fine to
forget an unused product name; it is more consequential to forget who can read
the data or which resources keep costing money.

## A reset after a long break

Do not start by replaying every video. Open the destination README, check its
dated exam-status notice, and spend one short session on the re-entry test.
Read the missed explanations and attempt one fresh scenario the next session.
Resume at the first unmet stage outcome, not at an arbitrary video timestamp.

If the credential has retired during the break, keep the useful skills and
follow the documented transition route. Do not purchase an old exam pack just
because your earlier notes still mention its code.

## Readiness without made-up certainty

Proceed when you can explain a stage, solve a changed task without its worked
solution, identify common failures, and repeat that reasoning after a gap.
For practical objectives, add authorised hands-on evidence when feasible;
paper design is not a substitute for operating the real service.

Official practice assessments can expose gaps. Memorising their repeated
answers is not a readiness gate, and a practice percentage is not a conversion
to Microsoft's scaled exam score. Use current assessments linked from the
credential page; some older Learn practice assessments are no longer updated.
Always recheck current booking and credential requirements separately.
