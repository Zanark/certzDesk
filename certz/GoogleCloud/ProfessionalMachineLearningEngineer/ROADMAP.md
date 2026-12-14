# Professional Machine Learning Engineer — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [Professional Machine Learning Engineer exam](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english.pdf). Active credential / published exam route.
Weights below refer to the inspected standard content blueprint, not a guarantee of
the number of questions on any form or beta. Google weights are approximate; rounded
totals need not equal 100%. Provider material can change.


**Version/availability caution:** The current PDF uses Gemini Enterprise Agent Platform naming and includes generative AI, agents, foundation models and monitoring. Its approximate domain weights are 13, 16, 21, 20, 18 and 13 percent, summing to 101%; these provider-published rounded figures are preserved, not silently normalized. The credential page also links an older *_3.1_final.pdf; the primary 'View exam guide' PDF was inspected and is the route mapped here. Do not silently combine different guide editions.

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
    R06["Stage 1 — Architecting low-code AI solutions"]
    R07["Stage 2 — Collaborating within and across teams to manage data and models"]
    R08["Stage 3 — Scaling prototypes into ML models"]
    R09["Stage 4 — Serving and scaling models"]
    R10["Stage 5 — Automating and orchestrating ML pipelines"]
    R11["Stage 6 — Monitoring AI solutions"]
    R12["Worked case — decisions in sequence"]
    R13["Supplied mechanism fixture — cumulative case and explained results"]
    R14["Practice questions with explained answers"]
    R15["Revision, retention and readiness"]
    R16["Optional no-spend practice and stop conditions"]
    R17["Cross-roadmap handoff"]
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
    R16 --> R17
    R17 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#start-here-ten-minute-local-refresher"
    click R02 "#prerequisites-rebuilt-for-this-role"
    click R03 "#prerequisite-recovery--supplied-mechanism-not-assumed-memory"
    click R04 "#how-to-study-a-stage-without-mistaking-reading-for-learning"
    click R05 "#blueprint-to-learning-map"
    click R06 "#stage-1--architecting-low-code-ai-solutions"
    click R07 "#stage-2--collaborating-within-and-across-teams-to-manage-data-and-models"
    click R08 "#stage-3--scaling-prototypes-into-ml-models"
    click R09 "#stage-4--serving-and-scaling-models"
    click R10 "#stage-5--automating-and-orchestrating-ml-pipelines"
    click R11 "#stage-6--monitoring-ai-solutions"
    click R12 "#worked-case--decisions-in-sequence"
    click R13 "#supplied-mechanism-fixture--cumulative-case-and-explained-results"
    click R14 "#practice-questions-with-explained-answers"
    click R15 "#revision-retention-and-readiness"
    click R16 "#optional-no-spend-practice-and-stop-conditions"
    click R17 "#cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [Start here: ten-minute local refresher](#start-here-ten-minute-local-refresher)
2. [Prerequisites rebuilt for this role](#prerequisites-rebuilt-for-this-role)
3. [Prerequisite recovery — supplied mechanism, not assumed memory](#prerequisite-recovery--supplied-mechanism-not-assumed-memory)
4. [How to study a stage without mistaking reading for learning](#how-to-study-a-stage-without-mistaking-reading-for-learning)
5. [Blueprint-to-learning map](#blueprint-to-learning-map)
6. [Stage 1 — Architecting low-code AI solutions](#stage-1--architecting-low-code-ai-solutions)
7. [Stage 2 — Collaborating within and across teams to manage data and models](#stage-2--collaborating-within-and-across-teams-to-manage-data-and-models)
8. [Stage 3 — Scaling prototypes into ML models](#stage-3--scaling-prototypes-into-ml-models)
9. [Stage 4 — Serving and scaling models](#stage-4--serving-and-scaling-models)
10. [Stage 5 — Automating and orchestrating ML pipelines](#stage-5--automating-and-orchestrating-ml-pipelines)
11. [Stage 6 — Monitoring AI solutions](#stage-6--monitoring-ai-solutions)
12. [Worked case — decisions in sequence](#worked-case--decisions-in-sequence)
13. [Supplied mechanism fixture — cumulative case and explained results](#supplied-mechanism-fixture--cumulative-case-and-explained-results)
14. [Practice questions with explained answers](#practice-questions-with-explained-answers)
15. [Revision, retention and readiness](#revision-retention-and-readiness)
16. [Optional no-spend practice and stop conditions](#optional-no-spend-practice-and-stop-conditions)
17. [Cross-roadmap handoff](#cross-roadmap-handoff)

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

A feature is model input; a label is the known outcome. A training split fits the model, validation selects settings and an untouched test split evaluates it. Precision measures correctness among predicted positives; recall measures the fraction of actual positives found. Drift is a change in data or relationships, not automatically proof of error.

Recommended background: No formal prerequisites. Google recommends 3+ years of industry experience including 1+ years designing/managing Google Cloud solutions; the guide assumes Python/SQL comprehension. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

Recover Python/SQL and fitting locally with an existing interpreter, not a cloud
notebook. A Python tuple below is `(feature_day, x, label)`; `None` represents
missing data, like SQL NULL. A list comprehension selects rows; `sum/len` computes
a mean. Fitting learns values from training rows; validation chooses a setting;
test labels are reserved for the final score. **Recovery SQL:** `SELECT AVG(x)
FROM examples WHERE feature_day<=4` ignores NULL and yields 3 for x=`1,NULL,3,5`.
Filtering by day before averaging is essential: a global AVG leaks future features.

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
| 1 | Architecting low-code AI solutions | ~13% | 1.1, 1.2 | Stage 1 decision, exercise and correction |
| 2 | Collaborating within and across teams to manage data and models | ~16% | 2.1, 2.2, 2.3 | Stage 2 decision, exercise and correction |
| 3 | Scaling prototypes into ML models | ~21% | 3.1, 3.2, 3.3 | Stage 3 decision, exercise and correction |
| 4 | Serving and scaling models | ~20% | 4.1, 4.2 | Stage 4 decision, exercise and correction |
| 5 | Automating and orchestrating ML pipelines | ~18% | 5.1, 5.2 | Stage 5 decision, exercise and correction |
| 6 | Monitoring AI solutions | ~13% | 6.1, 6.2 | Stage 6 decision, exercise and correction |

## Stage 1 — Architecting low-code AI solutions

**Official scope:** approximately 13%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english.pdf).

**Task coverage:** 1.1 BigQuery ML and AutoML; 1.2 AI APIs and foundation models.

### Learn the causal model

Start from task type: classification, regression, forecasting and clustering imply different evaluation. BigQuery ML keeps suitable modeling close to SQL data; AutoML reduces model-selection work; prebuilt APIs can solve document/image/language tasks without custom training. Model Garden/foundation-model choice still requires quality, safety, latency and cost evaluation. Low-code does not mean data preparation or responsibility disappears.

### Produce evidence, then check it

**Try before reading the answer:** Would you train a new image model before testing whether an existing API meets an ordinary document extraction need?

**Explained answer:** Not without a reason. Benchmark a managed baseline first, then justify customization by measured quality, control or cost gaps.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [BigQuery data and analytics capabilities](https://cloud.google.com/bigquery/docs/introduction); [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Collaborating within and across teams to manage data and models

**Official scope:** approximately 16%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english.pdf).

**Task coverage:** 2.1 Explore/preprocess data; 2.2 Notebook collaboration; 2.3 Experiment tracking.

### Learn the causal model

Choose SQL, Dataflow, Spark or in-memory processing by scale and complexity. Protect PII and ensure shared features have consistent definitions. Notebooks support exploration but need identity, dependency and reproducibility controls. Track dataset versions, parameters, artifacts and lineage across experiments. Evaluate predictive metrics and generative outputs separately; an LLM judge needs calibration and cannot certify its own truth.

### Produce evidence, then check it

**Try before reading the answer:** Two teammates obtain different scores from the same model name. What evidence should be compared?

**Explained answer:** Exact artifact, data version/split, preprocessing, parameters, environment and metric implementation. A display name alone cannot identify an experiment.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform); [Dataflow batch/stream processing model](https://cloud.google.com/dataflow/docs/overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 3 — Scaling prototypes into ML models

**Official scope:** approximately 21%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english.pdf).

**Task coverage:** 3.1 Model/product strategy; 3.2 Training and tuning; 3.3 Hardware strategy.

### Learn the causal model

Choose model type, explainability, deployment plan and cost before increasing complexity. Organize tabular, text, image and other training data with reproducible ingestion. Custom training, managed training and tuning offer different control. CPU/GPU/TPU selection follows supported operations, memory and throughput; distributed training adds communication overhead. Foundation-model tuning must be justified against prompting/RAG baselines.

### Produce evidence, then check it

**Try before reading the answer:** A small dataset trains faster on CPU than a large accelerator setup. Is the measurement necessarily wrong?

**Explained answer:** No. Startup, transfer and distributed coordination can dominate. Measure end-to-end performance and cost for the actual workload.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Serving and scaling models

**Official scope:** approximately 20%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english.pdf).

**Task coverage:** 4.1 Serving/version rollout; 4.2 Online serving scale.

### Learn the causal model

Batch inference tolerates delay; online endpoints need latency and capacity planning. Package preprocessing and model dependencies consistently using suitable containers/services. Model Registry tracks versions; canaries and A/B tests answer different rollout questions. Feature serving, endpoint access, hardware and autoscaling must preserve training-serving consistency and privacy. A model's offline score does not describe its live latency.

### Produce evidence, then check it

**Try before reading the answer:** A good model times out during peak traffic. Does retraining address the immediate cause?

**Explained answer:** Not necessarily. Inspect serving capacity, request size, dependency latency and scaling behavior; keep model quality and service performance as separate signals.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform); [Cloud Run execution model and constraints](https://cloud.google.com/run/docs/overview/what-is-cloud-run). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 5 — Automating and orchestrating ML pipelines

**Official scope:** approximately 18%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english.pdf).

**Task coverage:** 5.1 End-to-end pipelines; 5.2 Retraining automation.

### Learn the causal model

Use managed pipelines, orchestration or custom workflows to version preprocessing, validation, training and deployment. Ensure identical feature transformations at training and serving. CI/CD/CT separates code delivery, deployment and retraining; it must retain validation/approval gates. Define retraining triggers from data/label availability and impact rather than automatically promoting every newly trained artifact.

### Produce evidence, then check it

**Try before reading the answer:** Why might a successful training job still fail the release pipeline?

**Explained answer:** Data/model validation, subgroup quality, latency, cost, security or reproducibility gates may fail. Training completion is not acceptance.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform); [Cloud Build execution and configuration](https://cloud.google.com/build/docs/overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 6 — Monitoring AI solutions

**Official scope:** approximately 13%; [primary domain/task detail](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english.pdf).

**Task coverage:** 6.1 AI risks; 6.2 Monitor/test/troubleshoot.

### Learn the causal model

Protect against prompt manipulation, data exfiltration and model misuse with access control, constrained tools, filters and Model Armor where appropriate. Evaluate bias and explainability along with quality. Distinguish data drift, concept drift, feature-attribution change and training-serving skew. Establish continuous evaluation with labels where available; monitor generated outputs for grounding and policy compliance without exposing sensitive logs.

### Produce evidence, then check it

**Try before reading the answer:** Can an absence of drift alarms prove that a model remains fair?

**Explained answer:** No. Drift detection covers selected distributions, not every subgroup outcome or harm. Evaluate relevant fairness and quality criteria explicitly.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [Google Cloud architecture framework](https://cloud.google.com/architecture/framework) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Google managed AI/ML platform overview](https://cloud.google.com/vertex-ai/docs/start/introduction-unified-platform); [Security Command Center coverage and capabilities](https://cloud.google.com/security-command-center/docs/security-command-center-overview); [RAG Engine ingestion, retrieval and generation](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-overview). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A medical appointment service predicts no-shows and uses an assistant to explain scheduling policies, without diagnosing patients.

**Annotated reasoning:** Separate prediction from generated explanations. Establish a simple baseline, temporal data split and subgroup evaluation. Use BigQuery ML/AutoML for an appropriate low-code baseline or custom training when justified. Version data, transforms and models; choose batch versus online serving from response needs. Ground generated policy answers and keep sensitive data out of unnecessary model context.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Source data -> validated features -> reproducible experiment -> approved version
                                                   -> batch/online serving -> labeled evaluation
Authorized policy -> retrieval -> model answer -> groundedness/safety evaluation
```

**Original miniature exercise with solution and retry:** With 100 actual no-shows, a model flags 80 appointments and catches 60 true no-shows. Precision is 60/80 = 75%; recall is 60/100 = 60%. Retry when intervention capacity is only 40 appointments daily: rank/threshold selection must consider operational capacity and subgroup impact, not just maximizing recall. Re-evaluate on untouched, temporally appropriate data before comparing models.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** A new hospital changes patient mix while true no-show labels are delayed.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Monitor service health and input drift now, collect delayed labels and evaluate each cohort before retraining/promotion. An automatic retrain on fresh unlabeled data cannot demonstrate improved predictive quality. Preserve rollback and patient-impact review.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Executable local temporal-split and serving-transform fixture

Original data: January 2026 feature days 1,2,3,4 are training; 6,7 validation;
9,10 test. Each label becomes available the following day. Fit after day5,
choose settings after day8, and report test results only after day11. The future
test outcomes do not influence the imputer, baseline or selected threshold.
The following standard-library-only Python runs in memory with no network/files.

```python
import hashlib
import json

rows = [(1, 1, 0), (2, None, 0), (3, 3, 1), (4, 5, 1),
        (6, None, 1), (7, 6, 1), (9, 1, 0), (10, 7, 1)]
train = [r for r in rows if r[0] <= 4]
valid = [r for r in rows if 6 <= r[0] <= 7]
test = [r for r in rows if r[0] >= 9]
known = [x for _, x, _ in train if x is not None]
mean = sum(known) / len(known)  # fit on training only: 3.0
baseline = int(sum(y for _, _, y in train) > len(train) / 2)
# Tied training labels select baseline 0 under this predeclared rule.
def transform(x):
    return mean if x is None else x
def score(data, threshold):
    return sum(int(transform(x) >= threshold) == y
               for _, x, y in data) / len(data)
scores = {t: score(valid, t) for t in (2, 4)}
chosen = max(scores, key=lambda t: (scores[t], -t))
artifact = {"mean": mean, "threshold": chosen, "transform": "v1",
            "training_rows": train}
digest = hashlib.sha256(json.dumps(artifact, sort_keys=True).encode()).hexdigest()
print("mean", mean, "baseline", baseline)
print("validation", scores, "test", score(test, chosen))
print("serving_missing", int(transform(None) >= chosen))
print("wrong_zero_fill", int(0 >= chosen))
assert score(valid, chosen) == score(test, chosen) == 1.0
assert int(transform(None) >= chosen) != int(0 >= chosen)
assert len(digest) == 64  # same canonical artifact produces the same digest
```

**Expected output:** mean3.0, baseline0, validation `{2:1.0,4:0.5}`, test1.0;
serving_missing1 versus wrong_zero_fill0. Validation baseline accuracy is 0/2.
Imputed validation inputs are `[3,6]`; threshold2 gives `[1,1]`, threshold4
`[0,1]`. Untouched test `[1,7]` gives `[0,1]`. Repeating this deterministic
artifact serialization produces the same digest; changing preprocessing/rows
changes the artifact identity.

**Mixed stages 1–6:** a low-code/custom baseline choice still needs versioned data,
reproducible experiments, appropriate training/serving resources, pipeline gates
and monitoring. This toy rule/fit is not a trained production neural model.
Promotion rule here also requires latency, privacy, subgroup and operational
evidence; those are **missing**, so hold production promotion despite 2/2 test
success. Reject a serving package using zero-fill because it changes behavior.

**Retry:** someone recomputes the imputer on all rows, or chooses threshold after
seeing test mistakes. Reject the experiment, restore temporal boundaries and
evaluate a newly fixed procedure without reusing test data for tuning. Do not
claim this eight-row demonstration establishes real-world predictive accuracy.
No Google service, training job, endpoint, install or cloud credential is needed.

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


**Planning range:** 14–24 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[Professional Data Engineer](../ProfessionalDataEngineer/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
