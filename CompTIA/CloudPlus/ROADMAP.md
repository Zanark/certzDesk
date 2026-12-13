# Cloud+: design the failure path before the cloud bill

[Overview](README.md) | [Evidence](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-recovery-time-is-a-path-not-a-vm)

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
    R01["0. First action and refresher"]
    R02["1. Public CV0-004 blueprint summary map"]
    R03["2. Worked example: inference service and data recovery"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend practice"]
    R06["Feedback"]
    R07["5. Revision and handoff"]
    R08["6. Cumulative case: recovery time is a path, not a VM"]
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
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-first-action-and-refresher"
    click R02 "#1-public-cv0-004-blueprint-summary-map"
    click R03 "#2-worked-example-inference-service-and-data-recovery"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-practice"
    click R06 "#feedback"
    click R07 "#5-revision-and-handoff"
    click R08 "#6-cumulative-case-recovery-time-is-a-path-not-a-vm"
```

**Text route and direct section links:**

1. [0. First action and refresher](#0-first-action-and-refresher)
2. [1. Public CV0-004 blueprint summary map](#1-public-cv0-004-blueprint-summary-map)
3. [2. Worked example: inference service and data recovery](#2-worked-example-inference-service-and-data-recovery)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend practice](#4-no-spend-practice)
6. [Feedback](#feedback)
7. [5. Revision and handoff](#5-revision-and-handoff)
8. [6. Cumulative case: recovery time is a path, not a VM](#6-cumulative-case-recovery-time-is-a-path-not-a-vm)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and refresher

Sketch a caller, a network, a compute service and stored data. A **virtual
machine** virtualizes hardware; a **container** shares an OS kernel while
isolating application processes; **orchestration** coordinates deployments.
A **subnet** groups addresses by a prefix; a **route** chooses a next hop;
**DNS** maps names to records; **IAM** determines allowed identity actions.

Define an outage tolerance of 30 minutes and a data-loss tolerance of
5 minutes. These are the example **RTO** (time to recover) and **RPO**
(recoverable-data age), not guarantees. Returning readers: explain why a
backup's existence establishes neither a measured RTO nor a restore success.

## 1. Public CV0-004 blueprint summary map

| Official domain | Teach the visible subskills and produce evidence | Primary resource |
|---|---|---|
| Cloud architecture, 23% | Compare public/private/hybrid/multi-cloud models; virtualization, VPN/virtual networks, containers/orchestration, database types, optimization and billing. Produce a placement/ownership/cost-driver diagram with named failure domains. | [Official Cloud+ page](https://www.comptia.org/en/certifications/cloud/), [NIST cloud definition](https://csrc.nist.gov/pubs/sp/800/145/final) |
| Deployment, 19% | Analyze migration/system requirements, infrastructure as code, workload migration and provisioning. Define desired state, dependencies, cutover checks and rollback before deployment. | Official Cloud+ page; [IaC learning through Ansible](../../RedHat/RHCE/ROADMAP.md) |
| Operations, 17% | Trace resource lifecycle/scaling, backup/recovery and observability. Separate logs/events/metrics and demonstrate a restore rather than reading a success status. | Official Cloud+ page; [RHEL documentation](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10) |
| Security, 19% | Map vulnerabilities, IAM, container controls, compliance contexts such as PCI DSS/SOC 2/ISO 27001 and security controls. A cloud service does not make the customer's whole workload compliant. | Official Cloud+ page; [Security+ route](../SecurityPlus/ROADMAP.md) |
| DevOps, 10% | Connect automation/source control, CI/CD, integration, Kubernetes/Ansible/Jenkins roles and event-driven architecture. Identify which state each tool owns and where duplicate events can occur. | Official Cloud+ page; [Actions route](../../GitHub/Actions/ROADMAP.md) |
| Troubleshooting, 12% | Build a hypothesis tree for deployment, networking, leaked credentials/privilege issues, DNS/DHCP/NTP disruption and misconfiguration. Gather evidence before changing several layers at once. | Official Cloud+ page; [Linux+ route](../LinuxPlus/ROADMAP.md) |

This is a map of the inspected official summary, not a claim that the full
downloadable exam-objective tree was audited. Expand it against the current
complete objective document before a final booking decision.

## 2. Worked example: inference service and data recovery

A fictional classifier has two application instances in separate failure
domains and a database backed up nightly. An instance fails; traffic moves
to the other and service remains available. The next day a bad application
update deletes database rows; both instances read the same damaged data.

Two instances protected a compute failure, not the database's logical state.
With nightly backups, a 5-minute RPO cannot be inferred. Add a recovery
design whose actual data capture interval and consistency meet the target,
then restore into an isolated location and measure data age and recovery
time. Also protect backups from the application's deletion identity.

```text
compute failure -> redundant instance
bad data change -> independent recoverable history -> tested restore
```

**CL-Q1:** Does multi-cloud automatically fix the deletion scenario?
[Answer](#feedback).

## 3. Changed-condition retry

The model artifact is 40 GB and a failover location has no copy. Compute
can start in two minutes, but artifact transfer is slow. What must be
included in RTO and deployment planning? Then assume personal data cannot
leave its approved region. [Answer](#feedback).

## 4. No-spend practice

Use paper inventories and a fictional timestamped backup log. Given last
recoverable state at 09:00 and failure at 09:20, the possible data-age gap
is 20 minutes, exceeding the example target. Draft a cost-driver table
without inventing cloud prices: instance hours, stored bytes, transfers,
requests and observability retention.

Do not open free trials, deploy resources or rely on spending alerts as a
hard cap. An existing authorized local VM/container environment is optional;
paper failure simulation requires no installation or account.

## Feedback

- **CL-Q1:** No. Replicating the same deletion can spread damage. Recovery
  requires appropriate independent history, permissions and tested procedures.
  A second provider also adds operational and transfer costs.
  [Return](#2-worked-example-inference-service-and-data-recovery).
- **Retry:** Include artifact availability/transfer/validation, data restore,
  configuration, keys, dependencies and traffic change in measured recovery.
  Regional constraints limit valid placement; an unapproved region is not
  a permissible shortcut to a better recovery number.
  [Return](#3-changed-condition-retry).

## 5. Revision and handoff

Tomorrow redraw compute versus data protection. Next week retry a DNS fault
and a failed migration, one changed condition at a time. Exit with an
artifact and discriminating check for each public domain, then reconcile
against the full official objectives and practical gaps.

Use [Linux+](../LinuxPlus/README.md) for OS diagnosis and
[RHCE](../../RedHat/RHCE/README.md) for desired-state automation.
No authored example proves production recovery targets or exam readiness.

## 6. Cumulative case: recovery time is a path, not a VM

Use decimal units: 1 GB = 1,000 MB. The artifact is 40 GB = 40,000 MB;
the supplied **effective** transfer rate, already net of overhead, is
100 MB/s. Therefore transfer takes 400 seconds = 6 minutes 40 seconds.
This fixture deliberately runs the following stages sequentially; do not
silently assume overlap or count only the two-minute VM start.

| Recovery stage | Duration | Elapsed from failure |
|---|---:|---:|
| Detect/authorize recovery | 3 min | 3 min |
| Start compute/configuration | 2 min | 5 min |
| Transfer absent artifact | 6 min 40 sec | 11 min 40 sec |
| Restore/replay consistent database | 8 min | 19 min 40 sec |
| Validate model, data and access | 4 min | 23 min 40 sec |
| Switch traffic and confirm | 1 min | 24 min 40 sec |

| State/failure-domain inventory | What a failure changes |
|---|---|
| App A in zone A; App B in zone B, same approved region | One zone lost can leave an application instance |
| Both apps use DB D; D has cross-zone replicas | A valid-but-wrong row deletion can propagate to every copy |
| Nightly snapshot at 00:00 only | At 09:20 failure, recoverable age can be 9 hr 20 min |
| Separately protected snapshot+replay through 09:18 | At 09:20 failure, measured fixture data gap is 2 min |
| Backups owned by recovery identity, app cannot delete | Limits damage from app authority; still requires restore testing |
| Alternate region not approved for personal data | Not a valid recovery destination under this contract |

**CL-M1 — attempt:** test the original 30-minute RTO/5-minute RPO against
both recovery-history choices, then retry with a revised 15-minute RTO.
Does pre-positioning only the artifact solve the new target? Explain why
another app instance or provider does not reconstruct deleted rows.
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

The supplied complete path is 24 min 40 sec, meeting 30 but not 15.
Nightly-only recovery misses the RPO; the protected replay fixture reaches
09:18 and meets the stated five-minute target, assuming consistency checks
actually pass. Eliminating artifact transfer leaves 18 minutes, still over
15: restore/detection/validation/dependency work needs redesign and measured
rehearsal, not a changed spreadsheet promise. Keep approved regional
placement and backup authority separation. Compute replicas help compute
failure; independent recoverable history addresses logical deletion.
These are illustrative durations, not measured provider performance.
[Return to CL-M1](#6-cumulative-case-recovery-time-is-a-path-not-a-vm).
