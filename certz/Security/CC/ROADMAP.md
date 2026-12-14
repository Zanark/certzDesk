# Learning Certified in Cybersecurity (CC)

[Credential/cost boundary](README.md) · [Sources](SOURCES.md)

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
    R01["Outcome and route"]
    R02["Local refresher"]
    R03["Blueprint-to-teaching map"]
    R04["Stage 1 — 1.1–1.5 / Security Principles — 24%"]
    R05["Stage 2 — 2.1–2.4 / Security Governance — 17.3%"]
    R06["Stage 3 — 3.1–3.2 / Identity and Access Management Concepts — 20%"]
    R07["Stage 4 — 4.1–4.3 / Networking and Cloud Security Concepts — 21.3%"]
    R08["Stage 5 — 5.1–5.5 / Security Operations and Incident Response — 17.3%"]
    R09["Worked decision — trace before choosing"]
    R10["Changed-condition retry"]
    R11["Original exercises — attempt before answers"]
    R12["No-spend practice"]
    R13["Revision and local returning-reader route"]
    R14["Study pacing and readiness evidence"]
    R15["Explained answers"]
    R16["Cross-roadmap retrieval"]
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
    R16 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#outcome-and-route"
    click R02 "#local-refresher"
    click R03 "#blueprint-to-teaching-map"
    click R04 "#stage-1--1115--security-principles--24"
    click R05 "#stage-2--2124--security-governance--173"
    click R06 "#stage-3--3132--identity-and-access-management-concepts--20"
    click R07 "#stage-4--4143--networking-and-cloud-security-concepts--213"
    click R08 "#stage-5--5155--security-operations-and-incident-response--173"
    click R09 "#worked-decision--trace-before-choosing"
    click R10 "#changed-condition-retry"
    click R11 "#original-exercises--attempt-before-answers"
    click R12 "#no-spend-practice"
    click R13 "#revision-and-local-returning-reader-route"
    click R14 "#study-pacing-and-readiness-evidence"
    click R15 "#explained-answers"
    click R16 "#cross-roadmap-retrieval"
```

**Text route and direct section links:**

1. [Outcome and route](#outcome-and-route)
2. [Local refresher](#local-refresher)
3. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
4. [Stage 1 — 1.1–1.5 / Security Principles — 24%](#stage-1--1115--security-principles--24)
5. [Stage 2 — 2.1–2.4 / Security Governance — 17.3%](#stage-2--2124--security-governance--173)
6. [Stage 3 — 3.1–3.2 / Identity and Access Management Concepts — 20%](#stage-3--3132--identity-and-access-management-concepts--20)
7. [Stage 4 — 4.1–4.3 / Networking and Cloud Security Concepts — 21.3%](#stage-4--4143--networking-and-cloud-security-concepts--213)
8. [Stage 5 — 5.1–5.5 / Security Operations and Incident Response — 17.3%](#stage-5--5155--security-operations-and-incident-response--173)
9. [Worked decision — trace before choosing](#worked-decision--trace-before-choosing)
10. [Changed-condition retry](#changed-condition-retry)
11. [Original exercises — attempt before answers](#original-exercises--attempt-before-answers)
12. [No-spend practice](#no-spend-practice)
13. [Revision and local returning-reader route](#revision-and-local-returning-reader-route)
14. [Study pacing and readiness evidence](#study-pacing-and-readiness-evidence)
15. [Explained answers](#explained-answers)
16. [Cross-roadmap retrieval](#cross-roadmap-retrieval)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Outcome and route

You should be able to explain and defend foundational security decisions before AI/cloud specialization; not an advanced architect credential. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — from a browser to a protected service

- **Port:** a numbered network endpoint, such as TCP 443 for a typical HTTPS service. Allowing a port permits a network path; it does not prove that the caller may read every record.
- **Certificate trust:** during TLS setup, the client checks the intended service name, validity and an accepted issuer/key chain. An unexpected or untrusted certificate is not fixed safely by simply disabling validation.
- **IaaS / PaaS / SaaS:** infrastructure, platform and software as a service. With a rented virtual machine you commonly manage the guest operating system; a managed application platform takes on more runtime work; a ready-to-use SaaS application takes on more application operation. In every case, customer data and access decisions still have owners.
- **Workload identity:** a verifiable identity for a running application or service, rather than a human. It can receive narrow permissions without embedding an employee's password or requiring a person to approve every login.

### Filled first-ten-minute example

**Actor:** a fictional support analyst's browser. **Request:** read one permitted case from `support.example.test` over HTTPS. **State and owner:** the identity system verifies the analyst; the application owns case-access rules; the server's certificate identifies the service under the client's trust configuration. **Failure:** a valid TLS connection reaches the correct server, but an overbroad application role permits every customer's cases. **Check:** encryption and identity verification did not establish record-level authorization. In ten minutes, draw browser → encrypted connection → login → allowed case. Write “connection,” “who” and “which records” above the three different checks. No real website or account is needed.

An asset is something valuable; a threat could harm it; a vulnerability makes harm easier. Encryption is reversible with a key; hashing supports integrity/password verification patterns; encoding only changes representation. A policy states the rule, a procedure says how, and an incident needs an accountable response owner.

**First ten minutes:** Write the refresher terms on one page. Draw an actor, a request, the component that owns the state and a failure boundary. Label what you know versus what needs verification. If any term remains unclear, keep its plain-language definition next to your diagram; no prior roadmap completion is assumed.

```mermaid
flowchart TD
    A[Purpose and constraints] --> B[Identify state and responsible owner]
    B --> C[Choose a mechanism and explain its limits]
    C --> D[Predict and check observable evidence]
    D --> E[Change one important condition]
    E --> B
```

This is the learning/decision loop, not a claim that every provider product has this architecture. The backward arrow means revise assumptions when conditions change.

## Blueprint-to-teaching map

The stage titles retain official domain names, weights or subskill ranges where recovered. Their prose and exercises are original teaching, not copied exam questions. S1 and the additional blueprint source in SOURCES establish scope; explicit access gaps remain gaps, not completed audits.

## Stage 1 — 1.1–1.5 / Security Principles — 24%

**Question:** What decision does this part of the blueprint help you make?

Confidentiality limits disclosure, integrity protects correctness and availability supports authorized use. Risk depends on threat, weakness, likelihood and consequence, not only a scanner score. Governance assigns accountable decisions. Preventive, detective and corrective controls have different roles. Professional ethics means authorized scope and honest reporting, including saying when evidence is insufficient.

**Do and check:** Classify an exposed customer prompt, corrupted prediction and unavailable service against the three goals. Propose a control and its owner for each.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cc/cc-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — 2.1–2.4 / Security Governance — 17.3%

**Question:** What decision does this part of the blueprint help you make?

Governance, risk and compliance connect policy to responsibility and evidence. Redundancy reduces selected failures but can share a common dependency. Awareness should teach relevant behavior rather than rely on an annual checkbox. Measuring effectiveness requires outcome evidence, such as a restoration result or access-review correction, not just counting policies.

**Do and check:** Design a fictional outage exercise and a phishing-awareness measure; identify what duplicated infrastructure still cannot protect against.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cc/cc-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — 3.1–3.2 / Identity and Access Management Concepts — 20%

**Question:** What decision does this part of the blueprint help you make?

Identity lifecycle includes join, role change and departure. Authentication verifies identity; authorization grants actions; least privilege narrows them. Multifactor authentication uses distinct factor types, not two passwords. Logical access must be revoked when purpose ends; a remembered account name is not an authorization.

**Do and check:** Create a joiner/mover/leaver matrix for a support analyst and an inference worker. Remove inherited privileges when the analyst moves teams.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cc/cc-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — 4.1–4.3 / Networking and Cloud Security Concepts — 21.3%

**Question:** What decision does this part of the blueprint help you make?

A network connects endpoints using addresses and ports; segmentation limits reachability. DNS translates names and TLS protects transport under certificate trust. Cloud responsibility shifts by service model but never makes customer data governance disappear. A public endpoint with authentication still needs rate, logging and data-handling decisions.

**Do and check:** Trace browser to cloud API to data store; mark encrypted edges, identity checks and which owner configures each boundary.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cc/cc-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — 5.1–5.5 / Security Operations and Incident Response — 17.3%

**Question:** What decision does this part of the blueprint help you make?

Data security starts with classifying and minimizing what is retained. Operations protect assets through inventory, baselines, updates and authorized testing. Incident response needs detection, triage, containment, recovery and learning with preserved evidence. Backups and response plans are only hypotheses until safe restoration and communication paths are tested.

**Do and check:** Triage a fictional leaked API key: record evidence, identify authority, contain, replace the key and verify dependent services before closure.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cc/cc-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional help desk shares one cloud-admin account among six analysts. Replace it with individual identities, multifactor authentication and roles limited to the required work. This creates attributable actions and revocable access. A log under the shared account could not reliably identify the actor; more logging alone would not repair the identity design.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now the credential belongs to a non-interactive inference worker. Human MFA prompts are unsuitable. Use a managed/workload identity or another supported machine-auth mechanism with narrow permissions and lifecycle controls. The principle stays least privilege, while the implementation changes with the actor.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Encryption does not revoke a departed analyst**

A support application is delivered as SaaS over trusted HTTPS. An analyst changes departments but retains access to customer cases. The background summary worker uses that analyst's saved password. Identify the identity-lifecycle failure, a different design for the worker and the evidence you would need to show access was corrected.

<a id="q1"></a>
**[Q1](#answer-q1) — A free exam voucher is available. Is CC a fully free credential?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Two passwords: two-factor authentication?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Make a fictional asset register and an access matrix in a text editor. Then simulate a departing employee, a lost device and an expired machine identity. Expected result: named owner, revoked rights, preserved evidence and a recovery path. No phishing messages, live scans or account changes are needed.

**Stop rule:** if a step asks for payment details, a cloud account, software installation, a public endpoint, real data or privileged access, stop and use the paper version. 'Free tier' is not a hard spend cap. Read-only commands are only optional examples for a pre-existing, owned disposable environment, not executed results.

## Revision and local returning-reader route

After the first session, write three cards: a term you confused, a decision you could not justify and a failure you misdiagnosed. On the next day, rebuild the diagram without notes. After about a week, redo the changed-condition retry. After a longer gap, begin here at the refresher rather than assuming the previous guide is retained.

Keep a small mistake log with date, incorrect prediction, evidence, corrected mechanism and a new test case. Review weak stages more often; stop rereading what you can already explain. Compare two related terms in each revision session and say what observation distinguishes them.

## Study pacing and readiness evidence

Suggested planning, not a pass promise: take one or two stages per week at roughly four to six focused hours weekly; beginners may need extra weeks for the refresher and terminology. This is a starting cadence, not a validated completion-time estimate. Split dense domains into separate sessions and repeat until the evidence is reproducible.

Readiness means you can produce every stage artifact, explain each worked decision without copying, handle the changed condition, and answer the exercises with reasons. For practical exams, paper reasoning is not enough: separately obtain authorized disposable hands-on practice before booking. For knowledge exams, use current official sample questions and blueprint to find gaps; these few exercises do not cover every exam item or predict a score.

Immediately before any booking, re-read the current official blueprint and compare its subskills to your artifacts; record additions, retired items and unresolved gaps. Reconfirm eligibility, permitted resources, exam delivery, fees, tax and maintenance rather than using this dated guide as a checkout quote.

## Explained answers

<a id="answer-mixed-case"></a>
**[Mixed-stage answer](#mixed-case):** The role change should trigger a reviewed change/removal of no-longer-needed case permissions, including applicable sessions or tokens under the service's rules. Give the worker its own supported machine/workload identity and narrowly scoped permissions rather than depending on a human's password and employment lifecycle. Test a synthetic allowed and denied record/operation for each identity, inspect the access assignment and retain the authorized change/audit evidence. Trusted HTTPS protects the connection, and SaaS shifts some operation to the vendor; neither automatically fixes customer role assignments or proves all copies of a saved credential are gone.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. CC-only annual maintenance is USD50, including the required payment associated with becoming certified. Verify any explicit AMF support separately.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. They are the same factor type, knowledge. Use a genuinely different factor under an appropriate authentication design.

## Cross-roadmap retrieval

[CCSK](../CCSK/README.md) introduces cloud security breadth; [CCSP](../CCSP/README.md) has formal experience requirements. Carry the identity matrix and recheck vocabulary instead of assuming retention.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
