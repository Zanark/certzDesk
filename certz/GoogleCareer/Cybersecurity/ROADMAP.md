# From suspicious event to bounded response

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
    R01["Local capsule: words before tools"]
    R02["Actual course-to-outcome map"]
    R03["Starter fixture and authority contract"]
    R04["Annotated worked example"]
    R05["Changed-condition retry"]
    R06["Cumulative mixed-stage exercise"]
    R07["Retrieval, questions and readiness"]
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
    click R01 "#local-capsule-words-before-tools"
    click R02 "#actual-course-to-outcome-map"
    click R03 "#starter-fixture-and-authority-contract"
    click R04 "#annotated-worked-example"
    click R05 "#changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#retrieval-questions-and-readiness"
```

**Text route and direct section links:**

1. [Local capsule: words before tools](#local-capsule-words-before-tools)
2. [Actual course-to-outcome map](#actual-course-to-outcome-map)
3. [Starter fixture and authority contract](#starter-fixture-and-authority-contract)
4. [Annotated worked example](#annotated-worked-example)
5. [Changed-condition retry](#changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Retrieval, questions and readiness](#retrieval-questions-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local capsule: words before tools

An **asset** is something valuable; a **threat** could harm it; a **vulnerability** is a weakness; **risk** combines likelihood and impact. A **control** reduces risk. **Least privilege** gives only the access needed. **IAM** means identity and access management: managing who can do what to which resources.

A **log** records events, not necessarily their true cause. A **SIEM** (security information and event management system) collects/correlates security data. An **alert** is a signal to investigate; an **incident** is an event requiring the organisation's response process. **SQL** asks structured questions of tabular data. **Linux** is an OS family; a **shell** reads commands. **Python** can process records, but a script's output does not create response authority. A **false positive** is a flagged event that does not meet the target condition.

Returning reader: distinguish failed authentication from successful unauthorized data access. Expected: failed attempts alone do not prove a breach; successful access still needs authorization and context checks.

## Actual course-to-outcome map

[Displayed nine-course sequence](https://www.coursera.org/professional-certificates/google-cybersecurity), 2026-12-13; original local evidence, not copied assessments.

| Current course | Intended learning | Evidence artifact |
|---|---|---|
| 1. [Foundations of Cybersecurity](https://www.coursera.org/learn/foundations-of-cybersecurity) | Roles, ethics and security's organisational purpose | Name assets, potential harms and limits of authority |
| 2. [Play It Safe: Manage Security Risks](https://www.coursera.org/learn/manage-security-risks) | Frameworks, controls and risk prioritisation | Rank the three fixture observations with reasons |
| 3. [Connect and Protect: Networks and Network Security](https://www.coursera.org/learn/networks-and-network-security) | Network communication and defensive controls | Draw client → authentication service → data service |
| 4. [Tools of the Trade: Linux and SQL](https://www.coursera.org/learn/linux-and-sql) | OS permissions and filtering tabular events | Select only successful, out-of-hours sensitive reads |
| 5. [Assets, Threats, and Vulnerabilities](https://www.coursera.org/learn/assets-threats-and-vulnerabilities) | Assets, attack surfaces, access and weaknesses | Separate confirmed facts from potential exposure |
| 6. [Sound the Alarm: Detection and Response](https://www.coursera.org/learn/detection-and-response) | Logs, detection, investigation and incident response | Build an evidence-preserving escalation record |
| 7. [Automate Cybersecurity Tasks with Python](https://www.coursera.org/learn/automate-cybersecurity-tasks-with-python) | Process text/files and automate bounded security analysis | Express the selection predicate; test its boundary |
| 8. [Put It to Work: Prepare for Cybersecurity Jobs](https://www.coursera.org/learn/prepare-for-cybersecurity-jobs) | Incident communication and career preparation | Explain an investigation with uncertainty, not a fabricated breach |
| 9. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional job search, applications and interview planning | Use a sanitized portfolio example without uploading private events |

## Starter fixture and authority contract

Fictional organisation, UTC timestamps, synthetic data.

```csv
event_id,time_utc,user,result,action,resource,change_id
E1,2026-12-10T02:00:00Z,svc-report,success,read,payroll,C17
E2,2026-12-10T02:03:00Z,lee,failure,login,portal,none
E3,2026-12-10T10:00:00Z,sam,success,read,public-guide,none
```

Rules: review successful payroll reads outside **08:00 inclusive to 18:00 exclusive UTC**. A change identifier alone is not approval. Approved change register: `C17, owner=Finance, window=01:00–03:00 UTC, principal=svc-report, resource=payroll, action=read`. Analysts can inspect these sanitized records and recommend action; only the incident commander/data owner can authorize account containment or access changes. Preserve original event IDs/time and avoid publishing payroll contents.

## Annotated worked example

1. **Filter first:** E1 matches success + payroll + out-of-hours. E2 fails authentication but is not a successful payroll read; E3 reads public data during normal hours.
2. **Intermediate result:** `review_candidates=[E1]`. “Candidate” deliberately does not mean “confirmed breach.”
3. **Correlate with approval:** E1's principal, action, resource and time match C17. Expected result: `E1=approved scheduled activity for supplied evidence; no unauthorized access established`.
4. **Prioritise remaining uncertainty:** E2 may merit review under a separate failed-login rule, but one failure cannot establish compromise or be merged into E1's identity. Request additional context only through the approved process.
5. **Handoff:** retain source event IDs, matched approval fields, investigator conclusion and missing evidence. Do not disable `svc-report` merely to make the alert disappear; that could break an authorized financial workflow.

A detection is useful because it narrows review. It is not a substitute for authorization evidence or the responder's actual permissions.

## Changed-condition retry

**Only change:** E1 now occurs at **04:00 UTC**. The C17 window remains 01:00–03:00. All authority and privacy rules remain.

**Try:** Is the change ID enough to close the alert?

**Explained answer:** no. E1 is outside both normal hours and the approved exception window. Classify it as an unexplained sensitive read requiring escalation, preserve the event and request service-owner/incident-commander review. It still is not proof of a stolen credential. Do not broaden C17's window after the fact or unilaterally revoke access.

## Cumulative mixed-stage exercise

Restore the original fixture. Add:

```csv
E4,2026-12-10T18:00:00Z,svc-report,success,read,payroll,none
E5,2026-12-10T17:59:00Z,svc-report,success,read,payroll,none
E6,2026-12-10T19:00:00Z,svc-report,success,write,payroll,none
```

Produce a small risk register, a plain-language detection predicate, a review table and an escalation message. Include IAM, network dependence, privacy and two tests of your filtering logic. Should an automated script contain the account?

**Expected answer:** E1 is a candidate explained by C17; E4 is a candidate with no supplied approval; E5 is within normal hours under the explicit boundary. E6 is a successful out-of-hours payroll **write**, so it is outside this **read** detector; that does not establish that the write is authorized or harmless, and a separate write-review rule may be needed. E2 remains a failed-login observation, not a proven sensitive read. A suitable predicate is `result = success AND action = read AND resource = payroll AND (hour < 8 OR hour >= 18)`. Automation may flag and summarize, but containment remains outside this analyst's authority. Escalation should name E4's time/resource/principal, known policy and uncertainty without exposing payroll rows.

## Retrieval, questions and readiness

- **Day 1:** define asset, threat, vulnerability, risk and control using payroll as the example. Recreate E1's intermediate status.
- **Day 7:** solve the 04:00 retry blind. Explain why “has a change ID” differs from “matches an approved change.”
- **Day 30:** recreate the cumulative review including the 17:59/18:00 boundary and an authority-preserving response.
- **Question:** Does more automation allow the analyst to contain an account? **Answer:** no; execution capability and organizational authority are separate.
- **Question:** Is E2 a false positive? **Answer:** not enough context; it is outside this sensitive-read detector and may be relevant to another rule.

Keep original conclusions and corrections. Proceed when you can state what evidence supports a finding, what is unknown and who may authorize action. This does not establish operational incident-response qualification or passing platform assessments.
