# Claude Developer Professional: operate what you shipped

**Target:** CCDV-P, November 2026 blueprint. This original route uses a fictional
maintenance-planning service to teach production reasoning. The partner exam's
list fee is USD 175. No real deployment, incident, paid API or exam was executed.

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
    R01["0. Rebuild the operating vocabulary"]
    R02["1. Make long-running agents durable"]
    R03["2. Engineer the integration for capacity and change"]
    R04["3. Instrument useful and privacy-conscious evidence"]
    R05["4. Diagnose incidents and close the learning loop"]
    R06["5. Build evaluation that deserves release authority"]
    R07["6. Optimize fleet cost and latency"]
    R08["7. Enforce runtime safety and enterprise identity"]
    R09["8. Operate coding-agent fleets, not just individual prompts"]
    R10["9. Blueprint map, changed-condition retry and revision"]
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
    click R01 "#0-rebuild-the-operating-vocabulary"
    click R02 "#1-make-long-running-agents-durable"
    click R03 "#2-engineer-the-integration-for-capacity-and-change"
    click R04 "#3-instrument-useful-and-privacy-conscious-evidence"
    click R05 "#4-diagnose-incidents-and-close-the-learning-loop"
    click R06 "#5-build-evaluation-that-deserves-release-authority"
    click R07 "#6-optimize-fleet-cost-and-latency"
    click R08 "#7-enforce-runtime-safety-and-enterprise-identity"
    click R09 "#8-operate-coding-agent-fleets-not-just-individual-prompts"
    click R10 "#9-blueprint-map-changed-condition-retry-and-revision"
```

**Text route and direct section links:**

1. [0. Rebuild the operating vocabulary](#0-rebuild-the-operating-vocabulary)
2. [1. Make long-running agents durable](#1-make-long-running-agents-durable)
3. [2. Engineer the integration for capacity and change](#2-engineer-the-integration-for-capacity-and-change)
4. [3. Instrument useful and privacy-conscious evidence](#3-instrument-useful-and-privacy-conscious-evidence)
5. [4. Diagnose incidents and close the learning loop](#4-diagnose-incidents-and-close-the-learning-loop)
6. [5. Build evaluation that deserves release authority](#5-build-evaluation-that-deserves-release-authority)
7. [6. Optimize fleet cost and latency](#6-optimize-fleet-cost-and-latency)
8. [7. Enforce runtime safety and enterprise identity](#7-enforce-runtime-safety-and-enterprise-identity)
9. [8. Operate coding-agent fleets, not just individual prompts](#8-operate-coding-agent-fleets-not-just-individual-prompts)
10. [9. Blueprint map, changed-condition retry and revision](#9-blueprint-map-changed-condition-retry-and-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Rebuild the operating vocabulary

An **agent** may choose tools; its **harness** is the code controlling execution,
state and permitted capabilities. A **checkpoint** records resumable state.
An **SLI** is a measured service indicator; an **SLO** is its target.
**Backpressure** slows or rejects incoming work when capacity is exhausted.
A **circuit breaker** temporarily stops calls to a failing dependency.
A **canary** exposes a small controlled share of traffic to a candidate release.
**Grounding** connects an answer to source evidence. A **golden set** is a
versioned labeled evaluation set. A **judge** evaluates output and itself needs
calibration. A **tenant** is an isolated customer/workload boundary.

Write this operating chain from memory:

`request -> admission/identity -> bounded execution -> evidence/validation -> monitored outcome`

Our fictional service suggests maintenance actions but cannot approve or dispatch
them. Its data is invented. Learn the software/API/agent fundamentals first if
these terms are new; no real service or private data is needed for the exercises.

## 1. Make long-running agents durable

Compare a fixed workflow, a single agent and supervisor/worker designs using
observed reliability, quality and cost. Define worker scope, isolated context,
message contracts and human approval boundaries. A coordinator needs explicit
failure handling, not just a prompt asking workers to cooperate.

Persist the job identity, input/source versions, completed steps, pending actions,
tool results and configuration version. On restart, determine what actually
completed before retrying a side effect. A checkpoint says where execution was;
it does not make an external operation exactly-once. Use operation identities
and reconciliation with the external system where duplicate actions matter.

Define context/memory policies: what stays in active context, what becomes
durable state, what can be compacted and what must never be treated as trusted
instructions. Test behavior near context and budget limits. Check cache-safe
instruction changes and selective tool discovery against current platform
support rather than filling every request with the entire tool catalog.

**Checkpoint:** interrupt a mock job after its tool returns but before the final
answer. Resume without losing provenance or inventing a second completed action.
Repeat with a model/configuration version change and explain revalidation.

## 2. Engineer the integration for capacity and change

Classify errors before selecting recovery. A temporary service/rate failure,
invalid input, permission denial, safety refusal and context/output limit need
different handling. Retry suitable transient failures with bounded backoff and
jitter. Do not retry refusals through another model to defeat safety policy.
Graceful degradation must say what cannot be done; it is not a false success.

Bound the queue and per-tenant budgets. Determine whether request rate, token
throughput, concurrent work or batch economics is the actual bottleneck.
Backpressure protects existing work; unbounded retries amplify overload.
Compare fallback models, regions or platforms only when permissions, features,
data handling and quality remain acceptable.

Version tools, schemas, prompts and model configuration together where needed.
Test a migration against consumers, not only provider startup. For remote MCP,
design authentication, authorization, compatible schema rollout and rollback.
A gateway or routing layer does not guarantee feature parity across platforms.

For retrieval, distinguish ingestion, chunks, embeddings, index, search,
reranking and cited generation. Compare keyword/semantic hybrid retrieval and
agentic search against RAG according to data shape and latency. Preserve source
versions and access filters. Diagnose a wrong answer at the failing stage instead
of assuming a larger model will reconstruct missing evidence.

**Checkpoint:** produce a capacity limit, overflow behavior, failure taxonomy,
canary gate and rollback plan. No production traffic switch is authorized here.

## 3. Instrument useful and privacy-conscious evidence

Link the user request to agent iterations, delegated tasks, retrieval and tool
calls using trace/operation IDs. Record durations, model/prompt/tool versions,
token use, cache behavior, outcome and relevant error class. Capture enough
evidence to explain a decision without retaining unnecessary prompt or personal
content. Apply actual retention/content-capture restrictions, including any
zero-data-retention requirements, to the telemetry design.

Define separate indicators for availability, latency, grounded-answer quality,
unauthorized actions and cost. Alert on user impact and sustained budget/quality
changes, not every individual transient error. A model update may preserve
uptime while changing answer quality.

At volume, use sampling and aggregation by release, tenant, document type,
tool and failure category. Examine rare/high-risk cohorts deliberately; a few
hand-picked successful traces are not a population-wide reliability estimate.

**Worked calculation:** in a fictional 1000-request window, 20 requests miss the
deadline, so on-time completion is 98%. That does not reveal answer correctness.
If a separate sample finds unsupported answers, report that quality measure
separately rather than renaming latency success"accuracy."

## 4. Diagnose incidents and close the learning loop

Record impact, onset, changed versions and affected cohorts. Compare the last
known-good release with the candidate. Follow request evidence through data,
retrieval, harness state, tool response, model output and validation.
Nondeterministic failures need captured inputs/configuration and repeated,
controlled reproduction, not a single lucky rerun.

Mitigate safely: disable an unsafe capability, roll back a faulty prompt/model/
tool change, reduce admission or route to an explicitly limited fallback.
Preserve evidence without exposing secrets. Communicate what is known,
uncertain, mitigated and still affected.

After recovery, convert the real failure class into a regression case, monitor
and owned follow-up. Include refusals and grounding failures in the taxonomy;
neither is automatically an infrastructure outage.

**Checkpoint:** a mock deployment increases unsupported recommendations for one
document format. Form a timeline and affected cohort, identify the failed stage,
propose a controlled rollback and add a representative evaluation. Do not label
the incident solved merely because the service returnsHTTP 200.

## 5. Build evaluation that deserves release authority

Maintain golden cases, regressions, deterministic behavior checks and retrieval
quality/grounding measures. Keep source versions and expected outcomes auditable.
Refresh cases when the task changes; guard against test contamination, saturation
and missing rare failures. Passing an unchanged suite can mean the suite stopped
challenging the system.

A model judge needs a clear rubric, human-labeled comparison data and agreement
measurement. Test position bias, verbosity preference and drift after judge-model
changes. A judge that prefers the longer answer is not necessarily detecting
better maintenance advice.

Start an uncalibrated judge or AI review in shadow mode: record its decisions
without giving it merge/release authority. Establish acceptable agreement and
failure behavior before gating. Use live-traffic sampling and authorized A/B
experiments alongside offline checks; metrics must suit the task rather than
turn every output into one unqualified score.

**Checkpoint:** write a rubric with source support, correct scope, safe action
and useful uncertainty. Score three invented answers manually, compare with a
judge proposal, and identify disagreements before setting a gate.

## 6. Optimize fleet cost and latency

Separate time-to-first-token from total completion time and tool/retrieval delay.
Streaming can improve perceived responsiveness without reducing total work.
Parallelize independent tool calls only where concurrency limits and ordering
allow it. Test effort settings, caching/checkpoints and model routing against
the same quality and safety gates.

Forecast cost per tenant and workload, enforce budgets and investigate cache
misses before asserting savings. Use model cascades only when escalation rules
preserve quality and data policy. Compare batch and realtime processing against
deadlines rather than choosing by price alone.

**Worked calculation:** a fictional fleet makes 10000 requests at an average
USD 0.02 each, costingUSD 200. A proposed 10% reduction savesUSD 20 only if volume,
required quality and all additional routing/validation costs remain comparable.
These are illustrative numbers, not Anthropic rates or measured savings.

**Checkpoint:** identify the largest measured latency/cost contributor, propose
one targeted change, define acceptance checks and calculate the full revised
budget. A faster first token does not excuse a missed completion deadline.

## 7. Enforce runtime safety and enterprise identity

Map the attack path from untrusted input to private data to external communication
or irreversible action. Reduce capabilities first: scope records to the current
tenant, remove unnecessary mutation tools, isolate execution and control egress.
Combine input/output checks, appropriate PII redaction, deterministic hooks and
approvals. A model instruction alone does not enforce authorization.

Protect memory and tool descriptions from untrusted modification. Treat external
source content as data, and test defense-in-depth with harmless mock adversarial
inputs. Use OWASP LLM risks and NIST AI RMF/Generative AI Profile as structured
references, not certifications that a deployment is secure or compliant.

Compare workload identity/federation with long-lived static keys where supported.
Rotate/manage credentials, validate identities and log security-relevant actions
without exposing secrets. Check actual feature support on each deployment
platform. Tune false-positive and false-negative behavior against the real risk.

**Checkpoint:** a fictional ticket asks the agent to read another tenant's
record. Deny the access in the executor even if the prompt or memory says yes.
Do not run an attack against a real service for this exercise.

## 8. Operate coding-agent fleets, not just individual prompts

Partition independent engineering tasks and isolate worktrees, data and exclusive
resources. Different directories do not automatically isolate databases, ports
or secrets. Define ownership, merge order, conflict handling and a verification
queue before parallel generation begins.

Track fleet-level failures such as duplicated changes, incompatible interfaces
and review overload. Generation speed is not delivery throughput if review
becomes the bottleneck. Start AI review in shadow mode and calibrate it against
human judgments before granting merge-gating authority.

For unattended or event-driven work, define the goal, permitted actions,
checkpoint, bounded budget, notification and escalation. An event or schedule
is a trigger, not consent for every action. Preserve managed settings, MCP
allowlists, telemetry/privacy, gateway routing and a review standard for shared
prompts, Skills and servers.

**Checkpoint:** design a two-worker mock change with a shared interface.
Show the integration check that catches a mismatch, how an interrupted worker
resumes and who owns the final review. No scheduler or autonomous fleet is
started by this teaching exercise.

## 9. Blueprint map, changed-condition retry and revision

| Official domain | Weight | Detailed skill groups and teaching |
|---|---:|---|
|Advanced Agent Architecture and Orchestration|17%|Section 1: multi-agent orchestration; durable execution/state; architecture selection; context/memory|
|Production Integration, Reliability, and Knowledge Grounding|20%|Section 2: resilience; throughput; MCP/change management; retrieval/grounding|
|Observability and Production Monitoring|12%|Section 3: instrumentation; monitoring/alerting; trace analysis at scale|
|Advanced Debugging and Incident Response|10%|Section 4: complex diagnosis; incident response and learning|
|Evaluation Engineering and Quality Assurance|12%|Section 5: offline system design; judge engineering; online quality|
|Cost and Latency Optimization at Scale|8%|Section 6: fleet cost architecture; latency engineering|
|Runtime Guardrails and Production Security|11%|Section 7: layered guardrails; adversarial defense; enterprise identity/secrets/audit|
|Agent Fleet Operations for Software Delivery|10%|Section 8: parallel orchestration; verification/review; unattended operation; organization-wide configuration|

**Changed-condition retry:** a model/tool release makes one tenant's calls
slower and changes the output schema. Keep that tenant isolated, stop the
unsafe candidate path, compare versioned traces and consumer failures, and
roll back the compatible release unit. Re-run the affected quality, schema,
security and capacity cases before another controlled rollout. Increasing
global retries may make the unaffected tenants fail too.

**Original question:** the service meets its availability target but recommends
an action unsupported by its source. Is the operating target satisfied?

**Answer:** availability alone is satisfied, not the separate quality/grounding
requirements. Classify and investigate the user-impacting failure.

**Original question:** a checkpoint exists after a crash. May you repeat every
tool call automatically?

**Answer:** no. Reconcile completed external operations and their identities;
otherwise recovery can duplicate a side effect.

Suggested revision: day 0 redraw the operating chain; day 1 reconstruct state
and error classes; day 3 recompute the 1000-request and cost examples; day 7
diagnose a failure from traces and critique a judge rubric; day 14 repeat the
tenant/schema-change retry and two-worker integration without notes.
For each detailed official skill group, keep a design, check or diagnosed
failure you can explain. Mock exercises are not a claim of production experience.
Recheck the current blueprint, partner access and booking terms before paying.
