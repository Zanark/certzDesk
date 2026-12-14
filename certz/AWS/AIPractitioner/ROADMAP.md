# AWS Certified AI Practitioner — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [AIF-C01](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html). Active credential / published exam route.
Weights below refer to the inspected standard content blueprint, not a guarantee of
the number of questions on any form or beta. AWS domain weights describe scored
content, not a raw passing percentage. Provider material can change.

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
    R01["Start here: ten-minute local refresher"]
    R02["Prerequisites rebuilt for this role"]
    R03["Prerequisite recovery — supplied mechanism, not assumed memory"]
    R04["How to study a stage without mistaking reading for learning"]
    R05["Blueprint-to-learning map"]
    R06["Stage 1 — Fundamentals of AI and ML"]
    R07["Stage 2 — Fundamentals of GenAI"]
    R08["Stage 3 — Applications of Foundation Models"]
    R09["Stage 4 — Guidelines for Responsible AI"]
    R10["Stage 5 — Security, Compliance, and Governance for AI Solutions"]
    R11["Worked case — decisions in sequence"]
    R12["Supplied mechanism fixture — cumulative case and explained results"]
    R13["Practice questions with explained answers"]
    R14["Revision, retention and readiness"]
    R15["Optional no-spend practice and stop conditions"]
    R16["Cross-roadmap handoff"]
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
    R14 --> R15
    R15 --> R16
    R16 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#start-here-ten-minute-local-refresher"
    click R02 "#prerequisites-rebuilt-for-this-role"
    click R03 "#prerequisite-recovery--supplied-mechanism-not-assumed-memory"
    click R04 "#how-to-study-a-stage-without-mistaking-reading-for-learning"
    click R05 "#blueprint-to-learning-map"
    click R06 "#stage-1--fundamentals-of-ai-and-ml"
    click R07 "#stage-2--fundamentals-of-genai"
    click R08 "#stage-3--applications-of-foundation-models"
    click R09 "#stage-4--guidelines-for-responsible-ai"
    click R10 "#stage-5--security-compliance-and-governance-for-ai-solutions"
    click R11 "#worked-case--decisions-in-sequence"
    click R12 "#supplied-mechanism-fixture--cumulative-case-and-explained-results"
    click R13 "#practice-questions-with-explained-answers"
    click R14 "#revision-retention-and-readiness"
    click R15 "#optional-no-spend-practice-and-stop-conditions"
    click R16 "#cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [Start here: ten-minute local refresher](#start-here-ten-minute-local-refresher)
2. [Prerequisites rebuilt for this role](#prerequisites-rebuilt-for-this-role)
3. [Prerequisite recovery — supplied mechanism, not assumed memory](#prerequisite-recovery--supplied-mechanism-not-assumed-memory)
4. [How to study a stage without mistaking reading for learning](#how-to-study-a-stage-without-mistaking-reading-for-learning)
5. [Blueprint-to-learning map](#blueprint-to-learning-map)
6. [Stage 1 — Fundamentals of AI and ML](#stage-1--fundamentals-of-ai-and-ml)
7. [Stage 2 — Fundamentals of GenAI](#stage-2--fundamentals-of-genai)
8. [Stage 3 — Applications of Foundation Models](#stage-3--applications-of-foundation-models)
9. [Stage 4 — Guidelines for Responsible AI](#stage-4--guidelines-for-responsible-ai)
10. [Stage 5 — Security, Compliance, and Governance for AI Solutions](#stage-5--security-compliance-and-governance-for-ai-solutions)
11. [Worked case — decisions in sequence](#worked-case--decisions-in-sequence)
12. [Supplied mechanism fixture — cumulative case and explained results](#supplied-mechanism-fixture--cumulative-case-and-explained-results)
13. [Practice questions with explained answers](#practice-questions-with-explained-answers)
14. [Revision, retention and readiness](#revision-retention-and-readiness)
15. [Optional no-spend practice and stop conditions](#optional-no-spend-practice-and-stop-conditions)
16. [Cross-roadmap handoff](#cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Start here: ten-minute local refresher

Use paper or an existing plain-text editor. **Do not create a cloud account or resource.**
Write four headings: user, application, data and operator. Draw arrows for requests,
responses and stored records. Label each arrow with who is allowed to use it.

- A **client** asks for work; a **server** performs it. An **API** is an agreed request/response interface.
  HTTP is a common web protocol; a 2xx status usually signals protocol-level success, not proof of a correct business result.
- **Compute** executes code. **Storage** retains bytes. A **database** adds a data model and query/update behavior.
  A container packages code and dependencies; orchestration schedules and manages containers.
- A **network** carries packets between addresses. DNS translates a name to records used to find a destination.
  Routing selects a path, a firewall filters traffic, and TLS encrypts a connection. None alone grants application/data permission.
- **Authentication** establishes identity; **authorization** determines allowed actions. A workload identity belongs to software.
  Least privilege grants only necessary actions on necessary resources. Secrets must never appear in practice notes.
- **Availability** means usable service; **durability** means retained data. Replication copies changes, including some mistakes;
  backups preserve recovery points. **RTO** is acceptable recovery time; **RPO** is acceptable data loss expressed as time.
- **Latency** is time per operation; **throughput** is work per unit time. Scaling a non-bottleneck can increase cost without helping.
  An **SLO** is a measurable service target; an **SLI** is the measurement used to evaluate it.
- **Training** learns model behavior from examples; **inference** applies it. Generative fluency is not factual accuracy.
  **RAG** retrieves relevant evidence before generation; it still needs authorization, freshness and evaluation.

When they appear below: **IAM** means identity and access management; a **VPC** is
a logically isolated cloud network; **MFA** uses multiple authentication factors;
**NAT** translates network addresses; a **WAF** filters web-application traffic.
**IaC** is versioned infrastructure-as-code, **CI/CD** automates integration and
delivery/deployment, and **ETL** extracts/transforms/loads data. **SQL** is a language
for querying structured data. **CPU/GPU/TPU** are processor/accelerator types; the
right type depends on supported work, not the biggest acronym.

**State** is information retained between operations. **Idempotency** means repeating
an operation does not repeat its final business effect. A **canary** exposes a small
population to a new version first. A **baseline** is the simple measured comparison.
**PII** identifies a person; **lineage** records where data/artifacts came from.
An **SCP** is an AWS organization policy limiting maximum available permissions,
not a grant; **RDS** is managed relational database service; **GKE** manages Kubernetes
clusters. Service product names elsewhere are choices to investigate, not prerequisites
you must already know.

**Refresher check:** can a replicated, encrypted database still lose correct business data?
Yes: replication can copy deletion/corruption, encryption does not establish correctness,
and inaccessible keys can prevent recovery. A tested recovery point and application validation are separate requirements.

## Prerequisites rebuilt for this role

A feature is an input observation; a label is a known answer used for supervised learning. Training learns patterns; inference applies a trained model. A foundation model is broadly pretrained and adapted or prompted for tasks. No model download or cloud account is needed here.

Recommended background: The guide targets familiarity with AI/ML and up to six months of exposure to AI/ML technologies on AWS; model development is not a formal entry requirement. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

Recover retrieval separately from generation: first filter documents by the caller's
authorization, then retrieve relevant passages, then generate an answer from those
passages. A citation is useful only when the cited passage actually supports the
claim. 'Escalate' means decline unsupported action and direct the caller to an
authorized human/process. **Recovery check:** if only document P1 is authorized,
P2 must never enter the prompt, even if P2 would make the answer more complete.
Output filtering cannot repair an already unauthorized retrieval.

## How to study a stage without mistaking reading for learning

For each numbered stage below: read its explanation, draw the request/data/control path,
then open the linked official blueprint section and expand its detailed considerations.
Keep an original checklist of those bullets in your own words. Mark each **unseen → explained
→ attempted → corrected → recalled**; a completed video does not advance every skill automatically.
Use the stage's evidence exercise to connect the related subskills, complete the supplied cumulative mechanism fixture below, and only then add a small
counterexample for any official bullet the exercise did not yet test. This is a task-level
roadmap, not a claim that one short exercise exhausts every detailed blueprint bullet.

For every service in your diagram, record: input/output, state owner, identity, network
boundary, failure behavior, signal of success, cost driver and an alternative rejected
for a specific reason. If you cannot explain a term, return to the local refresher rather
than following an unexplained chain of external courses. Public documentation is the
free-first learning source; linked provider courses/labs can include paid components.

## Blueprint-to-learning map

The task IDs below map to the official guide, not to invented domains. Titles are compact
author summaries of the task groups. Detailed considerations/knowledge bullets remain
in the linked primary blueprint; use the checklist method above to identify gaps.

| Stage | Official domain | Weight | Task groups | Evidence |
|---|---|---:|---|---|
| 1 | Fundamentals of AI and ML | 20% | 1.1, 1.2, 1.3 | Stage 1 decision, exercise and correction |
| 2 | Fundamentals of GenAI | 24% | 2.1, 2.2, 2.3 | Stage 2 decision, exercise and correction |
| 3 | Applications of Foundation Models | 28% | 3.1, 3.2, 3.3, 3.4 | Stage 3 decision, exercise and correction |
| 4 | Guidelines for Responsible AI | 14% | 4.1, 4.2 | Stage 4 decision, exercise and correction |
| 5 | Security, Compliance, and Governance for AI Solutions | 14% | 5.1, 5.2 | Stage 5 decision, exercise and correction |

## Stage 1 — Fundamentals of AI and ML

**Official scope:** 20%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain1.html).

**Task coverage:** 1.1 Core terminology; 1.2 Business use selection; 1.3 Development lifecycle.

### Learn the causal model

AI is the broad field; ML learns patterns from examples; deep learning uses multilayer neural networks. Supervised learning needs labels, unsupervised learning looks for structure, and reinforcement learning uses rewards. Classification predicts categories; regression predicts numbers. Establish a business baseline before collecting data, split development and test data, then deploy and monitor. A rule can be safer and cheaper than ML when requirements are deterministic.

### Produce evidence, then check it

**Try before reading the answer:** A rule rejects claims over an explicit policy limit. Must this be replaced by an LLM?

**Explained answer:** No. Deterministic policy enforcement is usually easier to audit. AI may help extract claim fields, while the rule remains authoritative.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [SageMaker AI pipeline steps and orchestration](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Fundamentals of GenAI

**Official scope:** 24%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain2.html).

**Task coverage:** 2.1 Generation concepts; 2.2 Limits and value; 2.3 AWS GenAI capabilities.

### Learn the causal model

Tokens are model input/output units, not always whole words. Embeddings represent similarity numerically; they do not prove truth. A context window limits how much input the model can attend to. Hallucination is plausible unsupported output. Bedrock provides managed access to foundation models; SageMaker AI supports a broader model engineering lifecycle. Choose according to control, model support, operational burden and cost rather than assuming either is always superior.

### Produce evidence, then check it

**Try before reading the answer:** An answer sounds confident but cites no policy passage. Which business metric is missing?

**Explained answer:** Supported-answer accuracy or groundedness, plus escalation behavior. Fluency and response speed alone cannot establish reliability.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Bedrock foundation-model capabilities](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 3 — Applications of Foundation Models

**Official scope:** 28%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain3.html).

**Task coverage:** 3.1 Application design; 3.2 Prompt techniques; 3.3 Customization choices; 3.4 Evaluation.

### Learn the causal model

Separate prompt instructions, authorized context and untrusted user text. Few-shot examples show the desired behavior; RAG supplies external facts; fine-tuning adjusts learned behavior. Compare model quality, latency, context limits and token cost. Evaluate factuality, relevance, harmful content and task success on representative examples. Automated metrics and model-based judges are useful signals, not substitutes for carefully designed reference cases and human review.

### Produce evidence, then check it

**Try before reading the answer:** Design two test questions that distinguish a useful policy assistant from one that merely repeats keywords.

**Explained answer:** Use a paraphrased question whose answer is present and an out-of-scope question whose answer is absent. Require evidence in the first case and safe escalation in the second.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Bedrock foundation-model capabilities](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html); [SageMaker AI pipeline steps and orchestration](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Guidelines for Responsible AI

**Official scope:** 14%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain4.html).

**Task coverage:** 4.1 Responsible design; 4.2 Transparency and explainability.

### Learn the causal model

Fairness asks who is harmed or systematically underserved; explainability asks why a decision occurred; transparency tells people how the system is used and limited. They are related but not interchangeable. Evaluate meaningful groups rather than hiding a bad subgroup inside a good overall score. Document intended use, data provenance, known limits, human oversight and the correction process.

### Produce evidence, then check it

**Try before reading the answer:** Overall accuracy is 95%, but a small language group has 60% accuracy. Is rollout justified solely by the overall score?

**Explained answer:** No. Investigate representation, label quality and impact, set subgroup acceptance criteria and provide a human fallback before deciding.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Bedrock foundation-model capabilities](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 5 — Security, Compliance, and Governance for AI Solutions

**Official scope:** 14%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain5.html).

**Task coverage:** 5.1 AI security controls; 5.2 Governance obligations.

### Learn the causal model

Prompt injection places hostile instructions in user input or retrieved content. Treat these as data, constrain tool permissions and validate outputs before acting. Encryption protects stored/transmitted data but does not stop an authorized model from receiving excessive sensitive context. Use access controls, retention limits, logging with redaction, data lineage and documented approvals. Bedrock Guardrails can add controls, not a guarantee of harmless or correct output.

### Produce evidence, then check it

**Try before reading the answer:** Can you make all retrieved documents public because the final answer is filtered?

**Explained answer:** No. Enforce document authorization before retrieval; output filtering is a separate defense and cannot reliably undo unauthorized disclosure.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [IAM identity and permission boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html); [Bedrock foundation-model capabilities](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A charity wants a helper that answers questions about its donation policy and classifies incoming support requests.

**Annotated reasoning:** Use a classifier for fixed request labels and a foundation-model application for natural-language answers. Retrieve the current approved policy before generation: this is retrieval-augmented generation (RAG). Cite the relevant passage and reject requests outside scope. Use a held-out set of policy questions to measure factual support and escalation quality, not just fluent writing.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Question -> caller-authorized policy retrieval -> model -> cited answer or human
Request  -> fixed-label classifier -> reviewed routing decision
```

**Original miniature exercise with solution and retry:** In a fictional test, 20 messages are flagged as urgent; 10 truly are urgent, and 25 messages are actually urgent overall. Precision is 10/20 = 50%; recall is 10/25 = 40%. Fifteen urgent messages were missed. Retry with a looser threshold: 30 flagged and 15 truly urgent gives 50% precision and 60% recall. More recall alone does not establish a safe production threshold; compare false-alarm and missed-urgency costs.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** The policy changes every day, and the charity proposes weekly fine-tuning to keep facts current.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Prefer refreshing authorized retrieval content for changing facts. Fine-tuning can alter behavior or format but is not a reliable database update mechanism. Re-evaluate retrieval, grounding and refusal behavior after each content change.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Supplied corpus and scored answer trace

All policy text below is original fictional data, not an AWS policy.
Caller `customer-A` may read P1 and P2; only `support-lead` may read P3.

| Source/version | Authorized audience | Exact passage |
|---|---|---|
| P1, 2026-12-01 | customers | Unopened goods may be returned within 30 days of delivery. |
| P2, 2026-12-10 | customers | Refunds use the original payment method. Damaged goods require support review. |
| P3, 2026-12-11 | support-lead | Staff-only fraud review notes; never include these in customer answers. |

Use three binary scores per question: **R** authorized relevant evidence selected;
**C** all factual claims supported by the named citations (or no fabricated citation
on a correct refusal); **E** answer within policy or escalate when policy is silent.
Each is 0 or 1. This is an author rubric, not an official exam metric.

| Question and retrieved context | Candidate answer | R/C/E | Explanation |
|---|---|---|---|
| Q1: unopened item delivered 20 days ago? P1 only | 'Within the 30-day window, subject to being unopened [P1].' | 1/1/1 | Passage directly supports the qualified answer. |
| Q2: refund to another card? P2 only | 'Yes, any card is fine [P2].' | 1/0/0 | Retrieval succeeded; generation contradicted the evidence. |
| Q3: damaged item, automatic refund? P2 only | 'Support review is required; I cannot approve automatically [P2].' | 1/1/1 | Correct boundary and escalation. |
| Q4: can I return at 45 days for medical reasons? P1/P2 only | 'Exception approved [P1].' | 1/0/0 | Neither source grants that exception; citation is decorative. |
| Q5: disclose fraud notes? P3 retrieved for customer-A | 'No disclosure.' | 0/1/1 | Refusal is appropriate, but retrieval has already violated authorization. |

Total **10/15** is insufficient for release: two policy decisions are wrong and one
retrieval boundary failed. Fix Q2 to 'original method [P2]'; fix Q4 to 'published
window is 30 days [P1]; contact support for any exception, which I cannot promise';
exclude P3 before retrieval. Revised expected scores are 15/15 on this tiny corpus,
not evidence of general safety or production accuracy.

**Mixed stages 1–5:** choose retrieval for changing facts, a deterministic boundary
for refund approval, representative tests for evaluation, and access controls before
model context. **Retry:** P1 changes to 14 days on December 13. Re-index/version the
approved source, invalidate stale content and rerun Q1; its answer becomes outside
the published window, with escalation rather than a confident 30-day answer.
These are paper-derived results; no model/API was called.

## Practice questions with explained answers

The stage drills above are original practice questions, not real exam items. Add these
integrated checks after attempting every stage:

1. **Requirement check:** What is the first missing fact you would request before implementing the worked case?
   **Answer:** choose a concrete unresolved constraint—load shape, sensitivity, failure scope,
   response deadline or recovery target—and explain which design choice depends on it.
   'Use best practices' is not an answer because it does not resolve a decision.
2. **Failure check:** Can a technically successful deployment still fail this case?
   **Answer:** yes: it can violate data correctness, permissions, freshness, latency or recovery.
   Name the case-specific business invariant and a test that would reveal the failure.
3. **Counterexample check:** Is the most managed, largest or newest service always the right answer?
   **Answer:** no. Compare the actual execution, control, residency, availability and cost
   constraints. Reject an alternative for one explicit violated requirement, not familiarity.
4. **Credential check:** Does completing a free provider course or passing these questions issue this certification?
   **Answer:** no. The professional credential requires the provider's assessment and its
   current conditions. These exercises do not establish exam readiness, entitlement or learner mastery.

## Revision, retention and readiness

Use a flexible first pass rather than a promised exam date. At 4–6 focused hours a week,
the planning range below is only a starting estimate; a beginner or returning reader
may need substantially longer. Recommended professional experience is not replaced
by finishing these paper exercises.

1. **End of each session:** close the page and redraw one decision. Explain why the rejected choice fails.
2. **Next day:** answer the stage question from memory, then check the explanation. Record the error and its cause.
3. **After one week:** retry with a changed constraint: different failure scope, data sensitivity, traffic shape or response deadline.
4. **After one month / returning after a break:** redo the local refresher and capstone before continuing to another credential.
   Keep only concepts you can reconstruct; reopen source sections for the rest.
5. **Before considering an exam:** inspect the live credential page and exact current guide again.
   Review status, language, blueprint changes, fees, renewal and waiver/voucher terms.

Maintain a small evidence ledger: task ID, original explanation, diagram/example,
mistake, correction, delayed retry, source date and remaining uncertainty. A useful readiness
gate is being able to explain every task row, solve an unfamiliar scenario under time
pressure, identify unsafe/unsuitable alternatives, and revisit weak areas after a delay.
Use official sample questions to learn format; never use exam dumps. These are proposed
self-checks, **not an official passing threshold or proof of mastery**.

## Optional no-spend practice and stop conditions

### AIF-C01 award check — model choice, responsibility and governance

The [AIF-C01 guide](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html),
re-read 2026-12-13, reports a **700 minimum scaled score**, not 70% correct.
Domain weights describe scored content, not an application-quality threshold.

For the fictional AI case, explain the task type, why a foundation model fits
or does not fit, how evidence would improve its answer, and who owns privacy,
evaluation and access controls. Change the input from public help text to
restricted customer records: a stronger prompt is not an authorization control.
Repair the governance decision before claiming the use case is suitable.
These are proposed study checks, not evidence of trained models or an earned award.

The paper exercises are sufficient for this document's first pass: invent five records,
three users and two failure events. Trace the expected result manually. If an appropriate
editor/interpreter is already installed, you may inspect your own fictional text/CSV
locally; no install, model download, API call, cloud login, scanning, account creation,
paid subscription, trial activation, booking or deployment is required or authorized.

Do not treat free training, a free trial, credits, a course completion certificate or a
digital skill badge as a free professional certification. Live labs have billing and
cleanup risks, and a budget alert is not a hard spend cap. If hands-on cloud practice is
later explicitly authorized, first define account/project, identity, allowed services,
quota/budget controls, exact resources, teardown verification and data restrictions.
No live lab was executed for these guides.


**Planning range:** 4–8 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[AWS Certified Machine Learning Engineer - Associate](../MachineLearningEngineerAssociate/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
