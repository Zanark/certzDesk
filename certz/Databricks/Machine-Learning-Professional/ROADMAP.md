# Teaching route — Databricks Certified Machine Learning Professional

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Advanced production ML platform, distributed learning and monitored lifecycle architecture. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["1. Distributed model development (44%, part 1)"]
    R04["2. Feature correctness and experiment depth (44%, part 2)"]
    R05["3. Release and validate the lifecycle (44%, part 1)"]
    R06["4. Retrain and diagnose drift (44%, part 2)"]
    R07["5. Controlled model deployment (12%)"]
    R08["Worked scenario: trace the mechanism"]
    R09["Changed-condition retry"]
    R10["Questions — attempt before the answer boundary"]
    R11["Explained answers"]
    R12["No-spend practice and a useful readiness record"]
    R13["Revision and cross-roadmap handoff"]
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
    R13 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#1-distributed-model-development-44-part-1"
    click R04 "#2-feature-correctness-and-experiment-depth-44-part-2"
    click R05 "#3-release-and-validate-the-lifecycle-44-part-1"
    click R06 "#4-retrain-and-diagnose-drift-44-part-2"
    click R07 "#5-controlled-model-deployment-12"
    click R08 "#worked-scenario-trace-the-mechanism"
    click R09 "#changed-condition-retry"
    click R10 "#questions--attempt-before-the-answer-boundary"
    click R11 "#explained-answers"
    click R12 "#no-spend-practice-and-a-useful-readiness-record"
    click R13 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [1. Distributed model development (44%, part 1)](#1-distributed-model-development-44-part-1)
4. [2. Feature correctness and experiment depth (44%, part 2)](#2-feature-correctness-and-experiment-depth-44-part-2)
5. [3. Release and validate the lifecycle (44%, part 1)](#3-release-and-validate-the-lifecycle-44-part-1)
6. [4. Retrain and diagnose drift (44%, part 2)](#4-retrain-and-diagnose-drift-44-part-2)
7. [5. Controlled model deployment (12%)](#5-controlled-model-deployment-12)
8. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
9. [Changed-condition retry](#changed-condition-retry)
10. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
11. [Explained answers](#explained-answers)
12. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
13. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Start here, or rebuild forgotten prerequisites

A **table** is rows with named columns; SQL filters, joins and aggregates those rows. `SELECT tenant, SUM(amount) FROM orders GROUP BY tenant` produces one row per tenant, not one row per order. A **join** combines matching rows; two matches on each side can produce four rows. A **null** is missing/unknown, not zero. Before processing data, write its **grain**: what exactly one row means.

Spark distributes processing across workers. Its DataFrame operations describe work; an action triggers execution. A **shuffle** moves records between workers for operations such as joins and aggregation; skew means one key receives disproportionate work. **Delta Lake** adds a transaction log to data files; **Unity Catalog** governs objects and access. Bronze preserves landed input, silver cleans it, and gold serves a use case: these are design roles, not a guarantee of correct data.

For machine learning, features are inputs, labels are known answers, training fits parameters, and inference predicts. A test set must remain unseen during selection. **MLflow** records experiments and packages models; registration does not automatically make a model safe to deploy. In RAG, retrieval supplies relevant source passages to a language model; generation must still be evaluated. A **serving endpoint** accepts network requests; authorization, capacity and cost remain separate concerns.

**First action, no account:** write three fictional order rows with an ID, tenant, event time and amount. Add one duplicate and one missing amount. Predict the total before and after deduplication. Keep the table as your input fixture; do not confuse a paper trace with a Databricks execution.

**Working glossary:** ETL means extract, transform and load. A DAG is a directed acyclic graph: tasks point to dependent tasks, with no cycle. CI/CD automates integration and controlled delivery of reviewed changes; a Declarative Automation Bundle packages resource/configuration definitions by environment. A UDF is a user-defined function applied in processing. A checkpoint records streaming progress/state for recovery. A watermark defines how event-time lateness affects supported stateful processing; it is not a universal promise to retain every late event. CDC means change data capture. SCD1 stores current dimension values; SCD2 retains versions and validity intervals. ABAC means attribute-based access control using governed attributes/tags; an ACL is an access-control list. A PyFunc model packages a Python prediction interface. MCP is Model Context Protocol, an interface for exposing model tools/resources; connecting it creates a trust boundary, not automatic permission. MLOps is the engineering lifecycle around developing, testing, deploying and monitoring models. A metric is a measurement; a model signature is an input/output schema, not a human approval.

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


## 1. Distributed model development (44%, part 1)

**Objective map:** SparkML suitability/pipelines/estimators/transformers/tuning/evaluation/batch-stream scoring; SparkML vs single node; Spark/Pandas Function API scaling; Optuna/MLflow; Ray tuning; vertical/horizontal and model/data parallel trade-offs; group-specific models.

Use single-node training when the data/model fit and distributed coordination costs more than it saves. SparkML distributes appropriate algorithms; Ray and other frameworks fit different training workloads. Data parallelism processes batches with replicated models, while model parallelism divides model state. Per-group training can parallelize independent models but must handle tiny groups and skew.

**Do and check:** A scale-out decision with data/model memory estimates and a small-group fallback. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: distributed training, SparkML, Ray and Optuna — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Feature correctness and experiment depth (44%, part 2)

**Objective map:** Nested MLflow runs; custom metrics/parameters/artifacts; custom models with realtime features; point-in-time lookups; automated FeatureEngineering Client pipelines; online tables via SDK; streaming/on-demand features.

A feature lookup must use the value available at the historical prediction time. Joining the latest customer total to an old label leaks the future. Preserve event and availability times, then test late updates. Nested runs organize tuning without replacing explicit data lineage. On-demand features need the same definition at training and inference.

**Do and check:** A point-in-time join fixture with a future value that must not be used, plus run lineage. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: feature engineering and advanced MLflow — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Release and validate the lifecycle (44%, part 1)

**Objective map:** Deploy-code lifecycle architecture; Databricks lifecycle features; unit/integration tests; test organization; scalable environments; bundle-defined serving, experiments and registered models.

Unit-test pure transformations with fixed inputs and schema assertions. Integration-test feature lookup, training, registration and serving contracts as a chain. A bundle declares deployable assets, but each environment still needs scoped identities, data access and dependency configuration. Keep production promotion separate from successful training.

**Do and check:** A dev/test/prod dependency map and one failure-injection test per promotion boundary. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: Declarative Automation Bundles and ML CI/CD — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Retrain and diagnose drift (44%, part 2)

**Objective map:** Automated retraining triggers/candidate choice; numerical/categorical drift tests; monitor types; snapshot/time-series/inference monitors; logs/health/quality; thresholds; baseline/windows; custom/sliced metrics; latency/request/error/CPU/memory.

Drift is a signal, not a command to replace the model. Separate an input schema incident, a business shift and a serving-capacity problem. Profile both the whole population and meaningful slices. A candidate must pass quality, safety and service gates before replacing a champion; keep the old artifact available for rollback.

**Do and check:** A monitoring-to-triage decision tree and retraining workflow with a no-promote path. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: Lakehouse Monitoring/data profiling and Model Serving metrics — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 5. Controlled model deployment (12%)

**Objective map:** Blue-green/canary suitability; serving rollout; custom PyFunc artifacts in UC; queries and deployments via REST, MLflow Deployments SDK or UI.

Canary sends some traffic to a candidate while retaining the old path; blue-green separates complete environments. Neither is safe without comparable measurements and rollback thresholds. PyFunc packages custom behavior, so validate its input/output and dependencies, not only the estimator. Ensure the caller is authorized at the endpoint.

**Do and check:** A rollout plan with traffic split, observation window, quality guardrail and rollback artifact. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: custom model serving, REST APIs and MLflow deployment — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional subscription service scores churn risk. On March 1 a customer's spend is 100; by April 1 it is 1000 after a retention offer. A March 1 training example must not use April's value. Make the feature lookup point-in-time correct, then compare candidates with a fixed split and a stable business metric.

Log a candidate as a nested experiment, run unit/integration checks, deploy to a low-traffic canary and monitor both latency and delayed churn labels. An apparent offline improvement caused by a future feature is a failure, even if the endpoint is fast. The illustrative trace can be checked manually; no serving endpoint was created.

## Changed-condition retry

A new regional customer segment causes drift but overall accuracy barely changes. Slice metrics by region and check sample counts and label delay. Hold promotion if the affected segment regresses; do not average away harm or retrain automatically on unvalidated labels.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Why preserve event and availability time? [Answer](#a1)
<a id="q2"></a>
**Q2.** Is distributed training always preferable? [Answer](#a2)
<a id="q3"></a>
**Q3.** Can a drift alert directly promote a new model? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** An event may be recorded late. Reproducing what was knowable at prediction time requires more than the final event timestamp. [Question](#q1)
<a id="a2"></a>
**A2.** No. Communication, scheduling and serialization can dominate smaller jobs. Select it from measured workload constraints. [Question](#q2)
<a id="a3"></a>
**A3.** It should not. Drift initiates diagnosis; candidate training and independent validation gates determine whether promotion is justified. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — point-in-time truth and reversible releases

<a id="cq1"></a>
**C1.** A feature lookup joins today's account balance onto transactions from last month. Distributed tuning improves validation results. What invariant failed, and why would additional workers not repair it? [Answer](#ca1)

<a id="cq2"></a>
**C2.** A candidate is promoted to champion, then input drift increases while labels arrive seven days later. Propose a reversible serving/monitoring response without claiming drift proves the model is worse. [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** each training row must use only feature values available at its prediction time; today's balance leaks later information. Rebuild point-in-time lookups, split/evaluate correctly and rerun a baseline before tuning. Distributed search accelerates the wrong experiment if that invariant is broken. Reread stages 1–2 and the lifecycle validation in stage 3. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** preserve the prior model/environment and use controlled traffic/rollback criteria. Check input schema, freshness and serving errors now; evaluate delayed labels and subgroup outcomes when available. Drift is a diagnostic signal, not proof of harm or an automatic retraining mandate. Track alias/artifact versions and prevent a failed pipeline from promoting an incomplete model. Reread stages 3–5. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with the [provider index](../README.md) to choose the next complementary architecture route. Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
