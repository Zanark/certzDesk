# OTCA — from a request to trustworthy telemetry

**2027 study target; verified baseline 2026-12-12.**
[Credential/cost](README.md) · [Sources](SOURCES.md).
Four stages map all **4 official domains / 20 competency bullets**. Percentages are18/46/26/10.
Everything below can be completed in an existing text editor or on paper.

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
    R01["0. Prerequisite capsule"]
    R02["Supplied synthetic dataset"]
    R03["1. Fundamentals of Observability — 18%, four bullets"]
    R04["2. OpenTelemetry API and SDK — 46%, seven bullets"]
    R05["3. OpenTelemetry Collector — 26%, five bullets"]
    R06["4. Maintaining and Debugging Observability Pipelines — 10%, four bullets"]
    R07["Cumulative case and revision"]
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
    R07 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-prerequisite-capsule"
    click R02 "#supplied-synthetic-dataset"
    click R03 "#1-fundamentals-of-observability--18-four-bullets"
    click R04 "#2-opentelemetry-api-and-sdk--46-seven-bullets"
    click R05 "#3-opentelemetry-collector--26-five-bullets"
    click R06 "#4-maintaining-and-debugging-observability-pipelines--10-four-bullets"
    click R07 "#cumulative-case-and-revision"
```

**Text route and direct section links:**

1. [0. Prerequisite capsule](#0-prerequisite-capsule)
2. [Supplied synthetic dataset](#supplied-synthetic-dataset)
3. [1. Fundamentals of Observability — 18%, four bullets](#1-fundamentals-of-observability--18-four-bullets)
4. [2. OpenTelemetry API and SDK — 46%, seven bullets](#2-opentelemetry-api-and-sdk--46-seven-bullets)
5. [3. OpenTelemetry Collector — 26%, five bullets](#3-opentelemetry-collector--26-five-bullets)
6. [4. Maintaining and Debugging Observability Pipelines — 10%, four bullets](#4-maintaining-and-debugging-observability-pipelines--10-four-bullets)
7. [Cumulative case and revision](#cumulative-case-and-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Prerequisite capsule

A **process** is a running program; an **endpoint** is an address and port it accepts messages on.
An HTTP request has a method, path and response code. A **key-value attribute** attaches a named
fact, such as `service.name=checkout`. A **trace** groups the work for one request; a **span**
records one operation with start/end times and parent identity. A log records an event; a metric
summarizes numeric measurements. A backend stores/queries data; **OpenTelemetry is not itself a
general-purpose storage/query backend**.

An application uses an **API** to describe telemetry. An **SDK** implements collection, processing
and export policy. A **Collector** receives, processes and exports telemetry outside the application.
An **agent deployment** is near the workload (for example one per host); a gateway aggregates centrally.
These are deployment patterns, not different signal types. **Context propagation** passes identities
across process boundaries; timestamp proximity alone cannot establish a parent-child relationship.

```text
application API -> configured SDK -> exporter -> Collector receiver
               -> ordered processors -> exporter -> backend
```

**Warm-up:** a server returns HTTP200 with the wrong item. Is it reliable?
**Answer:** not for the user goal. O6 distinguishes being up from doing what users expect.
A success metric must measure the intended outcome, not just a process heartbeat.

## Supplied synthetic dataset

IDs T1/T2 and A/B/C below are human-readable aliases, **not wire-format trace IDs**.
All rows and identifiers are invented; relative times share the same clock for this exercise.

```text
SPANS (milliseconds from fixture start)
trace span parent service   operation       start end  status
T1    A    -      checkout  POST /checkout  0     220  ERROR
T1    B    A      inventory reserve         20    90   OK
T2    C    -      payment   charge          100   210  ERROR
T1    D    A      checkout  render-error    215   220  OK

BOUNDARY CAPTURE
checkout -> inventory: trace identity T1, parent A forwarded and extracted
checkout -> payment:   propagation header absent

LOGS
at_ms service   trace span message
205   payment   T2    C    provider deadline exceeded
216   checkout  T1    D    checkout failed

METRICS, same five-minute window, same complete request population
checkout attempts=100 failures=8
inventory attempts=100 failures=0
payment attempts=100 failures=8

COLLECTOR COUNTERS, cumulative, no restarts
at_s received exported dropped queue_depth
0    0        0        0       0
10   1000     700      0       300
20   2000     1400     0       600
```

Example valid W3C-style traceparent shape for reading, not sending:

```text
00-11111111111111111111111111111111-2222222222222222-01
version | 32hex trace-id | 16hex parent-id | trace-flags
```

## 1. Fundamentals of Observability — 18%, four bullets

O3 physical p2 lists these competencies; O6 explains the underlying concepts.

| Map ID | Official competency | What to learn and retain |
|---|---|---|
| O1.1 | Telemetry Data | Label the fixture's spans/logs/counters; note that three views describe different aspects of the same failure. |
| O1.2 | Semantic Conventions | Choose consistent service/HTTP attributes; avoid calling the same payment service `pay` and `payments` without a mapping. |
| O1.3 | Instrumentation | Mark entry, outbound call and failure boundaries that must emit data; distinguish automatic framework spans from business outcome spans. |
| O1.4 | Analysis and Outcomes | Calculate checkout failure8/100=8%; connect it to failed purchases, not a CPU graph alone. |

**Worked reasoning:** A lasts220ms; B lasts70ms. Adding A+B would double-count nested work.
The payment span appears as a separate root because the header is absent. Matching times and eight
payment failures suggest an investigation direction, but **do not prove** that C caused A.
Use the boundary capture to identify the missing relationship, then reproduce with propagation.

**Changed-condition retry:** checkout now reports zero failures because the counter only includes
requests that reached the success handler; eight failed requests never increment attempts.
**Explained answer:** repair instrumentation and denominator first. A “0% error rate” from a
success-only population is invalid. Count all attempted user operations consistently and classify
outcomes; do not tune alerts around the biased series.

**Retrieval:** which signal preserves one request's path; which summarizes a population?
**Answer:** traces versus metrics. Logs gain diagnostic value when correlated to trace/span IDs.
Keep this distinction before learning SDK settings.

## 2. OpenTelemetry API and SDK — 46%, seven bullets

| Map ID | Official competency | Concrete local mapping |
|---|---|---|
| O2.1 | Data Model | Draw resource→scope→span/log/metric records; assign service identity to the resource, request facts to a span. |
| O2.2 | Composability and Extension | Sketch a library emitting through the API with the application choosing SDK/exporter; avoid each library installing a competing global provider. |
| O2.3 | Configuration | Write a configuration card: service identity, endpoint/protocol, propagation, sampler, batch/flush policy, credentials kept outside documents. |
| O2.4 | Signals (Tracing, Metric, Log) | Pair T1's request span, failure count and redacted event; explain why a count cannot reconstruct individual requests. |
| O2.5 | SDK Pipelines | Trace create→sample/process→batch→export; include shutdown flush and bounded buffers. |
| O2.6 | Context Propagation | Identify injection at checkout outbound call and extraction at payment entry; repair both, not just IDs in logs. |
| O2.7 | Agents | Compare workload-near instrumentation/collection agents with central gateways and their operational ownership. |

### Read one annotated record before writing an SDK plan

This simplified view is **not OTLP wire-format YAML**. T1/A are the earlier display aliases.

```yaml
resource:
  service.name: checkout
scope:
  name: shop.checkout.instrumentation
  version: "1.0"
span:
  trace_alias: T1
  span_alias: A
  parent_alias: null
  name: POST /checkout
  start_ms: 0
  end_ms: 220
  attributes:
    http.request.method: POST
    http.route: /checkout
  status: ERROR
```

- **Resource** identifies the producing entity: this running checkout service.
- **Instrumentation scope** identifies the software emitting the record: here a named
  instrumentation module/version. It is not a tenant, permission scope or trace ID.
  One service can emit through several instrumentation libraries/scopes.
- **Span** identifies this operation and its timing; attributes describe the operation.
  Do not put an individual customer's identity into the constant service name or module scope.
  The scope is chosen when obtaining a tracer/meter/logger from its provider. See O8 in
  [sources](SOURCES.md).

### Histogram: a distribution, not just an average

For a separate five-request duration fixture, record40,80,120,220,500milliseconds with a
duration **histogram**. A histogram groups measurements into intervals so you can ask how many
requests were fast or slow; a counter merely adds occurrences.

| Disjoint duration bucket | Values in this fixture | Bucket count | Cumulative count through upper bound |
|---|---|---:|---:|
|0–100ms inclusive|40,80|2|2|
|above100 through250ms|120,220|2|4|
|above250ms|500|1|5|

Count=5, sum=960ms, mean=192ms;4/5=80%finish within250ms. If only these bucket counts are retained,
you cannot recover the exact individual durations or exact p95; a quantile estimate depends on
bucket resolution and backend method. These are authored bounds, not SDK defaults. Record the
unit and bounded route label in the plan; see O9.

### Sample → buffer → export → shutdown, step by step

**Sampling** chooses which traces to retain/export, reducing data volume at the cost of omitted
evidence. For this paper example a parent-aware head-sampling policy keeps T1/T3/T4 and drops T2;
the decisions are supplied, not a random-sampling implementation. Head decisions occur near span
creation and cannot guarantee retention of every error discovered later. The complete request
counter/histogram are recorded independently of this trace selection (O10/O11).

Use an illustrative batch processor with queue capacity3, batch size2 and a1000ms timer;
these are **teaching settings, not defaults**:

1. T1 is selected; when its span ends at220ms, it enters the in-memory buffer: depth1.
   T2 is not selected for this export path; its absence is not an exporter failure.
2. T3's selected span ends at260ms: depth2 triggers a batch to the exporter before the timer.
   The exporter serializes/sends those two spans to the configured destination.
3. In this fixture, export success is confirmed at280ms; no spans remain pending.
   Confirmation at this hop does not independently prove durable storage/queryability downstream.
4. T4's selected span ends at290ms: one span waits below the batch-size trigger.
   At300ms the application stops accepting new work, drains in-flight work and shuts down its
   telemetry provider with a bounded wait. Processor shutdown includes a flush attempt: export
   the pending T4 span rather than waiting until the ordinary timer. Here success arrives at310ms;
   then release exporter/provider resources. `ForceFlush` requests early export without itself
   ending provider lifetime; do not call it on every request.
5. **Changed-condition retry:** the destination is unavailable until after the shutdown deadline.
   **Answer:** inspect/report timeout or failure and pending/drop evidence; do not claim delivery
   or wait forever. An abrupt process kill can lose memory-buffered spans; flush/shutdown cannot
   recover records never sampled or guarantee delivery through an unavailable destination.

These are span-pipeline steps; metrics use their reader/aggregation/export lifecycle, not this
same per-span queue. The instrumentation plan must name both signal paths. O11 specifies the
span processor/exporter lifecycle; exact SDK-language API calls remain unexecuted.

**Worked reasoning:** fixing checkout injection alone does not join traces if payment ignores the
header. Both sides must agree on propagation, and asynchronous work must carry context into the
new execution scope. Assign a resource service name consistently; do not use a customer ID as that
name or as an unbounded metric label. With100,000 customers and10 routes, a per-customer/route metric
can create up to1,000,000 combinations before other labels; a per-route metric has only10 here.
These are fixture upper bounds, not backend billing estimates.

**Changed-condition retry:** payment processing becomes an asynchronous queue consumer that starts
after the checkout request ends. Should you infer parentage from close timestamps?
**Answer:** no. Carry the supported context through message metadata and deliberately choose the
appropriate parent/link semantics for that messaging design. Out-of-order clocks and separate work
lifetimes make a timestamp join unreliable. Use links where operations have multiple causal inputs.

**Cumulative retrieval:** a sampled trace population shows zero payment errors while complete metrics
show8/100. Which should define the all-request error SLI?
**Answer:** the complete correctly instrumented metrics population. Sampling can omit error traces;
check policy before diagnosing absence as health. Revisit stage1's denominator rule.

**Paper exit artifact:** one instrumentation plan with service/resource identity, boundary propagation,
one metric instrument choice (counter for attempts, histogram for duration), bounded labels,
sampling policy and shutdown handling. No API-language implementation has been executed.

## 3. OpenTelemetry Collector — 26%, five bullets

| Map ID | Official competency | Concrete local mapping |
|---|---|---|
| O3.1 | Configuration | Distinguish declared receiver/processor/exporter from enabled `service.pipelines` components. |
| O3.2 | Deployment | Draw application→near-workload agent→gateway→backend; name failure/security boundaries. |
| O3.3 | Scaling | Derive arrival/export rates and queue growth from counters, then choose capacity or admission/backpressure changes. |
| O3.4 | Pipelines | Follow each signal through its own pipeline; keep processors in intended order and verify exporter compatibility. |
| O3.5 | Transforming Data | Remove synthetic email/secret fields before exporting; preserve trace IDs and required correlation fields. |

Illustrative inert configuration, based on O7's component/service model:

```yaml
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: localhost:4317
exporters:
  debug: {}
service:
  pipelines:
    traces:
      receivers: [otlp]
      exporters: [debug]
```

This is a reading fixture, not a tested Collector distribution/version. It deliberately sends only
to a local debug exporter. Debug output can expose data: use only these synthetic rows. Components
vary by distribution; verify available components before any separately authorized execution.

**Worked reasoning:** from0→10s, arrival100 spans/s and export70 spans/s create30 queued spans/s.
At20s queue depth600 matches cumulative received2000−exported1400−dropped0.
At the same rates, a queue limit900 would fill after another10s. Buffers buy time but do not
raise sustainable throughput.

**Changed-condition retry:** adding a second gateway gives total theoretical export capacity140/s,
but a stateful tail-sampling decision requires all spans of a trace to meet at the same decision point.
**Answer:** keep trace-aware routing/ownership where that processing requires it; random independent
balancing may split a trace. Also measure actual exporter/backend capacity: two workers do not
guarantee140/s if the destination remains limited to70/s.

**Cumulative retrieval:** the exporter definition is correct, but metrics are absent.
**Answer:** check a metrics pipeline is enabled, its receiver actually supports/emits metrics, the
SDK signal export configuration, protocol/port and backend reception. A valid traces pipeline does
not automatically export metrics; recall API/SDK separation from stage2.

## 4. Maintaining and Debugging Observability Pipelines — 10%, four bullets

| Map ID | Official competency | Concrete local mapping |
|---|---|---|
| O4.1 | Context Propagation | Diagnose the absent checkout→payment header using boundary captures; verify the repair end-to-end. |
| O4.2 | Debugging Pipelines | Compare received/processed/exported/drop/queue evidence at each boundary; distinguish “not emitted” from “emitted but not exported.” |
| O4.3 | Error Handling | Classify authentication/config failures separately from transient backend overload; cap retries and preserve loss/queue visibility. |
| O4.4 | Schema Management | Inventory old/new attribute names and schema versions; migrate dashboards deliberately instead of silently merging incompatible meanings. |

**Worked reasoning:** if the SDK emitted100 spans, Collector received0 and backend received0,
investigate the SDK→receiver boundary first: export endpoint/protocol, enabled receiver, network and
authentication. If Collector received100 and exported0 with an authentication error, changing
application spans cannot fix the exporter credential. Do not copy real credentials into a debug log.
O7 distinguishes TLS and mutual authentication; disabling verification is not a production repair.

**Changed-condition retry:** received counter falls from2000 to50 and exporter counter to40 after
a restart. Can you report a negative arrival rate?
**Answer:** no; detect counter resets and start a new interval. The earlier “no restarts” assumption
no longer holds. Reconstruct per-instance rates with reset-aware analysis and inspect persistent
queue/recovery evidence. Do not label every received−exported difference as loss; it can be buffered.

**Schema exercise:** old rows use `http.method=POST`; new rows use
`http.request.method=POST`. A query reading only the old name drops new traffic.
**Answer:** use an explicitly version-aware compatibility mapping during migration, validate counts
against the complete population, then retire it on a defined schedule. Never assume a renamed field
is missing instrumentation without checking schema changes.

## Cumulative case and revision

Close the answers first. A new gateway shows a healthy process, no payment traces,8% complete
checkout failures, queue growth30/s and a new SDK schema version. What must be checked before
declaring a payment outage?

**Explained answer:** define the affected user outcome and denominator; inspect whether payment
emits spans and receives propagated context; verify signal-specific SDK export and enabled Collector
pipeline; inspect receiver/exporter rates, queues/errors and any counter restart; compare schema
mapping/backend filters. The supplied evidence demonstrates observability gaps and failing checkouts,
not by itself a proven root cause of payment failures.

After each stage, reconstruct the signal diagram and one failure without notes. At the next session,
answer a previous-stage question before adding a new concept. After a week, redo the cumulative case
with changed queue limits or a counter reset; explain what invalidated the old conclusion. Keep a
mistake log: observation, wrong inference, corrected evidence, next check.

Retain a20-bullet coverage checklist, trace repair, complete-population SLI, configuration annotation,
queue arithmetic and schema migration card. A local study gate is “can explain and revise each
artifact,” not an official pass score. The read FAQ publishes75% for the real MC exam, but these few
teaching questions do not predict that result. Actual SDK/Collector execution and broad exam practice
remain unverified, separately authorized next steps; no accounts or paid labs were used.
