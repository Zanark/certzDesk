# Teaching route — NVIDIA-Certified Associate AI Infrastructure and Operations

[Overview and costs](README.md) | [Sources/version limits](SOURCES.md) | [Provider index](../README.md)

**Reader outcome:** Foundational AI compute/network/facility design and operational diagnosis for AI architects. **Cutoff:** 2026-12-12. These original explanations teach decisions and mechanisms; they are not official training or a promise of complete exam coverage where sources were blocked.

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
    R03["1. Essential AI knowledge (38%)"]
    R04["2. Infrastructure and facility constraints (40%)"]
    R05["3. Operate, schedule and observe (22%)"]
    R06["Worked scenario: trace the mechanism"]
    R07["Changed-condition retry"]
    R08["Questions — attempt before the answer boundary"]
    R09["Explained answers"]
    R10["No-spend practice and a useful readiness record"]
    R11["Revision and cross-roadmap handoff"]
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
    R11 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-start-here-or-rebuild-forgotten-prerequisites"
    click R02 "#route-picture"
    click R03 "#1-essential-ai-knowledge-38"
    click R04 "#2-infrastructure-and-facility-constraints-40"
    click R05 "#3-operate-schedule-and-observe-22"
    click R06 "#worked-scenario-trace-the-mechanism"
    click R07 "#changed-condition-retry"
    click R08 "#questions--attempt-before-the-answer-boundary"
    click R09 "#explained-answers"
    click R10 "#no-spend-practice-and-a-useful-readiness-record"
    click R11 "#revision-and-cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [0. Start here, or rebuild forgotten prerequisites](#0-start-here-or-rebuild-forgotten-prerequisites)
2. [Route picture](#route-picture)
3. [1. Essential AI knowledge (38%)](#1-essential-ai-knowledge-38)
4. [2. Infrastructure and facility constraints (40%)](#2-infrastructure-and-facility-constraints-40)
5. [3. Operate, schedule and observe (22%)](#3-operate-schedule-and-observe-22)
6. [Worked scenario: trace the mechanism](#worked-scenario-trace-the-mechanism)
7. [Changed-condition retry](#changed-condition-retry)
8. [Questions — attempt before the answer boundary](#questions--attempt-before-the-answer-boundary)
9. [Explained answers](#explained-answers)
10. [No-spend practice and a useful readiness record](#no-spend-practice-and-a-useful-readiness-record)
11. [Revision and cross-roadmap handoff](#revision-and-cross-roadmap-handoff)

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


## 1. Essential AI knowledge (38%)

**Objective map:** NVIDIA software/lifecycle stack; training versus inference; AI/ML/DL; adoption drivers/use cases; solution selection; GPU versus CPU architecture.

An AI application includes data preparation, training, packaging and inference, not just a GPU. Training often emphasizes repeated large computations and data movement; inference depends on request latency and concurrency. The best hardware depends on those constraints. Explain which layer belongs to drivers, libraries, runtimes and applications so a version mismatch has a diagnosable owner.

**Do and check:** A software/hardware stack and separate training/inference workload profiles. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-AIIO official reading: TensorRT, training/inference and GPU Operator — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).
## 2. Infrastructure and facility constraints (40%)

**Objective map:** Hardware/use-case sizing; scaling; power/cooling/facilities; on-prem/cloud trade-offs; cluster components; network requirements/protocols/high-speed options; DPUs.

Size memory, CPU preprocessing, storage and interconnect along with GPUs. A fast GPU can wait for storage or cross-node communication. Compare cloud elasticity against on-prem utilization and facility/operations costs under explicit assumptions. Power and cooling are safety/engineering constraints: document requirements and escalate design to qualified facility staff, not DIY electrical changes. A DPU offloads selected infrastructure functions; it is not a general replacement for GPU compute.

**Do and check:** A capacity/failure-domain diagram and a no-hardware cost/suitability comparison. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-AIIO official reading: DGX reference architecture, networking, NVLink and BlueField — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).
## 3. Operate, schedule and observe (22%)

**Objective map:** Data-centre management/monitoring; cluster orchestration/job scheduling; GPU measures; virtualization.

A scheduler allocates resources and queues work; an orchestrator also manages lifecycle according to its model. Observe GPU utilization, memory, temperature/power, errors and data throughput with workload context. Low GPU utilization can indicate slow input rather than excess capacity. Virtualization/MIG choices change isolation and resource granularity but need workload/platform compatibility checks.

**Do and check:** An incident table mapping symptoms to discriminating metrics and a resource-sharing policy. First predict the result on paper, then use the named official reading to check the mechanism. Record one rejected alternative and the condition under which it would become preferable.

**Primary reading:** NCA-AIIO official reading: DCGM, Kubernetes/Slurm, BMC and MIG — [official documentation](https://docs.nvidia.com/); the exact exam source is in [SOURCES](SOURCES.md).

## Worked scenario: trace the mechanism

A fictional team reports 'the GPU is slow'. The training job spends 70% of its time waiting for input; GPU memory is not full and compute activity rises only when batches arrive. The first hypothesis is a data-loading/storage/CPU path constraint, not insufficient GPU arithmetic.

Draw storage → CPU preprocessing → host/device transfer → GPU → checkpoint storage. Define which timestamp or throughput measurement distinguishes each stage. Adding another GPU without fixing input could increase idle capacity and cost. No hardware commands, rack changes or cloud resources are needed for this diagnostic exercise.

## Changed-condition retry

The same application moves to multi-node training and network waits now dominate. Compare communication volume/topology and data placement before selecting a faster interconnect. Include redundant paths, scheduling and facility limits; an isolated link-speed number is not end-to-end training performance.

Before reading the answers, write the new decision, expected intermediate state and one failure that your first design no longer handles. Compare the retry against the original scenario rather than changing only names or numbers.

## Questions — attempt before the answer boundary

<a id="q1"></a>
**Q1.** Does low GPU utilization prove you should reduce GPU capacity? [Answer](#a1)
<a id="q2"></a>
**Q2.** Is a recommended degree a mandatory prior certification? [Answer](#a2)
<a id="q3"></a>
**Q3.** Does infrastructure literacy authorize changing power/cooling equipment? [Answer](#a3)

## Explained answers

Stop here until you have tried the questions.

<a id="a1"></a>
**A1.** No. The accelerator may be starved by storage, CPU preprocessing or network transfer. Diagnose the pipeline first. [Question](#q1)
<a id="a2"></a>
**A2.** No. The official page separates basic prerequisites and recommended qualifications; it does not list a paid prerequisite certification. [Question](#q2)
<a id="a3"></a>
**A3.** No. This roadmap teaches requirements and coordination. Physical electrical/cooling work belongs to appropriately qualified personnel under site procedures. [Question](#q3)

## No-spend practice and a useful readiness record

1. Use only fictional records and a text editor, paper or an already available spreadsheet. Copy the scenario's stated inputs, calculate its expected intermediate/final states and add a malformed or unauthorized case.
2. Produce each numbered stage's evidence artifact. For every choice, record the constraint, mechanism, rejected alternative, expected observation and limitation. Do not mark an unexecuted recipe as a passed lab.
3. If you later have an approved provider environment, execute a small equivalent fixture and compare actual results. Check current service/region limits, trial expiry, billing and cleanup first. No accounts, paid resources, installations or provider calls are required by the present route; a trial credit is conditional, not always-free.
4. Before claiming exam readiness, reconcile the official current detailed blueprint with your evidence. Close any source-access gaps recorded in SOURCES. A complete paper design does not demonstrate hands-on platform operation or guarantee a passing result.

## Revision and cross-roadmap handoff

### Cumulative retrieval — resource symptoms need causal checks

<a id="cq1"></a>
**C1.** A workload needs 40 GiB of model/runtime memory but a worker has one 24 GiB GPU. Adding more identical data-parallel workers increases cost and the worker still fails. Explain the mismatch and two kinds of redesign. [Answer](#ca1)

<a id="cq2"></a>
**C2.** A training job's GPUs are mostly idle while storage waits and network retransmissions increase. Is purchasing faster GPUs the first justified change? What facility/cluster/monitoring evidence belongs in the decision? [Answer](#ca2)

**Answer boundary.**

<a id="ca1"></a>
**C1 explained:** data parallelism replicates the workload; it does not split a single oversized replica. Investigate supported state/model sharding or a smaller/optimized workload/higher-memory device, accounting for communication and quality trade-offs. Recompute the full ledger including overhead. Reread stages 1–2 and scheduling in stage 3. [Prompt](#cq1)

<a id="ca2"></a>
**C2 explained:** first correlate utilization, storage throughput/latency, network errors, job placement and CPU/input-pipeline behavior. Check power/cooling and hardware health when signals warrant it, but do not infer thermal trouble from idle GPUs alone. Fix the evidenced bottleneck and compare the same workload before spending. Reread infrastructure in stage 2 and operations in stage 3. [Prompt](#cq2)

After the session, close the page and redraw the data/control path. The next day, answer the questions and redo the retry without notes. After about a week, change one failure assumption and explain the consequences; after a longer gap, restart section 0 rather than trusting recognition.

Keep an error log: mistaken prediction → cause → corrected mechanism → smallest counterexample → next retrieval date. Revisit errors sooner than comfortable items; these intervals are adjustable practice, not a scientifically guaranteed schedule. Readiness means you can explain and check the artifacts, not merely recognize vocabulary.

Continue with the [provider index](../README.md) to choose the next complementary architecture route. Carry only a one-page handoff: glossary in your own words, architecture diagram, evaluation/data invariant, cost/security caveats and unresolved questions. Re-explain those locally at the next route.
