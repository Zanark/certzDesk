# Cloud Cybersecurity — evidence, containment and recovery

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
    R01["0. Local prerequisite / returning-reader capsule"]
    R02["1. Complete public five-course/module map"]
    R03["2. Supplied defensive tabletop"]
    R04["3. Changed-condition retries"]
    R05["4. Cumulative exercise and explained answers"]
    R06["5. Revision and readiness"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-local-prerequisite--returning-reader-capsule"
    click R02 "#1-complete-public-five-coursemodule-map"
    click R03 "#2-supplied-defensive-tabletop"
    click R04 "#3-changed-condition-retries"
    click R05 "#4-cumulative-exercise-and-explained-answers"
    click R06 "#5-revision-and-readiness"
```

**Text route and direct section links:**

1. [0. Local prerequisite / returning-reader capsule](#0-local-prerequisite--returning-reader-capsule)
2. [1. Complete public five-course/module map](#1-complete-public-five-coursemodule-map)
3. [2. Supplied defensive tabletop](#2-supplied-defensive-tabletop)
4. [3. Changed-condition retries](#3-changed-condition-retries)
5. [4. Cumulative exercise and explained answers](#4-cumulative-exercise-and-explained-answers)
6. [5. Revision and readiness](#5-revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Local prerequisite / returning-reader capsule

**Confidentiality** restricts disclosure; **integrity** prevents unauthorized changes; **availability** keeps a service usable. **Threat** is a potential cause of harm; **vulnerability** is a weakness; **risk** combines potential consequences and likelihood.

**Authentication** establishes identity; **authorization** permits actions; **auditing** records them. **IAM** manages identities/permissions. A **service account** is a workload identity, not a reason to grant broad owner access. **Least privilege** grants only required actions.

**Encryption** protects data using keys but does not prevent an authorized identity from reading it. Data can be at rest, in transit or in use. **CSPM** (cloud security posture management) finds misconfigurations; a finding is not automatically an exploit or proof of compliance. **SecOps** is security operations. An **indicator of compromise** is evidence suggesting suspicious activity, not certainty by itself.

An **organization policy constraint** restricts resource configuration, distinct from IAM's action permissions. **Inheritance** carries applicable controls through the organization/folder/project hierarchy; evaluate the effective constraint and its override rules, not just a local setting. **Sovereignty** concerns jurisdiction, legal/operational control and access as well as data location. Google's **Risk Protection Program** is a risk-management/protection programme discussed by this course; learning about it does not establish enrollment, insurance coverage, eligibility or compliance.

**Incident response** coordinates investigation/containment/recovery. **Evidence preservation** keeps trustworthy records of what happened. **RTO** is a service recovery-time objective; **RPO** is maximum tolerable data loss measured in time. A backup is not recovery proof.

Warm-up: does a successful login prove the account was authorized to export data? **No:** authentication, authorization and business approval are different controls.

## 1. Complete public five-course/module map

S2–S7 publicly expose activity cards and module boundaries. Module descriptions here are **author summaries** of visible topic clusters, not copied official module titles or assessment answers.

| Course | Public module outcome clusters | Local evidence |
|---|---|---|
| 1 Introduction to Security Principles in Cloud Computing (1300) | M1 cloud architecture/deployment/virtualization/containers; M2 defense in depth, shared responsibility/fate, IaaS/PaaS/SaaS; M3 DevSecOps, CI/CD/software supply chain and infrastructure as code; M4 analyst roles, stakeholder communication, AI/automation/tools | Responsibility matrix and asset/identity flow |
| 2 Strategies for Cloud Security Risk Management (1301) | M1 domains/controls/compliance and security management; M2 risk frameworks, privacy and standards; M3 control mapping/compliance lifecycle/audit evidence, control inheritance/resource hierarchy and policy as code; M4 vulnerability/posture tools and findings remediation, Risk Protection Program/shared fate, digital sovereignty/sovereign clouds, Organization Policy Service constraints/inheritance/violations | Risk register, effective inherited-control/evidence mapping, sovereignty questions, risk-protection eligibility boundary and limits |
| 3 Cloud Security Risks: Identify and Protect Against Threats (1302) | M1 identity/AAA/credentials/service accounts/firewalls/trust boundaries; M2 asset/threat/vulnerability/posture management; M3 cloud-native/ephemeral/immutable design and policy automation; M4 data states/encryption/keys/classification/governance | Minimum permissions, boundary cases and data/key ownership |
| 4 Detect, Respond, and Recover from Cloud Cybersecurity Attacks (1303) | M1 SecOps/response plans/detection/exercises; M2 attack progression, false positives/monitoring/queries/indicators; M3 evidence/incident coordination/log analysis/documentation; M4 recovery/BCDR/backup/communications | Defensive timeline, containment approval and tested recovery criteria |
| 5 Put It All Together: Prepare for a Cloud Security Analyst Job (1305) | M1 portfolio/resume/hiring/interviews and truthful skill evidence; M2 incident capstone/final report | Cumulative scoped report, not a claim of real incident response |

This accounts for **18 teaching modules**. Intro/tips/closing activities are not additional credential domains. Standards such as NIST CSF, HIPAA and SOC are taught in context; knowing their names or passing this course does not establish legal compliance.

## 2. Supplied defensive tabletop

```text
Fictional Bluebird Library; all times UTC.
Assets: public event app; private registration store; immutable audit-log archive.
Policy P1: web-reader reads public events only; cannot export registrations.
P2: incident lead Isha authorizes containment changes.
P3: preserve relevant logs before destructive changes; no public claim beyond evidence.
Objectives: RTO60min, RPO15min.
09:00 successful web-reader login.
09:02 exportRegistrations by web-reader -> DENIED.
09:03 public event page read -> ALLOWED.
09:04 alert: "possible registration export".
09:05 unknown source requests broad admin role -> NOT APPROVED.
09:10 latest verified registration backup timestamp.
09:20 hypothetical service outage begins.
```

### Worked stages and intermediate artifacts

1. **Responsibility matrix:** provider secures underlying managed infrastructure; library owns correct role assignment and app behavior. P1 is a customer permission requirement, not something shared responsibility makes optional.
2. **Risk register:** unauthorized registration disclosure has high consequence; least-privilege denial and log preservation are controls. Likelihood is **not quantified** from this tiny fixture; do not invent a numeric risk score or compliance certification.
3. **Permission test:** public read allowed; registration export denied; owner grant not approved. Using the same identity in three records does not make all requested operations authorized.
4. **Triage:** the 09:02 export attempt is suspicious, but its result is DENIED. The alert warrants investigation; it is **not proof that registrations left the system**. Check additional authorized evidence before claiming breach/no breach.
5. **Evidence ledger:** record timestamps, identity, requested action and result; preserve originals and context. A hash can detect later change to a captured file but alone does not prove the file was authentic or complete at capture.
6. **Containment proposal:** ask Isha whether to disable/scope the identity while preserving relevant logs. Do not delete the archive or grant broad admin to an unknown requester. This paper exercise performs no real action.
7. **Recovery test plan:** if restored at10:00 after09:20 outage, recovery time40min meets RTO60. A09:10 backup loses at most10min only if all accepted data through09:10 is actually restored and the last pre-outage state is09:20; verify rather than infer from a filename.
8. **Report:** “Denied export attempt observed; extent of access under investigation; no successful export in supplied records; containment pending lead approval; recovery objectives require verification.” This is more accurate than “100% secure.”

**Course1301 modules3/4 paper check:** an additional fictional organization has an effective enforced constraint forbidding public database endpoints, with child overrides disallowed in this scenario. A project administrator's IAM permission and local wish to allow an endpoint do **not** override that constraint; inspect effective inherited policy and report the proposed configuration violation. Choosing an in-country region alone does not establish sovereignty: authorized reviewers must also consider access/control and applicable legal obligations. A Risk Protection course completion badge proves neither programme enrollment nor coverage of an incident. These checks do not change P1–P3 or authorize any real policy/insurance action.

## 3. Changed-condition retries

**Retry A — explicit additional evidence:** at09:06 a different identity `batch-reader` records a successful export; policy says it has no export approval. Original P1/P2/P3 unchanged.

Expected: investigate a **successful unauthorized operation** for batch-reader; scope affected records from export evidence, not the earlier denied web-reader attempt. Preserve both timelines; update lead/communications and propose containment. Do not claim every user/email leaked without object/count evidence.

**Retry B — recovery evidence changes:** restore completes10:30, latest recovered data08:50. Outage remains09:20.

Expected: recovery70min **fails** RTO60; data gap30min **fails** RPO15. A green backup-job status cannot override these measurements.

**Retry C — signed lead instruction permits identity revocation but not log deletion:** revoke only within the approved scope in a real authorized environment; keep archive. No rule authorizes destruction simply because one containment action was approved.

## 4. Cumulative exercise and explained answers

1. Can an overall99% denied-attempt rate dismiss batch-reader's successful unauthorized export? **No:** investigate that specific event and exposed subset. Aggregate success cannot justify a subgroup/identity decision.
2. Does encryption prove the export harmless? **No:** an identity with decrypt/read permission can export plaintext; inspect actual access and key boundaries.
3. Is the public statement “confirmed all registrations stolen” justified? **No:** successful operation plus missing approval establishes concern, not the exported object set/count or recipient. Communicate knowns/unknowns.
4. What evidence demonstrates recoverability? **Answer:** measured restore time, restored data point/integrity and functional checks against stated objectives, not only backup existence.

## 5. Revision and readiness

- **Day 1:** distinguish login, authorization and approval; reconstruct the denied-attempt finding.
- **Day 7:** redo successful-export and failed-recovery retries; explain why the conclusions changed.
- **Day 30:** build a different fictional alert timeline and preserve evidence/authority boundaries while writing a scoped incident report.

Maintain error → cause → correction → delayed retest notes. Ready for official labs when you can defend each conclusion with exact records and explain every unknown. Local tabletop success is not issuer completion, live operational readiness or compliance clearance. Continue to Cloud Engineering or the separate security-certification roadmap only when relevant.
