# AWS Certified Machine Learning Engineer - Associate — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [MLA-C02](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html). Beta exam route; credential family is established.
Weights below refer to the inspected standard content blueprint, not a guarantee of
the number of questions on any form or beta. AWS domain weights describe scored
content, not a raw passing percentage. Provider material can change.


**Version/availability caution:** The official credential page explicitly lists MLA-C02 as English-only beta, delivery from September 29, 2026, with GA dates TBD. MLA-C01 English ended September 28, 2026; Korean, Japanese and Simplified Chinese C01 remain until C02 GA. This route teaches C02, not an invented universally available C01. The page's overview has a conflicting ME1-C02 table cell; its heading, timeline and linked guide say MLA-C02. The guide's normal question-count/scoring text explicitly excludes beta where noted; use the credential page for beta logistics.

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
    R06["Stage 1 — Data Preparation for ML and AI"]
    R07["Stage 2 — ML Model and Foundation Model Development"]
    R08["Stage 3 — Deployment and Orchestration of ML and AI Workflows"]
    R09["Stage 4 — Operating, Monitoring, and Securing ML and AI Solutions"]
    R10["Worked case — decisions in sequence"]
    R11["Supplied mechanism fixture — cumulative case and explained results"]
    R12["Practice questions with explained answers"]
    R13["Revision, retention and readiness"]
    R14["Optional no-spend practice and stop conditions"]
    R15["Cross-roadmap handoff"]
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
    R15 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#start-here-ten-minute-local-refresher"
    click R02 "#prerequisites-rebuilt-for-this-role"
    click R03 "#prerequisite-recovery--supplied-mechanism-not-assumed-memory"
    click R04 "#how-to-study-a-stage-without-mistaking-reading-for-learning"
    click R05 "#blueprint-to-learning-map"
    click R06 "#stage-1--data-preparation-for-ml-and-ai"
    click R07 "#stage-2--ml-model-and-foundation-model-development"
    click R08 "#stage-3--deployment-and-orchestration-of-ml-and-ai-workflows"
    click R09 "#stage-4--operating-monitoring-and-securing-ml-and-ai-solutions"
    click R10 "#worked-case--decisions-in-sequence"
    click R11 "#supplied-mechanism-fixture--cumulative-case-and-explained-results"
    click R12 "#practice-questions-with-explained-answers"
    click R13 "#revision-retention-and-readiness"
    click R14 "#optional-no-spend-practice-and-stop-conditions"
    click R15 "#cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [Start here: ten-minute local refresher](#start-here-ten-minute-local-refresher)
2. [Prerequisites rebuilt for this role](#prerequisites-rebuilt-for-this-role)
3. [Prerequisite recovery — supplied mechanism, not assumed memory](#prerequisite-recovery--supplied-mechanism-not-assumed-memory)
4. [How to study a stage without mistaking reading for learning](#how-to-study-a-stage-without-mistaking-reading-for-learning)
5. [Blueprint-to-learning map](#blueprint-to-learning-map)
6. [Stage 1 — Data Preparation for ML and AI](#stage-1--data-preparation-for-ml-and-ai)
7. [Stage 2 — ML Model and Foundation Model Development](#stage-2--ml-model-and-foundation-model-development)
8. [Stage 3 — Deployment and Orchestration of ML and AI Workflows](#stage-3--deployment-and-orchestration-of-ml-and-ai-workflows)
9. [Stage 4 — Operating, Monitoring, and Securing ML and AI Solutions](#stage-4--operating-monitoring-and-securing-ml-and-ai-solutions)
10. [Worked case — decisions in sequence](#worked-case--decisions-in-sequence)
11. [Supplied mechanism fixture — cumulative case and explained results](#supplied-mechanism-fixture--cumulative-case-and-explained-results)
12. [Practice questions with explained answers](#practice-questions-with-explained-answers)
13. [Revision, retention and readiness](#revision-retention-and-readiness)
14. [Optional no-spend practice and stop conditions](#optional-no-spend-practice-and-stop-conditions)
15. [Cross-roadmap handoff](#cross-roadmap-handoff)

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

A dataset is a collection of examples. Training data fits parameters; validation data selects settings; held-out test data estimates generalization. Precision is correct positive predictions divided by all positive predictions; recall is correct positives divided by all actual positives. Reusing the test set for tuning leaks information.

Recommended background: The updated guide recommends at least one year with SageMaker AI, Bedrock and related services, plus one year in a related engineering role. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

A missing-value imputer learns a replacement value from training features only.
A baseline is a simple comparison fixed without test outcomes. A hyperparameter is
a setting selected on validation data; test data is reserved for the final estimate.
**Recovery calculation:** training values `1, missing, 3, 5` have mean `(1+3+5)/3=3`,
so the transformed training inputs are `1,3,3,5`. Averaging validation/test inputs
too leaks information. Feature timestamps and label-availability timestamps must
both precede the relevant training/selection cutoff.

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
| 1 | Data Preparation for ML and AI | 28% | 1.1, 1.2, 1.3 | Stage 1 decision, exercise and correction |
| 2 | ML Model and Foundation Model Development | 24% | 2.1, 2.2, 2.3 | Stage 2 decision, exercise and correction |
| 3 | Deployment and Orchestration of ML and AI Workflows | 24% | 3.1, 3.2, 3.3 | Stage 3 decision, exercise and correction |
| 4 | Operating, Monitoring, and Securing ML and AI Solutions | 24% | 4.1, 4.2, 4.3 | Stage 4 decision, exercise and correction |

## Stage 1 — Data Preparation for ML and AI

**Official scope:** 28%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain1.html).

**Task coverage:** 1.1 Collect and store data; 1.2 Transform and engineer features; 1.3 Validate quality and bias.

### Learn the causal model

Ingestion preserves provenance, access scope and event time. Batch/stream choices affect freshness and reproducibility. Clean missing values and leakage before fitting preprocessing; fit learned transforms only on training data. For RAG, chunk authorized documents and track source versions with embeddings. Measure group representation and label quality. Data validation should reject broken schemas and quarantinable records rather than silently changing the training population.

### Produce evidence, then check it

**Try before reading the answer:** A feature contains the parcel's actual arrival timestamp. Can it predict lateness at dispatch?

**Explained answer:** No: it is unavailable at prediction time and leaks the outcome. Remove it and rebuild the evaluation; a high leaked score has no deployment value.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Glue integration and catalog capabilities](https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html); [S3 object/storage management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — ML Model and Foundation Model Development

**Official scope:** 24%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain2.html).

**Task coverage:** 2.1 Modeling approach; 2.2 Training and customization; 2.3 Model and AI evaluation.

### Learn the causal model

Choose a simple baseline before a costly model. Distinguish algorithm parameters from hyperparameters chosen during experimentation. Compare classical models, pretrained models and foundation models against task quality and interpretability. RAG supplies facts; fine-tuning adapts behavior. Evaluate classification thresholds and generative outputs separately. Version prompts, retrieval indexes and evaluation datasets so an apparent improvement can be reproduced.

### Produce evidence, then check it

**Try before reading the answer:** A classifier with 99% accuracy never detects rare late parcels. What went wrong?

**Explained answer:** Class imbalance makes overall accuracy misleading. Inspect recall, precision and the confusion matrix against the costs of missed versus false alerts.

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

## Stage 3 — Deployment and Orchestration of ML and AI Workflows

**Official scope:** 24%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain3.html).

**Task coverage:** 3.1 Deployment infrastructure; 3.2 Resource provisioning; 3.3 Automated ML and AI pipelines.

### Learn the causal model

Batch inference suits delay-tolerant jobs; real-time endpoints trade idle capacity for response time. Package dependencies and preprocessing together, register versions and define rollback. Pipelines separate validation, training, approval and deployment. Agentic workflows introduce tool calls and state: constrain permissions, timeouts, retries and budgets. CI/CD automation should make approved behavior repeatable, not turn every new model into an automatic production release.

### Produce evidence, then check it

**Try before reading the answer:** A retraining pipeline improves an offline metric but violates endpoint latency. Should the pipeline promote it?

**Explained answer:** No. Promotion gates must cover latency, cost, security and business metrics as well as predictive quality.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [SageMaker AI pipeline steps and orchestration](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html); [EC2 Auto Scaling behavior](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Operating, Monitoring, and Securing ML and AI Solutions

**Official scope:** 24%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain4.html).

**Task coverage:** 4.1 Inference and model monitoring; 4.2 Cost and performance; 4.3 Workload and endpoint security.

### Learn the causal model

Observe model quality, data drift, service latency, errors and agent tool activity separately. Training-serving skew is inconsistent transformation; concept drift changes the relationship between inputs and outcome. Autoscaling does not fix a model bug. Use least privilege, encrypted data and endpoints, redacted logs and controlled tool access. Optimize batching, instance/accelerator selection and model size only after measuring the relevant bottleneck.

### Produce evidence, then check it

**Try before reading the answer:** The model is accurate but logs raw customer addresses and prompts. Is the system ready?

**Explained answer:** No. Quality and privacy are independent gates. Minimize/redact logs, constrain access and retention, then verify the revised monitoring remains useful.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [CloudWatch monitoring capabilities](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html); [IAM identity and permission boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A delivery firm predicts late parcels and wants an assistant that explains approved delivery policies.

**Annotated reasoning:** Keep the supervised prediction pipeline separate from the retrieval-grounded policy assistant. Split parcel data by time to avoid future information leakage. Version data transforms with the model, evaluate precision/recall against business impact, and canary the chosen model. For the assistant, authorize retrieved documents, test prompt injection and measure supported answers. Bedrock and SageMaker AI choices follow workload control and lifecycle requirements.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Versioned data -> validation -> training/evaluation -> approved model registry
                                                -> canary serving -> monitored outcomes
Authorized documents -> retrieval -> foundation model -> constrained answer/tools
```

**Original miniature exercise with solution and retry:** Suppose 1,000 parcels include 50 late parcels. Predicting 'on time' for every parcel yields 950/1,000 = 95% accuracy but zero late-parcel recall. A model finding 30 late parcels with 10 false alerts has 30/40 = 75% precision and 30/50 = 60% recall. Retry with a higher missed-lateness penalty: consider the threshold and operational review capacity, not accuracy alone.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** The model's input distribution changes, but labels arrive two weeks later.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Monitor input drift and service health immediately, but do not claim drift proves accuracy loss. Collect delayed labels, evaluate cohort performance, investigate causes and gate retraining. Preserve the last known good version and avoid automatically promoting an unevaluated retrain.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Timestamped preparation, evaluation and promotion fixture

Fictional January 2026 day numbers below identify when a feature was available;
each label arrives the following day. `y=1` means late parcel. No personal data.

| Split / decision cutoff | Feature day:x / y | Available-label check |
|---|---|---|
| Train, fit after day 5 | 1:1/0; 2:missing/0; 3:3/1; 4:5/1 | Labels all available by day 5. |
| Validation, choose after day 8 | 6:missing/1; 7:6/1 | Labels available by day 8; never fit preprocessing here. |
| Test, score after day 11 | 9:1/0; 10:7/1 | These outcomes were unavailable when selecting the setting. |

Fit the training mean **3**. Baseline always predicts 0 (training label tie broken
as 0, rule fixed in advance): validation accuracy is **0/2**.
Candidate setting A predicts 1 when transformed x ≥ 2: validation inputs `[3,6]`
produce `[1,1]`, **2/2**. Setting B uses threshold 4: `[0,1]`, **1/2**.
Select A using validation, freeze `{imputer_mean:3, threshold:2, transform:v1,
training_days:[1,2,3,4]}`. Untouched test `[1,7]` gives `[0,1]`, **2/2**.
Do not tune again using these test labels.

The toy two-example result is not a credible real-world accuracy estimate.
For this exercise, the promotion rule additionally requires complete lineage,
same serving transform and no unresolved privacy gate. The fixture's latency/load
evidence is **absent**, so the correct production decision is **reject/hold**, not
'100% test accuracy, deploy'. A sandbox paper candidate can still be selected.

**Serving consistency check:** a missing live x must become 3 and predict 1.
An implementation replacing missing with 0 predicts 0: reject that serving artifact,
even if its model threshold file matches. Version preprocessing with the model.

**Mixed stages 1–4:** prepare timestamp-valid data, compare baseline/settings,
register the whole artifact, gate promotion, then monitor quality and skew separately.
**Retry:** a proposed feature 'actual arrival time' is available only after delivery.
Remove it from dispatch-time prediction, reconstruct historical features and repeat
the train/validation/test protocol. A good score from future information is invalid.
These arithmetic results are supplied, not a SageMaker training or endpoint run.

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

### MLA-C02 award check — preserve the beta and language boundary

The [MLA-C02 guide](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html),
re-read 2026-12-13, prints a **720 minimum scaled score** and explicitly qualifies
its pass/fail designation as not applying to the beta version. Do not convert
720 to 72% correct or promise ordinary exam reporting for the English beta.
The selected non-English MLA-C01 route is a different version; do not silently
apply the C02 map to it.

Trace one model from point-in-time training data through baseline comparison,
registered artifact, serving configuration and drift monitoring. Change the
feature availability to after the prediction time: the earlier validation
result is no longer trustworthy. Repair the data split before tuning or scaling.
Local checks do not establish SageMaker execution, model mastery or beta results.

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


**Planning range:** 12–20 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[AWS Certified Data Engineer - Associate](../DataEngineerAssociate/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
