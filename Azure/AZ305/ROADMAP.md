# AZ-305: from requirements to defensible architecture

[Entry](README.md) · [Evidence](SOURCES.md)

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
    R01["Stage 0: restart from zero"]
    R02["Stage 1: identity, governance and monitoring"]
    R03["Stage 2: storage and integration"]
    R04["Stage 3: continuity and availability"]
    R05["Stage 4: compute, applications, migrations and networks"]
    R06["Blueprint-to-teaching map"]
    R07["Worked architecture and changed-condition retry"]
    R08["Revision and readiness"]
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
    click R01 "#stage-0-restart-from-zero"
    click R02 "#stage-1-identity-governance-and-monitoring"
    click R03 "#stage-2-storage-and-integration"
    click R04 "#stage-3-continuity-and-availability"
    click R05 "#stage-4-compute-applications-migrations-and-networks"
    click R06 "#blueprint-to-teaching-map"
    click R07 "#worked-architecture-and-changed-condition-retry"
    click R08 "#revision-and-readiness"
```

**Text route and direct section links:**

1. [Stage 0: restart from zero](#stage-0-restart-from-zero)
2. [Stage 1: identity, governance and monitoring](#stage-1-identity-governance-and-monitoring)
3. [Stage 2: storage and integration](#stage-2-storage-and-integration)
4. [Stage 3: continuity and availability](#stage-3-continuity-and-availability)
5. [Stage 4: compute, applications, migrations and networks](#stage-4-compute-applications-migrations-and-networks)
6. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
7. [Worked architecture and changed-condition retry](#worked-architecture-and-changed-condition-retry)
8. [Revision and readiness](#revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Stage 0: restart from zero

A **workload** is an application plus everything it needs to serve a purpose. A **requirement** states an outcome; a **constraint** removes choices. “Recover within an hour” is a requirement; “data must remain in this country” is a constraint. A **region** is a deployment geography; an **availability zone** is an isolated location within a supported region. Neither is a backup.

An **identity** names a person or program. Authentication verifies that identity; authorization decides its allowed actions. **Telemetry** is operational evidence: metrics summarize numbers, logs record events, traces follow requests. A **subscription** is a management/billing boundary, not the same thing as an identity tenant.

Returning reader: close these definitions and explain each contrast using the application you drew. If “who is this?” and “may this read orders?” blur together, redo the identity paragraph before Stage 1. Refresh implementation in [AZ104](../AZ104/README.md); the refresh does not award its required credential.

Use the official [AZ-305 course outline](https://learn.microsoft.com/en-us/training/courses/az-305t00) and the [live study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305) throughout. The guide's study-resource links are the canonical continuation into the Well-Architected Framework, Cloud Adoption Framework and service documentation. Course attendance is not mandatory certification credit.

## Stage 1: identity, governance and monitoring

Primary reading: [Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/) for workload-quality decisions and [Cloud Adoption Framework](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/) for organizational adoption/governance. Use both again in Stages 3–4; workload reliability and organizational governance are not interchangeable.

Start with an access table: human operator, deployment pipeline, running app; required resource; required action; expiry/review owner. Give the app a workload identity instead of putting a person's password into configuration. Store secrets, certificates and keys in an appropriate managed secret store, restrict access and plan rotation. Key storage does not itself solve who can retrieve the key.

Organize management groups and subscriptions around policy, delegated ownership and isolation requirements. Resource groups collect lifecycle-related resources; tags describe accountability but do not grant permission. Azure Policy evaluates resource compliance; role-based access control grants actions. Identity governance reviews access over time. For hybrid access, explicitly distinguish access to Azure management resources from authentication to an on-premises application.

For each business journey, record a success metric, diagnostic log, routing destination, retention purpose and responder. Sending every log everywhere increases noise and exposure; centralize only with an access and retention design. Exercise: design alert ownership for failed checkouts. **Answer:** measure business failures as well as infrastructure health; a running server can still reject every order.

## Stage 2: storage and integration

Relational storage represents related records with constraints and transactions. Semi-structured documents allow variable fields; unstructured files need object/file storage rather than forced database columns. Choose the required query, consistency, latency, protection and scale characteristics before naming a product.

For relational data compare managed database, managed instance and database on a virtual machine by compatibility and operational responsibility. Separate the database service tier from its compute configuration. Scale-up adds capacity to an instance; partitioning spreads data but complicates cross-partition work. Choose protection for accidental deletion and durability for component loss independently.

For documents and files, explain partition keys, access patterns, redundancy, retention and lifecycle. A cheaper access tier can conflict with retrieval latency or access frequency. Integration moves/transforms data; analysis answers questions about it. Specify batch versus streaming, a schema contract, duplicate handling, and a freshness objective before choosing an integration engine. [DP900](../DP900/README.md) rebuilds this vocabulary; [DP700](../DP700/README.md) deepens the pipeline decisions.

Deliverable: one comparison table with two rejected alternatives and a protection test for each store. “Use a database because it scales” is not a decision rationale.

## Stage 3: continuity and availability

**RPO**, recovery point objective, is the maximum acceptable lost history. **RTO**, recovery time objective, is the maximum acceptable restoration time. High availability keeps serving through expected component failures; disaster recovery restores service after larger disruption. Backups preserve recoverable history. Replication can rapidly replicate bad writes.

For compute, database and file/object data separately list: failure scope, redundancy, backup retention, restore target, consistency, dependencies and test owner. An application restored without its identity, DNS or secrets may still be unusable. A region pair or multi-zone setting is not an end-to-end recovery guarantee.

Paper drill: failure at 14:00, last usable backup 13:15, target restore 14:45. **Answer:** lost history can be 45 minutes and recovery takes 45 minutes; a 15-minute RPO is missed even if a one-hour RTO is met. Test restore and failback, not only backup success notifications.

## Stage 4: compute, applications, migrations and networks

A VM gives operating-system control but increases patching work. Containers package applications; orchestration manages replicas and placement but adds platform responsibilities. Serverless removes some capacity management, not application limits or identity design. Batch processing suits bounded jobs rather than an interactive request waiting for hours. Start with state, runtime, scaling unit and operational ownership.

Commands ask a receiver to perform work; events report that something happened. Durable messaging decouples producer and consumer, but consumers must handle redelivery. Design API authentication, versioning and throttling; caches speed repeat reads but introduce stale data. Keep configuration separate from secret material; deploy with health checks and rollback criteria. Use the existing [developer route](../AZ204/README.md) for implementation, not as a current AZ-204 booking plan.

Migration begins with dependency discovery and business criticality, not copying a VM. Apply CAF planning; assess servers, apps and data; choose rehost versus managed-platform changes; separately plan database and unstructured-data migration. Validate data, cutover, rollback and identity/network reachability.

For networks draw internet ingress, outbound dependencies, hybrid routes, private service access and DNS. Compare global versus regional routing and transport versus HTTP-aware balancing. Name resolution, connectivity, authorization and application health are separate checks. [AZ700](../AZ700/README.md) supplies the detailed network workshop.

## Blueprint-to-teaching map

Snapshot: **April 17, 2026**. Each row covers an official subskill group; the scoped concepts summarize its bullets rather than reproducing the entire syllabus. Use the live guide to mark individual objectives and record evidence, not merely reading completion.

| Official domain / subskill group | Teaching and required evidence |
|---|---|
| Identity/governance/monitoring, 25–30%: logging and monitoring | Stage 1: log choice, log routing and monitoring; journey telemetry table |
| Authentication and authorization | Stage 1: authentication, identity management, Azure and on-premises authorization, secrets/certificates/keys; actor-access table |
| Governance | Stage 1: management hierarchy, tags, resource compliance, identity governance; boundary diagram |
| Storage, 20–25%: relational | Stage 2: store, service/compute tiers, scaling, protection; relational alternatives record |
| Semi/unstructured storage | Stage 2: both data shapes, performance/features/cost trade-off, protection/durability; access-pattern table |
| Data integration | Stage 2: integration and analysis choices; freshness and duplicate contract |
| Continuity, 15–20%: backup/disaster recovery | Stage 3: Azure/hybrid objectives; compute, database, unstructured recovery; restore runbook |
| High availability | Stage 3: compute, relational, semi/unstructured redundancy; failure matrix |
| Infrastructure, 30–35%: compute | Stage 4: workload components, VM, container, serverless and batch selection; runtime decision |
| Application architecture | Stage 4: messaging, events, APIs, caching, configuration, automated deployment; sequence diagram |
| Migrations | Stage 4: CAF, assessment, IaaS/PaaS, database and unstructured moves; cutover/rollback sheet |
| Networks | Stage 4: internet, hybrid, performance, security, balancing/routing; annotated path |

### Individual-objective traceability

The full official outline contains **49 measured-objective bullets** in 12 subskill groups, excluding audience bullets, summaries and change history. Number groups in the table above in order, and bullets within each group in source order. Every ordinal in an inclusive range below maps to the linked teaching section and its artifact; the original official wording remains in [A3](SOURCES.md). This indexes objectives without copying the complete syllabus. It does not claim that a short design explanation substitutes for implementation experience.

| Official group / bullet identifiers | Teaching / evidence | Primary continuation |
|---|---|---|
| G01.01–G01.03 | [Stage 1](#stage-1-identity-governance-and-monitoring): telemetry table | A3, A4, A6 |
| G02.01–G02.05 | [Stage 1](#stage-1-identity-governance-and-monitoring): actor-access table | A3, A4, A7 |
| G03.01–G03.03 | [Stage 1](#stage-1-identity-governance-and-monitoring): governance boundary | A3, A4, A7 |
| G04.01–G04.04 | [Stage 2](#stage-2-storage-and-integration): relational comparison | A3, A4 |
| G05.01–G05.04 | [Stage 2](#stage-2-storage-and-integration): document/file comparison | A3, A4 |
| G06.01–G06.02 | [Stage 2](#stage-2-storage-and-integration): integration/freshness contract | A3, A4 |
| G07.01–G07.04 | [Stage 3](#stage-3-continuity-and-availability): restore runbook | A3, A4, A6 |
| G08.01–G08.03 | [Stage 3](#stage-3-continuity-and-availability): availability matrix | A3, A4, A6 |
| G09.01–G09.05 | [Stage 4](#stage-4-compute-applications-migrations-and-networks): runtime decision | A3, A4 |
| G10.01–G10.06 | [Stage 4](#stage-4-compute-applications-migrations-and-networks): application sequence | A3, A4 |
| G11.01–G11.05 | [Stage 4](#stage-4-compute-applications-migrations-and-networks): migration cutover | A3, A4, A7 |
| G12.01–G12.05 | [Stage 4](#stage-4-compute-applications-migrations-and-networks): network path | A3, A4 |

## Worked architecture and changed-condition retry

A fictional appointment service tolerates 15 minutes of lost bookings and one hour of downtime. It serves one geography; uploads are documents, not database rows.

1. Put transactional bookings in a managed relational store for atomic conflict prevention; put documents in object storage and store references in the database.
2. Use managed application hosting unless a documented runtime constraint requires OS control. Use distinct deployment and runtime identities.
3. Design zonal availability where supported, then separately verify backup frequency, restoration duration and dependency recovery against RPO/RTO. Do not infer the numbers from a product name.
4. Route the public application through the required entry control, keep data access restricted, document DNS and collect journey-level telemetry.
5. Record an architecture decision: managed hosting reduces OS operations; a VM is rejected absent an OS dependency. The trade-off includes platform limitations and portability.

**Retry:** now the only supported application binary requires a custom kernel component, and records must remain in one country. Choose a VM-compatible design and an in-country recovery target only after checking actual service/region capabilities. The original managed runtime may fail the technical constraint; an arbitrary second region may fail residency. The recovery objectives remain unchanged, so evidence may show the requirements cannot all be met yet. Escalate that conflict rather than silently relaxing them.

**Exercise:** would synchronous replication replace backup? **Explained answer:** no; it improves some availability/recovery behavior but can copy accidental deletion. Retained, independently recoverable versions and tested restores address different failure modes.

## Revision and readiness

After each stage: close the page, redraw one diagram, explain one rejected alternative, and solve its exercise. Next session, then roughly a week and a month later, retrieve RPO/RTO, identity versus permission and availability versus backup without notes. Wrong answers send you to the local stage, not an unexplained new course.

Capstone portfolio: requirement sheet, access table, data decisions, end-to-end path, failure matrix, migration plan, telemetry ownership and a changed-condition decision. Track each live-guide bullet as explain/simulate/implemented/troubleshoot; paper work cannot fill the last two. Use current official practice assessments only after explaining mistakes; the credential page warns legacy Learn assessments are no longer updated. No score here guarantees a pass.

Safe route: paper and an existing editor only. Cloud validation later requires separate authorization, identity, quota, regional and cost checks; budgets are alerts, not hard spending caps. Do not start a subscription or trial to complete this roadmap.
