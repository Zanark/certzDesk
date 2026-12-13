# Database engineering — correctness before availability claims

[Entry/cost](README.md) · [Sources](SOURCES.md)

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
    R01["0. Prerequisites and recovery capsule"]
    R02["Full numbered objective map"]
    R03["S1. Worked fictional fixture — Alder Tickets"]
    R04["S2. Diagnose with evidence; restore to the right place"]
    R05["S3. Migration fixture and changed-condition retry"]
    R06["S4. Cumulative HA, cost and recovery exercise"]
    R07["Explained questions and spaced recovery"]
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
    click R01 "#0-prerequisites-and-recovery-capsule"
    click R02 "#full-numbered-objective-map"
    click R03 "#s1-worked-fictional-fixture--alder-tickets"
    click R04 "#s2-diagnose-with-evidence-restore-to-the-right-place"
    click R05 "#s3-migration-fixture-and-changed-condition-retry"
    click R06 "#s4-cumulative-ha-cost-and-recovery-exercise"
    click R07 "#explained-questions-and-spaced-recovery"
```

**Text route and direct section links:**

1. [0. Prerequisites and recovery capsule](#0-prerequisites-and-recovery-capsule)
2. [Full numbered objective map](#full-numbered-objective-map)
3. [S1. Worked fictional fixture — Alder Tickets](#s1-worked-fictional-fixture--alder-tickets)
4. [S2. Diagnose with evidence; restore to the right place](#s2-diagnose-with-evidence-restore-to-the-right-place)
5. [S3. Migration fixture and changed-condition retry](#s3-migration-fixture-and-changed-condition-retry)
6. [S4. Cumulative HA, cost and recovery exercise](#s4-cumulative-ha-cost-and-recovery-exercise)
7. [Explained questions and spaced recovery](#explained-questions-and-spaced-recovery)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Prerequisites and recovery capsule

A **transaction** groups changes that must succeed together. Atomicity means
all-or-nothing; isolation governs concurrent observations. An **index** accelerates
specific lookups at a storage/write-maintenance cost. A lock coordinates concurrent
access and can cause waiting. A connection pool reuses a bounded set of database
connections; application instances multiplying can exhaust the database even at
modest CPU use.

SQL databases emphasize relations, schema and transactional queries; NoSQL is a
family of different document/wide-column/key-value models, not “no consistency.”
Cloud SQL and AlloyDB fit managed relational needs; Spanner targets distributed
relational requirements; Firestore and Bigtable serve different document and
wide-column access patterns. A vector index supports similarity retrieval, not
proof that a retrieved fact is authorized or correct.

**RPO** (recovery point objective) is acceptable lost data measured in time.
**RTO** (recovery time objective) is acceptable service restoration time.
**PITR** (point-in-time recovery) restores to a retained time using appropriate
backups/logs. Replication copies changes, including mistaken changes; it is not
automatically an independent historical recovery point. High availability (**HA**)
handles designated failures; disaster recovery (**DR**) addresses broader failure
scenarios. A service-level objective (**SLO**) is your target; an SLA is the
provider's conditional contractual commitment, not your measured recovery result.

**DDL** changes schema; **DML** changes records. **CDC**, change data capture,
streams changes after an initial copy. **IAM** grants platform permissions;
database authentication and SQL privileges can be separate checks. Encryption
protects stored/transmitted bytes, not a query that an overprivileged user can run.

Recovery check: synchronous HA and an accidental `DELETE` occur together.
Expected: HA can keep the service up while the deletion is replicated. Use a
configured retained recovery point and validate it, not “fail over to undo DELETE.”
If unclear, draw live replicas and historical restore copies separately.

## Full numbered objective map

All4pages of the current linked guide were read. Topic families below paraphrase
every numbered objective and its subordinate considerations into stages/evidence.

| Official scope | Subordinate considerations → stage and artifact |
|---|---|
| 1. Design innovative/scalable/HA databases ~32% | **S1** requirements before product choice. |
| 1.1 Capacity/usage | Current/future workload sizing, machine/storage cost/performance tradeoffs, compute/storage sizing → workload/capacity worksheet. |
| 1.2 HA/DR | Multi-region/regional/zonal tradeoffs, maintenance windows/notifications → failure matrix with RPO/RTO. |
| 1.3 Application connection | Network, keys, encryption/security, session poolers, managed-service auditing → connection/identity path. |
| 1.4 Product choice | Self-managed/bare metal/managed/native/partner; SQL/NoSQL/structured/semi/unstructured/vector needs; comparative cost, app dependencies, regulations/org policy, federation/export/hybrid, GenAI/LLM uses → decision record with rejected alternative. |
| 2. Manage multiple technologies ~25% | **S2** observe and operate deliberately. |
| 2.1 Access/connectivity | IAM/connectivity policies and database users/authentication/access → platform versus SQL permission matrix. |
| 2.2 Monitor/troubleshoot | Slow queries/locks/missing indexes; RAM/CPU/storage/I/O/audit, quotas, contention, errors/performance alerts → evidence-led incident worksheet. |
| 2.3 Backup/recovery | Scheduled backups, import/export, RTO/RPO/PITR, retention → restore point and validation manifest. |
| 2.4 Cost/performance | Scale up/out, upcoming/current load, replication strategies, continuous costs and query optimization → before/after workload prediction. |
| 2.5 Automation | Index maintenance/exports/upgrades and SLA/SLO monitoring → schedule, permissions, rollback and health gate. |
| 3. Migrate solutions ~23% | **S3** bounded cutover with an actual fallback contract. |
| 3.1 Migration/replication | Zero/near-zero/extended-outage strategies; reverse replication, schema/DML conversion, source-hosted tools and fallback → copy/CDC/validation/fence/cutover/rollback plan. |
| 4. Deploy scalable/HA databases ~20% | **S4** verify deployment and recovery assumptions. |
| 4.1 Implementation | HA provisioning/tests, multi-region replication, read replicas, automated provisioning and HA monitoring → topology/failure drill with explicit expected results. |

## S1. Worked fictional fixture — Alder Tickets

Business rules: sell at most100tickets for eventE1, each sale is atomic, no negative
inventory, unique payment request means at most one charge. Initial deployment
needs relational transactions in one region. Maximum acceptable loss is5minutes
for a regional disaster, recovery target30minutes; a zonal failure should not
require manual rebuilding. These are fictional requirements, not service promises.

```text
event: E1 | capacity=100 | sold=98 | price_cents=2500
requests:
P1 | buyer=u1 | quantity=2 | key=k1
P1-retry | buyer=u1 | quantity=2 | key=k1
P2 | buyer=u2 | quantity=1 | key=k2
observations:
application_instances=20
unbounded_pool_per_instance=100
database_connection_budget=300
data_size=80GB | daily_growth=2GB | planning_horizon=30days
```

Walk it: use a transactional conditional update or equivalent concurrency control:
increment sold only if `sold + quantity <= capacity`, and persist the idempotency
key/result atomically with the sale. P1 sells2 → sold100; retryk1 returns the same
receipt without adding2; P2 is rejected as sold out. A separate read-then-write
without locking/transactional condition can oversell when two callers read98.

Managed relational service with regional HA is a starting candidate, not an
automatic global design. Baseline80+30×2=140GB before indexes, logs, backups,
headroom and retention overhead. Connection demand20×100=2000 exceeds300;
an initial bound of10per instance gives200, leaving100for administration,
migration and bursts. This is a planning hypothesis; load test actual driver/
pool behavior and service limits before production.

A private address establishes reachability, not authentication. Document application
identity → allowed network path → database authentication → SQL role. Keep migration
and application roles distinct. Session pooling must preserve the application's
transaction/session assumptions; not every session-bound feature is pooler-safe.

## S2. Diagnose with evidence; restore to the right place

Synthetic symptom: latency rises, CPU35%, connection count295/300, lock waits high,
and query `SELECT ... WHERE buyer_id=?` scans the full table.

Expected investigation: inspect active queries/locks and connection churn before
buying more CPU. Evaluate an appropriate buyer index with the query plan and
write overhead. Bound pool size and fix transactions holding locks too long.
A read replica may serve eligible stale reads; it does not solve primary
write-lock contention or guarantee read-your-own-write semantics.

At10:12, an accidental delete is discovered; retained logs permit recovery to10:11.
For Cloud SQL PostgreSQL, the inspected PITR procedure creates a **new instance**.
Write this recovery plan: isolate writes if needed → choose clean timestamp →
restore new instance → verify schema, row counts, business invariants and recent
transactions → reconcile legitimate post-restore writes → approve client
connection cutover → monitor. Do not promise zero lost sales merely because
restoration returned an operation ID. Audit who restored, accessed and switched.

## S3. Migration fixture and changed-condition retry

Source ledger at sequence500:

```text
events:
E1 capacity100 sold98 price_cents2500
E2 capacity20 sold0 price_cents4000
committed payments:
earlier E1 sales: quantity96, total_cents240000 (historical aggregate)
q499 event=E1 quantity=1 cents2500 key=k499
q500 event=E1 quantity=1 cents2500 key=k500
target initial copy: through sequence500
new source requests:
q501 event=E1 quantity=2 cents5000 key=k501 -> committed at source sequence501
q502 event=E1 quantity=1 cents2500 key=k502 -> rejected sold_out; no payment
target CDC watermark before cutover:500
```

E2 is an explicit additional event for the migration exercise, not extra capacity
for E1 or a changed sale rule. The listed payment amounts cover this fixture's
complete monetary ledger: at sequence500, E1 sold98 and collected245000cents;
E2 sold0 and collected0. After q501 commits atomically, E1 sold100 and collected
250000cents; q502 changes neither inventory nor money. The old source is the
only authorized writer until the cutover fence.

Expected: target is not ready at watermark500; source contains committedq501.
Validate schema conversion, counts, checksums and **business sums/uniqueness**, not
just database-up status. Catch up throughq501, fence old writes, establish that no
new source commit is unreplicated, then switch. Keep one authoritative writer.
DDL conversion can change defaults/types/indexes; matching row counts alone does
not prove application compatibility.

**Changed condition:** original plan allowed30minutes downtime; now only2minutes
and no loss of acknowledged sales. The initial data and sale invariants do not
change. Pre-copy plus CDC and a rehearsed short write fence may be a candidate;
it is not a guarantee of zero downtime. Measure lag, validation time and reconnection.
If these exceed2minutes, defer cutover rather than relax correctness.

After the source is fenced, target catches up through sequence501, validation
passes and write authority moves to the target, submit this valid new transaction:

```text
q503 event=E2 quantity=1 cents4000 key=k503 -> committed on target
q503 retry event=E2 quantity=1 cents4000 key=k503 -> same receipt, no new charge
```

In the same transaction, verify E2 has capacity, increment its sold count and
persist its unique payment key/receipt. A retry of k503 with changed event,
quantity or amount is a conflict, not a second sale. Expected target ledger:
E1 sold100/collected250000cents; E2 sold1/collected4000cents; total101tickets
across two events and **254000cents (USD2540)**. Each event remains within its own
capacity. The fenced old source still has E1 sold100/E2 sold0 and250000cents
until q503 is reconciled; there must never be two active authoritative writers.

Redirecting traffic back without transferring q503 loses its acknowledged
one-ticket E2 sale and4000cents of recorded payment. Fallback needs tested reverse
replication/replay with compatible schema, or a controlled target write stop and
reconciliation. Before restoring old-source write authority, apply q503 exactly
once and validate E1 sold100/E2 sold1, total254000cents and unique k503. Replaying
k503 must not change those totals. Record the point after which “just switch back”
is no longer valid.

## S4. Cumulative HA, cost and recovery exercise

New fictional requirement: simultaneous writes from two continents with strict
transactional inventory and an entire-region failure requirement. Do not silently
assume the original one-region product solves it. Evaluate distributed relational
options such as Spanner against latency, transaction scope, consistency, locations
and cost; compare application redesign/partitioning where justified.

Produce:

1. A failure matrix: zone loss, region loss, accidental delete, missing key,
   compromised database user and failed schema migration.
2. The response for each, distinguishing failover, restore, key recovery, access
   revocation and schema rollback. Expected: neither failover nor read replicas
   undo an authorized destructive write.
3. Capacity140GB plus separately identified overhead/headroom, connection bound200
   under the original20instances, and a scale-out warning: at40instances the same
   per-instance10pool gives400 and breaks the300budget.
4. A migration gate through q501 with one writer; fallback after q503 requires its
   E2 quantity1/payment4000cents/key k503 on the old side before resuming.
5. A restore validation proving `0 <= sold <= capacity`, unique payment keys,
   and expected money totals:245000cents before q501,250000 after q501 and rejected
   q502,254000 after q503 and its identical retry. Cost includes replicas, backups/log retention,
   cross-region traffic, storage growth, operations and optional tooling—not
   only primary-instance hourly price.

Do not execute the plan against any real database. Paper evidence does not verify
RPO/RTO or SLA eligibility.

## Explained questions and spaced recovery

- Why can't an aggregate count prove inventory correctness? **The total can match
  while individual events oversell.** Check per-event capacity and idempotency.
- Does platform IAM necessarily grant SQL-table rights? **No.** Treat connection,
  authentication and database authorization as separate gates.
- Can a green backup job meet RTO30minutes? **Not established.** Restore, validation,
  application reconfiguration and recovery traffic all consume time.
- Is federation a migration? **Not necessarily.** Querying remote data does not
  establish copied ownership, cutover or recovery semantics.

Day1: replay P1/retryk1/P2 and explain concurrency. Day7: redo the migration with
target lagging by one commit and defend a no-go. Day30: restore the synthetic
manifest and recalculate pools after scaling. Retain one explain/design/test
artifact per numbered objective and mark unexecuted services “not hands-on.”
Only current sources plus lawful practical experience can close those gaps.
