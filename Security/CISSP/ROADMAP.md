# Learning Certified Information Systems Security Professional (CISSP)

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
    R04["Stage 1 — 1.1–1.12 / Security and Risk Management — 16%"]
    R05["Stage 2 — 2.1–2.6 / Asset Security — 10%"]
    R06["Stage 3 — 3.1–3.10 / Security Architecture and Engineering — 13%"]
    R07["Stage 4 — 4.1–4.3 / Communication and Network Security — 13%"]
    R08["Stage 5 — 5.1–5.6 / Identity and Access Management — 13%"]
    R09["Stage 6 — 6.1–6.5 / Security Assessment and Testing — 12%"]
    R10["Stage 7 — 7.1–7.15 / Security Operations — 13%"]
    R11["Stage 8 — 8.1–8.5 / Software Development Security — 10%"]
    R12["Worked decision — trace before choosing"]
    R13["Changed-condition retry"]
    R14["Original exercises — attempt before answers"]
    R15["No-spend practice"]
    R16["Revision and local returning-reader route"]
    R17["Study pacing and readiness evidence"]
    R18["Explained answers"]
    R19["Cross-roadmap retrieval"]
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
    R17 --> R18
    R18 --> R19
    R19 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#outcome-and-route"
    click R02 "#local-refresher"
    click R03 "#blueprint-to-teaching-map"
    click R04 "#stage-1--11112--security-and-risk-management--16"
    click R05 "#stage-2--2126--asset-security--10"
    click R06 "#stage-3--31310--security-architecture-and-engineering--13"
    click R07 "#stage-4--4143--communication-and-network-security--13"
    click R08 "#stage-5--5156--identity-and-access-management--13"
    click R09 "#stage-6--6165--security-assessment-and-testing--12"
    click R10 "#stage-7--71715--security-operations--13"
    click R11 "#stage-8--8185--software-development-security--10"
    click R12 "#worked-decision--trace-before-choosing"
    click R13 "#changed-condition-retry"
    click R14 "#original-exercises--attempt-before-answers"
    click R15 "#no-spend-practice"
    click R16 "#revision-and-local-returning-reader-route"
    click R17 "#study-pacing-and-readiness-evidence"
    click R18 "#explained-answers"
    click R19 "#cross-roadmap-retrieval"
```

**Text route and direct section links:**

1. [Outcome and route](#outcome-and-route)
2. [Local refresher](#local-refresher)
3. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
4. [Stage 1 — 1.1–1.12 / Security and Risk Management — 16%](#stage-1--11112--security-and-risk-management--16)
5. [Stage 2 — 2.1–2.6 / Asset Security — 10%](#stage-2--2126--asset-security--10)
6. [Stage 3 — 3.1–3.10 / Security Architecture and Engineering — 13%](#stage-3--31310--security-architecture-and-engineering--13)
7. [Stage 4 — 4.1–4.3 / Communication and Network Security — 13%](#stage-4--4143--communication-and-network-security--13)
8. [Stage 5 — 5.1–5.6 / Identity and Access Management — 13%](#stage-5--5156--identity-and-access-management--13)
9. [Stage 6 — 6.1–6.5 / Security Assessment and Testing — 12%](#stage-6--6165--security-assessment-and-testing--12)
10. [Stage 7 — 7.1–7.15 / Security Operations — 13%](#stage-7--71715--security-operations--13)
11. [Stage 8 — 8.1–8.5 / Software Development Security — 10%](#stage-8--8185--software-development-security--10)
12. [Worked decision — trace before choosing](#worked-decision--trace-before-choosing)
13. [Changed-condition retry](#changed-condition-retry)
14. [Original exercises — attempt before answers](#original-exercises--attempt-before-answers)
15. [No-spend practice](#no-spend-practice)
16. [Revision and local returning-reader route](#revision-and-local-returning-reader-route)
17. [Study pacing and readiness evidence](#study-pacing-and-readiness-evidence)
18. [Explained answers](#explained-answers)
19. [Cross-roadmap retrieval](#cross-roadmap-retrieval)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Outcome and route

You should be able to explain and defend core broad security-program and architecture judgment, including organizational risk around AI-enabled systems. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — models and keys answer different questions

- **Confidentiality model:** rules intended to prevent inappropriate disclosure. In the simplified strict Bell–LaPadula teaching model, “no read up” and “no write down” protect information across classification levels. This is a model to reason with, not proof that a real application's labels enforce it.
- **Integrity model:** rules intended to prevent less-trusted information from corrupting more-trusted state. Simplified strict Biba reverses the direction: “no read down” and “no write up.” A production design must choose/apply controls fitting its actual integrity needs, not combine slogans blindly.
- **Symmetric encryption:** the same secret key is used for corresponding encryption/decryption operations; useful for bulk data protection. Anyone allowed to use that key for decryption may recover the plaintext under the design.
- **Asymmetric keys:** a related public/private pair supports mechanisms such as signature verification or key establishment. A public key can be shared; the private key needs protection. Signing is not the same operation or guarantee as encrypting data.
- **Envelope/key lifecycle:** a data-encryption key protects data; a separate managed key can protect that key. Choose owners, authorized uses, protected storage, recovery, rotation and retirement together. Destroying a still-required recovery key can make backups useless; rotating a key does not automatically re-encrypt every old record.

### Filled first-ten-minute example

**Actor:** a fictional clinical-reference service operator, not a medical decision-maker. **Request:** deliver the currently approved reference to authorized staff without allowing an unreviewed upload to replace it. **State and owner:** a designated content authority approves version R17; operations stores/distributes it, and access/key owners control readers and protected copies. **Failure:** an untrusted upload replaces approved content, or the only decryption key is unavailable during an outage. **Check:** the first is an integrity/approval problem; the second is a key-availability/recovery problem. In ten minutes, draw uploader → approval → versioned store → authorized reader, and add an independent recoverable-key path. Encryption alone does not prove the content was approved.

Security governance determines who decides; management executes within that authority. A control reduces a particular risk under assumptions. Confidentiality and integrity models answer different questions. A vulnerability finding, an incident and an accepted risk are not interchangeable records.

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

## Stage 1 — 1.1–1.12 / Security and Risk Management — 16%

**Question:** What decision does this part of the blueprint help you make?

Start with ethics, security goals and governance. Interpret legal/investigation duties through authorized specialists. Policies, personnel lifecycle, business continuity, risk assessment, threat modeling, supply-chain management and awareness connect technical choices to business consequences. Risk acceptance needs accountable authority, not a developer silently documenting a problem.

**Do and check:** Build a fictional risk register with threat, exposure, likelihood assumptions, business impact, treatment, owner and review trigger. Add a supplier and personnel dependency.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — 2.1–2.6 / Asset Security — 10%

**Question:** What decision does this part of the blueprint help you make?

Classify information and assets before choosing handling rules. Owners decide appropriate use and protection; custodians operate controls. Provisioning, retention, end-of-life and secure disposal are lifecycle decisions. Deleting a database row may leave backups, exports, logs and model-training derivatives; scope the actual retention obligation.

**Do and check:** Trace a fictional dataset through collection, annotation, training, backup and disposal. Identify which owner can approve reuse or deletion.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — 3.1–3.10 / Security Architecture and Engineering — 13%

**Question:** What decision does this part of the blueprint help you make?

Secure design uses least privilege, separation, fail-safe defaults and explicit trust boundaries. Security models organize confidentiality/integrity rules; hardware capabilities, cryptography and facility controls implement particular guarantees. Evaluate system vulnerabilities over the lifecycle, choose appropriate key/algorithm use and understand attack classes without treating encryption as a universal control.

**Do and check:** Compare protecting data at rest, in transit and in use; name the threat, key owner and residual exposure. Add power/fire and hardware trust dependencies.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — 4.1–4.3 / Communication and Network Security — 13%

**Question:** What decision does this part of the blueprint help you make?

Network architecture, components and secure channels must fit trust relationships. Segmentation limits reachable paths; protocol protection authenticates/encrypts particular conversations. Administrative paths deserve separate attention from user traffic. A private address is not proof of authorization, and a VPN does not make every internal workload trustworthy.

**Do and check:** Draw user, management and backup network flows and justify each allowed path. Remove one unneeded trust relationship.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — 5.1–5.6 / Identity and Access Management — 13%

**Question:** What decision does this part of the blueprint help you make?

Control physical and logical access through identity proof, authentication, federation and authorization. Identity lifecycle includes provisioning, changes, reviews and revocation. Differentiate role-based permissions, attributes and contextual conditions. Federation delegates an identity assertion, not unlimited trust in every relying application.

**Do and check:** Design human and workload access separately. Trace a department transfer and a compromised federated identity through privilege review and revocation.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 6 — 6.1–6.5 / Security Assessment and Testing — 12%

**Question:** What decision does this part of the blueprint help you make?

An assessment strategy chooses what evidence would challenge a control claim. Testing, process data and audit reports have different purposes and independence needs. Collect relevant evidence, analyze findings and report risk honestly. A passing test is bounded by inputs, scope and time; production trust requires more than a tool's green badge.

**Do and check:** Write a control assertion, a negative test, expected evidence and a limitation. Explain how an independent audit differs from a developer's test run.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 7 — 7.1–7.15 / Security Operations — 13%

**Question:** What decision does this part of the blueprint help you make?

Operations connect investigations, logging, baselines, resource protection, incident handling, prevention, patching and controlled change. Recovery strategies and tested disaster-recovery/continuity plans need realistic dependencies. Physical/personnel safety outranks saving equipment. Evidence handling requires authority, integrity and chain of custody; indiscriminate copying can create new privacy risk.

**Do and check:** Run a paper outage-plus-data-exposure exercise with evidence owner, containment, approved change, recovery check, communications and safety stop.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 8 — 8.1–8.5 / Software Development Security — 10%

**Question:** What decision does this part of the blueprint help you make?

Integrate security into requirements, design, implementation, testing, release and maintenance. Repositories, CI/CD and dependencies are part of the development ecosystem. Assess purchased/open-source software, test API authorization and apply secure coding standards. Model-generated code still needs review, provenance and tests; its origin does not waive engineering controls.

**Do and check:** Trace an AI-assisted code change from proposal to release. Add dependency assessment, security testing and rollback evidence at concrete boundaries.

**Primary reading:** [official blueprint/technical reference](https://www.isc2.org/certifications/cissp/cissp-certification-exam-outline). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional hospital considers an AI triage assistant. Do not start by picking the strongest encryption algorithm. Identify patient-safety and privacy outcomes, classify data, establish human oversight and accountable decision authority, then select technical controls and evidence. A system can encrypt perfectly and still make unsafe recommendations; architecture must address the whole risk, not one security feature.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now a service outage prevents clinicians from accessing validated guidance. Confidentiality-first shutdown is not automatically the best answer. Follow the approved continuity and patient-safety model, use a verified fallback and preserve evidence. Explain the authorized trade-off; do not improvise clinical decisions or claim availability always outranks confidentiality.

### Supplied continuity model for this fictional tabletop

This is an invented **service-continuity** contract for reasoning, not a recommended clinical policy or evidence of any real approval:

1. The AI assistant is advisory and never the sole source of approved reference material. The fictional clinical-content authority approves version R17 separately; operations cannot invent a substitute reference.
2. The continuity owner maintains a read-only local copy of that approved version for already authorized staff, protected by device/access controls and a recoverable key path. Its version, integrity and current approval must be checkable without the failed AI service.
3. The exercise objective is to restore access to the approved reference within 15 minutes. A once-daily copy would permit up to 24 hours of copy lag, but **not** permission to use an obsolete or withdrawn reference: approval/version must still match. These invented objectives require explicit stakeholder acceptance in a real system.
4. On outage, the operator disables misleading AI-generated responses, records the incident and asks the named continuity owner to activate the tested reference-only route. Authorized staff retain their established human workflow; the exercise supplies no treatment instructions.
5. If the local copy is R16 while only R17 is approved, or the key cannot be recovered, the fallback gate fails. Escalate through the organization's established continuity/safety process rather than fabricating guidance or sending data to an unreviewed public model.
6. Recovery requires verifying live-service version/access, checking captured incident evidence and obtaining the appropriate owner decision before leaving fallback mode.

**Trace:** at minute 0 the live endpoint fails; at minute 3 the operator verifies local R17 and its approval/integrity; by minute 5 the continuity owner activates authorized read-only access. The 15-minute objective is met in this paper trace. **Changed condition:** local R16 fails the approval check even if it is perfectly encrypted. Availability must mean access to an acceptable service/content state, not just any readable file. No restoration or clinical outcome has actually been tested here.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — An available but unapproved fallback**

During the tabletop, the approved version is R17. The local copy is R16, its file has a valid old signature, and its key is recoverable. The live service is unavailable. Decide whether the fallback gate passes, which security goals are implicated and what the operator/decision owner should do next. Explain why “decrypts successfully” is not enough.

<a id="q1"></a>
**[Q1](#answer-q1) — A learner passes CISSP without the experience. May they advertise CISSP?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Is purchasing a compliant cloud service enough to transfer all accountability?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Create a fictional architecture decision, asset register, access model and incident tabletop. For each control state an owner, evidence and residual risk. Use synthetic records only. Do not scan systems, collect patient data, contact regulators or claim a real assessment took place.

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
**[Mixed-stage answer](#mixed-case):** The supplied contract requires the currently approved version, so R16 fails even if the old signature is genuine and decryption works. Cryptography can support integrity/provenance of particular bytes without establishing present business/clinical approval. Availability, content integrity and confidentiality all matter: do not expose data to an unreviewed endpoint or invent guidance just to restore a screen. Preserve authorized incident/version evidence, keep misleading AI output disabled and escalate to the continuity/content authority under established procedures. Only an acceptable approved reference with working access/key controls can satisfy this fallback gate; a real plan needs a tested alternative when that gate fails.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. They may follow the Associate of ISC2 route if eligible; certification title use depends on completing the formal requirements.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. Contracted work and provider assurance do not remove customer responsibilities, governance or legal duties; scope them explicitly.

## Cross-roadmap retrieval

[CCSP](../CCSP/README.md) specializes in cloud; [TOGAF Practitioner](../../Architecture/TOGAFPractitioner/README.md) connects transformation governance. Neither badge substitutes for verified domain experience.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
