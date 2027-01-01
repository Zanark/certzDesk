# AI development: how to tell whether the change helped

Imagine a teammate submits a change that passes every example they wrote.
Then a customer enters "not Pro" and gets the same answer as a Pro customer.
The code runs. The tests pass. The product is wrong.

That is a good reason to learn more than how to ask for code. In **Courses**,
choose **AI development** under **Study track**. Start with one problem you
can judge for yourself. Keep the original task, the first failure, the
change and a test that would catch the failure next time. An engineer
reviewing your work can use those four things even if they use a different
assistant.

## Choose a starting point

You do not need to finish the FDE or business tracks first. The AI route assumes
you can read a small function, change a file and run a test. If those steps
are unfamiliar, try CS50 Python and Introduction to GitHub in Courses first.
For a route without code, start with the paper exercise below and N8N101.

| What you need to do at work | Start here | Evidence to keep |
|---|---|---|
| Review AI-written changes | [Test and Debug with GitHub Copilot](https://github.com/skills/test-and-debug-with-github-copilot) | A failing example the assistant missed and the smallest change that fixes it |
| Build a feature end to end | [AI Dev Tools Zoomcamp](https://datatalks.club/courses/ai-dev-tools-zoomcamp) | One specification, an integration test and a rollback plan |
| Answer questions from changing manuals | [Qdrant Beginner](https://qdrant.tech/course/beginners/) or [Essentials](https://qdrant.tech/course/essentials/) | Queries, expected sources and the actual pages returned |
| Make automation recoverable | [n8n Foundations](https://n8n.io/education/) or [LangGraph in Python](https://academy.langchain.com/courses/intro-to-langgraph) | A saved decision, a retry and proof that the work did not happen twice |
| Keep a feature usable offline | [llama.cpp Practical Course](https://corso-llamacpp.giuseppebosi.com/en/) | Results on your own hardware and a fallback when the model is unavailable |
| Decide whether to release | [Improving Agents With Evals](https://academy.langchain.com/courses/improving-agents-with-evals) and [AI Leadership](https://academy.openai.com/public/search?query=AI%20Leadership) | A release decision based on errors, review effort and running cost |

Pick the row closest to your job. The six stages on the Courses page connect
them through one fictional help desk. The exercises are our suggestions, not
submissions for a provider award.

## Try it on paper first

The current policy reads: **Pro customers can export a CSV file. Basic
customers cannot.** A CSV is a text file that stores a table. The assistant
can draft an answer. It cannot upgrade a plan, send a message or make a
promise about a feature the policy does not mention.

Use the plan field from a fictional account record, not a word someone
typed in the question. The three possible decisions are **yes**, **no**
and **ask for more information**. Cover the last column and decide each
one before you look.

| Known plan | Ticket | Expected decision and reason |
|---|---|---|
| Pro | Can I download my table as a CSV? | Yes. The wording is different, but the current rule covers this file. |
| Basic | I am not Pro. Can I export a CSV? | No. The plan field says Basic. Finding the word "Pro" in the ticket proves nothing. |
| Missing | I paid yesterday. Can I export? | Ask for the current plan. A payment alone does not identify it. |
| Pro | Can I import a CSV? | Ask for the import policy. Permission to export says nothing about importing. |

**A worked failure.** A proposed implementation looks for the word `Pro`
in each ticket. It rejects the first request and accepts the second. Start
the repair with a test for the second row. Then make the decision depend on
the known plan, the requested operation and the current policy. Rerun all
four rows. Saving only the corrected reply would not catch the bug next time.

**Change the conditions.** An older article says everybody can export. A
search ranks it above the current article. If the assistant quotes it perfectly,
has it passed? No. It found the wrong source. Keep the version and effective
date with each article. If there is no current article, send the draft to a
person rather than inventing an answer. Now the same check will also catch
an incorrect answer that happens to include a citation.

## What each step adds

1. **Specify.** Write the three decisions before generating code. Start with
   an ordinary rule that handles a known plan and operation. This is the
   baseline: the simpler alternative the AI has to beat.
2. **Test.** Keep the original four requests. Add misspellings, missing
   fields and questions about an unrelated feature. A test checks a known
   expectation; a second model agreeing is not an independent answer key.
3. **Retrieve.** Retrieval means finding the evidence before writing a
   reply. Compare exact words with a search for similar meanings. A product
   code may need exact matching while "download my table" may need synonyms.
   Keep a separate column for the page selected. This is the retrieval part
   of retrieval-augmented generation, often shortened to RAG.
4. **Control the workflow.** A fixed workflow takes predefined steps. An
   agent chooses a next step. Neither needs permission to send a reply.
   Keep a draft under the ticket's unique number and check for an existing
   draft on retry. Interrupt the lookup and replay it. One ticket should
   still have at most one draft awaiting review.
5. **Compare alternatives.** Try fixed text, a local model and a hosted
   model only where available. Keep the inputs the same. Measure wrong
   decisions, unsupported claims and time spent reviewing. Do not put
   customer data in a public exercise or an external tool.
6. **Decide.** An evaluation is a repeatable comparison against those
   expectations. A trace is a record of the steps that led to one answer.
   Use it to find the first wrong step. If the source was wrong, changing
   the wording of the final reply will not fix the underlying error.

Suppose the rule handles eight of ten tickets correctly and refers two to
a person. A model handles nine correctly but promises a Basic customer
an export. The model answers more questions, yet it fails the requirement
never to invent an entitlement. Keep the rule for that decision. Try the
model only for drafting the wording, with review. These are illustrative
numbers, not measured results for a product.

**Retry after a break.** Tomorrow, reconstruct the four decisions without
the table. Next week, allow Basic customers one export per month. You now
need the number already used. An unknown count means you must check, not
assume zero. In a month, try a different product and write a one-page
decision: what improved, what still fails, who checks the result and when
to switch back. If you cannot explain a decision, return to its example.

## What is actually free

Review date: **2027-01-01**. All 31 entries from 12 providers have
free-to-read or free-to-enrol teaching material. The two prices on each
card are independent. The note below the learning price identifies the
main practical requirement. Free tuition does not buy a subscription,
provide a graphics card or remove a cloud spending limit.

- **Ten list a no-fee course award with conditions.**
  [OpenAI Academy](https://help.openai.com/en/articles/20001270-openai-academy-courses)
  requires the matching course and assessment, at least 80% and recorded
  completion for each of the three Codex courses and AI Leadership. Choose
  the named **Path** in the linked Academy results, not a webinar. These
  are course badges, not professional certifications.
  [n8n](https://n8n.io/education/) lists separate certificates and badges
  for its three Foundations courses. Each requires 70% overall. The cloud
  trial is not permanent hosting. N8N103 also uses a model API.
- The other three no-fee awards need extra care. DataTalks.Club requires a
  [passing project and timely peer reviews](https://datatalksclub.github.io/docs/courses/ai-dev-tools-zoomcamp/project/)
  **during a live cohort**. No new cohort was announced at review. The
  [smol-course](https://huggingface.co/learn/smol-course/unit0/1) separates
  fundamentals from full completion; verify deadlines. For audio, the
  [final certification unit](https://huggingface.co/learn/audio-course/chapter8/certification)
  specifies three of four assignments for completion, four for excellence.
  The [older introduction](https://huggingface.co/learn/audio-course/chapter0/introduction)
  uses percentages instead. Check the grader before committing time or
  publishing an assignment.
- **One has an optional paid exam.** [NPTEL's accelerated AI course](https://nptel.ac.in/courses/106106238)
  offers free lectures from IIT Guwahati and KLE Technological University.
  The October 2026 exam is over; check the next enrolment window.
- **Nine have unverified course award costs.** The six [LangChain Academy](https://academy.langchain.com/)
  courses are free to study. The professional exam is separate and paid.
  [Qdrant Academy](https://qdrant.tech/course/) lists three available courses,
  but the [Beginner](https://qdrant.tech/course/beginners/certification/),
  [Essentials](https://qdrant.tech/course/essentials/certification/) and
  [Multi-Vector](https://qdrant.tech/course/multi-vector-search/certification/)
  pages direct learners to an exam whose fee was not explicit. Do not infer
  an exam price from a course price.
- **Eleven make no credential promise here.** Public GitHub Skills exercises
  can still use [Copilot](https://docs.github.com/en/copilot/get-started/plans)
  and [Codespaces](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces)
  allowances. Both Microsoft paths specify a Copilot subscription even
  though [Learn content is free](https://learn.microsoft.com/en-us/training/support/faq).
  A profile trophy is not a certification. The [vision course](https://huggingface.co/learn/computer-vision-course/unit0/welcome/welcome)
  explicitly offers no certification. The independent llama.cpp course,
  [Made With ML](https://madewithml.com/courses/mlops/setup/) and the
  [2023 bootcamp archive](https://fullstackdeeplearning.com/llm-bootcamp/)
  are included for practice, not an award.

## How to maintain this list

Read `site/data/ai-development-resources.json` for each syllabus, access
source, date, exercises and limits. Recheck the named course and assessment,
not just a provider's home page. No enrolment, paid lab, exam attempt or
credential issuance was tested. Account, regional and cohort terms can change.

The review compared the new titles and links to the earlier public build
at `4511f8e`. The five courses in the [OpenAI API pathway](../../certz/OpenAI/APIPathway/README.md)
are deliberately not listed again. A framework mentioned in a guide is
different from an individual course on it. The build rejects reused course
sources and repeated provider/title pairs; a renamed syllabus still needs
editorial review. Keep upcoming courses out until the lessons are available.
The GitHub Skills exercise **AI in Actions** was excluded because its
[GitHub Models dependency was retired](https://docs.github.com/en/github-models).

The site's pictures are original study aids. Course records never change
your earned credentials or the Free Certifications list.
