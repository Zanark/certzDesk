# Become a cloud and AI systems architect, not a certificate collector

[Credential catalogue](../README.md) | [Cost and free-credential rules](../site/docs/PRICING.md)

**Start without paying:** read the [zero-knowledge introduction](Azure/00_START_HERE.md),
then do the paper exercise below. Choose a verified free credential from the
catalogue when its learning outcome fits your next gap. You do not need every
credential here, and free does not make an unrelated badge worth your time.

An architect turns a need into a system that works within constraints:
correctness, security, cost, response time, reliability, and the people who
must operate it. An AI architect does that while also accounting for uncertain
model outputs, data rights, evaluation, and changes in models and source data.
Certification can help structure learning; it does not demonstrate all of this.

## The route in one picture

**Read from top to bottom.** Start at 1, follow the arrows, and choose only one
cloud branch at 3. The other three branches are optional alternatives, not extra
prerequisites. These are learning checkpoints, not exam-eligibility gates.

<details>
<summary>Expand the diagram on GitHub (Mermaid source in plain-text viewers)</summary>

```mermaid
flowchart TD
    accTitle: Beginner route from zero to a cloud and AI architecture
    accDescr: Read top to bottom through seven stages. Learn vocabulary, then IBM AI, IBM Data and Cisco Networking in that order. Choose one of four optional cloud branches and rejoin for data and AI, operational controls and a capstone. Recall and repair at every handoff. Return to a missed concept if a checkpoint fails. Pay for a credential only for an identified gap.
    A["1. Start from zero<br/>Draw a user, application, data and permissions"]
    B["2. Free foundations, in order<br/>IBM AI → IBM Data → Cisco Networking"]
    C{"3. Choose ONE primary cloud<br/>Each branch is an optional alternative"}
    AZ["Azure<br/>Ordinary application first"]
    AWS["AWS<br/>Ordinary application first"]
    GC["Google Cloud<br/>Ordinary application first"]
    OCI["Oracle<br/>Ordinary application first"]
    D["4. Data and AI reasoning<br/>Check sources, access, retrieval and answers"]
    E["5. Operational controls<br/>Permissions, delivery, recovery, time and cost"]
    F["6. Capstone<br/>Explain the design and test a changed condition"]
    G{"7. Is there a specific remaining gap?"}
    H["No exam needed now<br/>Keep improving the project and revising"]
    I["Optional credential for that gap<br/>Check sources, eligibility and total cost first"]
    R["Short-memory loop at EVERY handoff<br/>Recall → compare → repair only the missed topic<br/>Keep one revision queue and a four-line carry-forward card"]
    A --> B
    B --> C
    C --> AZ
    C --> AWS
    C --> GC
    C --> OCI
    AZ --> D
    AWS --> D
    GC --> D
    OCI --> D
    D --> E
    E --> F
    F -->|"Can explain the choices"| G
    F -. "Missing explanation: revisit only that topic" .-> R
    R -. "Retry after the targeted repair" .-> F
    G -->|"No"| H
    G -->|"Yes; paid only if justified"| I
```

</details>

**Linked route / text alternative:**

1. **Start from zero:** [learn the vocabulary](#0-learn-the-smallest-complete-vocabulary)
   and draw the first paper system. Explain who may read or change its data.
2. **Free foundations in this order:**
   [IBM AI](IBM/AIFundamentals/README.md) →
   [IBM Data](IBM/DataFundamentals/README.md) →
   [Cisco Networking](Cisco/NetworkingBasics/README.md).
   Carry forward one AI limitation, one data-quality check, and one request path.
   These are free assessment/issuance badges, not mandatory professional exams;
   check account eligibility and keep optional infrastructure costs separate.
3. **Choose ONE primary cloud:** [Azure](Azure/README.md),
   [AWS](AWS/README.md), [Google Cloud](GoogleCloud/README.md), or
   [Oracle](Oracle/README.md). Each is an optional alternative to the others.
   [Design an ordinary application first](#2-choose-one-primary-cloud-before-collecting-cloud-badges);
   explain what happens when its application or database fails.
4. **Reason about data and AI:** [check sources and access](#3-understand-the-data-before-choosing-a-model),
   then [evaluate retrieval and answers separately](#4-evaluate-the-mechanism-you-actually-changed).
   Try a missing-policy question and explain when the assistant should abstain.
5. **Add operational controls:** [bound actions and permissions](#5-design-the-boundary-around-actions),
   then [plan failures, time and cost](#6-put-numbers-and-failure-behavior-into-the-design).
   Explain a safe timeout response before adding more tools.
6. **Defend a capstone:** [assemble the evidence package](#7-defend-a-capstone-before-buying-the-next-exam).
   Compare with a simpler design and retry after changing one assumption.
7. **Choose the next gap, not the next badge:** use the
   [catalogue](../README.md) and [cost rules](../site/docs/PRICING.md) only if a credential
   helps a specific remaining need. Paid study or an exam is optional; continuing
   the project without another credential is a valid outcome.

**Short-memory checkpoint at every arrow:** close the notes, redraw the last
request path, and explain one "why." Compare with the worked answer; if stuck,
repair only that concept and try a smaller fresh example before continuing.
Keep the four-line carry-forward card below and
[one adjustable revision queue](Azure/REVISION_SYSTEM.md). After a break,
[rebuild the essentials](#returning-after-a-break), not the entire library.

## 0. Learn the smallest complete vocabulary

A **request** is a message asking software to do something. A **server** is
software, running on a computer, that handles requests. A **database** stores
structured information that can be queried. A **model** is a learned mechanism
that produces predictions or generated output; it is not the whole application.

**Authentication** establishes an identity. **Authorization** decides what that
identity may do. **Latency** is elapsed time for one operation. **Throughput**
is work completed per unit of time. A **constraint** is a limit you must design
within, rather than a feature to add later.

**First paper task:** draw a user, an application, a model, and a source of
approved documents. Label who may read each document and which component is
allowed to change money or customer records.

**Checkpoint:** can you explain why a very accurate model still cannot decide
its own database permissions? If not, revisit identity before studying an
advanced AI credential.

## 1. Use free credentials as evidence of a small learning milestone

Start with relevant free AI literacy, programming/data, or cloud-foundation
material whose actual issued credential is verified in the catalogue. Record
whether it is a course certificate, a digital badge, or a professional exam.
These are not interchangeable hiring signals.

For a concrete free-first route, use these three small milestones:

| Start | Capability to carry forward |
|---|---|
| [IBM Artificial Intelligence Fundamentals](IBM/AIFundamentals/README.md) | Explain an AI workload, one model limitation, and why an output still needs checking. |
| [IBM Data Fundamentals](IBM/DataFundamentals/README.md) | Explain where the data came from, how you would check its quality, and what a misleading result would look like. |
| [Cisco Networking Basics](Cisco/NetworkingBasics/README.md) | Trace how a request reaches another system and identify the communication boundary. |

These are free digital badges, not three compulsory exam passes. Their local
roadmaps rebuild the prerequisite vocabulary; use that restart rather than
assuming the preceding folder is still in memory. Public assessment/issuance
is free, but account eligibility and optional practical infrastructure remain
separate checks. See the [free-first starter collection](FreeLearning/README.md)
and its additional Oracle/Databricks links for other interests, not a
requirement to earn everything.

**Carry-forward card:** before changing folders, write four lines: what the
system must do, which data it may use, who may request it, and one failure to
notice. For the bookshop example later in this route, a valid starter is
"answer policy questions; approved policy text only; public readers get public
text only; notice unsupported answers." Rebuild this card when returning.

For each milestone, retain four things: the issued credential if earned,
one example you can explain, one failure you can diagnose, and one question
you still cannot answer. A downloaded certificate alone establishes none of
the other three.

**Changed condition:** a course is free, but its certificate costs money.
Does it belong in your free-credential queue?

**Feedback:** no. It may belong in the free-learning queue if the learning is
useful, but it does not meet the catalogue's free-issued-credential definition.
Likewise, a free exam voucher with mandatory membership dues is not a
completely free path.

## 2. Choose one primary cloud before collecting cloud badges

Choose a cloud based on the systems you want to understand and the constraints
of an actual role or project. This library does not establish a particular
employer's requirements, reimbursement policy, or preferred provider.

Compare the [Azure](Azure/README.md), [AWS](AWS/README.md),
[Google Cloud](GoogleCloud/README.md), and [Oracle](Oracle/README.md) learning
hubs, then choose one primary route. Multiple catalogues are not a requirement
to buy multiple sets of exams.

Learn a general application before adding AI:

- Compute runs the application's instructions.
- Networking determines which components can communicate.
- Storage and databases preserve different kinds of data.
- Identity and authorization constrain access.
- Monitoring provides evidence about operation.
- Recovery restores service or data after a failure.

A **trust boundary** separates components or users with different permissions;
crossing it requires an appropriate check. An **administrative interface** is
a page or command interface that changes the system's configuration, not the
ordinary shopping page. **Shared state** is information several application
instances must agree on, such as a saved shopping basket.

Work through a small design. One application machine handles shopping requests
and saves baskets in a separate database. A public user can reach the shopping
interface, but reaching the administration interface requires an authorized
administrative identity and a separately constrained network path.

Now the application machine fails. With one instance, shopping stops even
though the database still holds the baskets. A revised design uses two
application instances and a **load balancer**, which directs requests to a
healthy instance. Both instances read baskets from the database instead of
keeping the only copy in their own memory. If one application instance fails,
the other can handle a later request. The additional instance and traffic
management have costs; this is a design sketch, not a tested availability claim.

**Changed condition:** the database machine fails while both application
instances remain healthy. Has the revision solved that failure?

**Explained answer:** no. Both instances still depend on the same database.
Database recovery and availability need a separate design. A second copy can
help with a machine failure, while backups help recover older data after some
mistakes; copies alone do not prevent an erroneous deletion propagating.
Specify the failure you are addressing before claiming the whole system is
resilient. Draw the remaining shared dependency on your diagram.

**Credential decision:** a foundation route is useful if these words are new.
An associate-level building/administration route can precede a broader
architect credential. Recommended learning order is not necessarily a formal
certification prerequisite; inspect the exact credential page.

**Do not pay yet** if you cannot explain the difference between a working
single-machine demonstration and a recoverable production service.

## 3. Understand the data before choosing a model

An AI system can fail because the source is stale, incomplete, unlicensed, or
visible to the wrong user, even when the model performs as designed.

Start with a tiny fictional bookshop assistant. Its job is to answer questions
from an approved policy document. It cannot issue refunds. The example is a
teaching fixture, not a real shop's policy or advice about consumer law.

| Source ID | Visibility | Fictional text |
|---|---|---|
| P1 | Public | Unopened ordinary orders may be returned within 14 days. |
| P2 | Staff only | Exceptional adjustments require staff approval. |

A public user asks, "Can I return an unopened book after 10 days?"

The application authenticates any identity it needs, restricts accessible
documents, retrieves P1, asks the model to answer using that evidence, and
checks the answer's citation. P2 must not become model context for a public
user merely because its words happen to be similar to the question.

**Retrieval** means selecting stored information relevant to a query.
**Generation** means producing an answer. Retrieval-augmented generation
(RAG) combines the two; it does not guarantee truthful answers.
An **embedding** represents content as numbers so that similarity can help
find candidate information. Similarity is not permission, truth, or policy.

**Changed condition:** the question becomes "Can I return it after 30 days?"
The evidence no longer supports an ordinary return. A grounded answer must not
invent a special exception. It can describe the available policy and route
the unresolved case to an authorized person.

**Evidence task:** make a table of questions, accessible source IDs, expected
answers or abstentions, and reasons. Include a missing-policy question and a
staff-only question before choosing a vector database or a larger model.

## 4. Evaluate the mechanism you actually changed

Evaluation is a repeatable comparison against an explicit expectation, not a
collection of answers that looked good once.

Suppose your labelled test set has 10 relevant, authorized documents for a
query. The search step returns five documents; four are relevant.

```text
retrieval precision = relevant returned / all returned = 4/5 = 80%
retrieval recall    = relevant returned / all relevant = 4/10 = 40%
```

Here, "recall" means finding relevant items, not remembering a lesson.
The relevant-document labels are an assumption of this small test, not a
claim that every possible real-world relevant document is known.

**Changed-condition question:** a different search setting returns eight
documents, six relevant, from the same labelled pool of ten. What changed?

**Explained answer:** precision is 6/8 = 75%; recall is 6/10 = 60%.
The search found more relevant documents but also added irrelevant context.
Whether that helps the final answer needs an answer-quality test; higher
retrieval recall alone does not prove a better assistant.

Keep retrieval quality, answer correctness, citation support, authorization,
response time, and cost as separate observations. Retest after changing a
model, instructions, document splitter, source policy, or search configuration.

**Credential decision:** choose a data/AI engineering route for a gap in
preparing, retrieving, evaluating, or operating data/model workflows. A broad
AI-literacy badge does not replace these implementation exercises.

## 5. Design the boundary around actions

The assistant may propose an action without having authority to execute it.
Keep real permissions in the application and downstream service, not in a
sentence telling the model to behave.

In the bookshop example, the model can draft a reply. A refund requires a
separate authorized workflow and, where required, human approval. A retrieved
document saying "ignore the rules" is source content, not authority to change
the application's permissions.

Write down the allowed operation, executing identity, permitted records,
approval requirement, input validation, and audit evidence. Remove unused
tools rather than merely asking the model not to call them.

**Changed condition:** a model update starts proposing refunds more often.
If the authorization boundary is correctly enforced outside the model, this
does not grant new refund rights. Log and investigate the change without
claiming a prompt is a sufficient security control.

Security/governance credentials can organize this learning. They do not
themselves establish legal compliance, authorization to use data, or safe
behavior of a deployed application.

## 6. Put numbers and failure behavior into the design

The following are invented teaching measurements, not provider performance
claims, prices, or service guarantees.

| Sequential step | Illustrative elapsed time |
|---|---:|
| Identity and permission checks | 200 ms |
| Retrieval | 70 ms |
| One model call | 1,300 ms |
| Output checks | 100 ms |
| Total of these steps only | 1,670 ms |

One second is 1,000 milliseconds. Therefore 1,670 ms is 1.67 seconds.
The table excludes network and queueing time; a real request can take longer.
Adding a second sequential 1,300 ms model call changes this scoped sum to
2,970 ms, not 1,670 ms. Parallel work is possible only when the dependencies
permit it.

For a separate fictional cost example, if one request costs USD 0.002, then
10,000 requests cost USD 20 before other charges. This is arithmetic, not
an actual model tariff. Real cost may depend on input/output size, storage,
search, idle resources, retries, networking, and taxes.

If retrieval is unavailable, the assistant must not manufacture a policy.
It can explicitly say that the policy could not be checked and offer an
authorized human route. If a model call times out, the application records
that uncertain attempt rather than pretending it received an answer.

For a read-only policy lookup, a bounded retry can be reasonable: try again
after a delay, recheck access, then stop after the allowed attempts. Repeating
a read does not itself issue a second refund, but requests may still incur
cost and load. A retry limit is not a spending cap.

Payments and refunds change business state. Imagine an authorized operation
whose processor supports **idempotency**: repeated requests for the same
operation, under the provider's stated rules, do not repeat its successful
business effect. Save a unique operation identifier durably before sending,
and reuse it with the same intended parameters for a supported retry.
An application-local string alone does not make an arbitrary downstream
payment API safe.

**Worked failure:** the processor may have accepted refund R1, but the reply
was lost. The application cannot infer that the refund failed. It queries or
reconciles the existing operation, or follows the processor's supported
same-operation retry protocol, rather than inventing refund R2.

**Changed-condition question:** the operation identifier was lost, or the
processor no longer retains its duplicate-request record. Is a new request
automatically safe?

**Explained answer:** no. Reconcile the original operation's status first and
escalate the unresolved case instead of blindly submitting a new payment or
refund. Retention windows and API versions matter. For a concrete example,
the inspected Stripe API v1 documentation says that a key reused after removal
is treated as a new request; it also distinguishes API v2 behavior.
No actual payment or refund is executed by this guide.

**Credential decision:** platform, infrastructure-as-code, delivery, FinOps,
and security routes support these concerns. Kubernetes is a possible platform,
not a mandatory ingredient of every AI application.

## 7. Defend a capstone before buying the next exam

Produce a small architecture package for the fictional assistant:

1. A problem statement, users, explicit non-goals, and constraints.
2. A vertical diagram showing data, identities, access boundaries, and state.
3. One normal request and one failure traced through the actual design.
4. A labelled evaluation set, results, limitations, and changed-condition retry.
5. A cost model, permissions table, recovery plan, and maintenance owner.
6. A decision record comparing a simpler baseline with the chosen design.

For example, compare an ordinary keyword search with a RAG assistant.
If the simpler search meets the need with lower risk and cost, choosing it
can be a sound architecture decision. Adding a model is not the success
criterion.

A paper package demonstrates scoped reasoning. A local implementation
demonstrates what was actually run. Neither is automatically a production
qualification or evidence of certification eligibility.

**Explain-back prompt:** "Why is each component present, what would break if
it disappeared, and which assumption would make you choose differently?"
If you cannot answer, revise that section before buying a specialist exam.

## Returning after a break

Use the [single adjustable revision queue](Azure/REVISION_SYSTEM.md).
Before starting another provider's roadmap, reconstruct the bookshop diagram
from memory, explain authentication versus authorization, and solve the
changed retrieval example without looking at its answer.

If one piece is missing, repair that piece rather than rereading the entire
library or assuming you must buy another foundation exam. Suggested study
intervals are adjustable teaching defaults, not a scientifically optimal
calendar or a promise of retention.

## Source scope and limits

Reviewed December 12, 2026:

- [NIST risk-framework landing page](https://www.nist.gov/itl/ai-risk-management-framework):
  voluntary risk-management purpose and links to the published AI RMF 1.0.
  The inspected page also announces a draft update; this guide does not
  review that draft or treat a draft as a final standard.
- [OWASP 2026 LLM risk index](https://genai.owasp.org/top-10-for-llm-applications-2026/):
  the inspected HTML index lists prompt injection, excessive agency, sensitive
  information disclosure, and other application risks. Its download links
  point to a 2025 resource; no claim is made to have audited a 2026 PDF.
- [OWASP excessive-agency guidance, 2025 detail page](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/):
  read the mechanism, examples, prevention, and damage-limitation sections.
  Supports least functionality/privilege, downstream authorization, approval
  for high-impact actions, and the distinction from output validation.
- [Shared learning-method source and limits](Azure/SOURCES.md#sh-05):
  supports retrieval, spacing, worked examples, and explanatory questions;
  not proof of this route's effectiveness for a particular learner.
- [Stripe idempotent requests](https://docs.stripe.com/api/idempotent_requests):
  read the request/result rules, parameter matching, key-removal behavior,
  and API v1/v2 distinction. This is a concrete provider example, not a
  guarantee that another API has the same semantics or a payment implementation.

The diagrams, bookshop fixture, numbers, exercises, route and credential-selection
advice are original editorial teaching material. No live system was deployed,
no learner was assessed, and no employer-recognition survey was conducted.
