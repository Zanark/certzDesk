# From “the site is down” to a defensible diagnosis

## Local prerequisite capsule

A **computer** runs instructions; **hardware** is its physical equipment. An **operating system (OS)** manages memory, files, users and running programs. A **process** is a running program; a file on disk is not necessarily running. A **client** asks a **server** for a service across a network. An **IP address** identifies a network endpoint; **DNS** translates a name into an address. A **port** distinguishes services at an endpoint. **TCP** supplies an ordered, reliable byte stream, but does not guarantee that the application is healthy.

A **permission** authorizes an action on a resource. **Authentication** checks who you are; **authorization** checks what you may do. **Backup** is a recoverable copy, not merely a second icon pointing to the same file. **Troubleshooting** tests competing explanations with observations, one controlled change at a time.

Returning after a break? Sketch client → DNS → network → server → application → storage. Say which component could explain “name fails but known address works.” Expected: DNS is a candidate, not proven until name resolution is checked. An application can also route differently by hostname.

## Actual course-to-outcome map

Source: [current six-course list](https://www.coursera.org/professional-certificates/google-it-support), checked 2026-12-13. Outcomes and local artifacts below are original teaching translations, not the platform's grading rubric.

| Course | Learn and explain | Local evidence |
|---|---|---|
| 1. [Technical Support Fundamentals](https://www.coursera.org/learn/technical-support-fundamentals) | Hardware/software roles, binary representation, customer-oriented diagnosis | Separate symptom, scope, hypothesis and safe next test for ticket T1 |
| 2. [The Bits and Bytes of Computer Networking](https://www.coursera.org/learn/computer-networking) | Network layers, addressing, DNS, transport and connectivity failures | Label each hop in T1; do not call a successful DNS lookup “network healthy” |
| 3. [Operating Systems and You: Becoming a Power User](https://www.coursera.org/learn/os-power-user) | Files, users, permissions, processes, packages and OS inspection | Explain T2's permission failure without granting administrator access |
| 4. [System Administration and IT Infrastructure Services](https://www.coursera.org/learn/system-administration-it-infrastructure-services) | Shared services, directory administration, infrastructure and recovery | Write an owner-approved backup/restore check, recovery order and rollback |
| 5. [IT Security: Defense against the digital dark arts](https://www.coursera.org/learn/it-security) | Threats, cryptography, authentication and layered safeguards | Minimize T2's access and avoid exposing logs or credentials |
| 6. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional skills inventory, job plan, resume and interview practice | Explain one truthful troubleshooting example; no fabricated work experience |

Use one to three weeks per technical stage initially, then revisit the estimate. The programme's public duration is a marketing pace, not a reason to rush permissions or recovery.

## Starter fixture: a fictional support queue

No commands need to run. Read these records as supplied observations, not live systems.

```text
policy:
  Analyst may read sanitized diagnostics; service owner approves changes.
  Never disable security or grant broad access as a diagnostic shortcut.
  A successful fix requires the original user workflow and a rollback plan.

T1 at 09:00: two users on Office-A cannot open portal.example.test by name.
  Office-A DNS result: SERVFAIL
  Office-B DNS result: 192.0.2.40
  Office-B HTTPS request to portal.example.test: 200
  Office-A known-address connection test to 192.0.2.40: TCP connected
T2 at 09:05: user Mira cannot read team-report.csv.
  Mira groups: analysts
  file reader groups: finance
  report contains payroll; analyst entitlement is not approved.
T3: last backup finished yesterday; no restore has been attempted.
```

`.test` and `192.0.2.0/24` are documentation fixtures, not targets to contact.

## Annotated worked example

1. **Clarify scope:** T1 is not “the internet is down.” It affects a named workflow and a location; Office-B has a successful application observation.
2. **Locate the failing step:** Office-A returns SERVFAIL before the client can use the normal name. A TCP connection to the supplied address narrows the search but does not prove HTTPS, certificates or application routing.
3. **Choose the smallest next evidence:** compare Office-A's configured resolver and sanitized resolver health with Office-B. Ask the owner about recent DNS changes. Do not replace corporate DNS with an arbitrary public resolver.
4. **Proposed intermediate record:** `candidate=Office-A DNS path; support=SERVFAIL plus other-location success; not_proven=server healthy for every path; next=owner reviews resolver`.
5. **Validate a permitted repair:** after owner-approved DNS recovery, repeat resolution and the original HTTPS workflow from Office-A. Record time, result, affected scope and how the change would be reversed. Without that retest, mark the ticket unresolved.

For T2, “add analysts to finance” would be a security failure. Expected outcome is an entitlement review or redacted report through the data owner, not a technically convenient permission change. For T3, a completed backup job is evidence of copying, not proof of recoverability; request an authorized isolated restore test.

## Changed-condition retry

**Only change:** Office-A now resolves the name correctly, but HTTPS returns 403; Office-B still returns 200. All authority rules remain.

**Try before reading:** which part of the old diagnosis no longer holds?

**Explained answer:** current name resolution is working for the observed test. A 403 means an application/access layer refused this request; it does not prove a firewall block. Compare identity, group membership, request path and location policy using sanitized evidence. Do not keep changing DNS because it was broken yesterday. Do not bypass an access rule to obtain a 200.

## Cumulative mixed-stage exercise

Combine T1–T3 into a one-page handoff: dependency sketch, separate ticket hypotheses, authorized owners, minimum tests, privacy precautions, restore evidence and rollback. Then add **a new fictional requirement:** payroll recovery must finish within four hours. Estimate whether yesterday's untested backup can support that promise.

**Expected answer:** the four-hour target cannot be confirmed from a successful backup alone. Require an isolated restoration measurement, required keys/access, application consistency and the most recent restorable point. Keep T1's DNS observation separate from T2's entitlement boundary. A credible “not yet verified” is better than a false closure.

## Retrieval, readiness and days 1/7/30

- **Day 1, closed book:** redraw the request path and explain authentication versus authorization. Rebuild T1's intermediate record.
- **Day 7:** retry the 403 case without seeing the worked solution. Explain why direct-address success does not prove the named HTTPS workflow.
- **Day 30:** repeat the cumulative handoff with only the fixture. Add a new failure location and defend one low-risk next test.
- **Question:** Does a backup job marked complete establish a four-hour recovery? **Answer:** no; restoration and dependencies need measurement.
- **Question:** Does a permission error authorize more privilege? **Answer:** no; the data owner controls entitlement.

Keep the original attempt, correction and one-paragraph explanation. Move on when you can distinguish observation from inference, preserve access boundaries and reproduce the changed case without prompts. These local checks are not Coursera assessment passes or exam readiness.
