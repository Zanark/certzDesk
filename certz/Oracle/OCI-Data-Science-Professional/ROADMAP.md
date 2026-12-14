# Teaching route — Oracle Cloud Infrastructure Data Science Professional

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Specialist predictive-model lifecycle, explainability and managed MLOps architecture. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

**PARTIAL GUIDE — release/exam-readiness clearance deferred for this route only.** Stage 5 teaches the verified Oracle Open Data repository but cannot establish its equivalence to the exam's exact “OCI Open Data Service” label. Do not treat the domain map or completed paper exercises as all-objective clearance.

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

**Excluded research - outside the reviewed catalogue.** Partial teaching guide: current exam-label linkage for OCI Open Data Service remains unverified; repository and cluster examples do not close this objective.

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
    R03["Verified blueprint-domain route"]
    R04["1. Configure Data Science and its workspace (10% + 15%)"]
    R05["2. Prepare and reason about data (45%, part 1)"]
    R06["3. Train, explain and publish models (45%, part 2)"]
    R07["4. Automate and operate ML (20%)"]
    R08["5. Integrate related OCI services (10%)"]
    R09["Worked scenario: trace the mechanism"]
    R10["Changed-condition retry"]
    R11["Questions — attempt before the answer boundary"]
    R12["Explained answers"]
    R13["No-spend practice and a useful readiness record"]
    R14["Revision and cross-roadmap handoff"]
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
    R14 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#verified-blueprint-domain-route"
    click R04 "#1-configure-data-science-and-its-workspace-10--15"
    click R05 "#2-prepare-and-reason-about-data-45-part-1"
    click R06 "#3-train-explain-and-publish-models-45-part-2"
    click R07 "#4-automate-and-operate-ml-20"
    click R08 "#5-integrate-related-oci-services-10"
    click R09 "#worked-scenario-trace-the-mechanism"
    click R10 "#changed-condition-retry"
    click R11 "#questions--attempt-before-the-answer-boundary"
    click R12 "#explained-answers"
    click R13 "#no-spend-practice-and-a-useful-readiness-record"
    click R14 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [Verified blueprint-domain route](#verified-blueprint-domain-route)
4. [1. Configure Data Science and its workspace (10% + 15%)](#1-configure-data-science-and-its-workspace-10--15)
5. [2. Prepare and reason about data (45%, part 1)](#2-prepare-and-reason-about-data-45-part-1)
6. [3. Train, explain and publish models (45%, part 2)](#3-train-explain-and-publish-models-45-part-2)
7. [4. Automate and operate ML (20%)](#4-automate-and-operate-ml-20)
8. [5. Integrate related OCI services (10%)](#5-integrate-related-oci-services-10)
9. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
10. [Changed-condition retry](#changed-condition-retry)
11. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
12. [Explained answers](#explained-answers)
13. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
14. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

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

### Local Python rebuilding block

A **list** is an ordered collection; a **dictionary** maps named keys to values. A function takes inputs and returns a result; `for` repeats a step; `if` chooses a branch. This standard-library-only example uses fictional data and no provider API:

```python
rows = [
    {"device": "A", "hours": 10, "failed": 1},
    {"device": "B", "hours": 30, "failed": 0},
    {"device": "C", "hours": 20, "failed": 1},
]

def features(records):
    output = []
    for row in records:
        if row["hours"] >= 0:
            output.append({"device": row["device"], "days": row["hours"] / 24})
    return output

print([round(row["days"], 3) for row in features(rows)])
print(sum(row["failed"] for row in rows))
```

Expected output: `[0.417, 1.25, 0.833]`, then `2`. Division changes hours into days; `failed` stays out of the input features because it is the target. Bracketed iteration builds a new list; `round` changes display precision, not the underlying records. Predict the result if B has `hours=-1`: B is excluded and the first output becomes `[0.417, 0.833]`; the separate target count remains 2. In real work, quarantine invalid rows and align retained feature/label IDs rather than dropping one side independently. This is a refresher, not a complete Python or ML programming course.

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


## Verified blueprint-domain route

Rendered/expanded and read the public current exam's five weighted domains: 10% Introduction/Configuration, 15% Workspace, 45% ML Lifecycle, 20% MLOps, 10% Related Services. Published topic bullets are grouped in the stage maps, including Generative AI integration, Quick Actions and the explicitly optional Operators topic. The “OCI Open Data Service” objective has an unresolved product-naming/source gap described in stage 5; a listed topic is not a claim that this gap has been taught completely.

## 1. Configure Data Science and its workspace (10% + 15%)

**Objective map:** Overview/concepts, ADS SDK and tenancy configuration; projects/notebooks, Conda environments, Vault credentials and Git source management.

Configure the compartment, policies and network access before opening a notebook. Projects organize resources; notebooks provide interactive code execution; ADS supplies helpers across the lifecycle. Conda environments pin dependencies so training/serving need not silently diverge. Store credentials in a supported secret store rather than code, and version source separately from the mutable notebook session. Record which identity may read data, fetch secrets and publish models.

**Do and check:** A tenancy/workspace permission map, environment manifest and Git/Vault boundary. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI Data Science documentation: configuration, ADS, projects, notebooks, Conda, Vault and source repositories — [official documentation](https://docs.oracle.com/en-us/iaas/Content/data-science/using/overview.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Prepare and reason about data (45%, part 1)

**Objective map:** Lifecycle overview; acquire different sources; explore/prepare; visualize/profile.

Define the prediction time and available inputs before cleaning data. Split before fitting imputation or scaling and avoid features created after the event. Keep units explicit: a missing amount is not a zero purchase. Compare a simple business rule against ML before paying for training.

**Do and check:** A feature table with availability time, a split plan and a deliberately rejected leakage feature. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI Data Science Overview: ADS lifecycle and data preparation — [official documentation](https://docs.oracle.com/en-us/iaas/Content/data-science/using/overview.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Train, explain and publish models (45%, part 2)

**Objective map:** OCI/open-library training; Oracle AutoML; evaluation; global/local explanations; Model Catalog; deployment/invocation; ADS/Generative AI integration; LangChain deployment; optional Operators; AI Quick Actions.

Compare candidate models using a metric aligned to the actual harm. Precision counts correct positives among predicted positives; recall counts found positives among actual positives. Tune on validation data, use the test set once for the chosen procedure, and inspect subgroup errors. An explanation describes learned associations, not proof of causation. Global explanations summarize broader behavior; local explanations address an individual prediction. A cataloged artifact needs an input/output schema and compatible runtime before invocation. ADS/GenAI integration and Quick Actions can accelerate setup but must preserve licensing, endpoint permission and evaluation. Deploying a LangChain application still requires dependency packaging and tool controls. Study Operators as explicitly optional background, not an invented weighted requirement.

**Do and check:** A model card, local/global explanation comparison, artifact manifest and a classical-ML versus GenAI deployment decision. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI Data Science documentation: training, AutoML, explanations, model catalog/deployment, GenAI integration and AI Quick Actions — [official documentation](https://docs.oracle.com/en-us/iaas/Content/data-science/using/overview.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Automate and operate ML (20%)

**Objective map:** MLOps architecture; custom jobs; Data Science scaling; inference autoscaling; logging/monitoring; workflow pipelines.

A notebook is an interactive workspace, not a reproducible release by itself. Version source data references, code, environment and parameters; package a model artifact with a prediction contract. Jobs execute repeatable tasks and pipelines order dependent steps. A failed training step must not publish a half-built model as production-ready. Plan autoscaling from supported deployment signals and warm-up/capacity constraints. Distinguish training parallelism from inference replica scaling; neither fixes a corrupt feature pipeline. An HTTP endpoint needs input validation, caller authorization and an output schema in addition to the model. Monitor service health separately from model quality because correct HTTP responses can still be wrong predictions. Capture delayed outcomes for quality measurement and choose retraining based on evidence, not simply every alert.

**Do and check:** A pipeline with repeatable jobs, promotion gates, inference scaling signals and service/model rollback conditions. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** OCI Data Science documentation: MLOps, jobs, pipelines, scaling, logs and metrics — [official documentation](https://docs.oracle.com/en-us/iaas/Content/data-science/using/overview.htm); the exact exam source is in [SOURCES](SOURCES.md).
## 5. Integrate related OCI services (10%)

**Objective map:** Spark applications with Data Flow/Data Science; OCI Open Data Service; Data Labeling dataset creation/export.

Use a distributed Spark application when its workload justifies data movement and coordination, not simply because the data came from a cloud bucket. Keep the Data Flow job's identity and output contract explicit. A labeling dataset needs a schema, instructions and quality checks; exporting labels creates a separately governed artifact whose version must match training.

**Verified repository concept:** [Oracle Open Data](https://docs.oracle.com/en/programs/research/oracle-open-data/index.html) is a free repository of scientifically relevant datasets from trusted sources, curated with metadata and aligned with FAIR data principles. Its documented areas include life sciences, geospatial data and AI/ML. The public page explicitly says access needs **neither login nor payment**. Examples listed there include Open GWAS, Landsat and MODIS collections. Its role is supplying discoverable data and provenance, not provisioning a Hadoop cluster, training a model or hosting an inference endpoint.

**Worked no-download example:** suppose a geospatial project is choosing a public satellite dataset. First inspect its repository metadata for source, spatial/temporal coverage, version, units and applicable usage/attribution terms; free access alone does not establish suitability for a prediction problem. For an original fictional paper fixture—not extracted Landsat/MODIS data—take records `(tile A, day 1, value 10)` and `(tile A, day 2, value 20)` with a day-2 prediction cutoff. A feature-preparation step produces `(tile A, mean=15, cutoff=day 2)`. Record the dataset/version and transformation; do not include day-3 outcomes in prediction-time features. The repository provides source material; a local transformation, Data Flow job or Data Science workflow performs preparation under its own compute/cost contract. No dataset download, login or cloud resource is needed for this fixture.

**Unresolved exam-to-product boundary:** the exam says **“OCI Open Data Service.”** The verified repository page says **Oracle Open Data**; similar names and relevant data-science use do **not** establish exact objective equivalence. Authenticated topic metadata establishing that relationship remains unavailable. Obtain authoritative exam-topic linkage or provider clarification before closing this objective. **Big Data Service is a different documented managed Hadoop/Spark service and is not counted as coverage for this objective**; its earlier adjacent example has been removed from the teaching substitution. The repository itself is now sourced and taught, but this guide remains partial and deferred.

**Do and check:** A repository metadata/provenance checklist, the supplied cutoff/mean calculation, a repository-versus-compute boundary, and a versioned label/export manifest. Keep the unresolved exact exam-topic linkage visibly open; a correct mean does not close it.

**Primary reading:** [Oracle Open Data documentation](https://docs.oracle.com/en/programs/research/oracle-open-data/index.html), plus the [Data Science overview](https://docs.oracle.com/en-us/iaas/Content/data-science/using/overview.htm). The repository concept is verified; its exact linkage to the exam label remains unresolved in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional repair service predicts whether a device will fail in the next week. 'Technician replaced component' is not a legitimate input if it happens after the prediction. Reserve later dates for evaluation so the test better resembles future operation.

For an illustrative set of 20 actual failures, the model flags 12, 9 of which really fail. Precision is 9/12 = 75%; recall is 9/20 = 45%. A cheap inspection may justify lowering the threshold to catch more failures, while an expensive automatic shutdown may require stronger precision. Package the chosen model with its feature schema, threshold, evaluation date and rollback artifact.

## Changed-condition retry

The device mix changes and the endpoint remains fast, but failures are missed more often. Check input distributions, label delay and subgroup recall before retraining. A lower threshold is a reversible policy change with a different false-alarm cost; it is not proof the old model generalizes.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Why exclude a repair outcome from prediction inputs? [Answer](#a1)
<a id="q2"></a>
**Q2.** Is a healthy endpoint the same as a healthy model? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does drift prove retraining will help? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** It is not available at prediction time and leaks the future answer, producing misleading offline results. [Question](#q1)
<a id="a2"></a>
**A2.** No. Availability and latency describe serving; outcome-based quality can degrade while every request returns HTTP success. [Question](#q2)
<a id="a3"></a>
**A3.** No. Drift signals a change. Check labels, business impact, data defects and whether a candidate improves the relevant metric before promotion. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — preserve the prediction contract

<a id="cq1"></a>
**C1.** A notebook uses “component replaced tomorrow” as an input and achieves excellent offline accuracy. The job publishes only a model file, without environment or feature schema. Name the data and release defects, then propose a valid comparison. [Answer](#ca1)

<a id="cq2"></a>
**C2.** In the worked fixture, precision is 9/12 and recall 9/20. After a device-mix change, the endpoint remains fast but recall falls. Would adding replicas, lowering the threshold, or retraining each address the same problem? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** tomorrow's replacement leaks the outcome; remove it and evaluate a baseline/candidate on later untouched data with only prediction-time features. Version schema, dependencies, code/data references and model artifact before publishing. Otherwise successful training cannot establish reproducible inference. Reread the local Python block and stages 1–4. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** replicas address supported capacity/latency constraints, not missed failures. A lower threshold trades additional false alarms for possible recall; quantify that cost. Retrain only after checking feature defects, label delay, subgroup drift and held-out candidate improvement. The original 75% precision/45% recall illustrate separate quality dimensions. Reread stages 2–4 and the retry. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with the [provider index](../README.md) to choose the next complementary architecture route. Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
