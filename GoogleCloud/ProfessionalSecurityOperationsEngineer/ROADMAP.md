# Security operations — reliable evidence before automated response

[Entry/fees](README.md) · [Primary evidence](SOURCES.md)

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
    R01["0. Defensive prerequisites and returning-reader capsule"]
    R02["Full numbered objective map"]
    R03["S1–S2. Worked fictional fixture — Maple Operations"]
    R04["S3–S4. Hunt and detect with controlled logic"]
    R05["S5. Changed-condition retry — approved change without blanket suppression"]
    R06["S6. Cumulative exercise"]
    R07["Questions, answers and revision"]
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
    click R01 "#0-defensive-prerequisites-and-returning-reader-capsule"
    click R02 "#full-numbered-objective-map"
    click R03 "#s1s2-worked-fictional-fixture--maple-operations"
    click R04 "#s3s4-hunt-and-detect-with-controlled-logic"
    click R05 "#s5-changed-condition-retry--approved-change-without-blanket-suppression"
    click R06 "#s6-cumulative-exercise"
    click R07 "#questions-answers-and-revision"
```

**Text route and direct section links:**

1. [0. Defensive prerequisites and returning-reader capsule](#0-defensive-prerequisites-and-returning-reader-capsule)
2. [Full numbered objective map](#full-numbered-objective-map)
3. [S1–S2. Worked fictional fixture — Maple Operations](#s1s2-worked-fictional-fixture--maple-operations)
4. [S3–S4. Hunt and detect with controlled logic](#s3s4-hunt-and-detect-with-controlled-logic)
5. [S5. Changed-condition retry — approved change without blanket suppression](#s5-changed-condition-retry--approved-change-without-blanket-suppression)
6. [S6. Cumulative exercise](#s6-cumulative-exercise)
7. [Questions, answers and revision](#questions-answers-and-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Defensive prerequisites and returning-reader capsule

A **log event** records an occurrence; entity context describes a user/asset.
A normalized schema makes different sources comparable, but a parser can map
fields incorrectly. **UDM** is Google SecOps' Unified Data Model.
An **IOC** (indicator of compromise) is an observable such as a hash/domain/IP;
its match is evidence to investigate, not proof by itself. **TTPs** are tactics,
techniques and procedures describing behavior. **MITRE ATT&CK** organizes such
behaviors; it is a coverage reference, not a complete list of every threat.

**SIEM** aggregates/searches security events; **SOAR** orchestrates response.
Google Security Operations (**SecOps**) supplies detection/investigation/response;
Security Command Center (**SCC**) adds cloud posture/threat context; Google Threat
Intelligence (**GTI**) supplies intelligence. These capabilities complement one
another, not interchangeable product labels. **IAM** grants platform permissions;
data access should be scoped separately from configuration administration.
Workforce Identity Federation delegates human identity, not blanket authorization.

**YARA-L** expresses event detection/correlation; it is not the same language as
file-scanning YARA. A rule needs expected fields, time/key correlation and tests.
Precision is true positives divided by all positive detections; recall is true
positives divided by all known actual positives. A silent log source can look like
zero threats, so source freshness/ingestion health are part of security monitoring.

Recovery check: a shared proxy IP appears on a threat list. Expected: validate
time, context, affected identity/asset and confidence before destructive containment.
If unclear, label observation, hypothesis, corroboration and authorized action as
four separate fields.

## Full numbered objective map

All6pages of the linked guide were read. Its detailed considerations are
paraphrased into S1–S6/artifacts below; no enterprise platform was accessed.

| Official scope | Subordinate considerations → stage and evidence |
|---|---|
| 1. Platform operations ~13% | **S1** tool/identity architecture. |
| 1.1 Detection/response capability | Prioritize SCC/GTI/Logging/Chrome telemetry; Content Hub integrations; complementary tools/coverage gaps; AI/automation; UDM/stats search; assess/integrate IOC/TTPs → coverage and source register. |
| 1.2 Human/non-human access | SCC/SecOps/MCP authentication, feature/data IAM/conditions, audit/data access logs, service accounts/API keys/API automation, Workforce Federation → least-privilege identity matrix. |
| 2. Data management ~20% | **S2** ingestion correctness before rules. |
| 2.1 Ingest logs | Bindplane/Windows/SCC pipelines, required sources/ETD, parser evaluation/extensions, normalization/labels and costs → raw→UDM mapping plus parser regression fixture. |
| 2.2 Context baseline | Relevant intelligence, event versus entity logs, alias-field matching → stable entity join and freshness rule. |
| 2.3 Intelligence ingestion | GTI/third-party IOCs→Entity Context Graph; GTI hunt/LiveHunt/DTM/Insights/URL scanning → intelligence source, scope, age and confidence ledger. |
| 3. Hunting ~18% | **S3** falsifiable hypothesis and corroboration. |
| 3.1 Cross-environment hunts | Queries/stats/user anomalies; network/endpoints/services with Logs Explorer/BigQuery/SecOps; response-team collaboration; behavior/intelligence/exposure hypotheses; natural-language AI; SCC graph versus Entity Context Graph → scoped hunt notebook. |
| 3.2 Intelligence-led hunts | Historical IOC search, new patterns/risk/toxic combinations, entity risk, retrohunt after enrichment, proactive hunts and Triage/Investigation Agent results → evidence with alternative explanations. |
| 4. Detection engineering ~20% | **S4** tested, measurable rules. |
| 4.1 Risk/threat mechanisms | Intelligence/activity reconciliation, timelines, risk data tables/dynamic scoring/curated detections, posture/AI/Compliance Manager risk, scanner→SecOps, low-prevalence YARA-L/dashboard, context/assets, SCC ETD/Run/container/VM detectors, ATT&CK coverage, composite rules and AI-authored rules → versioned positive/negative/correlation tests. |
| 4.2 Intelligence detections | IOC risk/telemetry, repetitive-alert false positives, GTI TTP/IOC rules, Applied Threat Intelligence/Emerging Threats Center → precision/recall and expiry tuning. |
| 5. Incident response ~18% | **S5** authorized containment and case lifecycle. |
| 5.1 Contain/investigate | Scope/forensic artifacts, SCC/SecOps alerts, severity/posture/vulnerability context, engineering collaboration, isolation, hashes/IP/URL/binary/GTI analysis, root cause, DTM, AI/Triage/Gemini summaries → timeline, preserved evidence and bounded action. |
| 5.2 Playbooks | Automatable steps, valuable enrichment/integrations, new-attack processes/gap remediation, finding updates/notifications, Triage Agent invocation, custom transformers/logical operators → approval/idempotency/failure plan. |
| 5.3 Case management | Tags/SLAs/stages/closure metrics and escalation → case record with verified closure criteria. |
| 6. Observability ~11% | **S6** health and outcomes, not alert volume alone. |
| 6.1 Dashboards | Security metrics/KPIs/trends, telemetry/ingestion/detection/IOC dashboards, SecOps SIEM/SOAR/GTI/SCC reports → source and detection-quality dashboard. |
| 6.2 Health/alerts | Important metrics/central dashboards/thresholds, Monitoring notifications, Logging/Gemini Cloud Assist diagnosis, silent sources → ingestion freshness and notification test. |

## S1–S2. Worked fictional fixture — Maple Operations

Rules: investigate a successful login from an **unapproved** IP when at least
three failed logins for the **same tenant/user** occur in the previous five minutes.
No automatic disablement: an analyst must validate identity/source and approve
containment. Reserved documentation IPs below are fictional; no live scanning.

```text
time(UTC) tenant user raw_type result ip
10:00 A ana login failure 192.0.2.10
10:01 A ana login failure 192.0.2.10
10:02 A ana login failure 192.0.2.10
10:03 A ana login success 198.51.100.8
10:03 B ana login success 203.0.113.8
10:04 A bot login success 192.0.2.20
context:
A/ana approved_ips=[192.0.2.10], team=finance, privileged=no
A/bot approved_ips=[192.0.2.20], owner=ops
B/ana approved_ips=[203.0.113.8], team=research
```

Normalize raw login→UDM `USER_LOGIN`, preserve event timestamp, tenant and user
identity, result and source IP. Keep raw reference, parser version and ingestion
time for investigation. **Do not** map source IP into the target-IP field or join
Ana across tenants by bare username. Parse failures go to an error queue/metric;
they are not simply dropped to improve a dashboard.

Expected intermediate ledger: A/ana has3failures before10:03and success from an
unapproved IP; B/ana has0failures and an approved IP; A/bot approved success.
One investigation candidate: **A/ana10:03**, not3separate cases for the preceding
failures, notB/ana. Fresh context matters; a stale approved-IP list can create
false positives. No action is taken from this toy rule alone.

## S3–S4. Hunt and detect with controlled logic

Hypothesis: A/ana's credentials may be compromised. Corroborate endpoint, device,
authentication and relevant cloud audit context; consider travel/proxy changes
and parser mistakes. Query relevant time/scope, not every tenant indefinitely.
Threat intelligence can prioritize198.51.100.8in this fiction but must record
source, timestamp and confidence. Retrohunt means searching retained history
using newly available context, not silently rewriting the original evidence.

Pseudocode, **not deployment-ready YARA-L**:

```text
for each successful_login s:
  failures = events where tenant=s.tenant and user=s.user
             and result=failure and s.time-5min <= time < s.time
  if count(failures)>=3 and s.ip not in current_approved_ips(s.tenant,s.user):
      create_or_update_case(key=(tenant,user,success_event_id))
```

The linked YARA-L examples teach events/match/condition structure, but a correct
production rule needs actual normalized result fields, event-time windows,
duplicate-event handling and tested parser semantics. AI-generated queries/rules
must pass known positives, negatives and boundary cases before enabling.

Evaluate this separate synthetic labeled set:

```text
case       actual_malicious candidate_detected
finance1   yes              yes
finance2   no               yes
research1  yes              no
research2  no               no
```

Expected TP1,FP1,FN1,TN1; precision1/2=50%, recall1/2=50%.
Research recall0/1=0%; global50%cannot establish research coverage.
Tiny fixtures demonstrate arithmetic, not real detection efficacy. Tune from
corroborated false positives; blanket allowlisting finance would hide attacks.
ATT&CK coverage should cite relevant behaviors and telemetry gaps, not count
rules as equivalent to full technique coverage.

## S5. Changed-condition retry — approved change without blanket suppression

**Explicit new approval:** A/ana uses198.51.100.8from10:02to10:05for a documented
support test. All tenant keys, failure threshold and analyst-approval rules stay
unchanged. Expected: the10:03candidate no longer matches the unapproved-IP
condition **during that interval**, but the original raw events remain.
At10:06the same IP is no longer approved; evaluate a fresh preceding-five-minute
failure window, not the old10:00–10:02count automatically.

Playbook design: enrich→preserve evidence→notify analyst→verify authority→approved
scope-specific containment→verify outcome→update case/finding. Use an idempotency
key for repeated notifications/actions; a timeout after disablement needs status
lookup, not unlimited repeated calls. Human approval binds tenant/user/action/time;
approval for A/ana does not authorize B/ana or every finance account.

Evidence includes UTC timestamps, raw-reference/digest, parser/rule/context versions,
analyst decision, approved actions, outcome and escalation. Collect only authorized
artifacts; protect forensic data and record handling. A model summary is a pointer,
not the chain of evidence or permission to isolate.

## S6. Cumulative exercise

New observations:

```text
source idpA last_event=10:04; expected_interval<=2min; now10:10
source endpointA healthy; reports ana device unchanged
case A/ana action request approved for session revoke only
SOAR response timeout; status query says session already revoked
SCC finding still open pending root-cause remediation
```

Expected response:

1. Source idpA is stale6minutes, above the2minute expectation. Alert ingestion
   health; “no new login threats” is not a valid all-clear.
2. Unchanged device is contextual evidence, not proof no compromise. Maintain
   alternative hypotheses and coordinate the investigation.
3. Record the verified revocation once. Do not disable/delete the account because
   the approval was only for a session revoke.
4. Keep the case/remediation track open until defined evidence/owner/verification
   criteria are met; incident containment and root-cause remediation differ.
5. Dashboard per-source freshness/parse failures, per-team detection recall,
   false positives, case age/escalation and action outcomes. A decreasing alert
   count can mean broken ingestion, not improved safety.
6. Connect detection gaps to an updated telemetry/rule/playbook plan with measured
   retest criteria. No real accounts or security tools are modified here.

## Questions, answers and revision

- Is an IOC match a verdict? **No.** Shared infrastructure, stale intel and parser
  errors require context; document confidence and corroboration.
- Can one person's failures correlate with another tenant's success? **No.**
  Stable scoped identity is part of the detection contract.
- Does a closed SOAR action mean the incident is solved? **No.** Verify action
  outcome, scope, evidence, escalation and remediation separately.
- Should an AI summary replace raw evidence? **No.** Retain provenance and verify
  claims against scoped source records.

Day1: normalize the six events and derive the one candidate. Day7: rerun the
temporary approval and timing boundary. Day30: test source silence, duplicate
events and a deliberately broken parser. Suggested weeks1–2platform/data,
3–5hunting/detection,6–8response,9–14observability/mixed cases/lawful practice.
Keep objective-indexed artifacts and “not hands-on” labels. These examples do not
establish operational detection quality, exam readiness or independent clearance.
