# Teaching route — Databricks Certified Machine Learning Associate

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Foundational feature engineering, model comparison and governed deployment. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["1. Databricks ML and experiment lineage (36%)"]
    R04["2. Data processing without leakage (20%)"]
    R05["3. Choose, tune and explain a model (31%)"]
    R06["4. Deploy and monitor (13%)"]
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
    click R03 "#1-databricks-ml-and-experiment-lineage-36"
    click R04 "#2-data-processing-without-leakage-20"
    click R05 "#3-choose-tune-and-explain-a-model-31"
    click R06 "#4-deploy-and-monitor-13"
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
3. [1. Databricks ML and experiment lineage (36%)](#1-databricks-ml-and-experiment-lineage-36)
4. [2. Data processing without leakage (20%)](#2-data-processing-without-leakage-20)
5. [3. Choose, tune and explain a model (31%)](#3-choose-tune-and-explain-a-model-31)
6. [4. Deploy and monitor (13%)](#4-deploy-and-monitor-13)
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


## 1. Databricks ML and experiment lineage (36%)

**Objective map:** MLOps/runtime choices; UC versus workspace features/registry; feature create/write/train/score; online/offline tables; MLflow client logging/search, UI, registration/tags/aliases, code versus model promotion, compare runs and autologging.

An experiment must connect parameters, data version, artifacts and metrics. Log both a baseline and candidate, compare the same metric on the same held-out split, then register the candidate with a signature. A champion alias names a deployment choice; it is not evidence that the underlying model is objectively best. Offline features support training/batch work while online access serves low-latency use cases.

**Do and check:** A two-run comparison with feature lookup lineage and a reversible champion-alias decision. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: MLflow tracking, UC model registry and feature engineering — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Data processing without leakage (20%)

**Objective map:** Summary statistics; outlier tests (standard deviation/IQR); categorical/continuous visualization and comparisons; mean/median/mode imputation; one-hot suitability; log transformations.

Explore distributions before deleting extreme values: a rare failure may be the target, not bad data. Fit imputation and category encodings on training data only. Mean is sensitive to outliers; median is more robust. One-hot expands categories into indicators but may create too many columns. A log transform changes units and needs deliberate inverse interpretation.

**Do and check:** A preprocessing table with fit scope, transformed values and one retained extreme case. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: exploratory data analysis and feature engineering — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Choose, tune and explain a model (31%)

**Objective map:** Algorithm selection; imbalance; estimators/transformers; pipelines; random/grid/Bayesian search; parallel tuning; cross-validation/model counts; classification/regression metrics; inverse log; bias/variance; distributed Optuna; ML ROI; DL trade-offs; SHAP and feature selection.

An estimator learns from data; a transformer applies a transformation. Enclose learned preprocessing in the evaluation pipeline. Count tuning cost: six settings and four folds train 24 fold-models before any final refit. Use a simple baseline to ask whether ML creates enough value. Explanations such as SHAP describe a model's attribution under assumptions, not a causal guarantee.

**Do and check:** A tuning budget, metric choice and explanation of one prediction with a causality caveat. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: model training, Optuna, evaluation and model explainability — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Deploy and monitor (13%)

**Objective map:** Batch/realtime/streaming inference; custom endpoints; pandas batch; Lakeflow inference; endpoint traffic splits; Data profiling drift; custom metrics; deploy-code versus deploy-model trade-offs.

Choose serving mode from the time at which predictions are needed. A nightly queue does not need an always-on realtime endpoint. Keep feature transformations identical across training and inference. Profile inputs and measure delayed outcome quality; distribution drift can occur before labels arrive. Compare deploy-code/model choices using training cost, model size and organizational ownership.

**Do and check:** A serving-mode decision, staged rollout and two independent service/model monitors. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** Databricks docs: Model Serving, batch inference and data profiling — [official documentation](https://docs.databricks.com/aws/en/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional workshop predicts a repair's cost from inputs available at booking, such as device age and reported fault category. The eventual actual cost is the **target**, never an input feature; `log(actual_cost)` is a transformed training target, not a feature. Exclude actual cost and all its transformations from the input table. Fit preprocessing on the training split only, then compare a median-cost baseline against a regression model on later repairs.

For two held-out repairs, actual costs are 100 and 200. Suppose the model outputs natural-log predictions `ln(110)` and `ln(170)`. Apply `exp` to those predictions to obtain 110 and 170 in cost units; MAE is `(abs(100-110)+abs(200-170))/2 = 20`. Computing this metric directly on log values would measure a different quantity. If the training target were `log1p(cost)`, the inverse would instead be `expm1`; pair the actual transformation and inverse explicitly.

Record preprocessing, feature table, split boundaries, parameters and model signature. Choose batch inference if scheduling decisions are made once a night. An expensive realtime service would add cost without changing that decision deadline.

## Changed-condition retry

Rare high-cost repairs now dominate financial harm. Compare MAE with an explicitly cost-weighted metric and inspect subgroup errors before changing the model. A prediction useful on average may remain unsafe for the expensive tail; do not remove those cases as outliers without a domain reason.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Which outline is current on December 12, 2026? [Answer](#a1)
<a id="q2"></a>
**Q2.** Why not impute using the entire dataset? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does SHAP prove changing a feature causes a different outcome? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** The NEW outline effective December 9: 36% ML, 20% Data Processing, 31% Model Development, 13% Deployment/Monitoring. The landing page still shows older values. [Question](#q1)
<a id="a2"></a>
**A2.** That exposes held-out distribution information to training. Fit imputation within each training fold and apply it unchanged to that fold's validation data. [Question](#q2)
<a id="a3"></a>
**A3.** No. It explains a model's attribution relative to a method/background, not a controlled causal experiment. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — units, leakage and operational purpose

<a id="cq1"></a>
**C1.** A repair-cost model is trained on `log(cost)` targets and outputs `ln(110), ln(170)` for actual costs `100, 200`. The training table also contains actual cost as an input. Give the metric calculation and explain why it does not validate this training procedure. [Answer](#ca1)

<a id="cq2"></a>
**C2.** You test six settings with four folds and need predictions once nightly. What is the fold-training budget, where is imputation fitted, and why might realtime serving be unnecessary even if SHAP explanations look convincing? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** inverse with `exp` to get 110/170, then MAE `(10+30)/2=20` cost units. Actual cost—and any transformed copy—must be excluded from input features; it is unavailable at prediction time. Correct arithmetic cannot rescue leaked evaluation. Rebuild and compare with the baseline on later untouched data. Reread stages 2–3 and the worked scenario. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** 24 fold-models before any final refit; fit imputation within each training fold only. Batch inference can meet a nightly deadline without always-on endpoint cost. SHAP describes attribution, not business timeliness or causal validity. Version feature transforms and monitor quality separately from serving health. Reread stages 1–4. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [Machine-Learning-Professional](../Machine-Learning-Professional/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
