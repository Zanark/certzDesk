# Learning roadmap — Networking Basics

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
    R04["Stage 1 — Network types, devices and standards"]
    R05["Stage 2 — Media, cabling and wireless access"]
    R06["Stage 3 — IPv4 addresses, subnets and forwarding"]
    R07["Stage 4 — Transport and application services"]
    R08["Stage 5 — Home wireless practice and end-to-end diagnosis"]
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
    click R04 "#stage-1--network-types-devices-and-standards"
    click R05 "#stage-2--media-cabling-and-wireless-access"
    click R06 "#stage-3--ipv4-addresses-subnets-and-forwarding"
    click R07 "#stage-4--transport-and-application-services"
    click R08 "#stage-5--home-wireless-practice-and-end-to-end-diagnosis"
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
4. [Stage 1 — Network types, devices and standards](#stage-1--network-types-devices-and-standards)
5. [Stage 2 — Media, cabling and wireless access](#stage-2--media-cabling-and-wireless-access)
6. [Stage 3 — IPv4 addresses, subnets and forwarding](#stage-3--ipv4-addresses-subnets-and-forwarding)
7. [Stage 4 — Transport and application services](#stage-4--transport-and-application-services)
8. [Stage 5 — Home wireless practice and end-to-end diagnosis](#stage-5--home-wireless-practice-and-end-to-end-diagnosis)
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

No formal prerequisite credential is stated. A network connects devices so they can exchange data; a protocol is an agreed message format and behavior. Begin with two fictional computers and one service rather than a real cloud deployment.

- **IP address:** a logical address used to route packets.
- **Subnet:** an address range whose prefix identifies the network portion.
- **Router:** a device forwarding packets between networks.
- **TCP:** a reliable ordered transport with connection state.
- **UDP:** a datagram transport without TCP's delivery/order guarantees.
- **DNS:** a naming system resolving service names to records.
- **TLS:** Transport Layer Security, protecting a connection's confidentiality/integrity and normally authenticating the server.

Before continuing, explain three terms in your own words and draw one arrow showing
which component supplies information to which other component. If that is difficult,
read the relevant definitions again and use the worked example to anchor each term.
Do not assume finishing a different roadmap means remembering this one.

## Local prerequisite bridge — one concrete model

Use a fictional portal with user, document and action as three separate inputs. Authentication checks the user; authorization checks whether that user may read that document or perform that action. For a data question, a record describes one case and a sample contains only some cases. Both security and analysis need explicit scope: an authorized view may omit other users' data, and a sampled view may omit failures. Do not infer universal access or a population-wide conclusion from one successful example.

```text
Question or request -> identity and scope -> validated relevant evidence -> bounded conclusion/action
```

**Teach-back:** If one user can log in, have you proven every user can access every document?

**Feedback:** No. Login demonstrates one authentication case. Authorization differs by document/action, and availability may differ by user, region or time.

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
| Network types, devices and standards | Stage 1 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/networking-basics) |
| Media, cabling and wireless access | Stage 2 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/networking-basics) |
| IPv4 addresses, subnets and forwarding | Stage 3 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/networking-basics) |
| Transport and application services | Stage 4 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/networking-basics) |
| Home wireless practice and end-to-end diagnosis | Stage 5 | Its concrete task and expected evidence below | [Official learning route](https://www.netacad.com/courses/networking-basics) |

## Stage 1 — Network types, devices and standards

**Why it works:** A local network connects nearby devices; wider networks connect separate networks. Switches forward local-link traffic, routers connect IP networks, and shared standards allow independently built systems to communicate.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/networking-basics).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Draw a laptop, local switch/wireless access point, router and remote policy service.

**Expected evidence and feedback:** Distinguish local connectivity from reaching the remote service; one successful Wi-Fi connection is not end-to-end availability.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 2 — Media, cabling and wireless access

**Why it works:** A physical or wireless medium carries signals. Range, interference, link quality and configuration affect delivery before an application sees a request. Encryption on a wireless link is not the same as end-to-end HTTPS.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/networking-basics).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Compare a weak wireless signal with a healthy cable in a fictional home network; list what each observation can establish.

**Expected evidence and feedback:** A working physical link does not prove DNS, routing, application health or authorization.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 3 — IPv4 addresses, subnets and forwarding

**Why it works:** An IPv4 address has 32 bits. A /24 prefix fixes 24 network bits, leaving 8 host bits. In a conventional /24, 256 addresses include a network address and broadcast address; the remaining host addresses are distinct endpoints.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/networking-basics).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Place 192.168.10.10/24 and 192.168.10.20/24 together, then move the service to 192.168.20.20/24.

**Expected evidence and feedback:** The first pair is in the same subnet; the moved service needs routing through an appropriate gateway. Merely changing DNS does not create that route.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 4 — Transport and application services

**Why it works:** TCP provides ordered reliable bytes, while UDP sends datagrams without those guarantees. Ports identify service endpoints on a host. DNS names a destination; it does not prove that destination is reachable or its application correct.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/networking-basics).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Trace name resolution, IP routing, transport connection and an HTTPS request to a fictional AI endpoint.

**Expected evidence and feedback:** Locate a DNS failure separately from a blocked port, TLS validation failure or application error.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Stage 5 — Home wireless practice and end-to-end diagnosis

**Why it works:** The badge describes home-network practice and Packet Tracer activities. Use the actual course's authorized activities when pursuing the award; first learn to test layers without changing unrelated settings.

**Primary study:** [Issuer learning route / relevant official manual](https://www.netacad.com/courses/networking-basics).
Use this stage's named topics to select the matching lessons; signed-in lesson
details and any direct-link limits are disclosed in the source register.

**Try before reading the checkpoint:** Create a paper troubleshooting tree: link, local address/gateway, name resolution, remote path, transport and application result.

**Expected evidence and feedback:** A failed application request is not automatically a routing failure. Record the observed failing layer before proposing a change.
If your explanation skips a condition or boundary, redraw the flow with inputs and outputs,
then repeat this task using different fictional names. Memorizing the term is not the same as making the decision.

## Annotated worked scenario — reason before choosing a tool

A fictional laptop at 192.168.10.10/24 calls a policy service by name. First resolve the name, then compare the resolved address with the local subnet. A remote address requires the gateway; TCP must reach the service port; TLS must validate the server; the application must authorize the user. These are separate checks. A successful Wi-Fi association proves only an early layer, not that the policy answer is available or safe.

**Annotation:** identify the requirement, evidence used, decision, rejected shortcut and
remaining limitation. Those five labels make the causal chain visible: a different
requirement or source should sometimes lead to a different decision.

## Changed-condition retry — do not memorize the first answer

Cover the explanation, change the scenario as described, and decide what must change
before comparing with this answer:

Now DNS returns the correct remote address, but the service port is blocked by a network rule. Repeatedly changing DNS cannot repair the blocked transport. Identify the specific path/port and seek the narrowly authorized rule change; do not disable all filtering. If the port later opens but returns an unauthorized response, move diagnosis to application identity rather than continuing to widen network access.

**Self-check:** name the changed assumption, the failure of the original design under
that assumption, and the smallest justified correction. A different tool name without
an explanation of the failure is not a complete retry.

## Practice with explained feedback

### Question 1

Does DNS resolution prove the AI service is healthy?

**Explained answer:** No. It establishes a name-to-record result. Routing, transport, TLS and application checks can still fail independently.

### Question 2

Are 192.168.10.10/24 and 192.168.20.20/24 in the same subnet?

**Explained answer:** No. The first 24 bits differ. A configured route/gateway is needed between those subnets; matching the final octet is irrelevant.

### Question 3

Does a free student-level badge include CCNA certification?

**Explained answer:** No. The badge recognizes this course/exam. Professional certifications are separate programmes with separate requirements and prices.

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

Cisco's issuer page requires 70% on the comprehensive Networking Academy exam and describes successful course completion as a student-level credential. It explicitly lists Cost Free. The public description mentions up to 13 Packet Tracer activities; completion of this paper roadmap is not an issuer lab or badge.

Next: [Cisco Data Science](../IntroductionDataScience/README.md), [IBM Cybersecurity](../../IBM/CybersecurityFundamentals/README.md), then protocol-level integration with [MCP](../../Anthropic/MCPIntroduction/README.md).
Carry forward a short glossary, one design decision, one failure case and one unresolved
question. Refresh them before the next roadmap. No job offer, accreditation, exam pass
or production competence is guaranteed by finishing these documents.
