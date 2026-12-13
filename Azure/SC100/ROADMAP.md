# SC-100: protect business outcomes, not a product checklist

[Entry](README.md) · [Sources](SOURCES.md)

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
    R01["Stage 0: a local security refresher"]
    R02["Stage 1: best practices and business priorities"]
    R03["Stage 2: operations, identity, privileged access and compliance"]
    R04["Stage 3: infrastructure posture and network boundaries"]
    R05["Stage 4: applications, productivity and data"]
    R06["Blueprint-to-teaching map"]
    R07["Worked example: an assistant that can read confidential files"]
    R08["Revision, pacing and safe readiness"]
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
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#stage-0-a-local-security-refresher"
    click R02 "#stage-1-best-practices-and-business-priorities"
    click R03 "#stage-2-operations-identity-privileged-access-and-compliance"
    click R04 "#stage-3-infrastructure-posture-and-network-boundaries"
    click R05 "#stage-4-applications-productivity-and-data"
    click R06 "#blueprint-to-teaching-map"
    click R07 "#worked-example-an-assistant-that-can-read-confidential-files"
    click R08 "#revision-pacing-and-safe-readiness"
```

**Text route and direct section links:**

1. [Stage 0: a local security refresher](#stage-0-a-local-security-refresher)
2. [Stage 1: best practices and business priorities](#stage-1-best-practices-and-business-priorities)
3. [Stage 2: operations, identity, privileged access and compliance](#stage-2-operations-identity-privileged-access-and-compliance)
4. [Stage 3: infrastructure posture and network boundaries](#stage-3-infrastructure-posture-and-network-boundaries)
5. [Stage 4: applications, productivity and data](#stage-4-applications-productivity-and-data)
6. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
7. [Worked example: an assistant that can read confidential files](#worked-example-an-assistant-that-can-read-confidential-files)
8. [Revision, pacing and safe readiness](#revision-pacing-and-safe-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Stage 0: a local security refresher

An **asset** has business value; a **threat** could harm it; a **vulnerability** is a weakness; a **control** reduces risk. Risk combines likelihood and impact, not merely a scanner count. Confidentiality limits disclosure, integrity protects correctness, availability protects timely use.

**Zero Trust** means verify explicitly, use least privilege and assume breach. It does not mean “trust nothing so nobody can work.” Authentication verifies who; authorization checks permitted actions. A **privileged** account can make unusually damaging changes. A **workload identity** represents software, including an agent. **Governance** assigns decisions, ownership and evidence over time.

Exercise: a backup exists but attackers can delete it using the same account as production. What is missing? **Answer:** an independent protection/control boundary and a tested recovery process; the existence of a copy alone does not establish resilience.

Use the [live study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100) and its official study resources alongside the [SC-100 course outline](https://learn.microsoft.com/en-us/training/courses/sc-100t00). Course descriptions can lag credential changes; current award prerequisites come from the credential page.

## Stage 1: best practices and business priorities

Primary reading: [Zero Trust Guidance Center](https://learn.microsoft.com/en-us/security/zero-trust/) for principles and business/technology entry points; [MCRA](https://learn.microsoft.com/en-us/security/cybersecurity-reference-architecture/mcra) for end-to-end capability relationships. Use these references to challenge the control coverage in Stages 2–4.

Identify critical business journeys, rank loss scenarios and assign accountable owners before selecting tools. A ransomware design must protect administrative access, prevent easy destruction of recovery copies, and rehearse isolated restore. Patch prioritization uses exposure and business impact, with emergency and rollback processes.

MCRA, Microsoft's Cybersecurity Reference Architectures, organizes capabilities; MCSB, the Microsoft Cloud Security Benchmark, supplies control guidance. They are references, not certifications or proof of compliance. Map insider, external and supply-chain threats to prevention, detection, response and recovery. Include AI-specific data access, model/tool boundaries and ownership rather than treating AI as an exemption.

**CAF**, the **Cloud Adoption Framework for Azure**, structures organizational cloud adoption and governance: who owns platforms, how subscriptions are organized, and which baseline policies apply. **WAF** here means the **Azure Well-Architected Framework**, which reviews a particular workload's quality, such as reliability, security and operational practices. A **landing zone** is a prepared cloud foundation with agreed identity, connectivity, management and governance boundaries. In DevSecOps, security checks join the development/delivery lifecycle with owners for failures; a scanning stage that everybody ignores is weak governance.

**Control-choice example:** a fictional clinic needs consistent ownership and permitted deployment regions across ten teams. CAF/landing-zone guidance helps assign platform owners and resource-policy boundaries. Its appointment application must also survive a dependency failure: use a WAF workload review to examine recovery, not just the subscription's policy compliance. These are complementary questions. Neither framework directly blocks packets or replaces an implemented control. Later, “Web Application Firewall” is also abbreviated WAF; that is a filtering product category, **not** this architectural framework.

Deliverable: business priority → threat → control → evidence → owner. Distinguish an AI adoption policy from evidence that an individual AI application obeys it.

## Stage 2: operations, identity, privileged access and compliance

A SIEM collects/correlates security events; XDR correlates detection/response across products; SOAR orchestrates response actions. Microsoft Sentinel and Defender XDR serve related but different roles. Define log sources, centralized auditing including Purview Audit, retention, access and hybrid/multicloud gaps. Map detection coverage against relevant MITRE ATT&CK tactics for enterprise, mobile or industrial systems; a checked box is not a tested detection.

Write an incident workflow: signal → triage → scope → authorized containment → evidence preservation → recovery → lessons. Automation needs bounded permissions and approval for disruptive actions. Test a synthetic benign event only in an authorized environment; this paper route does not run attack simulations.

For people, external users, applications and agents, identify the authority that authenticates them, access policy, resource permissions, lifecycle owner and revocation path. Distinguish B2B collaboration from issuing internal employee identities. Conditional Access evaluates conditions; continuous access evaluation responds to supported changes. Agent identity and conditional access need explicit human oversight and resource limits, not shared human passwords.

Privileged access design includes the enterprise access model, delegated roles, just-in-time privilege, entitlement/access reviews, secure administrative workstations and tenant administration isolation. **Microsoft Entra Privileged Identity Management (PIM)** manages eligible privileged role access, including time-limited activation under configured requirements. Being eligible for a role is different from holding its active permissions continuously; an access review asks whether that eligibility/grant should continue.

**Active Directory Domain Services (AD DS)** is the directory/domain service commonly used for domain-joined Windows environments and authentication protocols such as Kerberos. **Microsoft Entra ID** is a cloud identity service; it is not a drop-in replacement for every AD DS protocol. Hardening AD DS means reducing attack opportunities in that domain environment, for example limiting domain-administrator use and protecting its privileged administration paths. Cloud entitlement management finds excessive grants; it does not automatically make every grant appropriate.

**Control-choice example:** an operator needs to repair one Azure resource group for 30 minutes. Prefer a narrowly scoped eligible role with appropriate PIM activation controls over permanent subscription-wide ownership; activation expiry reduces the time the grant remains usable. A legacy on-premises application's domain service account presents a different problem: granting an Azure role through PIM does not automatically change its AD DS permissions or secure its authentication. Inventory and protect the domain account and its actual access path separately.

Compliance translates an obligation into a scoped control and evidence. Use Purview for relevant information governance, Azure Policy for resource compliance and Defender for Cloud for posture/regulatory views. None automatically certifies legal compliance. Store a requirement, evidence source, owner and review cadence per control.

## Stage 3: infrastructure posture and network boundaries

Posture management asks “what is exposed or misconfigured?” Workload protection detects/prevents threats in running workloads. Defender for Cloud, Secure Score, attack-path/exposure analysis, EASM and Azure Arc provide different evidence and management surfaces. A numerical score can rise while the critical attack path remains open; prioritize the path, not the vanity number.

Define separate baselines for servers, client/mobile devices, IoT and OT/ICS. Include patching, endpoint protection, configuration, local administrator password management with Windows LAPS, ownership and recovery constraints. OT availability/safety can restrict ordinary patch windows; document compensating controls and responsible approval rather than blindly copying desktop policy.

For SaaS, PaaS, IaaS, web, containers, orchestration and AI services, identify customer/provider responsibilities and control points. Container-image checks do not replace runtime or orchestrator protections. Evaluate segmentation, routing and security inspection. Security Service Edge includes controls closer to user/service access: distinguish Entra Internet Access, Microsoft-services protection/cross-tenant behavior, and Entra Private Access to private resources.

Deliverable: one trust-boundary drawing and baseline checklist per workload class. [AZ700](../AZ700/README.md) deepens network mechanics; it is not a formal SC-100 prerequisite.

## Stage 4: applications, productivity and data

For Microsoft 365, distinguish Secure Score posture, Defender for Office 365, Defender for Cloud Apps, Intune device policy and Purview data controls. Copilot access follows data/identity boundaries; adding an AI interface can make existing oversharing easier to exploit.

Threat-model an application using entry points, identities, assets, trust boundaries and misuse paths. Apply secure development standards throughout the lifecycle: dependency integrity, review, testing, secret handling and incident response. Give workload identities minimum resource rights. API management enforces access/traffic policy; an HTTP-aware Web Application Firewall mitigates selected web attacks, not all authorization bugs.

Discover/classify data before protecting it. Encryption at rest and in transit protects different paths; key management and authorized access still matter. Define security for AI input/output, Azure SQL, Synapse, Cosmos DB and Storage, and evaluate relevant Defender for Storage/Databases coverage. Prevent unauthorized retrieval before relying on output filtering.

## Blueprint-to-teaching map

Snapshot **October 21, 2026**; cluster-level paraphrases, not a copied full syllabus. For each live objective record an explainable design and, where required, a future implementation gap.

| Official domain / subskill group | Teaching evidence |
|---|---|
| Best practices/priorities, 20–25%: resiliency against ransomware/attacks | Stage 1: critical assets, secure hybrid/multicloud recovery, privileged access, update strategy; recovery threat table |
| MCRA and MCSB alignment | Stage 1: capability/control mapping, insider/external/supply-chain threats, AI benchmark and Zero Trust; coverage rationale |
| CAF and WAF alignment | Stage 1: secure AI adoption, evaluate/recommend governance, landing zones, DevSecOps; governance decision |
| Operations/identity/compliance, 25–30%: security operations | Stage 2: SIEM/XDR, Purview Audit, centralized hybrid logs, Sentinel/Defender SOAR, incidents/hunting and ATT&CK coverage; workflow |
| Identity/access management | Stage 2: agent identities, SaaS/PaaS/IaaS/hybrid/multicloud access, Entra, external/decentralized identity, modern authentication/CA/CAE, AD DS and secrets; actor matrix |
| Privileged access | Stage 2: enterprise access delegation, PIM/entitlements/reviews, AD DS resilience, tenant admin, cloud entitlements, secure workstations; privileged path |
| Regulatory compliance | Stage 2: requirements to controls, Purview, Policy, Defender benchmarks; evidence register |
| Infrastructure, 25–30%: posture management | Stage 3: Defender/MCSB, Secure Score, hybrid workload protection, Arc, EASM, exposure attack paths/initiatives; prioritized backlog |
| Server/client endpoints | Stage 3: server/mobile/client/IoT baselines, OT/ICS and Defender for IoT, Windows LAPS; differentiated controls |
| SaaS/PaaS/IaaS requirements | Stage 3: baselines, IoT/web/container/orchestrator and AI services; responsibility matrix |
| Network security/SSE | Stage 3: network review, Entra Internet Access including Microsoft/cross-tenant, Entra Private Access; boundary drawing |
| Applications/data, 20–25%: Microsoft 365 | Stage 4: posture, Office/Cloud Apps protection, Intune, Purview and Copilot controls; oversharing assessment |
| Application security | Stage 4: portfolio assessment, threat model, lifecycle/development standards, technology mapping, workload identity, API and WAF; application design |
| Organizational data | Stage 4: discovery/classification, prioritization, encryption/keys, AI data and named Azure stores/Defender protection; data-flow controls |

### Individual-objective traceability

The official outline contains **81 measured-objective bullets** across the 14 groups above, excluding audience, domain summaries and change history. G01 means the first group in that table; `.01` means its first source-order objective. Every ordinal in each inclusive range maps to the linked teaching/artifact and official continuation below. Consult [S3](SOURCES.md) for original wording rather than copying the entire syllabus here.

| Group / objective identifiers | Teaching / artifact | Primary continuation |
|---|---|---|
| G01.01–G01.04 | [Stage 1](#stage-1-best-practices-and-business-priorities): recovery threat table | S3, S4, S8 |
| G02.01–G02.04 | [Stage 1](#stage-1-best-practices-and-business-priorities): benchmark/control mapping | S3, S4, S9 |
| G03.01–G03.05 | [Stage 1](#stage-1-best-practices-and-business-priorities): secure adoption/governance | S3, S4, S8 |
| G04.01–G04.06 | [Stage 2](#stage-2-operations-identity-privileged-access-and-compliance): operations workflow | S3, S4, S9 |
| G05.01–G05.08 | [Stage 2](#stage-2-operations-identity-privileged-access-and-compliance): identity matrix | S3, S4, S8 |
| G06.01–G06.07 | [Stage 2](#stage-2-operations-identity-privileged-access-and-compliance): privileged path | S3, S4, S8 |
| G07.01–G07.04 | [Stage 2](#stage-2-operations-identity-privileged-access-and-compliance): compliance evidence | S3, S4, S9 |
| G08.01–G08.07 | [Stage 3](#stage-3-infrastructure-posture-and-network-boundaries): posture priorities | S3, S4, S9 |
| G09.01–G09.06 | [Stage 3](#stage-3-infrastructure-posture-and-network-boundaries): endpoint/OT baselines | S3, S4, S9 |
| G10.01–G10.06 | [Stage 3](#stage-3-infrastructure-posture-and-network-boundaries): platform responsibilities | S3, S4, S9 |
| G11.01–G11.04 | [Stage 3](#stage-3-infrastructure-posture-and-network-boundaries): SSE boundary diagram | S3, S4, S8 |
| G12.01–G12.05 | [Stage 4](#stage-4-applications-productivity-and-data): Microsoft 365 assessment | S3, S4, S9 |
| G13.01–G13.08 | [Stage 4](#stage-4-applications-productivity-and-data): application threat model | S3, S4, S8 |
| G14.01–G14.07 | [Stage 4](#stage-4-applications-productivity-and-data): classified data controls | S3, S4, S9 |

These are learning pointers, not evidence that every control has been implemented or that every nested resource has been read.

## Worked example: an assistant that can read confidential files

A fictional support assistant should answer public product questions. Its retrieval identity can read HR documents as well.

1. Classify HR documents as out of scope and draw the retrieval trust boundary.
2. Remove HR access at the resource/identity layer; separate indexes or security-trim retrieval using the caller's permitted scope.
3. Keep tool permissions bounded and require approval for consequential actions.
4. Log access decisions without indiscriminately copying confidential prompts into a broadly readable log.
5. Test a denied HR request and an allowed public request using synthetic records. Passing one happy-path answer proves neither privacy nor complete security.

**Retry:** the assistant now performs HR tasks for authorized HR staff. A global block is no longer sufficient or useful. Enforce per-user authorization end to end; define agent identity, delegated authority, review owner and revocation. Test both authorized HR and non-HR callers, including changes in employment/access. Prompt wording cannot replace access control.

**Exercise:** should the highest-volume alert always get the highest priority? **Answer:** no. Business impact, confidence, exposure and asset criticality matter; a low-volume privileged takeover can outrank noisy low-impact events.

**Exercise:** does a high Secure Score prove ransomware recovery? **Answer:** no. Preserve scoped posture evidence, then separately demonstrate an isolated restore and dependency recovery against objectives.

## Revision, pacing and safe readiness

Start each session by redrawing the previous trust boundary and explaining one control's limitation. Revisit after a day, roughly a week and a month; if identity concepts are forgotten, return to Stage 0/2 locally. Complete one capability area per session or split it further; professional experience cannot be compressed into a fixed weekend.

Portfolio: asset/threat/control register, privileged path, identity matrix, logging/detection gaps, compliance evidence, workload baselines, data-flow diagram and incident/recovery tabletop. Mark unimplemented service controls honestly. Use official current practice assessments to diagnose reasoning gaps, not as credential substitutes.

No-spend route: fictional assets and paper tables, no real tenant data, scans, attacks, account creation, trial activation or cloud configuration. This route cannot validate real detection, licensing, conditional access behavior or containment. Those require separately approved environments and product-specific validation.
