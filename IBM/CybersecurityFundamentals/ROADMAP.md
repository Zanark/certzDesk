# Learning roadmap — Cybersecurity Fundamentals

[Award, price and access](README.md) | [Source register](SOURCES.md)

> Award type: **digital_badge**. This is an original teaching route based on the public
> scope cited below, not an exam dump or a substitute for issuer-required assessment.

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
    R01["Zero-to-start and returning-reader refresh"]
    R02["Local prerequisite bridge — one concrete model"]
    R03["Public skills/outcomes → substantive teaching"]
    R04["Stage 1 — Threats, actors and attack patterns"]
    R05["Stage 2 — Social engineering and case studies"]
    R06["Stage 3 — Strategies, cryptography and prevention"]
    R07["Stage 4 — Detection, threat intelligence and analysis"]
    R08["Stage 5 — Response, recovery and vulnerability management"]
    R09["Annotated worked scenario — reason before choosing a tool"]
    R10["Changed-condition retry — do not memorize the first answer"]
    R11["Practice with explained feedback"]
    R12["Safe no-spend practice and actual award boundary"]
    R13["Revision system — recall, repair, transfer"]
    R14["Readiness and handoff"]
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
    R14 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#zero-to-start-and-returning-reader-refresh"
    click R02 "#local-prerequisite-bridge--one-concrete-model"
    click R03 "#public-skillsoutcomes--substantive-teaching"
    click R04 "#stage-1--threats-actors-and-attack-patterns"
    click R05 "#stage-2--social-engineering-and-case-studies"
    click R06 "#stage-3--strategies-cryptography-and-prevention"
    click R07 "#stage-4--detection-threat-intelligence-and-analysis"
    click R08 "#stage-5--response-recovery-and-vulnerability-management"
    click R09 "#annotated-worked-scenario--reason-before-choosing-a-tool"
    click R10 "#changed-condition-retry--do-not-memorize-the-first-answer"
    click R11 "#practice-with-explained-feedback"
    click R12 "#safe-no-spend-practice-and-actual-award-boundary"
    click R13 "#revision-system--recall-repair-transfer"
    click R14 "#readiness-and-handoff"
```

**Text route and direct section links:**

1. [Zero-to-start and returning-reader refresh](#zero-to-start-and-returning-reader-refresh)
2. [Local prerequisite bridge — one concrete model](#local-prerequisite-bridge--one-concrete-model)
3. [Public skills/outcomes → substantive teaching](#public-skillsoutcomes--substantive-teaching)
4. [Stage 1 — Threats, actors and attack patterns](#stage-1--threats-actors-and-attack-patterns)
5. [Stage 2 — Social engineering and case studies](#stage-2--social-engineering-and-case-studies)
6. [Stage 3 — Strategies, cryptography and prevention](#stage-3--strategies-cryptography-and-prevention)
7. [Stage 4 — Detection, threat intelligence and analysis](#stage-4--detection-threat-intelligence-and-analysis)
8. [Stage 5 — Response, recovery and vulnerability management](#stage-5--response-recovery-and-vulnerability-management)
9. [Annotated worked scenario — reason before choosing a tool](#annotated-worked-scenario--reason-before-choosing-a-tool)
10. [Changed-condition retry — do not memorize the first answer](#changed-condition-retry--do-not-memorize-the-first-answer)
11. [Practice with explained feedback](#practice-with-explained-feedback)
12. [Safe no-spend practice and actual award boundary](#safe-no-spend-practice-and-actual-award-boundary)
13. [Revision system — recall, repair, transfer](#revision-system--recall-repair-transfer)
14. [Readiness and handoff](#readiness-and-handoff)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Zero-to-start and returning-reader refresh

Registered adult learners age 18+ have a named route; a separate school/educator route exists. An asset is something valuable; a threat can cause harm; a vulnerability is a weakness; risk considers likelihood and consequence.

- **Confidentiality:** only authorized parties can read data.
- **Integrity:** data and behavior are not altered without authorization.
- **Availability:** authorized use remains possible.
- **Cryptography:** mathematical protection of information using well-defined algorithms and keys.
- **Incident response:** organized handling of suspected or actual compromise.
- **Authentication (authn):** checking presented identity evidence, such as a valid login or token. Accepting a credential does not prove its holder is the intended person.
- **Authorization (authz):** deciding whether that identity may perform this operation on this resource.
- **Service account:** an identity used by software, rather than a person's interactive login.
- **Service token:** a credential software presents to act as a service identity; its scope, expiry and validity determine what it can authorize.
- **Bearer token:** a token whose possession can be sufficient to use it while valid, subject to the service's other checks. A stolen bearer token may be usable by its new holder.
- **TLS:** Transport Layer Security; protects data in transit and normally authenticates the server. It does not by itself establish the client's right to each operation.
- **Encryption at rest:** protection of stored data; an application with the proper keys can decrypt it when serving an accepted request.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

Use a fictional notes service. Its `notes-reader` service account has a
**nonexistent teaching placeholder**, `TOKEN-EXAMPLE-NOT-VALID`, representing a
bearer token scoped to **read N1 only**. Never substitute or disclose a real token.

```text
Caller presents token -> TLS-protected connection -> service validates token
                     -> service checks operation + note ID -> permitted read or denial
```

| Token holder / request | Authentication result in this simplified fixture | Authorization and outcome |
| --- | --- | --- |
| Intended assistant holds the valid token; requests `read N1` | Accepted as `notes-reader` | Allowed; return N1 |
| Same assistant requests `write N1` | Accepted as `notes-reader` | Denied; token has no write permission |
| An unintended holder obtains that same still-valid bearer token; requests `read N1` | May also be accepted as `notes-reader` | May be allowed unless additional controls block it; the credential was compromised |

**Why encryption does not fix the last row:** TLS can protect the unintended
holder's connection too. The service decrypts its stored N1 data to fulfill what
looks like a permitted read, then sends it over that connection. Neither a sound
TLS connection nor encrypted storage tells the service that this token was
stolen. Token revocation/expiry, appropriate binding or other identity controls,
narrow authorization and detection address that different problem.

**Teach-back:** A valid read-only token is presented for `write N1`. Which check
must reject it, and does switching on disk encryption change the permission?

**Feedback:** Authorization rejects the write even after authentication succeeds.
Disk encryption protects stored bytes; it does not add or remove the account's
write permission. Backups address recovery after loss and are a separate control.

If a prerequisite still feels unfamiliar, repeat this miniature example with three
new fictional records before proceeding. The linked provider lessons deepen the
topic; they are not a replacement for understanding these local starting terms.

## Public skills/outcomes → substantive teaching

The rows summarize the issuer's public outcomes/skills in original wording. They are
not invented exam percentages. Read the source register for hidden-syllabus/detail-page limits.
The first source below supplies the award/scope; additional official manuals or course
pages in [SOURCES.md](SOURCES.md) support implementation context.

| Public skill/outcome group | Local teaching | Readiness evidence | Official entry |
| --- | --- | --- | --- |
| Threats, actors and attack patterns | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD) |
| Social engineering and case studies | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD) |
| Strategies, cryptography and prevention | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD) |
| Detection, threat intelligence and analysis | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD) |
| Response, recovery and vulnerability management | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD) |

## Stage 1 — Threats, actors and attack patterns

**Why it works:** Different actors have different motives, capabilities and targets. Separate the weakness, attack method and business impact so mitigations address the actual problem.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Describe a fictional stolen password as credential compromise, not proof that encryption was broken.

**Expected evidence and feedback:** The proposed defense addresses identity and session control rather than only stronger disk encryption.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Social engineering and case studies

**Why it works:** Attackers exploit trust, urgency and routine. Verify requests through a known independent channel and treat unexpected approval prompts as suspicious.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Review a fictional urgent request to change a service's payment destination.

**Expected evidence and feedback:** Do not use the contact details inside the suspicious message as the sole verification route.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — Strategies, cryptography and prevention

**Why it works:** Use least privilege, secure configuration, updates and appropriate encryption together. Encryption protects particular data states; it does not prevent an authorized but compromised account from misusing decrypted data.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Place authentication, authorization, transport encryption and backups on a service diagram.

**Expected evidence and feedback:** Each control has a stated threat and a remaining limitation.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Detection, threat intelligence and analysis

**Why it works:** Monitor meaningful signals and correlate them with context. Threat intelligence can prioritize investigation, but an indicator match is not automatically proof of compromise.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Compare an unusual sign-in with known travel and the device/session history.

**Expected evidence and feedback:** Preserve uncertainty and investigate corroborating evidence rather than declaring guilt from a single alert.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Response, recovery and vulnerability management

**Why it works:** Contain harm, preserve relevant evidence, remove the cause, restore safely and learn from the event. Remediation and recovery are related but different goals.

**Primary study:** [Issuer learning route / relevant official manual](https://skills.yourlearning.ibm.com/activity/ILB-DNRPWDGQGMMY7GGD).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Order session revocation, scope investigation, credential rotation and verified restoration for a fictional account incident.

**Expected evidence and feedback:** Restoration includes checking the attacker no longer has access, not only that the login page responds.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

The fictional AI assistant above should read N1, not modify notes. Suppose its
still-valid bearer token was accidentally recorded in a public log. A second
holder can potentially present that credential and request `read N1`; the
service's successful authentication identifies the **credential's account**, not
the holder's legitimacy. A request to `write N1` should still fail authorization
because the token is read-only. Thus narrow permissions limit harm but do not
make token disclosure harmless.

The defensive response is to revoke the exposed token, preserve a safe incident
record **without copying the secret**, inspect the account's allowed scope and
use history, issue a replacement through the approved mechanism, and stop token
logging. Confirm the revoked token no longer works and the replacement supports
only the intended operation. This is an explanatory scenario, not an instruction
to test credentials against a real service.

The rejected shortcut is "the database is encrypted, so no response is needed."
The service normally decrypts N1 for authorized reads; a compromised accepted
token can misuse that normal path. Likewise, TLS can protect an unauthorized
holder's traffic without detecting that the bearer credential was stolen.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now the token has no observed use, but audit logs cover only six hours. State 'no misuse observed in available logs', not 'no misuse occurred'. Rotate and investigate according to policy while documenting the evidence window. The changed logging condition changes confidence, even though the same containment action is sensible.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does TLS stop an attacker with a stolen valid token?

**Explained answer:** Not by itself. TLS protects transport; identity/session controls and authorization determine what the bearer can do.

### Question 2

Why separate restoration from eradication?

**Explained answer:** A working service may still contain attacker access. Recovery must verify safe operation after the underlying exposure is addressed.

## Safe no-spend practice and actual award boundary

The tasks above can be done with a notebook or ordinary text editor using fictional
data. They require no installations, account creation, API calls, bookings, uploads,
public repository, deployment or payment. A protocol transcript or pipeline diagram
is a design exercise, not proof that code ran.

If you later choose hands-on practice, use a separately authorized disposable local
fixture and confirm every external service's quotas/fees first. Do not add a card,
create cloud resources, expose local tunnels, execute generated code or publish a
Space simply because a lesson demonstrates it. A mock does not replace an issuer's
mandatory practical assignment; see [README.md](README.md) for this award's conditions.

## Revision system — recall, repair, transfer

- **Same session:** close this guide and redraw the worked example from memory.
  Explain why the tempting shortcut fails. Check against the explanation and correct
  the specific missing step rather than rereading everything.
- **Next day:** define the local vocabulary without looking; redo Stage 2's task with
  new fictional inputs. Mark each answer correct, incomplete or incorrect.
- **Day 3-4:** retry the changed-condition scenario. State which assumption changed,
  what evidence now matters and why the original answer is no longer sufficient.
- **Day 7:** interleave one question from this route with one from the linked next route.
  Rebuild each route's prerequisites locally instead of assuming retained memory.
- **After a longer break:** start again with this page's vocabulary and one scenario.
  Use the error log to select weak stages; reset the schedule after substantial gaps.

In your private study notes record the misunderstood idea, the wrong causal assumption,
the corrected explanation and a new test example. Do not save live exam questions or
proprietary assessment content. Schedule dates are suggestions, not a claim of mastery.

## Readiness and handoff

Proceed to issuer assessment only when you can explain each mapped skill, reproduce
the worked decision, solve the changed-condition retry and answer the practice
questions on two separated occasions. For practical awards, also meet the issuer's
actual submission requirements; this self-check does not replace them.

Complete IBM Cybersecurity Fundamentals and pass the end-of-course assessment with at least 80%. This is a free digital learning badge, not a professional security certification.

Build the network foundation in [Cisco Networking Basics](../../Cisco/NetworkingBasics/README.md); apply the boundaries in [advanced MCP](../../Anthropic/MCPAdvanced/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
