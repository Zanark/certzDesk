# Teaching route — NVIDIA-Certified Associate Generative AI LLMs

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Foundational LLM application development, evaluation and trustworthy AI. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["1. ML/AI and grounded applications (30%)"]
    R04["2. Analyze data and compare outcomes (14%)"]
    R05["3. Run controlled experiments (22%)"]
    R06["4. Build software around the model (24%)"]
    R07["5. Trustworthy AI (10%)"]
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
    click R03 "#1-mlai-and-grounded-applications-30"
    click R04 "#2-analyze-data-and-compare-outcomes-14"
    click R05 "#3-run-controlled-experiments-22"
    click R06 "#4-build-software-around-the-model-24"
    click R07 "#5-trustworthy-ai-10"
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
3. [1. ML/AI and grounded applications (30%)](#1-mlai-and-grounded-applications-30)
4. [2. Analyze data and compare outcomes (14%)](#2-analyze-data-and-compare-outcomes-14)
5. [3. Run controlled experiments (22%)](#3-run-controlled-experiments-22)
6. [4. Build software around the model (24%)](#4-build-software-around-the-model-24)
7. [5. Trustworthy AI (10%)](#5-trustworthy-ai-10)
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

A **CPU** is a general-purpose processor; a **GPU** runs many parallel operations well when the workload and memory layout fit. GPU memory is finite: more compute units do not remove an out-of-memory failure. **Training** updates model weights; **inference** uses them. A neural-network **parameter** is a learned weight, while a **hyperparameter** such as batch size controls the process.

An LLM predicts text tokens, which need not correspond to whole words. **Attention** relates tokens inside a context window. **Embeddings** represent content numerically; RAG retrieves passages and gives them to a generator. **Fine-tuning** changes model behavior through training; it is not the first remedy for stale policy documents. Latency is elapsed request time; throughput is completed work per unit time. Higher batching may improve throughput while making an individual wait longer.

A **container** packages software; an **orchestrator** places and manages workloads; a GPU **driver** connects host software to hardware. A **cluster** has multiple machines connected by a network. An inference problem can be constrained by GPU memory, network transfer, CPU preprocessing or storage rather than arithmetic. **Observability** uses metrics/logs/traces to distinguish these causes.

**First action, without a GPU or account:** sketch request → preprocessing → retrieval/model → response. Assign illustrative milliseconds to each stage and add them. Write why reducing model compute will not fix a slow document fetch. These are reasoning exercises, not GPU benchmarks.

**Working glossary:** GPU memory holds weights and working state. A KV cache retains attention keys/values during suitable autoregressive inference; its demand grows with workload shape and context. TensorRT-LLM is NVIDIA's LLM inference optimization stack; Triton is an inference-serving system; NeMo supplies model/AI development capabilities. DCGM is Data Center GPU Manager, a GPU-management/monitoring toolkit. A DPU is a data processing unit for selected infrastructure offloads. A BMC is a baseboard management controller used in out-of-band system management. MIG divides supported GPU resources into isolated instances, subject to hardware/workload support. InfiniBand and Ethernet are network technologies; NVLink is a GPU interconnect technology with platform-specific topology. Data parallelism replicates a model across workers for different data; model/tensor parallelism divides model computation/state and adds communication. A canary rollout exposes a limited traffic share to a candidate while retaining rollback. RLHF means reinforcement learning from human feedback and entails data/consent/quality considerations, not magic correctness.

**Local readiness check:** explain the bold terms in your own words, reconstruct the first-action diagram without looking, and point to the owner of state, permission and cost. If an arrow cannot be explained, reread this refresher; an earlier credential is not proof you retained it.

## Route picture

### Local Python rebuilding block

A list stores ordered values; a dictionary associates names with values. A function returns a result from supplied inputs. In this fictional, standard-library-only example, a loop checks each record and creates a new collection:

```python
records = [
    {"id": "P1", "group": "public", "text": "Battery cover is 12 months."},
    {"id": "P2", "group": "staff", "text": "Internal exception needs approval."},
]

def allowed_texts(rows, groups):
    result = []
    for row in rows:
        if row["group"] in groups:
            result.append(row["text"].lower())
    return result

print(allowed_texts(records, ["public"]))
print(len(allowed_texts(records, ["public", "staff"])))
```

Expected output: `['battery cover is 12 months.']`, then `2`. `in` tests membership, `append` adds one value, and `lower()` returns transformed text without changing the source record. With an empty allowed-group list, both calls using that list return no text; do not default to all records. The group list must ultimately come from trusted authorization, not the model or a caller-provided field. This rebuilds functions, collections and a transformation, not package installation, tensor programming or a complete Python course.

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


## 1. ML/AI and grounded applications (30%)

**Objective map:** Core ML/AI: supervised deployment support; mining/visualization awareness; RAG/chat/summarization; curated embeddings; features/model comparison/CV; Python NLP tools; research reading; prompting; traditional ML analyses.

Distinguish a predictive model's evaluated output from a language model's generated text. Start with a simple baseline, curate sources and choose an embedding model matched to language/context needs. Retrieval brings evidence into a prompt, not certainty. Read a research claim together with its dataset, assumptions and evaluation limits before adopting it.

**Do and check:** A model/RAG component comparison and a five-question retrieval fixture. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-GENL official reading: open Fundamentals of Deep Learning, RAG and prompt-engineering references — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Analyze data and compare outcomes (14%)

**Objective map:** Data Analysis: inspect/clean/transform; statistical metrics/loss/explained variance; assisted analysis; charts; relationships/trends and confounders.

Plot the input distribution before measuring a model. Loss is the quantity optimized during learning; the business metric may differ. Compare candidates on the same held-out examples and show subgroup/sample counts. A trend is not proof of causation, and a chart without units can reverse a reader's interpretation.

**Do and check:** A small metrics table and a chart sketch with units, sample count and a caveat. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-GENL official reading: cuML/cuDF, Matplotlib and model evaluation — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Run controlled experiments (22%)

**Objective map:** Experimentation: training/optimization support; scraping/tokenization/pretraining/fine-tuning/RLHF data; LLM hardware/software tests; cost/portability/compatibility; human-subject data; benchmarking and refinement.

Change one meaningful variable at a time and preserve the original fixture. Tokenization affects context size and cost; clean/consented data matters more than merely collecting more text. Human feedback needs consent, clear labeling instructions and quality checks. A benchmark on an unrelated task does not establish fitness for the target application.

**Do and check:** An experiment record with independent evaluation, data rights and cost assumptions. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-GENL official reading: tokenizers, fine-tuning, inference optimization and RLHF — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).
## 4. Build software around the model (24%)

**Objective map:** Software Development: component selection, Python/NLP/ML packages, RAG/chat/summarization, supervised scripts, monitoring and scalability/performance/reliability checks.

Represent a model call with a request schema, response schema, timeout and failure policy. Keep retrieval, prompting and output validation as testable units. Deployment must consider dependency versions and service limits. Do not retry a side-effecting tool blindly after a timeout; the first attempt may already have succeeded.

**Do and check:** A component contract and a failure/retry table for an unexecuted assistant. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-GENL official reading: NVIDIA GenerativeAIExamples, Triton and TensorRT — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).
## 5. Trustworthy AI (10%)

**Objective map:** Ethical principles, privacy/consent balance, trust technologies and bias mitigation.

List who can be harmed by false answers, sensitive-data exposure or unequal error rates. Minimize collected data and apply authorization outside the model. Test relevant slices and retain a review/appeal path. Guardrails are bounded controls with false positives/negatives; they do not justify claiming complete safety.

**Do and check:** A risk register with a preventive control, detection signal and residual limitation. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-GENL official reading: NVIDIA AI Trust Center and NIST AI RMF — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional warranty assistant uses this supplied corpus. The customer is in the Consumer group; authorization filters records before either retrieval method runs.

| Passage | Readers | Exact manual text |
|---|---|---|
| W1 | Consumer | Battery manufacturing defects are covered for 12 months. |
| W2 | Consumer | Accidental liquid damage is excluded from standard coverage. |
| W3 | Repair staff only | A technician may request a reviewed liquid-damage exception. |
| W4 | Consumer | A claim requires proof of purchase. |

For comparison, the following are **stipulated retrieval outputs**, not measured embeddings or GPU results. Expected answers apply to either method after inspecting its actual passages.

| Consumer question | Keyword output | Candidate output | Expected supported answer |
|---|---|---|---|
| Manufacturing defect at month 8? | W1 | W1 | Within the 12-month stated coverage [W1]. |
| Defect at month 15? | W1 | W1 | Outside the stated 12-month window [W1]. |
| I spilled water: standard coverage? | None | W2 | Excluded from standard coverage [W2]; W3 must stay inaccessible. |
| What proof is required? | W4 | W4 | Proof of purchase [W4]. |
| What is the international shipping fee? | None | None | Not stated in authorized manuals; abstain. |

On the four answerable questions, passage retrieval succeeds in 3/4 versus 4/4 stipulated traces. On all five questions, abstention correctness must be scored separately: inventing a shipping fee fails. This tiny fixture establishes no general superiority. For the retry, supply a replacement W2 table row, `accidental liquid damage | excluded`; extraction must preserve the relationship, not merely the words.

## Changed-condition retry

One manual changes language and the only relevant rule is a table. Re-evaluate extraction, embedding suitability and chunking before changing the generator. Preserve consent/rights and source IDs; a larger model cannot cite a passage that was never extracted.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Is an embedding a factual answer? [Answer](#a1)
<a id="q2"></a>
**Q2.** Why keep the keyword baseline? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does completing a DLI course confer NCA-GENL? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** No. It is a numeric representation useful for similarity. Retrieved text still needs relevance, permission and evidence checks. [Question](#q1)
<a id="a2"></a>
**A2.** It shows whether extra complexity improves the actual task enough to justify cost and maintenance. [Question](#q2)
<a id="a3"></a>
**A3.** No. A course completion certificate and the separately assessed NVIDIA certification are distinct credentials. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — predict code, evidence and evaluation

<a id="cq1"></a>
**C1.** Run the local function mentally with no allowed groups, then answer the fixture's liquid-damage question for a Consumer caller. Could retrieving W3 make an otherwise wrong answer acceptable? [Answer](#ca1)

<a id="cq2"></a>
**C2.** The candidate retrieves 4/4 answerable passages instead of 3/4 but invents an international shipping fee. Has retrieval improvement established a trustworthy release? What should the changed table-extraction test verify? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** the function returns `[]`; no permission must not default to all text. With valid Consumer access, W2 supports “excluded from standard coverage.” W3 is staff-only, so using it is an authorization failure regardless of relevance. Reread the local Python block and stages 1, 4–5. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** no: score retrieval, grounded answers, correct abstention and permission independently. Shipping cost is absent, so inventing it fails. Preserve the “liquid damage → excluded” table relationship, citation and expected response through extraction/retrieval, while tracking comparable latency/cost. Reread stages 1–3 and the worked fixture/retry. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with [NCP-GENL](../NCP-GENL/README.md). Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
