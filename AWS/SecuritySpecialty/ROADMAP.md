# AWS Certified Security - Specialty — learning roadmap

[Entry and fees](README.md) · [Source register](SOURCES.md) · [Provider map](../README.md)

**Blueprint inspected 2026-12-12:** [SCS-C03](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html). Active credential / published exam route.
Weights below refer to the inspected standard content blueprint, not a guarantee of
the number of questions on any form or beta. AWS domain weights describe scored
content, not a raw passing percentage. Provider material can change.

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
    R01["Start here: ten-minute local refresher"]
    R02["Prerequisites rebuilt for this role"]
    R03["Prerequisite recovery — supplied mechanism, not assumed memory"]
    R04["How to study a stage without mistaking reading for learning"]
    R05["Blueprint-to-learning map"]
    R06["Stage 1 — Detection"]
    R07["Stage 2 — Incident Response"]
    R08["Stage 3 — Infrastructure Security"]
    R09["Stage 4 — Identity and Access Management"]
    R10["Stage 5 — Data Protection"]
    R11["Stage 6 — Security Foundations and Governance"]
    R12["Worked case — decisions in sequence"]
    R13["Supplied mechanism fixture — cumulative case and explained results"]
    R14["Practice questions with explained answers"]
    R15["Revision, retention and readiness"]
    R16["Optional no-spend practice and stop conditions"]
    R17["Cross-roadmap handoff"]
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
    R14 --> R15
    R15 --> R16
    R16 --> R17
    R17 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#start-here-ten-minute-local-refresher"
    click R02 "#prerequisites-rebuilt-for-this-role"
    click R03 "#prerequisite-recovery--supplied-mechanism-not-assumed-memory"
    click R04 "#how-to-study-a-stage-without-mistaking-reading-for-learning"
    click R05 "#blueprint-to-learning-map"
    click R06 "#stage-1--detection"
    click R07 "#stage-2--incident-response"
    click R08 "#stage-3--infrastructure-security"
    click R09 "#stage-4--identity-and-access-management"
    click R10 "#stage-5--data-protection"
    click R11 "#stage-6--security-foundations-and-governance"
    click R12 "#worked-case--decisions-in-sequence"
    click R13 "#supplied-mechanism-fixture--cumulative-case-and-explained-results"
    click R14 "#practice-questions-with-explained-answers"
    click R15 "#revision-retention-and-readiness"
    click R16 "#optional-no-spend-practice-and-stop-conditions"
    click R17 "#cross-roadmap-handoff"
```

**Text route and direct section links:**

1. [Start here: ten-minute local refresher](#start-here-ten-minute-local-refresher)
2. [Prerequisites rebuilt for this role](#prerequisites-rebuilt-for-this-role)
3. [Prerequisite recovery — supplied mechanism, not assumed memory](#prerequisite-recovery--supplied-mechanism-not-assumed-memory)
4. [How to study a stage without mistaking reading for learning](#how-to-study-a-stage-without-mistaking-reading-for-learning)
5. [Blueprint-to-learning map](#blueprint-to-learning-map)
6. [Stage 1 — Detection](#stage-1--detection)
7. [Stage 2 — Incident Response](#stage-2--incident-response)
8. [Stage 3 — Infrastructure Security](#stage-3--infrastructure-security)
9. [Stage 4 — Identity and Access Management](#stage-4--identity-and-access-management)
10. [Stage 5 — Data Protection](#stage-5--data-protection)
11. [Stage 6 — Security Foundations and Governance](#stage-6--security-foundations-and-governance)
12. [Worked case — decisions in sequence](#worked-case--decisions-in-sequence)
13. [Supplied mechanism fixture — cumulative case and explained results](#supplied-mechanism-fixture--cumulative-case-and-explained-results)
14. [Practice questions with explained answers](#practice-questions-with-explained-answers)
15. [Revision, retention and readiness](#revision-retention-and-readiness)
16. [Optional no-spend practice and stop conditions](#optional-no-spend-practice-and-stop-conditions)
17. [Cross-roadmap handoff](#cross-roadmap-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Start here: ten-minute local refresher

Use paper or an existing plain-text editor. **Do not create a cloud account or resource.**
Write four headings: user, application, data and operator. Draw arrows for requests,
responses and stored records. Label each arrow with who is allowed to use it.

- A **client** asks for work; a **server** performs it. An **API** is an agreed request/response interface.
  HTTP is a common web protocol; a 2xx status usually signals protocol-level success, not proof of a correct business result.
- **Compute** executes code. **Storage** retains bytes. A **database** adds a data model and query/update behavior.
  A container packages code and dependencies; orchestration schedules and manages containers.
- A **network** carries packets between addresses. DNS translates a name to records used to find a destination.
  Routing selects a path, a firewall filters traffic, and TLS encrypts a connection. None alone grants application/data permission.
- **Authentication** establishes identity; **authorization** determines allowed actions. A workload identity belongs to software.
  Least privilege grants only necessary actions on necessary resources. Secrets must never appear in practice notes.
- **Availability** means usable service; **durability** means retained data. Replication copies changes, including some mistakes;
  backups preserve recovery points. **RTO** is acceptable recovery time; **RPO** is acceptable data loss expressed as time.
- **Latency** is time per operation; **throughput** is work per unit time. Scaling a non-bottleneck can increase cost without helping.
  An **SLO** is a measurable service target; an **SLI** is the measurement used to evaluate it.
- **Training** learns model behavior from examples; **inference** applies it. Generative fluency is not factual accuracy.
  **RAG** retrieves relevant evidence before generation; it still needs authorization, freshness and evaluation.

When they appear below: **IAM** means identity and access management; a **VPC** is
a logically isolated cloud network; **MFA** uses multiple authentication factors;
**NAT** translates network addresses; a **WAF** filters web-application traffic.
**IaC** is versioned infrastructure-as-code, **CI/CD** automates integration and
delivery/deployment, and **ETL** extracts/transforms/loads data. **SQL** is a language
for querying structured data. **CPU/GPU/TPU** are processor/accelerator types; the
right type depends on supported work, not the biggest acronym.

**State** is information retained between operations. **Idempotency** means repeating
an operation does not repeat its final business effect. A **canary** exposes a small
population to a new version first. A **baseline** is the simple measured comparison.
**PII** identifies a person; **lineage** records where data/artifacts came from.
An **SCP** is an AWS organization policy limiting maximum available permissions,
not a grant; **RDS** is managed relational database service; **GKE** manages Kubernetes
clusters. Service product names elsewhere are choices to investigate, not prerequisites
you must already know.

**Refresher check:** can a replicated, encrypted database still lose correct business data?
Yes: replication can copy deletion/corruption, encryption does not establish correctness,
and inaccessible keys can prevent recovery. A tested recovery point and application validation are separate requirements.

## Prerequisites rebuilt for this role

A threat is a possible harmful event; a vulnerability is a weakness; risk combines likelihood and impact. Authentication verifies identity, authorization grants actions, encryption protects confidentiality, and an audit log records evidence. Defensive tabletop exercises below do not require scanning or accessing any real system.

Recommended background: The current guide targets substantial security experience, including securing AWS workloads; treat the role description as recommended preparation, not a prerequisite exam. If this paragraph is new, spend several
sessions drawing concrete examples before stage 1; reading the sentence once does not
establish understanding.

## Prerequisite recovery — supplied mechanism, not assumed memory

Role trust answers 'who may assume this identity'; role permission answers
'what may the assumed identity do'. Cross-account assumption also needs the
caller's permission. A permissions boundary/SCP limits applicable identity grants;
it does not create one. A key policy can block decryption independently of an S3
read grant. **Recovery check:** an explicit deny is not canceled by adding another
allow. The following fixture assumes cross-account resource policies naming the
role ARN, not exceptional direct grants to a session principal.

## How to study a stage without mistaking reading for learning

For each numbered stage below: read its explanation, draw the request/data/control path,
then open the linked official blueprint section and expand its detailed considerations.
Keep an original checklist of those bullets in your own words. Mark each **unseen → explained
→ attempted → corrected → recalled**; a completed video does not advance every skill automatically.
Use the stage's evidence exercise to connect the related subskills, complete the supplied cumulative mechanism fixture below, and only then add a small
counterexample for any official bullet the exercise did not yet test. This is a task-level
roadmap, not a claim that one short exercise exhausts every detailed blueprint bullet.

For every service in your diagram, record: input/output, state owner, identity, network
boundary, failure behavior, signal of success, cost driver and an alternative rejected
for a specific reason. If you cannot explain a term, return to the local refresher rather
than following an unexplained chain of external courses. Public documentation is the
free-first learning source; linked provider courses/labs can include paid components.

## Blueprint-to-learning map

The task IDs below map to the official guide, not to invented domains. Titles are compact
author summaries of the task groups. Detailed considerations/knowledge bullets remain
in the linked primary blueprint; use the checklist method above to identify gaps.

| Stage | Official domain | Weight | Task groups | Evidence |
|---|---|---:|---|---|
| 1 | Detection | 16% | 1.1, 1.2, 1.3 | Stage 1 decision, exercise and correction |
| 2 | Incident Response | 14% | 2.1, 2.2 | Stage 2 decision, exercise and correction |
| 3 | Infrastructure Security | 18% | 3.1, 3.2, 3.3 | Stage 3 decision, exercise and correction |
| 4 | Identity and Access Management | 20% | 4.1, 4.2 | Stage 4 decision, exercise and correction |
| 5 | Data Protection | 18% | 5.1, 5.2, 5.3 | Stage 5 decision, exercise and correction |
| 6 | Security Foundations and Governance | 14% | 6.1, 6.2, 6.3 | Stage 6 decision, exercise and correction |

## Stage 1 — Detection

**Official scope:** 16%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03-domain1.html).

**Task coverage:** 1.1 Monitoring and alerts; 1.2 Logging architecture; 1.3 Detection troubleshooting.

### Learn the causal model

Separate evidence collection from alert interpretation. CloudTrail records API activity; CloudWatch provides workload signals; GuardDuty produces threat findings; Security Hub can aggregate posture/findings. Plan organization-wide coverage, immutable or protected retention and cross-account access. If an alert disappears, inspect event selectors, delivery permissions, Region coverage and timestamps before assuming the threat ended.

### Produce evidence, then check it

**Try before reading the answer:** The security dashboard is empty immediately after a logging policy change. What is the safe conclusion?

**Explained answer:** Only that no findings are visible. Validate collection and delivery with a benign synthetic event; missing telemetry is not proof of safety.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [CloudWatch monitoring capabilities](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 2 — Incident Response

**Official scope:** 14%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03-domain2.html).

**Task coverage:** 2.1 Response plans and tests; 2.2 Security event handling.

### Learn the causal model

Prepare roles, contacts, evidence retention and runbooks before an incident. Triage scope, contain proportionately, preserve evidence, eradicate cause and validate recovery. Isolation can destroy volatile evidence or interrupt essential services; choose actions under an approved plan. Tabletop exercises reveal missing permissions and ownership without attacking systems.

### Produce evidence, then check it

**Try before reading the answer:** A compromised instance is terminated before evidence capture. What tradeoff was missed?

**Explained answer:** Termination may remove volatile evidence and impede root-cause analysis. Containment must balance ongoing harm with evidence preservation and recovery needs.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [IAM identity and permission boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html); [CloudWatch monitoring capabilities](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 3 — Infrastructure Security

**Official scope:** 18%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03-domain3.html).

**Task coverage:** 3.1 Edge defenses; 3.2 Compute protection; 3.3 Network controls.

### Learn the causal model

Layer controls: edge filtering, WAF rules, private network boundaries, workload hardening, patching and image provenance. Security groups are stateful; network ACLs operate at subnet boundaries and require direction-aware rules. Private endpoints reduce public paths but still need authorization. Container/serverless workloads shift infrastructure duties without removing dependency and application risks.

### Produce evidence, then check it

**Try before reading the answer:** A workload has no public IP. Does that prove it cannot exfiltrate data?

**Explained answer:** No. NAT, private connectivity or allowed service paths may provide egress. Evaluate effective routes, destinations and application permissions.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [VPC components and traffic paths](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 4 — Identity and Access Management

**Official scope:** 20%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03-domain4.html).

**Task coverage:** 4.1 Authentication design; 4.2 Authorization design.

### Learn the causal model

Federate human identities and use temporary workload roles. Distinguish identity policy, resource policy, permission boundary, SCP and session policy; effective access depends on applicable policy evaluation and explicit denies. Role trust controls who can assume it; permissions control what an assumed role can do. Break-glass access needs restricted use, monitoring and periodic testing.

### Produce evidence, then check it

**Try before reading the answer:** A role permits reading a bucket, but its trust policy admits the wrong account. Which boundary is broken?

**Explained answer:** The assumption boundary. Correct resource permissions do not compensate for allowing an unintended principal to obtain the role.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [IAM identity and permission boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html); [Organizations governance and account management](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 5 — Data Protection

**Official scope:** 18%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03-domain5.html).

**Task coverage:** 5.1 Transit protection; 5.2 At-rest protection; 5.3 Secrets and key material.

### Learn the causal model

TLS protects transport; KMS-managed encryption protects stored data under key authorization. Envelope encryption separates data keys from the protecting key. Rotation, revocation and deletion have different consequences; deleting a key can make retained backups unreadable. Store secrets in an appropriate secret manager and rotate consumers deliberately. Classification and discovery guide controls; masking complements but does not replace access restrictions.

### Produce evidence, then check it

**Try before reading the answer:** Can a backup encrypted under a deleted key meet a restore obligation?

**Explained answer:** Not if it can no longer be decrypted. Key lifecycle, backup lifecycle and recovery testing must be designed together.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [S3 object/storage management](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html); [IAM identity and permission boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Stage 6 — Security Foundations and Governance

**Official scope:** 14%; [primary domain/task detail](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03-domain6.html).

**Task coverage:** 6.1 Account governance; 6.2 Secure deployment; 6.3 Compliance evaluation.

### Learn the causal model

Central account controls establish guardrails and delegated security administration. Infrastructure-as-code and policy checks reduce inconsistent deployment; drift detection finds later changes. Evaluate configuration with services such as Config and audit evidence against the actual control requirement. Compliance reports, vulnerability findings and risk acceptance are different artifacts; document exceptions with owners and expiry.

### Produce evidence, then check it

**Try before reading the answer:** Does a compliant template guarantee that every running workload is compliant six months later?

**Explained answer:** No. Runtime changes, identities, data handling and service evolution can invalidate assumptions. Continuous evaluation and accountable exception handling are needed.

**Extend the drill:** add one failure or misuse case from the linked official
considerations. Identify the failed assumption, a signal that would reveal it, and
the smallest corrective change. For each task ID above, annotate which part of
your diagram or decision demonstrates it. If an ID has no evidence, it remains a
study gap; do not mark the entire domain complete from the example alone.

**Primary follow-up:** use the [AWS architecture framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) to
review this decision's security, reliability, operations, performance and cost
consequences. Read the relevant service documentation linked from the blueprint
for implementation details rather than assuming a product name explains behavior.

**Focused public reading:** [Organizations governance and account management](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html). Read the overview and its capability/
responsibility boundaries, not only the quickstart commands. Add to your evidence
one thing the service does, one thing it does not guarantee, and the requirement
that would make you choose an alternative. These are learning links, not permission
to activate the services or run their resource-creation examples.

## Worked case — decisions in sequence

**Requirement:** A research company stores confidential training documents in several AWS accounts. A synthetic alert reports unusual access by one workload role.

**Annotated reasoning:** First validate the alert with account, principal, object and time evidence. Preserve relevant audit records, isolate the affected principal/workload under an approved incident plan, and determine whether credentials, policies or an application path were abused. Central logging must be protected from the compromised account. Restore service only after fixing the access path and checking data integrity.

### Concrete path and small worked test

The following is a conceptual data/control-flow sketch, not a deployable service
configuration. Each arrow requires a separately justified identity, interface and
failure behavior.

```text
Workload principal -> role trust + permissions -> protected data
Account activity -----------------------------> independent central evidence
```

**Original miniature exercise with solution and retry:** A role's trust admits account A; its permission policy permits reading bucket B. A principal in account C cannot assume that role merely because the role can read B. Retry after trust is broadened to C: data permissions did not change, but the population able to obtain them did. Verify both the assumption path and effective data permissions; audit each separately.

1. Write the user-visible success condition and the data that must remain correct.
2. Draw identity and data flows separately: the ability to reach a service is not permission to use its data.
3. Mark failure scope and operational owner. List the signal proving useful service, not just machine health.
4. Record the principal cost drivers and what remains unknown before any real deployment.
5. Trace the decision back to the stage task IDs. A convincing narrative without scope coverage is incomplete.

### Changed-condition retry — stop and redesign

**New condition:** The alert concerns the central logging role itself, and deleting it would stop evidence collection.

Before reading on, identify which original assumption is now false, what stays valid,
and which stage's decision must change. Do not simply add more services.

**Explained revision:** Do not apply a blanket delete automation. Use a tested break-glass and containment path that preserves independent logs and known-good administration. Record the evidence gap and tradeoff; incident response needs authorization and continuity, not only aggressive isolation.

This retry changes a requirement, not merely a service name. Compare both designs and
write the reason the original was reasonable before the change but inadequate afterward.

## Supplied mechanism fixture — cumulative case and explained results

**Evidence boundary:** fictional inputs and expected/derived results, not observed cloud output. Complete this supplied case before inventing your own variation.

### Supplied principal–action–resource decision fixture

Accounts: caller 222, role 111, data/key 333. `AnalystA` is the only trusted caller
for role `PayReader`; A's identity permits `sts:AssumeRole`. AnalystB is not trusted.
PayReader's identity policy permits `s3:GetObject` on `payments/*` and `kms:Decrypt`
on K1. Its permissions boundary permits those reads/decrypts, but not writes.
The bucket policy grants that role the matching cross-account reads; K1's key
policy grants that role decrypt. Applicable SCPs permit these read paths but
explicitly deny `s3:DeleteObject`. No policy grants access to `secrets/*` or K2.

| Principal / action / resource | Grant and limit trace | Expected decision |
|---|---|---|
| AnalystA / AssumeRole / PayReader | Caller identity allow + role trust match | Allow assumption; resulting session still has only bounded role permissions. |
| AnalystB / AssumeRole / PayReader | Trust mismatch even if B has an identity allow | Deny assumption. |
| PayReader / GetObject / payments/p1 encrypted under K1 | Identity + bucket grants; boundary/SCP permit; K1 decrypt granted | Allow this fixture's read/decrypt. |
| PayReader / GetObject / secrets/s1 | No matching read grant | Deny; 'same bucket' is not permission. |
| PayReader / DeleteObject / payments/p1 | Explicit SCP deny and no boundary write permission | Deny; adding a bucket allow cannot remove the SCP deny. |
| PayReader / GetObject / payments/p2 under K2 | Object read path allowed; no K2 decrypt authorization | Cannot retrieve plaintext; repair the justified key path, not public bucket access. |

This is a scoped policy reasoning model, not an exhaustive IAM evaluation engine.
Trust is checked when assuming the role; it is not re-used as an S3 permission.
Service/resource/session-policy details must be checked for a real deployment.

**Mixed stages:** record the denied event in protected logs (1), triage without
deleting evidence (2), distinguish network reachability from IAM (3), evaluate
identity paths (4), verify keys (5), and audit the role/exception owner (6).
**Retry:** give AnalystB an administrator policy in caller account 222 but leave
PayReader trust unchanged. B still cannot use that role solely on this fixture's
facts. Do not 'fix' a legitimate deny by widening trust to an entire organization.
No IAM role, bucket or key was created or tested.

## Practice questions with explained answers

The stage drills above are original practice questions, not real exam items. Add these
integrated checks after attempting every stage:

1. **Requirement check:** What is the first missing fact you would request before implementing the worked case?
   **Answer:** choose a concrete unresolved constraint—load shape, sensitivity, failure scope,
   response deadline or recovery target—and explain which design choice depends on it.
   'Use best practices' is not an answer because it does not resolve a decision.
2. **Failure check:** Can a technically successful deployment still fail this case?
   **Answer:** yes: it can violate data correctness, permissions, freshness, latency or recovery.
   Name the case-specific business invariant and a test that would reveal the failure.
3. **Counterexample check:** Is the most managed, largest or newest service always the right answer?
   **Answer:** no. Compare the actual execution, control, residency, availability and cost
   constraints. Reject an alternative for one explicit violated requirement, not familiarity.
4. **Credential check:** Does completing a free provider course or passing these questions issue this certification?
   **Answer:** no. The professional credential requires the provider's assessment and its
   current conditions. These exercises do not establish exam readiness, entitlement or learner mastery.

## Revision, retention and readiness

Use a flexible first pass rather than a promised exam date. At 4–6 focused hours a week,
the planning range below is only a starting estimate; a beginner or returning reader
may need substantially longer. Recommended professional experience is not replaced
by finishing these paper exercises.

1. **End of each session:** close the page and redraw one decision. Explain why the rejected choice fails.
2. **Next day:** answer the stage question from memory, then check the explanation. Record the error and its cause.
3. **After one week:** retry with a changed constraint: different failure scope, data sensitivity, traffic shape or response deadline.
4. **After one month / returning after a break:** redo the local refresher and capstone before continuing to another credential.
   Keep only concepts you can reconstruct; reopen source sections for the rest.
5. **Before considering an exam:** inspect the live credential page and exact current guide again.
   Review status, language, blueprint changes, fees, renewal and waiver/voucher terms.

Maintain a small evidence ledger: task ID, original explanation, diagram/example,
mistake, correction, delayed retry, source date and remaining uncertainty. A useful readiness
gate is being able to explain every task row, solve an unfamiliar scenario under time
pressure, identify unsafe/unsuitable alternatives, and revisit weak areas after a delay.
Use official sample questions to learn format; never use exam dumps. These are proposed
self-checks, **not an official passing threshold or proof of mastery**.

## Optional no-spend practice and stop conditions

### SCS-C03 award check — distinguish detection, authority and containment

The [SCS-C03 guide](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html),
re-read 2026-12-13, reports a **750 minimum scaled score**, not 75% correct.
Keep all six current domains, including detection and incident response as
separate decisions.

Trace an alert to supporting evidence, an authorized containment action,
infrastructure boundaries, IAM permission, data/key protection and governance.
Change a reachable encrypted object to an explicit-deny access failure:
widening the route or granting an unrelated role does not explain the denial.
Record the exact denied action/resource and the smallest justified correction.
Only use fictional defensive observations here; no live permissions or response
actions have been tested, and no readiness or award is inferred.

The paper exercises are sufficient for this document's first pass: invent five records,
three users and two failure events. Trace the expected result manually. If an appropriate
editor/interpreter is already installed, you may inspect your own fictional text/CSV
locally; no install, model download, API call, cloud login, scanning, account creation,
paid subscription, trial activation, booking or deployment is required or authorized.

Do not treat free training, a free trial, credits, a course completion certificate or a
digital skill badge as a free professional certification. Live labs have billing and
cleanup risks, and a budget alert is not a hard spend cap. If hands-on cloud practice is
later explicitly authorized, first define account/project, identity, allowed services,
quota/budget controls, exact resources, teardown verification and data restrictions.
No live lab was executed for these guides.


**Planning range:** 12–20 weeks at 4–6 hours/week, adjusted to actual evidence and
recommended experience—not a guarantee.

## Cross-roadmap handoff

Before opening the next route, recreate the identity boundary, data path, failure
model and cost argument from this case without looking. Bring the evidence ledger,
not an assumed memory of the previous course. Continue to
[AWS Certified Solutions Architect - Professional](../SolutionsArchitectProfessional/README.md)
for the related next layer. It is an optional skills handoff, not a mandatory
certification dependency. Reopen this local refresher whenever terms fade.
