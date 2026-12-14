# Learning HashiCorp Certified: Vault Associate (003)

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
    R04["Stage 1 — 1a–1f and 2a–2e / Authentication, identity and policies"]
    R05["Stage 2 — 3a–3f and 4a–4c / Tokens and leases"]
    R06["Stage 3 — 5a–5h and 6a–6b / Secrets engines and encryption"]
    R07["Stage 4 — 7a–7c / Encryption, sealing and environment"]
    R08["Stage 5 — 8a–8e / Architecture and operations"]
    R09["Stage 6 — 9a–9b / Application integration"]
    R10["Worked decision — trace before choosing"]
    R11["Changed-condition retry"]
    R12["Original exercises — attempt before answers"]
    R13["No-spend practice"]
    R14["Revision and local returning-reader route"]
    R15["Study pacing and readiness evidence"]
    R16["Explained answers"]
    R17["Cross-roadmap retrieval"]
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
    click R01 "#outcome-and-route"
    click R02 "#local-refresher"
    click R03 "#blueprint-to-teaching-map"
    click R04 "#stage-1--1a1f-and-2a2e--authentication-identity-and-policies"
    click R05 "#stage-2--3a3f-and-4a4c--tokens-and-leases"
    click R06 "#stage-3--5a5h-and-6a6b--secrets-engines-and-encryption"
    click R07 "#stage-4--7a7c--encryption-sealing-and-environment"
    click R08 "#stage-5--8a8e--architecture-and-operations"
    click R09 "#stage-6--9a9b--application-integration"
    click R10 "#worked-decision--trace-before-choosing"
    click R11 "#changed-condition-retry"
    click R12 "#original-exercises--attempt-before-answers"
    click R13 "#no-spend-practice"
    click R14 "#revision-and-local-returning-reader-route"
    click R15 "#study-pacing-and-readiness-evidence"
    click R16 "#explained-answers"
    click R17 "#cross-roadmap-retrieval"
```

**Text route and direct section links:**

1. [Outcome and route](#outcome-and-route)
2. [Local refresher](#local-refresher)
3. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
4. [Stage 1 — 1a–1f and 2a–2e / Authentication, identity and policies](#stage-1--1a1f-and-2a2e--authentication-identity-and-policies)
5. [Stage 2 — 3a–3f and 4a–4c / Tokens and leases](#stage-2--3a3f-and-4a4c--tokens-and-leases)
6. [Stage 3 — 5a–5h and 6a–6b / Secrets engines and encryption](#stage-3--5a5h-and-6a6b--secrets-engines-and-encryption)
7. [Stage 4 — 7a–7c / Encryption, sealing and environment](#stage-4--7a7c--encryption-sealing-and-environment)
8. [Stage 5 — 8a–8e / Architecture and operations](#stage-5--8a8e--architecture-and-operations)
9. [Stage 6 — 9a–9b / Application integration](#stage-6--9a9b--application-integration)
10. [Worked decision — trace before choosing](#worked-decision--trace-before-choosing)
11. [Changed-condition retry](#changed-condition-retry)
12. [Original exercises — attempt before answers](#original-exercises--attempt-before-answers)
13. [No-spend practice](#no-spend-practice)
14. [Revision and local returning-reader route](#revision-and-local-returning-reader-route)
15. [Study pacing and readiness evidence](#study-pacing-and-readiness-evidence)
16. [Explained answers](#explained-answers)
17. [Cross-roadmap retrieval](#cross-roadmap-retrieval)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Outcome and route

You should be able to explain and defend specialist secrets, workload identity and encryption lifecycle for cloud/AI systems. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Prerequisite cards — separate identity, permission and lifetime

- **Authentication method:** the configured way Vault verifies a human or machine's proof of identity. For example, a workload can present an accepted identity assertion rather than sharing a human password.
- **Policy path and capability:** a path names an API location, such as `secret/data/summary`; a capability is an allowed action, such as `read`. Access to one path does not imply access to every secret or permission to write.
- **TTL:** time to live, a maximum validity period subject to policy. A ten-minute TTL is not a promise that renewal will succeed; the application needs a response to expiry or revocation.
- **KV:** key/value storage, commonly for a static value such as a vendor API key. Vault controlling access to a stored password does not make the external password rotate automatically.
- **Transit:** a secrets engine offering cryptographic operations. The application supplies data for encryption/decryption and retains the returned ciphertext; transit is not a database for all application records.

### Filled first-ten-minute example

**Actor:** a fictional summary worker. **Request:** obtain permission to read one synthetic vendor key. **State and owner:** a machine authentication method issues a token governed by a policy with `read` on `secret/data/summary`; the KV engine stores the fake key. **Failure:** login succeeds but the application requests a different path, or its token has expired. **Check:** distinguish authentication success from authorized access to the exact path and from token validity. First draw identity proof → auth method → token/policy → requested path, and write “read, ten minutes” on the permission/lifetime boundary. Do not repair a path mismatch by giving the worker a root token.

Authentication is proof of who/what; a policy authorizes operations; a token carries authorized access; a lease tracks a temporary issued value. Encryption protects stored/transit data under key assumptions, while revocation limits future access. Memorize neither a root token nor a sample password.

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

## Stage 1 — 1a–1f and 2a–2e / Authentication, identity and policies

**Question:** What decision does this part of the blueprint help you make?

An auth method exchanges external proof for a Vault identity/token. Human login and machine authentication have different lifecycle needs. Entities/groups connect identities; policies grant capabilities on paths. A valid identity with no applicable capability should not read a secret. CLI, API and UI are interfaces to the same authorization boundary.

**Do and check:** Map a fictional inference worker to a machine auth method and a narrow secret path; explain why human credentials should not be embedded in the workload.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/vault/tutorials/associate-cert-003). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — 3a–3f and 4a–4c / Tokens and leases

**Question:** What decision does this part of the blueprint help you make?

Service and batch tokens differ in lifecycle/operational properties. A root token is exceptional administration, not application configuration. Accessors identify tokens without being the token. TTL bounds validity; renewal is policy-limited and not a promise of immortality. Leases track issued dynamic secrets so they can be renewed or revoked, including at the underlying system.

**Do and check:** Draw issue, expiry, renewal denial and revocation for a fake database credential. Distinguish token expiry from a separately leased secret's lifecycle.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/vault/docs/concepts). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — 5a–5h and 6a–6b / Secrets engines and encryption

**Question:** What decision does this part of the blueprint help you make?

A static key/value secret is stored data; a dynamic engine issues credentials under a configured backend role. Transit offers cryptographic operations without becoming your application database. Response wrapping limits initial secret delivery with a separate short-lived token. Key rotation and credential rotation solve different problems; old ciphertext may still need old key versions.

**Do and check:** Choose KV, dynamic database credentials or transit for three needs: fixed vendor key, temporary SQL access and application encryption. Explain the revocation owner for each.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/vault/docs/secrets). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — 7a–7c / Encryption, sealing and environment

**Question:** What decision does this part of the blueprint help you make?

Vault encrypts stored data behind a barrier. Unsealing enables the server to use its key material; it is not a user login. Environment variables choose address, namespace/context or authentication details and can leak secrets through process/debug outputs. Never place production tokens into tutorials.

**Do and check:** Explain sealed versus unauthorized versus unreachable using a three-row symptom table. Identify what evidence differentiates them before attempting a fix.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/vault/docs/concepts/seal). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — 8a–8e / Architecture and operations

**Question:** What decision does this part of the blueprint help you make?

Storage backends, clustering and recovery determine availability and recovery boundaries. Shamir key shares distribute unseal responsibility; auto-unseal introduces another trusted key service. Disaster-recovery replication and performance replication have different purposes and product availability. Self-managed and HashiCorp-managed deployments distribute operational responsibility differently.

**Do and check:** Design a paper recovery exercise for loss of one server versus loss of a region. State which data, keys and access paths must remain recoverable.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/vault/docs). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 6 — 9a–9b / Application integration

**Question:** What decision does this part of the blueprint help you make?

Vault Agent can authenticate, renew and render secrets for an application. Vault Secrets Operator integrates through Kubernetes resources and controller identity. Copying secrets into Kubernetes changes the exposure/storage boundary; neither integration absolves the application from reloading changed credentials and handling revocation.

**Do and check:** Compare file templating with operator synchronization. Decide how an inference process notices credential rotation without logging the secret.

**Primary reading:** [official blueprint/technical reference](https://developer.hashicorp.com/vault/docs/agent-and-proxy). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional inference worker needs a database connection for ten minutes. Give it workload authentication and a narrow role that issues short-lived database credentials. It renews only if still authorized and stops/reconnects cleanly when renewal fails. This limits standing credential lifetime; a shared static password in every container has a larger revocation blast radius.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now the database engine cannot issue dynamic credentials. Do not pretend wrapping a static password makes it dynamic. Use controlled KV delivery, external rotation and application reload, with explicit ownership of database-side revocation. Test loss of Vault connectivity without assuming cached credentials last forever.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Successful login, failing dependency**

A worker authenticates correctly and can read a static database password from KV. Its token renewal is denied at minute eight; the token expires at minute ten. The team claims this automatically revokes the database password and suggests switching to transit to store it longer. Explain the three confusions and choose a safer lifecycle plan.

<a id="q1"></a>
**[Q1](#answer-q1) — Does unsealing Vault authorize every client?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — Is rotating a transit key the same as re-encrypting all old data?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Use a paper timeline: token issued at t=0, secret lease expires at t=10, renewal denied at t=8. Predict application behavior and database invalidation. Optional local dev-mode study is only for a separately approved existing disposable setup: dev mode is insecure, in-memory and not a production pattern. No server, listener or root token is created by this guide.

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
**[Mixed-stage answer](#mixed-case):** Authentication and policy authorize Vault operations only while the token is valid. A password stored as a static KV value is not automatically a leased dynamic database credential; expiring the Vault token need not invalidate that password at the database. Transit performs cryptographic operations, not indefinite password storage or database-side revocation. Prefer a supported dynamic-credential engine with explicit lease/revocation behavior when appropriate, or assign external static-password rotation/revocation and application reload ownership. On renewal denial, stop assuming future access and handle expiry safely; never extend authority by substituting a root token.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. It unlocks server operation; clients still need authentication and policy authorization.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. New encryptions can use a new key version while old ciphertext remains tied to earlier versions; plan deliberate rewrap/retention behavior.

## Cross-roadmap retrieval

[KCA](../../LinuxFoundation/KCA/README.md) governs Kubernetes objects; [CCSP](../../Security/CCSP/README.md) expands key ownership and cloud responsibility.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
