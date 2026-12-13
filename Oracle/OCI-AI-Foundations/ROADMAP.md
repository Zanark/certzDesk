# Teaching route — Oracle Cloud Infrastructure AI Foundations Associate

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Foundational AI service selection and model-risk literacy for an AI architect. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R01["0. Start here, or rebuild forgotten prerequisites"]
    R02["Route picture"]
    R03["1. From business question to learning problem"]
    R04["2. Learning and deep-learning foundations"]
    R05["3. Generative AI and language-model limits"]
    R06["4. Select OCI AI/data services responsibly"]
    R07["Worked scenario: trace the mechanism"]
    R08["Changed-condition retry"]
    R09["Questions — attempt before the answer boundary"]
    R10["Explained answers"]
    R11["No-spend practice and a useful readiness record"]
    R12["Revision and cross-roadmap handoff"]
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
    R12 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#1-from-business-question-to-learning-problem"
    click R04 "#2-learning-and-deep-learning-foundations"
    click R05 "#3-generative-ai-and-language-model-limits"
    click R06 "#4-select-oci-aidata-services-responsibly"
    click R07 "#worked-scenario-trace-the-mechanism"
    click R08 "#changed-condition-retry"
    click R09 "#questions--attempt-before-the-answer-boundary"
    click R10 "#explained-answers"
    click R11 "#no-spend-practice-and-a-useful-readiness-record"
    click R12 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [1. From business question to learning problem](#1-from-business-question-to-learning-problem)
4. [2. Learning and deep-learning foundations](#2-learning-and-deep-learning-foundations)
5. [3. Generative AI and language-model limits](#3-generative-ai-and-language-model-limits)
6. [4. Select OCI AI/data services responsibly](#4-select-oci-aidata-services-responsibly)
7. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
8. [Changed-condition retry](#changed-condition-retry)
9. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
10. [Explained answers](#explained-answers)
11. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
12. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Start here, or rebuild forgotten prerequisites

A cloud is rented computing capacity plus managed services, not somebody else's automatic security policy. A **tenancy** is the account boundary; a **compartment** organizes resources and policies inside it. **Authentication** establishes who is calling; **authorization** decides whether that identity may act. A **region** is a geographic deployment area; an availability domain is a failure-isolation location within a region. Do not assume every region has the same number of domains or services.

A **VCN** is a private virtual network. Its subnets divide addresses, a route chooses the next hop, and a security rule permits or rejects traffic. An IPv4 address has four numbers from 0 to 255. In `10.0.0.0/24`, the prefix fixes 24 of 32 bits, leaving 256 addresses before provider reservations; it is not a public internet address. A route is not permission, and permission is not a route. A virtual machine runs an operating system; a container packages a process and dependencies; an object store holds named blobs rather than a mounted disk.

For AI, a **feature** is an input measurement and a **label** is the answer used in training. Inference applies a trained model. A token is a model's text unit, not necessarily a word. An embedding is a numeric representation used for similarity; retrieval-augmented generation (RAG) retrieves evidence before generating an answer. Neither similarity nor fluent writing proves truth.

**First action, without an account:** draw browser → application → data store. Mark identity, allowed network path, data owner, recovery copy and likely billable resource on each arrow. Explain the difference between losing one machine and losing a region before continuing.

**Working glossary:** IAM means identity and access management; a policy authorizes operations on resources. NSG means network security group, a set of virtual network interface traffic rules; a security list applies at the subnet level. DRG means dynamic routing gateway, a virtual router used for eligible connectivity scenarios. OKE is Oracle Kubernetes Engine, the managed Kubernetes service. Kubernetes orchestrates containers; Functions runs suitable event-driven functions. RPO is the maximum acceptable age of recovered data; RTO is the recovery-time target. High availability addresses selected routine failures; disaster recovery handles a defined larger outage. A VPN encrypts network traffic over a tunnel; FastConnect provides dedicated connectivity options, but neither proves application authorization. Infrastructure as code stores resource configuration as reviewable declarations. An HTTP API receives requests and returns status/data; a timeout means the caller does not know the final outcome, not proof nothing happened. OCIR is the OCI Container Registry for container images. FSDR means Full Stack Disaster Recovery, which coordinates supported recovery plans across application components. A bastion mediates administrative access; a WAF filters selected web application traffic; KMS manages cryptographic keys. ZPR is Zero Trust Packet Routing, an additional identity-based network policy layer, not a substitute for application authorization. A metric query selects/aggregates measurements; an alarm evaluates a condition and a notification routes the result. A Connector Hub routes supported service data/events; an audit log records supported administrative activity. ADS is the Accelerated Data Science SDK; Conda manages isolated dependency environments. AutoML automates parts of model selection/training, not the business acceptance decision.

**Local readiness check:** explain the bold terms in your own words, reconstruct the first-action diagram without looking, and point to the owner of state, permission and cost. If an arrow cannot be explained, reread this refresher; an earlier credential is not proof you retained it.

## Route picture

```text
Business constraint
       |
       v
Input + identity + state contract
       |
       v
Choose mechanism --> predict failure --> test expected result
       |                                  |
       +----------- revise <--------------+
       |
       v
Versioned decision + evidence + operational limits
```

The loop matters: a design is justified by requirements and observable results, not a list of product names. The numbered sections below map objectives to those results.


## 1. From business question to learning problem

**Objective map:** Learning-path topics: AI, supervised/unsupervised ML and the Oracle AI stack.

Separate a rule-based calculation from learning patterns. Predicting a numeric delay is regression; classifying spam uses labels; grouping similar requests without labels is clustering. Define what a wrong answer costs before choosing a service. A managed API removes some infrastructure work, not the need to validate results.

**Do and check:** Three use cases with input, desired output, available labels and a non-AI baseline. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: AI and machine learning service overviews — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Learning and deep-learning foundations

**Objective map:** Learning-path topics: ML workflow, neural networks, CNNs and sequence models.

Split data before fitting preprocessing. Fit on training data, tune on validation data and reserve a test set. Neural networks compose learned transformations; convolution exploits local patterns, while sequence models model ordered inputs. Model complexity can increase fit to noise, so compare on held-out examples rather than celebrating training accuracy.

**Do and check:** A ten-example train/validation/test assignment and a leakage counterexample. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Data Science overview and AI Foundations learning path — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Generative AI and language-model limits

**Objective map:** Learning-path topics: generative models, LLMs, embeddings and applications.

A language model generates plausible continuations. A prompt changes the request; retrieval adds current evidence; fine-tuning changes weights. Use retrieval for changing policy facts and evaluate citation support. A model can reproduce a malicious document instruction unless the application enforces boundaries outside model text.

**Do and check:** A two-document question with evidence, an unsupported answer and an abstention rule. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Generative AI Overview — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Select OCI AI/data services responsibly

**Objective map:** Learning-path topics: OCI AI Services, ML Services, Generative AI, Oracle AI Database and Select AI.

Map transcription to Speech, image interpretation to Vision and trained custom prediction to Data Science only after checking supported use cases. Distinguish structured-data querying from free-form generation: an AI-generated SQL statement still needs restricted execution permissions. Account for personal information, regional availability, latency and per-call costs.

**Do and check:** A service-selection table with one rejected alternative and a privacy/cost check per workload. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI documentation: Speech, Vision, Language, Data Science and Generative AI — [official documentation](https://docs.oracle.com/en-us/iaas/Content/home.htm); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional support team has 100 labeled tickets and two public policy documents. A simple keyword rule is the baseline. For ticket routing, reserve held-out tickets and measure errors by category; for policy answers, retrieve relevant passages and require a supporting citation. The classifier predicts a label; the assistant writes text: they need different evaluation.

Here is the complete small **fictional policy fixture**, not real customer data. Caller Maya belongs to Support, not Finance. A trusted access check selects passages before they reach a generator.

| Passage | Readers | Exact text |
|---|---|---|
| P1 | All staff | Device returns must be requested within 14 days of delivery. |
| P2 | All staff | Physical damage is excluded from the standard return policy. |
| P3 | Finance only | Finance may approve a damaged-device exception after review. |
| P4 | All staff | A password-reset ticket must be routed to Identity Support. |

| Maya's question | Chosen passages | Expected answer and reason |
|---|---|---|
| May I request a return on day 10 for an undamaged device? | P1 + P2 | It meets the supplied timing and damage conditions [P1, P2]; do not promise an unstated payout. |
| Can I return a physically damaged device under the standard policy? | P2; P3 filtered out | Physical damage is excluded [P2]. Never expose a private exception to improve the answer. |
| How much is express return shipping? | None | The supplied policies do not state a shipping price; abstain. |
| Where should a password-reset ticket go? | P4 | Identity Support [P4]. A classifier may output that category, while a generator must still support its explanation. |

These are expected traces, not measured AI-service results. Keep this evaluation fixture out of training examples if it is to test generalization. Fluency earns no factual credit: an answer inventing a shipping fee fails even with perfect grammar.

## Changed-condition retry

A policy changes tomorrow while the model weights stay fixed. Replace the source document and re-evaluate retrieval and answer grounding. Explain why retraining the ticket classifier is not the primary repair for a policy-answer problem.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Why is training accuracy insufficient? [Answer](#a1)
<a id="q2"></a>
**Q2.** Would a fluent answer without a supporting passage pass the scenario? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does managed AI remove privacy obligations? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** It measures fit to examples already used for learning. An untouched evaluation set tests a different question: whether the learned behavior generalizes. [Question](#q1)
<a id="a2"></a>
**A2.** No. The acceptance criterion is evidence support, not style. Abstain or ask for clarification when the sources do not establish the answer. [Question](#q2)
<a id="a3"></a>
**A3.** No. You still decide what data is sent, who may call the service, which region is acceptable and what is logged. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — classification, grounding and permission

<a id="cq1"></a>
**C1.** Maya asks the shipping-price question from the supplied fixture. A classifier correctly labels it “returns,” and a fluent assistant invents a price. Did the classifier's success validate the answer? Identify the right evidence/result. [Answer](#ca1)

<a id="cq2"></a>
**C2.** A new public P1 changes the return window from 14 to 7 days. A day-10 answer still says eligible, and retrieval traces show the old P1. Would retraining on the evaluation questions or exposing private P3 fix the cause? [Answer](#ca2)

**Answer boundary — attempt both before checking.**

<a id="ca1"></a>
**C1 explained:** no: category prediction and supported text are different contracts. No authorized passage states shipping price, so the assistant must abstain. Score grounding and authorization separately from classification accuracy or fluency. Reread stages 1 and 3–4 and the fixture's third row. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** repair source/index freshness and effective-version selection, then rerun the held-out grounding fixture. P3 remains inaccessible and does not change the public window. Training on the evaluation questions contaminates that test and does not establish that new source text is retrieved. Reread stages 2–4 and the changed-condition retry. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [OCI-Enterprise-AI-Professional](../OCI-Enterprise-AI-Professional/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
