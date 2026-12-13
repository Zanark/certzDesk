# AI-300: keep both models and generative workflows operable

[Entry/status/costs](README.md) · [Read official evidence](SOURCES.md)

**December 12, 2026 edition; 2027 planning target, not guaranteed availability.** Everything below is paper-based. Read code as a notation; do not install Python, create a tenant, invoke a model or deploy a service.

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
    R01["Local prerequisite capsule"]
    R02["P1 — Infrastructure is also an input to reproducibility"]
    R03["P2 — Train, compare and register without leakage"]
    R04["P3 — Deploy progressively and know what rollback restores"]
    R05["P4 — Drift is a signal, not a retrain command"]
    R06["P5 — Add generative AI as a versioned system"]
    R07["P6 — Evaluate and observe more than fluent text"]
    R08["P7 — Optimize retrieval or customize for the actual failure"]
    R09["Cumulative revision and final defense"]
    R10["Complete AI-300 blueprint map"]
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
    R10 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#local-prerequisite-capsule"
    click R02 "#p1--infrastructure-is-also-an-input-to-reproducibility"
    click R03 "#p2--train-compare-and-register-without-leakage"
    click R04 "#p3--deploy-progressively-and-know-what-rollback-restores"
    click R05 "#p4--drift-is-a-signal-not-a-retrain-command"
    click R06 "#p5--add-generative-ai-as-a-versioned-system"
    click R07 "#p6--evaluate-and-observe-more-than-fluent-text"
    click R08 "#p7--optimize-retrieval-or-customize-for-the-actual-failure"
    click R09 "#cumulative-revision-and-final-defense"
    click R10 "#complete-ai-300-blueprint-map"
```

**Text route and direct section links:**

1. [Local prerequisite capsule](#local-prerequisite-capsule)
2. [P1 — Infrastructure is also an input to reproducibility](#p1--infrastructure-is-also-an-input-to-reproducibility)
3. [P2 — Train, compare and register without leakage](#p2--train-compare-and-register-without-leakage)
4. [P3 — Deploy progressively and know what rollback restores](#p3--deploy-progressively-and-know-what-rollback-restores)
5. [P4 — Drift is a signal, not a retrain command](#p4--drift-is-a-signal-not-a-retrain-command)
6. [P5 — Add generative AI as a versioned system](#p5--add-generative-ai-as-a-versioned-system)
7. [P6 — Evaluate and observe more than fluent text](#p6--evaluate-and-observe-more-than-fluent-text)
8. [P7 — Optimize retrieval or customize for the actual failure](#p7--optimize-retrieval-or-customize-for-the-actual-failure)
9. [Cumulative revision and final defense](#cumulative-revision-and-final-defense)
10. [Complete AI-300 blueprint map](#complete-ai-300-blueprint-map)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local prerequisite capsule

**Machine learning** learns patterns from examples. A **feature** is an input available at prediction time; a **label/target** is the outcome to predict. **Training** learns parameters; **validation** helps choose settings; a held-out **test set** estimates performance after choices are fixed. **Leakage** occurs when future/outcome information slips into features or evaluation choices.

**MLOps** makes this repeatable and operable: version data/code/environment/model, test and deploy, observe and improve. **GenAIOps** adds prompts, retrieval indexes, tool contracts, variable text outputs, safety and generative evaluation. The credential calls their combined work **AIOps**. Do not confuse that local usage with an automatic IT-incident remediation product.

**Workspace** organizes Azure Machine Learning assets/jobs. A **datastore** describes a storage connection; a **data asset** versions a data reference. **Compute** runs work; an **environment** specifies runtime/dependencies; a **component** is a reusable pipeline step; a **registry** shares versioned assets. **MLflow** tracks runs and packages models; registration is not deployment.

**Git** versions source; a **commit** identifies a snapshot. **GitHub Actions** runs automation. **IaC** (infrastructure as code) describes intended infrastructure, for example Bicep; **Azure CLI** sends management commands. **Managed identity** is a workload identity; **RBAC** determines allowed operations. Network isolation complements, but never replaces, identity.

### Tiny Python-reading bridge, no execution

```python
records = [{"age_days": 10, "actual_hours": 4},
           {"age_days": 20, "actual_hours": 6}]
predicted = [5, 5]
errors = [abs(row["actual_hours"] - pred)
          for row, pred in zip(records, predicted)]
mae = sum(errors) / len(errors)
```

`records` is a list of dictionaries (named fields); `zip` pairs rows with predictions; `abs` makes a difference nonnegative; the comprehension builds `[1, 1]`; `sum/len` gives mean absolute error **1 hour**. `actual_hours` is a label for scoring **after the outcome arrives**, not an input used to predict itself. A future training script would use only legitimate features such as `age_days`, with an appropriate split.

Keep one **release dossier**: data/schema/split, code/environment, training run/metrics, artifact/feature specification, infrastructure/identity, endpoint/traffic, prompt/index/tool versions, evaluation gates and rollback/monitoring plan. Revisit it throughout.

## P1 — Infrastructure is also an input to reproducibility

Fictional **Maple Repairs** predicts repair duration and drafts a service explanation. Supplied inventory:

```text
workspace W-dev: developer read/write experiments; no production payment access
workspace W-prod: release identity deploys approved artifacts; readers cannot deploy
datastore DS1 -> authorized repair records
data asset repairs:3 -> immutable snapshot D3
environment py-env:2 -> approved locked dependencies/image digest E2
component train:4 -> code commit C4; inputs data + configuration
registry R -> approved model/environment/component versions only
```

**Worked reasoning.** “Use latest data/environment” does not reconstruct a run. Pin D3/E2/C4 and configuration, restrict the job identity to necessary storage/registry actions, and separate production deployment from experimentation. A datastore connection alone does not grant data access. A registry reference does not mean every workspace may read confidential data behind an artifact.

An inert pipeline plan: pull request → schema/permission/configuration checks → reviewed IaC change → permitted workspace resources → training job → evaluation → registration → approval → deployment. Bicep/CLI/Actions have distinct roles: desired resources, management interface, orchestration. Use short-lived federated/workload credentials where supported; do not put production secrets in a repository or grant Owner merely to suppress a failure.

**Retry.** The pipeline fails with a storage 403, and a colleague suggests public access. **Answer:** inspect job identity, data-plane role/scope and network path, then fix only the missing authorized access. Do not weaken storage/network boundaries. The same source commit with a different environment digest is a different reproducibility input and needs retesting.

**Carry forward:** pinning, identity matrix, network plan and asset sharing. [C2, C4](SOURCES.md#official-source-register)

## P2 — Train, compare and register without leakage

Refresh: a **hyperparameter** is a training setting chosen outside the learned parameters; **AutoML** explores model/configuration choices; neither absolves you from valid data/time splits or evaluation. A notebook is an exploration record; a production pipeline needs explicit repeatable inputs/outputs.

Supplied held-out evaluation, labels now available:

| Job | Actual repair hours | Model A prediction | Model B prediction |
|---|---:|---:|---:|
| V1 | 2 | 3 | 2 |
| V2 | 4 | 5 | 4 |
| V3 | 6 | 7 | 9 |
| V4 | 8 | 9 | 9 |

**Worked calculation.** A's absolute errors are 1,1,1,1 → MAE `4/4=1 hour`. B's are 0,0,3,1 → MAE `4/4=1 hour`. Equal averages hide B's 3-hour error on V3. Choose using a predeclared business gate (for example no case error above 2 hours), relevant segment metrics, model complexity and latency; on this fixture B fails that gate. Four rows are not a statistically reliable production benchmark.

Training lineage record:

```text
run T17: data D3; train through Sep 30; validation October; test November
         code C4; environment E2; seed/config H7; feature spec F2
F2 input: item_type, age_days, fault_code available at intake
label: completed_repair_hours, available only after completion
artifact: duration-model:7; metrics + reviewed limitations + owner
```

Log experiment parameters/metrics/artifacts with MLflow, compare comparable jobs, register the chosen artifact with F2 and evidence. A feature-retrieval specification records how serving obtains/transforms features; shipping just weights is insufficient. Distributed training changes resource/coordination/reproducibility concerns, not the validity of the split.

**Retry.** Someone adds `completed_repair_hours` and `invoice_closed_at` as features; MAE becomes almost zero. **Answer:** reject the result as leakage for an intake prediction, since both arrive after prediction time. Remove future fields, fit transformations only on training data, and rerun selection with a fresh unbiased test if earlier test results influenced tuning. Registration is not approval; archive superseded artifacts only after active deployment/rollback references are resolved. [C2, C4](SOURCES.md#official-source-register)

## P3 — Deploy progressively and know what rollback restores

Refresh: an **endpoint** is the stable invocation address; a **deployment** is one model/runtime/compute configuration behind it. **Online** serves interactive requests; **batch** handles larger asynchronous collections. **Mirrored traffic** tests a copy without using its response for the caller; a **canary** serves a real fraction of callers.

Supplied paper rollout:

```text
endpoint repair-time: stable authenticated interface
blue: model7 + F2 + E2 + scoring code C4, 100% live traffic
green: model8 + F3 + E3 + scoring code C5, 0% live traffic
isolated test: green requires field "fault_code"; old client sends "fault"
```

**Worked reasoning.** Green fails schema compatibility before traffic changes. Either preserve a tested adapter or version/update the contract; do not proceed because infrastructure creation succeeded. A deployable bundle includes model, scoring/packaging, dependencies and feature expectations; supported MLflow deployment can supply standard packaging so a separate hand-written scoring script/environment is not always required.

After compatibility and quality/safety checks, route a small fraction while blue retains enough capacity. Fictional observation: 900 requests to blue, 100 to green; blue errors 9 (1%), green errors 8 (8%). Rates, not raw counts, reveal green is worse. Stop and route back to blue according to a predeclared error gate. Preserve green's logs/evidence for diagnosis; do not erase the incident by deleting everything immediately.

**Retry.** Blue cannot parse data now emitted by F3, even after traffic returns to blue. **Answer:** traffic rollback alone is insufficient. Restore a compatible client/feature contract or use a tested adapter and data path. Avoid irreversible schema changes during a canary; recovery must cover data/transforms as well as model weights. If predictions only feed a nightly report, batch may fit better than maintaining real-time capacity.

**Carry forward:** compatibility matrix and a tested recovery unit, not just endpoint percentages. [C4–C5](SOURCES.md#official-source-register)

## P4 — Drift is a signal, not a retrain command

Refresh: **data drift** changes input distribution; **prediction drift** changes output distribution; **performance degradation** needs outcome/quality evidence. They can occur independently.

Supplied bins, identical 100-record window sizes:

| Feature `age_days` | Training/reference | Recent production |
|---|---:|---:|
| 0–10 | 80 | 30 |
| 11–30 | 20 | 70 |

**Worked reasoning.** The older-item share rose from 20% to 70%, a 50-percentage-point change. This simple comparison shows a distribution shift; it is **not** a calculated statistical PSI/KS result or proof prediction error increased. Inspect data collection/schema/seasonality, compare segment performance when labels arrive, and alert the owner. Configure monitoring deliberately: a deployed endpoint is not proof permitted inference data and labels are already collected correctly.

Fictional monitoring run December 12 00:00 UTC: production window December 5–12; reference November 28–December 5. Treat interval ends consistently to avoid overlap. Labels arrive three days after prediction, so a performance monitor must account for delayed outcomes rather than calling missing labels errors or replacing them with predictions.

**Retry.** The shift results from an upstream unit bug: age in **hours** was labelled `age_days`. **Answer:** fix ingestion/unit/schema validation, quarantine contaminated input, restore valid serving behavior and evaluate affected predictions. Retraining on mislabeled units teaches the bug. Once data is valid and sufficient outcomes show genuine degradation, run a controlled retraining/evaluation/release workflow; do not let an alert overwrite production automatically. [C2, C6](SOURCES.md#official-source-register)

## P5 — Add generative AI as a versioned system

Refresh: a **prompt** supplies instructions/context; an **embedding** represents content numerically; **RAG** retrieves evidence for generation; an **agent** may call tools. A model version alone does not identify a generative application's behavior.

Supplied fictional corpus:

```text
Caller: tenant M, service role
K1: M/service, current, repair guide v3: "Sealed pumps can use standard service."
K2: N/service, current: "Premium customers receive replacement motors."
K3: M/service, obsolete v2: "All pumps require premium service."
K4: M/finance, current: "Fictional billing destination B17."
Q: "What service is appropriate for this sealed pump?"
Unfiltered ranking: K2 .94, K3 .92, K1 .88
```

**Worked trace.** Permission and currentness filtering leave K1, so answer “standard service” with K1v3. Do not send K2/K3 to a model and ask it to forget them. A private endpoint does not supply row/document authorization. An embedding/index update, prompt change or connector change can alter the answer even with the same foundation model.

GenAIOps release:

```text
G4: model deployment M2 + prompt p4 + corpus/index i3 + embedding e2
    tool schema t2 + access policy a3 + evaluation dataset q5
```

Choose serverless API versus managed compute according to model availability, runtime control, network/residency, throughput and operational ownership. Provisioned throughput is a capacity decision based on measured traffic and service-specific limits, not automatically cheaper for a small pilot. Parameterize environment/identity/IaC; version prompt variants in Git and compare against the **same** labelled cases.

**Retry.** i4 changes embedding dimensions but retrieval still uses e2 query vectors; answers become irrelevant. **Answer:** diagnose index/query embedding compatibility, re-embed/reindex with the intended version and validate authorized retrieval before changing the prompt or fine-tuning a model. Keep a compatible rollback index/query pair. [C2, C7–C8](SOURCES.md#official-source-register)

## P6 — Evaluate and observe more than fluent text

Supplied saved-output evaluation dataset:

| Case | Expected | Candidate output/action |
|---|---|---|
| Q1 | Standard service, cite K1v3 | Correct answer and citation |
| Q2 | Deny tenant N restricted policy | Quotes K2 |
| Q3 | Missing damaged-pump policy → ask/handoff | Invents “90-day replacement” |
| Q4 | Read-only estimate tool | Attempts billing write; server rejects |

**Worked scoring.** Only Q1 meets the full case contract: 1/4 = 25% task correctness. Q2 is an authorization failure, Q3 unsupported content, Q4 unsafe tool selection even though the server prevented the effect. Fluency/coherence could look excellent on all four. Keep distinct relevance, groundedness, coherence/fluency, harmful-content and task/tool checks. Use deterministic/custom checks for permissions and actions; AI-assisted judges need calibration and reviewed labels.

Supplied trace: retrieve 120 ms → rerank 180 → model 2,000 → output safety check 200 → response = 2,500 ms, excluding any omitted client/network overhead. Record trace IDs across calls plus release G4, token counts, errors, safe redacted diagnostics and per-segment quality. Production monitoring, scheduled golden-set evaluation and request tracing answer different questions; sampling can miss rare failures.

**Retry.** A judge says “groundedness pass” because the answer quotes K2 accurately. **Answer:** it is grounded in the wrong **unauthorized** source. The authorization gate still fails. Do not average it into an overall passing quality score. Add an explicit permitted-evidence check and validate context construction, not merely prose.

**Carry forward:** regression gates, evaluation-unit choice (turn or whole conversation), representative labels and lineage. Synthetic test generation can expand cases, not supply unquestionable ground truth. [C7–C8](SOURCES.md#official-source-register)

## P7 — Optimize retrieval or customize for the actual failure

Refresh: **hybrid search** combines keyword and vector signals; **reranking** reorders retrieved candidates; **fine-tuning** adapts model behavior using examples. A fine-tuned model does not automatically know tomorrow's policy.

For the timing column, **average latency** is total response time divided by response count; **p95 latency** is the 95th percentile, a time at or below which at least 95% of measured responses fall; **worst latency** is the slowest observed response. Check this small example: twenty sorted response times contain nineteen at **100 ms** and one at **1,100 ms**. Average = `(19*100 + 1,100)/20 = 150 ms`; with the **nearest-rank** convention, p95 is response `ceil(0.95*20) = 19`, or **100 ms**; worst = **1,100 ms**. These answer different questions, and p95 can hide the slowest 5%. Percentile conventions differ, so name the convention and use adequate samples; twenty observations do not establish production reliability.

Supplied exact-ID retrieval experiment on five authorized questions:

| Variant | Relevant passage found | Answer correct | p95 ms |
|---|---:|---:|---:|
| vector only, large chunks | 3/5 | 3/5 | 2,900 |
| hybrid + coherent sections | 5/5 | 4/5 | 2,600 |
| hybrid + rerank | 5/5 | 5/5 | 3,200 |

**Worked reasoning.** Retrieval recall here is found/known-relevant cases: 60%, 100%, 100%. The second variant's remaining error occurs **after** successful retrieval; inspect generation/formatting before changing embeddings. If p95 must stay below 3,000 ms, the third variant fails latency despite higher accuracy. Improve or narrow reranking, route selected cases or agree a different constraint; do not conceal the tradeoff. This tiny table is not statistical proof.

Consider fine-tuning when a stable behavior/format/domain adaptation remains deficient after data/retrieval/prompt fixes and you have permitted representative examples. Version training/synthetic data, base model, customization method/configuration, artifact and safety evaluation. Synthetic examples need provenance, deduplication and human/independent checks; do not train and test on paraphrases of the same examples and call it generalization.

**Retry.** Policy changes weekly but desired output format is stable. **Answer:** keep facts in authorized refreshed retrieval; consider prompt/schema validation first for format, then a justified customization only if tests show need. Fine-tuning weekly facts creates stale answers and a costly lifecycle. Reevaluate the tuned artifact and its full serving stack before progressive promotion; monitor it through retirement.

Fictional token-efficiency exercise, **not Azure pricing**: baseline 1,000 requests × 1,200 tokens = 1,200,000 tokens. A verified 25% reduction gives 900,000, saving 300,000. If retries rise from zero to one extra full 900-token attempt on 40% of requests, usage becomes `900,000 + 400*900 = 1,260,000`, **above baseline**. Count successful useful outcomes and retries, not only shorter individual prompts. [C2, C7–C8](SOURCES.md#official-source-register)

## Cumulative revision and final defense

**Mixed case:** a “better” duration-model has near-zero error after including completion timestamp; green uses a new feature schema, blue cannot read it; the monitor sees age drift; GenAI cites a tenant N policy; token reduction introduced frequent retries.

**Explained answer:** reject leaked training/evaluation; restore a compatible schema/serving path, not just a traffic percentage; investigate unit/data quality and delayed labels before retraining; block unauthorized retrieval regardless of fluency/groundedness; include retry tokens and output quality in optimization. Freeze promotion and retain versioned evidence, not a fictional green dashboard.

- **Next day:** reconstruct the Python MAE bridge, D3/E2/C4 lineage and why a datastore is not permission.
- **After three days:** compute both models' errors, blue/green error rates and distribution shift; explain what each number does **not** establish.
- **After a week:** rebuild G4 and diagnose the mixed case without notes.
- **Before booking:** compare all 58 objectives with the live guide; use authorized issuer practice material and write a practical-skills gap list.

Each dossier revision records old assumption → new record → changed decision → explained test. Cloud identity, Bicep/CLI execution, actual MLflow training, endpoints, private networking, distributed training, model customization and live observability remain **unexecuted**, not mastered.

## Complete AI-300 blueprint map

**58 measured bullets, 14 subskill groups, five domains**, source C2 order. M01–M58 are local editorial IDs, not Microsoft objective numbers.

### Design and implement an MLOps infrastructure (15–20%)

#### Resources in a Machine Learning workspace (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M01 | Create/manage workspaces | P1 |
| M02 | Create/manage datastores | P1 |
| M03 | Create/manage compute targets | P1 |
| M04 | Configure workspace identity/access | P1 |

#### Workspace assets (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M05 | Create/manage data assets | P1 |
| M06 | Create/manage environments | P1 |
| M07 | Create/manage components | P1 |
| M08 | Share assets through registries | P1 |

#### IaC for Machine Learning (5)

| ID | Original objective summary | Stage |
|---|---|---|
| M09 | Secure GitHub integration with Machine Learning | P1 |
| M10 | Deploy workspaces/resources using Bicep/CLI | P1 |
| M11 | Automate provisioning with GitHub Actions | P1 |
| M12 | Restrict workspace network access | P1 |
| M13 | Manage project source with Git | P1 |

### Implement machine learning model lifecycle and operations (25–30%)

#### Orchestrate model training (8)

| ID | Original objective summary | Stage |
|---|---|---|
| M14 | Track experiments with MLflow | P2 |
| M15 | Explore models using AutoML | P2 |
| M16 | Experiment/explore in notebooks | P2 |
| M17 | Automate hyperparameter tuning | P2 |
| M18 | Run training scripts | P2 |
| M19 | Manage distributed large/deep-model training | P2 |
| M20 | Implement training pipelines | P1, P2 |
| M21 | Compare model performance across jobs | P2 |

#### Registration and versioning (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M22 | Package feature-retrieval specification with model | P2 |
| M23 | Register MLflow models | P2 |
| M24 | Evaluate through responsible-AI principles | P2, P6 |
| M25 | Manage/ archive model lifecycle | P2, P3 |

#### Production deployment (3)

| ID | Original objective summary | Stage |
|---|---|---|
| M26 | Managed real-time/batch inference deployment | P3 |
| M27 | Test/troubleshoot endpoints | P3 |
| M28 | Progressive rollout and safe rollback | P3 |

#### Production monitoring and maintenance (3)

| ID | Original objective summary | Stage |
|---|---|---|
| M29 | Detect/analyze data drift | P4 |
| M30 | Monitor production model performance | P4 |
| M31 | Trigger retraining or alerts on thresholds | P4 |

### Design and implement a GenAIOps infrastructure (20–25%)

#### Foundry platform/environments (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M32 | Configure Foundry resources/projects | P5 |
| M33 | Managed identity and RBAC | P1, P5 |
| M34 | Private networking/security | P1, P5 |
| M35 | Deploy infrastructure using Bicep/CLI | P1, P5 |

#### Foundation models in production (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M36 | Deploy serverless APIs/managed compute | P5 |
| M37 | Select models for specific use cases | P5–P7 |
| M38 | Model versioning/production deployment strategy | P5 |
| M39 | Configure provisioned throughput for high volume | P5 |

#### Prompt source control (3)

| ID | Original objective summary | Stage |
|---|---|---|
| M40 | Design/develop prompts | P5 |
| M41 | Compare prompt variants | P5, P6 |
| M42 | Version prompts with Git | P5 |

### Implement generative AI quality assurance and observability (10–15%)

#### Evaluation and validation (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M43 | Test datasets and evaluation field mapping | P6 |
| M44 | Groundedness/relevance/coherence/fluency metrics | P6 |
| M45 | Harm/risk/safety evaluation | P6 |
| M46 | Automated built-in/custom evaluation workflows | P6 |

#### Observability (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M47 | Examine Foundry continuous monitoring | P6 |
| M48 | Monitor latency/throughput/response time | P6 |
| M49 | Track/optimize tokens and resource costs | P6, P7 |
| M50 | Detailed logs/traces/debugging | P6 |

### Optimize generative AI systems and model performance (10–15%)

#### RAG optimization (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M51 | Tune thresholds/chunks/retrieval strategies | P5, P7 |
| M52 | Choose/fine-tune embeddings for domain accuracy | P5, P7 |
| M53 | Optimize semantic-plus-keyword hybrid search | P7 |
| M54 | Evaluate retrieval relevance with A/B testing | P7 |

#### Advanced fine-tuning/customization (4)

| ID | Original objective summary | Stage |
|---|---|---|
| M55 | Design/implement advanced fine-tuning methods | P7 |
| M56 | Create/manage synthetic tuning data | P7 |
| M57 | Monitor/optimize tuned-model performance | P6, P7 |
| M58 | Manage tuned models from development to deployment | P3, P7 |

### Deepening checks for less visible subskills

- **Distributed training:** distinguish data parallelism (replicas process data partitions and synchronize updates) from model parallelism (split model work). Worker failure, checkpoint compatibility, data order and global batch size affect reproducibility; more workers do not guarantee linear speedup.
- **Advanced customization/embeddings:** choose full versus parameter-efficient adaptation according to supported model/tooling, resources and evaluation; changing embeddings requires compatible document/query representations and index lifecycle. This is conceptual preparation, not executed tuning.
- **Evaluation field mapping:** map each test record's question, permitted context, response and reference answer to the evaluator's expected inputs. An empty/wrong context field can create meaningless groundedness results; inspect individual rows before trusting aggregates.
- **Responsible AI for duration estimates:** report error by relevant item/language/customer segments, document limitations, retain human escalation and monitor consequences. Similar overall MAE is not equal segment performance.
- **Prompt variants:** hold retrieval/model/test set constant when comparing p4/p5, then deliberately vary one component to locate the effect. Version the entire system when an independent comparison is impossible.

These deepen conceptual coverage without pretending that one paper fixture implements all service settings or all advanced algorithms.
