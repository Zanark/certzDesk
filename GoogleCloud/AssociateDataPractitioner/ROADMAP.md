# Associate Data Practitioner — trustworthy answers from small data

[Entry/cost](README.md) · [Evidence](SOURCES.md)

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
    R01["0. Returning-reader and first-time capsule"]
    R02["Complete numbered objective map"]
    R03["S1. Worked fictional fixture — Willow orders"]
    R04["S2. Queries and causal interpretation"]
    R05["S3. Retry without double counting"]
    R06["S4. Changed-condition retry and cumulative exercise"]
    R07["Self-check with explained answers"]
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
    click R01 "#0-returning-reader-and-first-time-capsule"
    click R02 "#complete-numbered-objective-map"
    click R03 "#s1-worked-fictional-fixture--willow-orders"
    click R04 "#s2-queries-and-causal-interpretation"
    click R05 "#s3-retry-without-double-counting"
    click R06 "#s4-changed-condition-retry-and-cumulative-exercise"
    click R07 "#self-check-with-explained-answers"
```

**Text route and direct section links:**

1. [0. Returning-reader and first-time capsule](#0-returning-reader-and-first-time-capsule)
2. [Complete numbered objective map](#complete-numbered-objective-map)
3. [S1. Worked fictional fixture — Willow orders](#s1-worked-fictional-fixture--willow-orders)
4. [S2. Queries and causal interpretation](#s2-queries-and-causal-interpretation)
5. [S3. Retry without double counting](#s3-retry-without-double-counting)
6. [S4. Changed-condition retry and cumulative exercise](#s4-changed-condition-retry-and-cumulative-exercise)
7. [Self-check with explained answers](#self-check-with-explained-answers)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Returning-reader and first-time capsule

A **row** describes one event; a **schema** defines fields and types. CSV is a
delimited table; JSON is nested text; Parquet is column-oriented and Avro is
schema-oriented binary serialization. A **primary/business key** identifies the
thing a row represents. Duplicate deliveries need not mean duplicate business events.
**SQL** is a language for selecting, filtering, joining and grouping tables.
`NULL` means missing/unknown, not zero. A join can multiply rows when keys are not unique.

**ETL** transforms before loading; **ELT** loads then transforms; ETLT combines
both. Batch processes bounded collections; streaming handles events as they arrive.
An **orchestrator** schedules/dependencies/retries tasks; a processing engine
actually transforms data. Infrastructure/platform/software as a service
(IaaS/PaaS/SaaS) move progressively more runtime management to the provider.
BigQuery is analytical storage/SQL compute, not a transactional checkout database.

**IAM** identifies who can perform which actions; least privilege grants only
needed permissions. A region is a geography; a zone is a failure domain within it.
Replication provides additional copies; a backup provides a retained recovery
point. Neither automatically proves recovery after accidental deletion.
Encryption in transit protects connections; at rest protects stored bytes.
Google-managed keys, customer-managed keys (**CMEK**) and customer-supplied keys
(**CSEK**) differ in custody and supported-service requirements; a key choice
does not replace IAM. Cloud KMS manages cryptographic keys.

Recovery check: three orders20,20,NULL. Expected sum40 and count-known2,
not “three orders average13.33.” The known-value average is20, with missingness
reported separately. If confused, manually label row count, non-null count and sum
before opening a notebook.

## Complete numbered objective map

The three-page linked guide was fully read. Its detailed considerations are
paraphrased below and tied to stages/artifacts; not every listed service was run.

| Official domain/objective | Subordinate scope → stage and evidence |
|---|---|
| 1. Preparation/ingestion ~30% | **S1**: establish types, keys and a quality contract. |
| 1.1 Prepare/process | ETL/ELT/ETLT; Storage Transfer Service versus Transfer Appliance; quality and cleaning with Data Fusion/BigQuery/SQL/Dataflow → tool-choice table plus accepted/rejected records. |
| 1.2 Extract/load | CSV/JSON/Parquet/Avro/tables; extraction with Dataflow, BigQuery Transfer, Database Migration Service, Data Fusion; Cloud Storage/BigQuery/SQL/Firestore/Bigtable/Spanner; regional/dual/multi/zonal location and structured/semi/unstructured needs; gcloud/bq/client-library/transfer loading → schema, location and ingestion plan. |
| 2. Analysis/presentation ~27% | **S2**: answer a stated question with a reproducible metric. |
| 2.1 SQL/notebooks | BigQuery reports, Colab Enterprise/Jupyter analysis/visualization and business interpretation → query and reconciled totals. |
| 2.2 Looker | Build/share dashboards; Looker versus Looker Studio; simple LookML model parameters → metric definition, access group and mock dashboard. |
| 2.3 ML | BigQuery ML/AutoML use cases; pretrained LLM remote connections; collect/train/evaluate/predict lifecycle; SQL model creation/evaluation/inference and Model Registry → split manifest, baseline and evaluation card, no cloud training claim. |
| 3. Orchestration ~18% | **S3**: make replay safe and failures visible. |
| 3.1 Simple pipelines | Choose Dataproc/Dataflow/Data Fusion/Composer/Dataform by requirements; ETL/ELT and basic transformation composition → dependency graph and retry contract. |
| 3.2 Automation/monitoring | BigQuery/Scheduler/Composer scheduled tasks; Dataflow UI, Logging/Monitoring; Composer/scheduled queries/Dataproc templates/Workflows; Pub/Sub→BigQuery and Eventarc triggers for Dataform/Dataflow/functions/Run/Composer → schedule, event, failure and silent-source cases. |
| 4. Management ~25% | **S4**: constrain access, lifespan and recovery. |
| 4.1 Access/governance | IAM basic versus predefined roles/permissions, private/public and uniform bucket access, Analytics Hub sharing → permission matrix and governed sharing choice. |
| 4.2 Lifecycle | Storage class by access/retention, BigQuery/bucket expiry and archive services → retention timeline with holds checked before deletion. |
| 4.3 HA/DR | Cloud Storage/SQL managed backup/recovery, replication and primary/secondary region/zone/dual/multi choices → deletion versus location-failure recovery table. |
| 4.4 Security/privacy | CMEK/CSEK/Google-managed keys, KMS, transit versus at-rest encryption → key-access and rotation/recovery responsibilities. |

## S1. Worked fictional fixture — Willow orders

Business contract: amounts are integer **USD cents**; report completed orders by
region using **event date**, keep the greatest sequence per order, reject negative
amounts, quarantine missing amounts, never infer them as zero. A refund is a
different event type and is excluded here. Raw data is private.

```csv
order,seq,event_date,arrival_date,region,status,cents
A,1,2026-12-01,2026-12-01,north,complete,2000
A,1,2026-12-01,2026-12-01,north,complete,2000
B,1,2026-12-01,2026-12-01,south,complete,3000
B,2,2026-12-01,2026-12-02,south,cancelled,3000
C,1,2026-12-01,2026-12-02,north,complete,
D,1,2026-12-01,2026-12-01,south,complete,-100
E,1,2026-12-01,2026-12-02,south,complete,1000
```

Import mapping for the SQL below: CSV `order` becomes `order_id` (text), and
`seq` becomes `sequence` (integer). Keep the other column names unchanged;
parse dates as dates and blank `cents` as NULL, not zero. Thus
`exact_duplicates_removed` contains the renamed columns `order_id`, `sequence`,
`event_date`, `arrival_date`, `region`, `status`, `cents` after exact-row
deduplication and conflicting-sequence checks.

Walk it: remove the identical A duplicate → choose B sequence2 → quarantine C →
reject D → exclude cancelled B from completed-order aggregation. Final included
orders are **A2000 and E1000**. Counts: 7 raw rows, 1 exact duplicate removed,
5 latest order records, 1 quarantined, 1 rejected, 1 cancelled, 2 included.
North2000/1 completed order; south1000/1; total3000cents=USD30.
Do not silently remove C from a data-quality dashboard just because it is absent
from the revenue chart.

A conflicting equal sequence is not resolved by arbitrary row order. Quarantine
the conflict or use a documented trusted tie-breaker; identical A deliveries
have no conflict. Raw retention supports correction without rewriting history.
Use BigQuery for the report, Cloud Storage for raw files, Cloud SQL for a
transactional order application. A disconnected physical transfer appliance is
not the default choice for a tiny daily file; latency/volume/connectivity matter.

## S2. Queries and causal interpretation

Conceptual SQL uses that explicit CSV-to-table mapping (`order` → `order_id`,
`seq` → `sequence`). It is dialect-neutral design, not an executed BigQuery query:

```sql
WITH latest AS (
  SELECT *, ROW_NUMBER() OVER
    (PARTITION BY order_id ORDER BY sequence DESC) AS position
  FROM exact_duplicates_removed
)
SELECT region, COUNT(*) AS completed_orders, SUM(cents) AS revenue_cents
FROM latest
WHERE position = 1 AND status = 'complete' AND cents IS NOT NULL AND cents >= 0
GROUP BY region;
```

This assumes S1 already rejected conflicting ties. Filter the report's event-date
partition as well as projecting needed columns; a `LIMIT` does not limit scanned
bytes. Define freshness and missingness next to revenue. Looker central modeling
helps keep metric definitions consistent; Looker Studio suits a lighter reporting
need but still requires governed access and clear definitions.

ML capsule: training fits parameters, validation selects choices, and the test set
is untouched until final evaluation. Do not select the best threshold on the test
set. A fictional binary delayed-delivery model predicts north `[0,0]` against true
`[0,0]` and south `[0,0]` against true `[1,1]`. Accuracy2/4=50%, south0/2=0%;
an aggregate cannot justify a south-specific rollout. A baseline “never delayed”
does exactly as well, so no improvement is shown. Preserve split IDs, target
definition, leakage checks and subgroup metrics in a model registry design.
An LLM remote function also needs permission, evaluation and cost controls.

## S3. Retry without double counting

For the fixture, scheduled daily SQL with a documented late-arrival backfill is
simpler than a continuously running distributed stream. A Dataform dependency
graph can express SQL transformations; Composer orchestrates richer cross-service
dependencies, while Dataflow transforms batch/stream data. Do not choose an
orchestrator as if it were the processing engine.

Use source object/version and order/sequence keys to make ingestion replayable.
On retry, build/replace the affected event-date partition from validated records,
or merge by unique keys; blindly append would double A/E. Log raw count, duplicate
count, rejection reasons, watermark/freshness and publish success separately.
A successful scheduler invocation does not prove that the correct partition was
published. Eventarc/Pub/Sub can signal new input, but duplicate events remain a
design requirement.

## S4. Changed-condition retry and cumulative exercise

**Changed reporting requirement:** close a provisional Dec1 report at midnight,
then allow corrections for **48 hours after event-day end**. All validation,
sequence, cancellation and money rules remain unchanged.

At the midnight cutoff, only A, Bseq1 and D have arrived. After S1 validation,
provisional revenue is north2000 + south3000 =5000cents. Rebuild after Dec2 arrivals:
B's cancellation replaces its prior completed state; E adds1000; C is quarantined.
Final revenue becomes3000. The2000 reduction is explainable, not unexplained
pipeline loss. Track provisional/final labels and counts; do not overwrite a
published total without a correction record.

Cumulative challenge: redo both snapshots; propose an analyst role allowed to read
the curated aggregate but denied raw customer columns; retain raw objects30days,
curated data365days, with legal-hold exceptions; recover a mistaken partition delete.
Expected artifact:

- Two dated totals5000→3000 and the reconciliation `-3000 B +1000 E`.
- A read-only curated access grant, not project-wide Owner or public bucket access.
- Lifecycle rules scoped by data class, with hold/retention policy checked first.
- Recovery from a configured retained copy/version/backup and a restore validation
  against A/E. Multi-region replication alone may replicate deletion; recovery
  capability must be configured and tested separately.
- A cost note: archive retrieval/latency and minimum storage durations can make
  “cheapest per-GB class” wrong for frequently accessed raw files.

## Self-check with explained answers

1. Why not sum Bseq1 and Bseq2? **They describe versions of one order.**
   Summation confuses delivery records with business facts.
2. Is an IAM permission enough if a customer-managed key is unavailable?
   **No.** Data access and decrypt/key availability are distinct dependencies.
3. Does encryption make a publicly readable aggregate appropriate? **No.**
   Authorized readers and disclosure rules must be defined independently.
4. Can a south deployment be approved from global accuracy alone? **No.**
   The provided south outcomes show failure, and the tiny sample cannot prove
   general production performance anyway.

Day1: recompute included/excluded counts from raw CSV. Day7: replay an input
twice and explain stable output plus the late-arrival correction. Day30: change
one schema field, document compatibility and rerun access/recovery cases.
For each numbered objective, retain an explanation, decision and expected result.
Leave “not hands-on” beside unexecuted services; no cloud account is required here.

Readiness is a portfolio plus lawful practical experience and the current guide,
not memorizing these tiny examples or a guaranteed exam score.
