# AZ-104 roadmap — operate by hypothesis, verify by evidence

[Home](README.md) · [Azure start](../00_START_HERE.md) · [Shared revision](../REVISION_SYSTEM.md) · [Objective map](SOURCES.md#objective-map)

**Cutoff: 2026-12-12.** Source IDs refer to the [first-party register](SOURCES.md#register). All worked systems, identities, names, times, and example records are fictional. Practice here is **not executed in Azure**.

The recurring example is a community library with a public catalogue, private catalogue data, staff and visiting reviewers, a legacy VM, a containerized image processor, and a recovery requirement. Each milestone changes one requirement so the answer must be reasoned again.

<a id="sequence"></a>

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
    R01["Your route and evidence notebook"]
    R02["Non-negotiable practice boundary"]
    R03["A0 — rebuild the foundations before administering them"]
    R04["A1 — create identities without handing out the whole subscription"]
    R05["A2 — govern a change at the right boundary"]
    R06["A3 — predict the packet path before opening access"]
    R07["A4 — storage is a service, a network boundary, and a recovery problem"]
    R08["A5 — understand a deployment before repeating it"]
    R09["A6 — operate virtual machines as related resources"]
    R10["A7 — containers need images, hosting, identity, and a scale policy"]
    R11["A8 — App Service separates the application from its hosting plan"]
    R12["A9 — prove telemetry exists before interpreting it"]
    R13["A10 — a recoverable backup is more than an enabled checkbox"]
    R14["A11 — cumulative administration, not disconnected product recall"]
    R15["Original questions — attempt without the worked examples"]
    R16["Explained answers — inspect the mechanism"]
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
    click R01 "#your-route-and-evidence-notebook"
    click R02 "#non-negotiable-practice-boundary"
    click R03 "#a0--rebuild-the-foundations-before-administering-them"
    click R04 "#a1--create-identities-without-handing-out-the-whole-subscription"
    click R05 "#a2--govern-a-change-at-the-right-boundary"
    click R06 "#a3--predict-the-packet-path-before-opening-access"
    click R07 "#a4--storage-is-a-service-a-network-boundary-and-a-recovery-problem"
    click R08 "#a5--understand-a-deployment-before-repeating-it"
    click R09 "#a6--operate-virtual-machines-as-related-resources"
    click R10 "#a7--containers-need-images-hosting-identity-and-a-scale-policy"
    click R11 "#a8--app-service-separates-the-application-from-its-hosting-plan"
    click R12 "#a9--prove-telemetry-exists-before-interpreting-it"
    click R13 "#a10--a-recoverable-backup-is-more-than-an-enabled-checkbox"
    click R14 "#a11--cumulative-administration-not-disconnected-product-recall"
    click R15 "#original-questions--attempt-without-the-worked-examples"
    click R16 "#explained-answers--inspect-the-mechanism"
```

**Text route and direct section links:**

1. [Your route and evidence notebook](#your-route-and-evidence-notebook)
2. [Non-negotiable practice boundary](#non-negotiable-practice-boundary)
3. [A0 — rebuild the foundations before administering them](#a0--rebuild-the-foundations-before-administering-them)
4. [A1 — create identities without handing out the whole subscription](#a1--create-identities-without-handing-out-the-whole-subscription)
5. [A2 — govern a change at the right boundary](#a2--govern-a-change-at-the-right-boundary)
6. [A3 — predict the packet path before opening access](#a3--predict-the-packet-path-before-opening-access)
7. [A4 — storage is a service, a network boundary, and a recovery problem](#a4--storage-is-a-service-a-network-boundary-and-a-recovery-problem)
8. [A5 — understand a deployment before repeating it](#a5--understand-a-deployment-before-repeating-it)
9. [A6 — operate virtual machines as related resources](#a6--operate-virtual-machines-as-related-resources)
10. [A7 — containers need images, hosting, identity, and a scale policy](#a7--containers-need-images-hosting-identity-and-a-scale-policy)
11. [A8 — App Service separates the application from its hosting plan](#a8--app-service-separates-the-application-from-its-hosting-plan)
12. [A9 — prove telemetry exists before interpreting it](#a9--prove-telemetry-exists-before-interpreting-it)
13. [A10 — a recoverable backup is more than an enabled checkbox](#a10--a-recoverable-backup-is-more-than-an-enabled-checkbox)
14. [A11 — cumulative administration, not disconnected product recall](#a11--cumulative-administration-not-disconnected-product-recall)
15. [Original questions — attempt without the worked examples](#original-questions--attempt-without-the-worked-examples)
16. [Explained answers — inspect the mechanism](#explained-answers--inspect-the-mechanism)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Your route and evidence notebook

Follow A0 → A1 → A2 → A3 → A4 → A5 → A6 → A7 → A8 → A9 → A10 → A11. Budget several sittings for a milestone if needed; there is no fixed pass-date promise. The sequence is a study recommendation, not Microsoft's formal certification requirements.

For each exercise, record **input/current state → proposed change → predicted result → confirming evidence → rollback/cleanup**. If your prediction fails, write which assumption was false. A completed page is exposure; a correct explanation without notes is retrieval; neither alone proves live operational proficiency.

<a id="safety"></a>
## Non-negotiable practice boundary

All required exercises work with paper and public documentation. Optional portal inspection is permitted only in an **existing explicitly authorized training environment**, viewing settings without changing them. Do not create accounts, attach cards, purchase licenses, activate trials, install tools, execute Azure CLI/PowerShell, deploy templates, launch Cloud Shell, upload real data, assign roles, or start/stop/delete resources to follow this manuscript.

Official labs often require an Azure subscription and actually create resources. Read their architecture, expected results, and cleanup, then simulate them here. The exam-interface sandbox is not a cloud sandbox. Microsoft's free Learn content and references to free exercises/offers do not establish that your account has unlimited free cloud use. [A04–A10, A22]

**Before separately authorized live practice later:** identify owner, tenant, subscription, allowed scope, time limit, price model, quota/region support, exact cleanup and retained-data implications. Budgets **do not stop consumption**; costs typically appear after **8–24 hours**, and budgets are evaluated every **24 hours**. Retained disks, IPs, plans, registry storage, logs, backups, replication, and data transfer can keep costing money after a visible workload stops. Do not change tenant-wide security or delete protected backup data merely to “clean up.” [A19]

For paper practice, cloud cleanup is **none**. Close documentation/portal views and discard only unwanted fictional notes. Any live cleanup instructions below describe the planning you must understand, not actions authorized by this roadmap.

<a id="a0"></a>
## A0 — rebuild the foundations before administering them

**Outcome:** explain a request, its resource boundaries, and a safe management action. No prior Azure reading is assumed.

A **computer** runs instructions and stores information. An **operating system (OS)** manages hardware, files, and programs. A **server** provides a service; a **client** asks for it. A **network** carries messages. An **application** is a useful program; its **data** is the information it reads and writes. **Compute** runs instructions; **storage** preserves information; **networking** connects participants. A **virtual machine (VM)** is a software-defined computer with its own guest OS; **virtualization** shares physical hardware among such environments.

**Azure** is Microsoft's cloud platform. A **resource** is a manageable service instance such as a VM or storage account. A **resource group** groups related resources for lifecycle/management. A **subscription** supplies a management/billing boundary; **management groups** organize subscriptions. A **region** is a geographic Azure deployment area; an **availability zone** is an independently provisioned datacenter grouping within a supported region. Group membership does not determine physical data location.

An **identity** represents a user/application/device. A Microsoft **Entra ID tenant** is an organizational directory instance containing identities and settings. **Authentication** verifies the caller; **authorization** decides permitted actions. A **role assignment** connects identity, permission role, and resource scope.

**IaaS**, infrastructure as a service, leaves guest OS/application operations to you; **PaaS**, platform as a service, manages more runtime infrastructure; **SaaS**, software as a service, provides a finished application. None removes your duty to protect organizational identities and data. A **portal** is a graphical management interface; a **shell** accepts commands. Azure CLI and Azure PowerShell are command-based management tools. ARM, **Azure Resource Manager**, handles Azure resource management; a **template** describes desired resources. **Bicep** is a declarative language for expressing that desired infrastructure.

**Entry diagnostic — close this page and answer:**

1. Draw browser → web application → storage, labelling processing, persistence, and communication.
2. Is an authenticated visitor necessarily allowed to edit the catalogue? Why?
3. If an operator moves a VM to another resource group, has its region necessarily changed?
4. Does shutting down a guest OS prove all associated charges stopped?
5. Does an exam-interface sandbox give you an Azure subscription?

**Expected reasoning:** separate components, authorization, management versus physical placement, retained resources, and exam demonstration versus cloud capacity. If any answer is uncertain, repair with [AZ-900 M0–M2](../AZ900/ROADMAP.md#m0), [identity M5](../AZ900/ROADMAP.md#m5), and [cost M6](../AZ900/ROADMAP.md#m6), then answer again using an online booking system instead of a library. Holding AZ-900 does not waive this gate.

**Official bridge:** read [A04](SOURCES.md#a04), the administrator-prerequisites path. Its modules introduce Cloud Shell and ARM JSON. **JSON (JavaScript Object Notation)** is structured text using property names and values. Do not follow installation/deployment steps here; annotate their purpose and expected evidence on paper.

**Worked example A104-W0:** the library's portal shows subscription `Training`, while a hypothetical command session targets `Production`. The same resource-group name could exist in both. The correct first check is the active account/tenant/subscription/scope, not running the creation again. The official template lab explicitly warns that shell contexts can differ. [A12]

**Changed-condition retry:** now the subscription is correct but a resource is invisible. Check directory selection, subscription filters, scope, and permission before assuming deletion. “I cannot see it” is not proof of nonexistence.

**Gate:** answer all five checks with causal explanations and identify the evidence you would inspect before any change. [Q0](#q0)

<a id="a1"></a>
## A1 — create identities without handing out the whole subscription

**Re-entry:** identity answers “who”; a resource role answers “what action at which scope.” A tenant and subscription are not synonyms. If these blur, revisit [A0](#a0) before [official identity path A05](SOURCES.md#a05).

### Users, groups, licenses, and guests

A **user object** is a directory record for a person. Its properties include identity names, display information, and operational attributes such as department or usage location. A **group** collects identities to simplify access or service assignment. Group purpose, type, and membership method matter; a **dynamic group** computes membership from rules rather than manual inclusion, with feature/licensing constraints.

Creating an identity does not purchase a license or grant every Azure permission. A **license** entitles eligible features/services under an organization's subscription package. Usage location, available entitlements, conflicting assignments, and group membership can affect licensing. Never solve a missing feature by buying a license without authorization.

An **external user/guest** can collaborate using an outside identity. Invitation/redemption establishes a collaboration relationship, not broad authorization. When a project ends, remove the no-longer-needed grants and guest access through the organization's lifecycle process.

**Self-service password reset (SSPR)** lets eligible users recover/unlock their account using registered verification methods and the configured policy. Enabling a scope is not enough: users must be eligible, properly licensed where required, registered, and able to satisfy verification. Password reset and application authorization are different mechanisms.

The fetched SSPR module specifically requires an Entra tenant/package including **P1** and at least an **Authentication Policy Administrator** account for its exercise. That is an exercise prerequisite, not a statement that every SSPR capability or the AZ-104 exam has that exact prerequisite. Do not change production SSPR or branding while learning. [A21]

### Azure resource roles and inheritance

**Azure RBAC** is role-based access control for Azure resources. **Reader** views management information; **Contributor** manages resources but does not normally assign Azure RBAC roles; **Owner** includes managing access. A specialized **data role**, such as Storage Blob Data Reader, controls a supported service's data operations. Managing the storage account and reading its blobs are not automatically the same grant.

A role assignment combines **principal + role definition + scope**. A principal can be a user, group, or application identity. Assignments from broader scopes can apply to descendants. A narrow Reader grant does not subtract an inherited Contributor grant. Interpreting access therefore requires inspecting direct and inherited roles, group membership, and applicable restrictions, not one visible row.

```mermaid
flowchart TD
    U[User belongs to reviewer group] --> R[Reader assigned at training resource group]
    R --> V[View training resource configuration]
    V --> N[No production grant implied]
```

**Figure A104-1:** a deliberately narrow grant. Plain text: reviewer membership → Reader at training-group scope → training configuration inspection, not production access. Other inherited grants must still be checked.

**Worked example A104-W1:** a visiting reviewer needs to inspect training infrastructure for one week. Plan an external user, reviewer group, correct properties, no unnecessary paid service license, and Reader at the training group. Record the end date and removal responsibility. A catalogue-data editor is a different task needing appropriate application/data permissions.

**Changed-condition retry A104-R1:** the reviewer signs in but cannot download a blob. Do not grant Owner. Check network reachability, data-role assignment/scope, token/session propagation, and whether the requested task actually requires data access. If the reviewer can edit production, inspect broader inherited grants/group membership.

**Paper exercise A104-E1:**

1. Create a fictional user table with employee, department, usage location, member/guest status, group, and required entitlement.
2. Add three access requests: inspect training settings, read one blob container, manage training resources.
3. Write the narrowest plausible built-in role/scope for each and identify who may assign it.
4. Simulate removing a user from one group while they retain a direct role. Predict the remaining access.
5. Draft an SSPR support checklist: policy scope → entitlement → registration → method verification → resulting reset, without resetting anyone.

**Expected:** management Reader is not a blob data role; group removal alone does not remove independent grants. A successful password reset does not prove service authorization. **Failure diagnosis:** a missing role picker can mean insufficient assignment privileges or wrong scope; an SSPR failure can be registration/eligibility, not a disabled application.

**Cleanup/cost planning:** remove only authorized test assignments, guest objects/groups, and entitlements in a separately approved live lab; licenses can have separate billing commitments. Paper exercise has no changes/cost. **Gate:** explain the effective access for all three requests and show how you would verify revocation, not merely submit it. [Q1](#q1)

<a id="a2"></a>
## A2 — govern a change at the right boundary

**Re-entry:** RBAC grants action at scope; a subscription is a billing/management boundary, not a geographic region. Read the core architecture/policy/RBAC modules in [A05](SOURCES.md#a05) and budget guidance [A19](SOURCES.md#a19).

**Azure Policy** evaluates resource configuration against rules. A **policy definition** states a rule/effect; an **assignment** applies it at a scope; an **initiative** groups definitions. An audit records noncompliance; deny can reject a prohibited create/update. Existing noncompliant resources do not universally repair themselves because a policy was assigned; remediation depends on the effect, permissions, and task.

A **resource lock** protects management operations. **CanNotDelete** allows changes but blocks deletion; **ReadOnly** can block changes and some operations that sound read-like but use management writes. Inherited locks matter. They are not file-level data permissions or backups.

**Tags** are key/value metadata such as `Owner=Library` and `Environment=Training`. Apply and manage them deliberately; resource-group tags do not automatically appear on every child resource without an appropriate mechanism. A policy can audit/enforce/modify supported tag settings, which is a different mechanism from ordinary grouping.

**Resource-group management** includes lifecycle, permissions, deployment records, and supported moves. A **subscription** has limits, billing context, access, and policy; moving a resource is subject to type/support/dependency checks, not just dragging a folder. **Management groups** organize subscriptions for common governance; apply high-scope policy with particular care because it can affect many teams.

**Cost management** combines actual/forecast analysis, budgets/alerts, and engineering changes. **Azure Advisor** offers recommendations; review workload impact before accepting a cheaper size or commitment. A budget can notify on actual or forecasted cost but **does not stop resources**. Data/evaluation delays make it unsuitable as the sole safety control. [A19]

**Worked example A104-W2:** require library training resources to use an approved region and carry an owner tag. Assign a scoped policy, give operators Contributor only where needed, place a deletion lock on an important training group, and create a fictional 50-unit monthly budget with notifications at 50% and 80%. These solve different problems.

**Changed-condition retry A104-R2:** a Contributor's deletion fails. Adding Owner is not the first repair: inspect the error and inherited lock/policy. Then change the task: the group is intentionally being retired. Removal of its lock requires a separately authorized lifecycle decision; never remove a production safeguard just to make a lab step succeed.

**Paper exercise A104-E2:**

1. Draw management group → subscription → resource group → resource.
2. Mark an approved-region deny policy at subscription scope and a lock at one group.
3. Predict: create in disallowed region; change tag; delete protected group; read settings. For each, consider both RBAC and policy/lock.
4. Compare a fictional bill: compute 20, disks 8, logs 12, networking 10. Identify the largest contributors and a measurement needed before reducing each.
5. Write a move checklist: source/target access, supported type/dependencies, policy/region constraints, validation, expected resource IDs, monitoring and cleanup.

**Expected:** multiple gates apply; authorization alone is insufficient. A tag does not grant access or cap spend. The invented bill totals 50; reducing compute by 10% saves 2, not 10% of every service. **Failure diagnosis:** a missing Cost Management view may be scope/permissions/agreement or a new-subscription delay; an empty current-day total is not proof of zero cost.

Optional portal **view-only:** inspect **Access control (IAM)**, **Policy**, **Locks**, **Tags**, **Cost analysis**, and **Budgets** in an authorized training scope. Do not save an assignment, budget, or tag. **Cleanup/cost:** paper/view-only produces no new resource; later live work must remove only its own assignments/locks/tags/budgets after checking inheritance and cost-data lag.

**Gate:** distinguish grant, constraint, deletion guard, metadata, recommendation, and notification with one concrete failure each. Retrieve A1's direct-versus-group grants. [Q2](#q2)

<a id="a3"></a>
## A3 — predict the packet path before opening access

**Re-entry:** the application needs both a reachable network path and correct data authorization. An **IP address** identifies an interface; a **packet** is a network message unit; a **port** distinguishes network services on a host. Read [networking path A08](SOURCES.md#a08) and [official networking lab A13](SOURCES.md#a13), but do not deploy it.

### Addressing, subnets, peering, and routing

A **virtual network (VNet)** is a logical Azure network. A **subnet** allocates part of its address range. Before choosing one, learn to read the address rather than treating its slash as a product code.

**IPv4 (Internet Protocol version 4)** writes an address as four numbers separated by dots, for example `10.20.10.4`. Each number is between 0 and 255 and represents **eight bits**. A **bit** is a position that can hold either 0 or 1. One bit has two possible patterns; two bits have four (`00`, `01`, `10`, `11`). Each additional bit doubles the possibilities, so eight bits have `2 × 2 × 2 × 2 × 2 × 2 × 2 × 2 = 256` patterns. That is why eight bits can represent the 256 numbers from 0 through 255. Four groups of eight make a **32-bit address**.

**CIDR**, classless inter-domain routing notation, adds a slash and a **prefix length**: the number of leftmost bits fixed for the range. The remaining bits can vary. In `10.20.10.0/24`, the first 24 bits—three complete eight-bit numbers—stay fixed. The final eight bits vary:

```text
10.20.10.0/24
[ 10 ][ 20 ][ 10 ] | [ 0 through 255 ]
  first 24 bits fixed | last 8 bits vary

Entire range: 10.20.10.0 through 10.20.10.255, inclusive
```

The `.0` identifies the beginning of this block; the slash says how much belongs to it. There are `32 − 24 = 8` varying bits, giving `2^8 = 256` addresses. Here `2^8` means multiply by two eight times, not multiply two by eight.

For an ordinary Azure IPv4 subnet, the **first four addresses and the last address are reserved**, so they cannot be assigned to your workload interfaces. Applying the official rule to this range gives: [A26](SOURCES.md#a26)

| Addresses in this example | Meaning |
|---|---|
| `10.20.10.0` | Reserved network address: identifies the subnet. |
| `10.20.10.1` | Reserved for Azure's default gateway. |
| `10.20.10.2` and `10.20.10.3` | Reserved for Azure's DNS mapping. |
| `10.20.10.255` | Reserved last address; Azure calls it the network broadcast address, although Azure VNets do not support broadcast traffic. |
| `10.20.10.4` through `10.20.10.254` | **251 assignable addresses** before any workload has used one: `256 − 5 = 251`. |

**Non-overlap means no address belongs to both ranges.** Web subnet `10.20.10.0/24` ends at `10.20.10.255`; data subnet `10.20.20.0/24` starts at `10.20.20.0` and ends at `10.20.20.255`. Their fixed third numbers differ (10 versus 20), so they share no addresses. Both fit inside parent `10.20.0.0/16`: `/16` fixes the first two numbers, allowing `10.20.0.0` through `10.20.255.255`. In contrast, a smaller range *inside* the web range overlaps it even if its written starting address differs.

**Changed-prefix prediction:** if `/24` becomes `/25`, is the block larger or smaller? Fixing one more bit leaves **seven** varying bits, so it halves the block to `2^7 = 128` addresses. The first `/25` fixes the first bit of the final number to 0 (`0xxxxxxx`, where each `x` may be 0 or 1); the second fixes it to 1 (`1xxxxxxx`). Those are the ranges 0–127 and 128–255. Attempt [Q3b](#q3b) before reading its explained answer.

**Minimum-size guardrail:** the fetched Azure FAQ says the smallest supported IPv4 subnet is **`/29`**: three varying bits, eight total addresses and only three after the five reservations. A `/30` has only four addresses and is **not** a supported smaller Azure subnet. Specific services can require a larger subnet or consume additional capacity; three generically assignable addresses is not evidence that a particular service will fit. Check that service's requirements before planning its subnet. This explanation concerns IPv4, not IPv6. [A26](SOURCES.md#a26)

**Peering** connects VNets with non-overlapping address ranges. A→B and B→C do not imply unrestricted A→C transit. A **public IP** provides public addressing; allocation/version/SKU and associated resource support matter. Private workloads do not automatically need one.

A **route** chooses the next destination for traffic. A **user-defined route (UDR)** can direct a subnet's traffic toward an approved next hop, such as a network virtual appliance. The most-specific matching prefix matters; for equivalent prefixes Azure routing preference also matters. Changing a route table is not the same as allowing the packet through a security rule. Missing return routing can break an otherwise plausible forward path.

**Worked example A104-W3:** use `10.20.0.0/16` for library core and `10.30.0.0/16` for processing. Put web and data subnets in non-overlapping `/24` ranges. Connect through peering only when communication is required. Record a specific expected source/destination/port, not “allow Azure.”

**Changed-condition retry A104-R3:** a second team uses the same range as core. You cannot wish overlap away with a role assignment; redesign addresses or a supported connectivity architecture before peering. Then introduce a route to an appliance that lacks a return path. Check routing in both directions rather than only adding an inbound allow rule.

### Security groups and endpoints

A **network security group (NSG)** filters traffic using rules defined by source, destination, port, protocol, direction, action, and priority. Lower numeric priority is evaluated first. An **application security group (ASG)** groups supported network interfaces by application role so rules do not need every IP written separately. An ASG does not itself enforce traffic rules.

**Effective security rules** combine relevant settings at the subnet and network-interface levels. A permission at one level does not neutralize a deny at another. NSGs are stateful, but statefulness is not an invitation to expose management ports to the world.

**Azure Bastion** provides managed access to supported VMs over private addresses through an approved connection experience, avoiding direct public exposure of each VM's remote administration port. SKU/region/features affect support and cost. No Bastion deployment is needed here.

A **service endpoint** extends subnet identity/reachability to a supported Azure service over its public service endpoint, enabling service-side network restriction. A **private endpoint** gives a supported service a private IP in your VNet. These are not equivalent: private endpoints require appropriate DNS and connectivity, and neither replaces data authorization. Disabling unwanted public access is a separate service setting to verify.

### DNS and load balancing

**DNS**, Domain Name System, answers name queries using records. An **A record** maps a name to an IPv4 address. A **CNAME** points a name at another name. A **zone** contains records for a domain. Public DNS hosting requires appropriate delegation from the parent/registrar to make the internet use those authoritative servers. A private DNS zone needs the intended VNet links or an appropriate resolver/forwarding design. Creating a public zone does not buy a domain.

A **load balancer** distributes connections to healthy back ends. Azure Load Balancer operates at transport level (commonly TCP/UDP), with a front end, backend pool, health probe, and rules. An **internal** front end uses a private address; a **public** one serves public traffic. A healthy probe proves only what its port/path actually tests, not that every business operation works.

```mermaid
flowchart TD
    C[Client resolves name] --> F[Public or private front end]
    F --> R[Load-balancing rule]
    R --> N[Allowed network path]
    N --> B[Healthy backend listener]
```

**Figure A104-3:** connectivity requires several independent successes. Plain text: name resolution → correct front end → matching rule → allowed path → working backend listener; reply traffic must also return.

**Paper exercise A104-E3:**

1. Allocate web `10.20.10.0/24` and data `10.20.20.0/24` on paper. Expand each into its first/last address, mark its five reserved addresses, and explain why no address can belong to both. Then attempt [Q3b's `/25` split](#q3b).
2. Evaluate hypothetical web traffic to TCP 443 against priority 100 allow and 200 deny in one NSG; then add a separate attached NSG denying it. Explain why the combined result changes.
3. Write a service-endpoint and private-endpoint storage design, including DNS and authorization requirements.
4. Diagnose a load-balancer timeout in order: DNS/front-end selection → rule/backend port → probe health → NSG/route → OS firewall/listener → return path.

**Expected:** each ordinary `/24` has 256 total and 251 assignable addresses; the fixed third number keeps these two ranges separate. A `/25` split creates two smaller non-overlapping ranges with their own reservations, as explained in [A3b](#ans3b). First matching rule within each NSG matters, and all applicable layers must permit the flow. A private IP with incorrect DNS is not a working private endpoint. If name resolution succeeds but the connection times out, that does not prove a credential problem.

Optional portal inspection: view an existing training VNet's address space, subnets, peerings, effective routes/rules on an authorized interface, and DNS records. Some effective views require a suitable associated/running resource; absent evidence is not permission to create one. **Cleanup/cost:** none for paper/view-only. Future live work may leave billable public IPs, Bastion, load balancers, DNS, appliances, and endpoints; do not assume deleting one VM deletes them.

**Gate:** trace a successful and failed path, including the reply. Retrieve A2's policy scopes and A1's authorization separately. [Q3](#q3)

<a id="a4"></a>
## A4 — storage is a service, a network boundary, and a recovery problem

**Re-entry:** authentication, authorization, and network access are independent. If the words hot/cool/archive or LRS/ZRS/GRS are forgotten, use [AZ-900 M4](../AZ900/ROADMAP.md#m4) first. Then read [storage path A06](SOURCES.md#a06), [storage lab A14](SOURCES.md#a14), and [redundancy A20](SOURCES.md#a20).

### Configure the account and failure boundary

A **storage account** is a management resource carrying supported data-service configuration. **Blob Storage** holds objects in blob containers. **Azure Files** supplies shared files/directories. These are different from compute containers and VM block disks.

Account choices include globally unique name, region, performance/account kind, redundancy, secure transport, network restrictions, protection settings, and encryption. **Encryption at rest** protects stored data cryptographically; platform-managed and supported customer-managed keys change who controls keys and their lifecycle. Losing access to a required key can disrupt data access; encrypting storage does not grant or revoke a reader.

**Redundancy** protects infrastructure failure: LRS is local; ZRS spreads copies across primary-region zones; GRS adds asynchronous geo-copying; GZRS combines zone redundancy with geo-copying. Read-access variants expose a read-only secondary. A regional outage can lose recent asynchronously copied writes. Verify service/region compatibility; do not promise every tier works with every redundancy option. [A20]

**Object replication** copies eligible block blobs asynchronously between configured accounts according to policy/rules. It is not the same mechanism as account redundancy or a backup. Source/destination features, supported account settings, and required versioning/change tracking must be checked before configuring it.

### Four separate ways an authorized transfer can fail

A storage **firewall** can restrict network paths/client addresses and permitted subnets. It can block a legitimate identity. **Access keys** grant powerful shared-key access where allowed; never put them in notes/screenshots/source. Rotation needs a plan so applications switch before the old key is regenerated.

A **shared access signature (SAS)** is a signed token granting constrained data access with permissions, scope, time, and other supported restrictions. Treat its URL as a secret. A **user delegation SAS** uses Entra-derived delegation; a service SAS or account SAS uses the storage account key. Microsoft recommends user delegation when possible. A **stored access policy** can control a supported service SAS's permissions/validity through a named server-side policy. It does **not** apply to account SAS or user-delegation SAS: token types and revocation models differ. Do not memorize an old claim that user delegation is necessarily Blob-only; check the current service/API support in [A25](SOURCES.md#a25).

For **identity-based Azure Files access**, select a supported identity source/protocol and configure both share-level authorization and directory/file permissions as applicable. A drive-mount failure may be network/protocol reachability, identity integration, share grant, or file permissions; adding account keys indiscriminately hides the actual missing boundary.

**Storage Explorer** is a graphical management tool; **AzCopy** transfers data from a command line. In this route, plan the source, destination, authentication, overwrite rules, network path, and verification without installing either. Verify a copy by expected count/size and, where supported/appropriate, integrity checks; a job starting is not a verified transfer.

**Worked example A104-W4:** a reviewer needs temporary read access to one cover image. Keep the container private, allow the authorized network path, and plan a short-lived read-only credential appropriate to the sharing requirement. Record expiry and revocation approach. The official storage lab shows that a private blob URL without authorization should fail while an appropriately signed request may work. [A14]

**Changed-condition retry A104-R4:** the same signed link fails from a new network. The SAS does not bypass the account firewall. Then suppose its write permission was mistakenly included: fix the excessive permission and invalidate according to that SAS type, rather than only removing the link from one message.

### Preserve history and control access cost

**Soft delete** retains a recoverable deleted object/container/share for a configured period; **versioning** preserves prior blob states on supported changes; a **snapshot** is a point-in-time read-only copy/reference supported by a particular service. These mechanisms have distinct scopes and retention/cost behavior. File-share snapshots can help restore previous files; soft delete of a share addresses deletion of the share. Blob and container soft delete are distinct settings.

Blob **tiers** reflect access pattern: hot, cool/cold online tiers, and archive offline storage. Retrieval, early-deletion, and rehydration costs/times matter. A **lifecycle rule** applies conditions such as age to transition/delete eligible data; it is not generally an instantaneous timer. Rules must consider versions/snapshots and the required retention. A successful rule save does not prove data has already moved.

**Paper exercise A104-E4:**

1. Draft a storage-account design and explain each setting's owner/failure scope.
2. Draw account → blob container → object, and account → file share → directory/file. Add a private network path and distinct identity/data grants.
3. Make a history: Monday upload v1; Tuesday overwrite v2; Wednesday delete. Mark which version/soft-delete/snapshot mechanism would recover which state.
4. Add a “move old covers to cool after 30 days” lifecycle rule, then change the requirement to “must display instantly every morning.” Explain why archive may be wrong.
5. Draft a copy plan using Storage Explorer or AzCopy and a key-rotation sequence without any actual secret.

**Expected:** preserve v1 intentionally; redundancy alone may simply repeat v2/deletion. Anonymous access is unnecessary for private review. A file-share data grant does not automatically override every file permission. **Failure diagnosis:** investigate network restrictions, token expiry/start-time/signature, role/scope/propagation, or protocol support separately.

**Cleanup/cost:** real versions, snapshots, soft-deleted data, geo-copies, transactions, and lifecycle actions may be charged. The official storage lab includes a long immutable-retention example: do **not** enable or lock retention in a disposable beginner lab without understanding irreversible retention and deletion impact. No data/token/account is created here. Optional portal practice is inspection of settings only; do not rotate a live key or broaden a firewall.

**Gate:** defend a restricted transfer, a lost-file restore, a zone outage, and an expired SAS as four different cases. Retrieve A3's private-endpoint DNS requirement. [Q4](#q4)

<a id="a5"></a>
## A5 — understand a deployment before repeating it

**Re-entry:** ARM manages resources, RBAC authorizes, Policy constrains, and a template describes desired configuration. If needed, reread [A0](#a0) and [A2](#a2). Read [prerequisite path A04](SOURCES.md#a04), [template lab A12](SOURCES.md#a12), and [Bicep overview A18](SOURCES.md#a18).

**Infrastructure as code (IaC)** represents infrastructure in reviewable text. An **ARM template** is declarative JSON; **Bicep** is a more concise language compiled into ARM template JSON for deployment. Declarative means specifying desired state, not listing every operational click.

An ARM template commonly declares parameters, variables, resources, and outputs. A **parameter** is an input; a **variable** helps compute reusable values; a **resource** declaration identifies type/name/API version/settings; an **output** exposes a result. An **API version** selects the service contract. Bicep adds symbolic references that can express dependencies. A dependency means a resource or value must exist before a dependent operation can complete.

**Illustrative unexecuted Bicep — reading exercise, not a deployment instruction:**

```bicep
param location string
param diskName string

resource trainingDisk 'Microsoft.Compute/disks@2023-10-02' = {
  name: diskName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  properties: {
    creationData: {
      createOption: 'Empty'
    }
    diskSizeGB: 32
  }
}
```

This declares a named empty managed disk, not a VM and not a backup. `location` and `diskName` have no defaults, so an input source must supply them. The type/API version and SKU must be checked against current documentation and policy before any future live use. No compiler, validation service, or deployment was run.

An analogous **ARM JSON fragment** looks like this (not a complete deployable document):

```json
{
  "type": "Microsoft.Compute/disks",
  "apiVersion": "2023-10-02",
  "name": "[parameters('diskName')]",
  "location": "[parameters('location')]",
  "sku": { "name": "Standard_LRS" },
  "properties": {
    "creationData": { "createOption": "Empty" },
    "diskSizeGB": 32
  }
}
```

**Worked example A104-W5:** change a fictional requirement from a 32-unit empty disk to a 64-unit empty disk. Identify the size property in both forms. Keep the name stable if modifying the intended existing resource is supported. A changed name instead represents a different resource identity and can leave the original in place, increasing cost.

**Changed-condition retry A104-R5:** a parameter file still supplies the old value/name. Editing one visible default may not change the final deployment input. Trace the effective parameter source. Then suppose one dependent resource is denied by policy after another succeeded: a failed deployment is not proof that no resource exists.

**Paper deployment procedure:**

1. Identify tenant, subscription, deployment scope, intended resources, effective parameters, and secret handling.
2. Compare intended changes with current state. A **what-if** preview can inform review in separately authorized practice but is not a guarantee of application health or zero changes.
3. Validate syntax/support, permission, policy, quota, naming, and regional availability. Avoid embedding passwords in files or outputs.
4. Simulate submission through portal, PowerShell, or CLI; describe each tool's equivalent purpose without executing it.
5. Verify deployment operations and actual resource properties, including partial success; record cleanup/rollback for created and changed items.

**Export/conversion exercise:** read the official lab's export-template tasks. **Export** captures a representation of resource configuration; it may need review, parameters, and changes before reuse. **Decompilation** converts ARM JSON to Bicep as a starting point, not proof of ideal source or a clean round trip. Annotate what you would inspect: omitted/unsupported fields, resource identities, dependencies, API versions, and secret references.

**Expected result:** explain how to interpret and modify both formats, choose a deployment interface, and check a deployment without assuming idempotence removes the need for review. **Idempotence** here means repeated application of the same intended state aims at the same resource configuration; a renamed resource or changed input is a different request.

Optional portal inspection: view **Deployments**, **Inputs**, and **Export template** for an authorized training resource without saving/uploading files or deploying. **Cleanup/cost:** retained disks or partial deployments can charge even with no VM. Paper work creates none; do not run the official template lab's multiple-disk deployment steps here.

**Gate:** identify the final inputs and resulting resource count after a name change; distinguish export, decompile, validate, deploy, and verify. Retrieve A4's retained-storage cost. [Q5](#q5)

<a id="a6"></a>
## A6 — operate virtual machines as related resources

**Re-entry:** a VM needs compute, a guest OS, disk, network interface, and subnet; a public IP is optional. Before the official [compute path A07](SOURCES.md#a07), revisit [A3](#a3)'s path and [A4](#a4)'s persistence.

### Create, size, and protect the machine

A VM creation plan chooses region/zone, image/OS, size, disks, authentication, network access, identity, diagnostics, backup, and owner/lifetime. A **VM size** determines supported compute/memory and performance limits, not just one “power” number. CPU, memory, disk throughput, network throughput, and regional quota can independently constrain performance.

The **OS disk** holds the operating system; **data disks** hold additional persistent data. A **temporary disk**, when present, must not be treated as durable application storage. Disk caching and size/performance options affect behavior. Detaching a disk does not erase or stop billing for it.

**Encryption at host** protects applicable data at the underlying VM host, including supported caches/temporary disks and data flowing toward storage. It is distinct from disk-server-side encryption and guest-based encryption. Supported VM sizes, subscription feature registration, current state, and other restrictions must be checked before configuring it; never infer that every image/size can simply toggle it while running. The fetched portal guide says existing VMs must be deallocated/reallocated for encryption to take effect, and VMs/scale sets that currently or previously used Azure Disk Encryption are restricted. These checks belong before a maintenance approval, not after a failed toggle. [A24](SOURCES.md#a24)

**Resize procedure on paper:** inspect CPU/memory/disk/network evidence → identify the actual bottleneck → check supported target size/capacity/quota and downtime implications → authorize change → verify both size and workload behavior. “More CPU” is not a repair for a full disk or blocked network.

### Availability and scale are different levers

An **availability set** distributes VMs across fault/update groupings; **availability zones** separate supported placements within a region. A single VM in one zone still fails if that instance fails; multiple instances need application-level routing/state design.

**Virtual Machine Scale Sets (VMSS)** coordinate multiple VM instances. **Scale out/in** adds/removes instances; **scale up/down** changes instance size. Health checks, image/configuration consistency, capacity policy, and where state lives determine whether scaling actually helps. Writing unique user data only to one instance's local disk undermines safe replacement/scale-in.

### Moving is not one operation

A move to another resource group or subscription is a supported management operation only for eligible resource types and dependencies. Validate source/target permissions, provider registrations, dependencies, locks/policies, and effects on IDs/references. A **region move** is a distinct relocation/migration process with service-specific preparation and cutover; moving groups does not physically relocate a VM.

**Worked example A104-W6:** a VM has high average CPU during daytime while disk latency and memory are normal. A larger supported size may help, but first compare running cost and possible restart interruption. Preserve data on persistent disks and establish an authorized recovery path before changing.

**Changed-condition retry A104-R6:** CPU is now low, disk latency high, and the OS disk nearly full. A CPU resize is not the first choice; investigate disk capacity/performance and the application I/O pattern. Then require survival of a zone outage: a larger single VM still has the same failure scope; plan redundant instances and traffic/state handling.

**Paper exercise A104-E6:**

1. Inventory one VM, OS/data disks, interface, subnet, NSG, and any public IP, with ownership and billable lifetime.
2. Draft a creation form including encryption-at-host support checks and private administration path.
3. Simulate a size change, data-disk attach, placement decision (set versus zones), and VMSS minimum/maximum capacity.
4. Write separate move plans for resource group, subscription, and region. Mark which one requires physical relocation/cutover.
5. Predict what remains if only the VM compute resource is deleted.

**Expected:** separately retained disks/interfaces/IPs or other services may remain according to deletion settings; never assume one checkbox cleans everything. Size unavailability can mean quota, regional capacity, or unsupported configuration, not bad credentials. A running VM is not proof the application or backup is healthy.

**Cleanup/cost:** stopped-inside-guest and deallocated are different states; deallocation may stop compute billing but does not remove associated costs. View-only inspection of **Size**, **Disks**, **Networking**, **Availability**, and **Properties** is optional; do not start/stop/resize a real VM. Official labs 08/10 are follow-on references, not executed qualifications.

**Gate:** defend creation, host encryption, size, disk, availability, scale-set, and three move choices, with expected evidence and downtime risk. Retrieve A5's partial-deployment warning. [Q6](#q6)

<a id="a7"></a>
## A7 — containers need images, hosting, identity, and a scale policy

**Re-entry:** a VM includes a guest OS; a **container** packages an application/dependencies while sharing the host OS kernel. A **container image** is the starting package; a running container is an instance. Return to [A0](#a0) if those are still just names. Read [A07](SOURCES.md#a07), [Container Apps overview A16](SOURCES.md#a16), and [official lab A15](SOURCES.md#a15).

A **registry** stores/version-controls images. **Azure Container Registry (ACR)** is Azure's managed registry. Plan registry name, region/tier, image tags/digests, authorized publishers/readers, network access, and retention. A **tag** such as `latest` is a mutable label; a **digest** identifies image content. A working registry page does not prove the host can authenticate and pull the intended image.

**Azure Container Instances (ACI)** runs container groups without requiring you to manage a VM fleet. A **container group** is a scheduling/lifecycle grouping of containers sharing relevant resources. Choose CPU/memory, OS/image, restart behavior, network exposure, registry authentication, and persistent storage where required. It does not imply a complete event-driven application autoscaling platform.

**Azure Container Apps (ACA)** supplies managed application hosting, revisions, ingress, and scaling. An **environment** groups apps with shared environmental infrastructure; a **revision** represents a version of app configuration. **Ingress** controls incoming traffic. Scaling can react to HTTP, events, or CPU/memory under supported rules/plans. Some apps can scale to zero; CPU/memory scaling does **not** support scaling to zero according to the fetched overview. [A16]

**Worked example A104-W7:** covers arrive in a queue. Store a reviewed image in ACR and run a containerized worker with a planned identity and network path to storage. ACA event-driven scaling may suit changing queue demand, while a one-off ACI job may suit a bounded task. Choose explicit resource requests and capacity limits; do not rely on product names to prevent runaway consumption.

**Changed-condition retry A104-R7:** the host reports image-pull failure before the application starts. Increasing replica count repeats the failure. Inspect image reference/tag/digest, registry existence/authorization/network path, and platform compatibility. Then require a long-running HTTP service with staged revisions: ACI by itself is not equivalent to ACA's app/revision/traffic model.

**Paper exercise A104-E7:**

1. Draw image producer → ACR → hosting service → data service. Mark separate identity/network permissions on each connection.
2. Draft portal choices for creating ACR, ACI, and an ACA app/environment without saving any form.
3. Predict capacity for a fictional 0.5 CPU/1 GiB worker at 1 and 4 replicas. Total requested resources become 0.5/1 and 2 CPU/4 GiB; that is capacity arithmetic, not an Azure price quote.
4. Compare manual replacement/sizing for ACI with ACA event-driven scale rules/minimum/maximum replicas. Explain why zero queue length, zero replicas, and zero total bill are not identical.
5. Define verification: image pulled, process healthy, correct ingress/port, completed work, durable output, and observed resource use.

**Expected:** registry storage is not running compute; a running process is not verified output; a private image needs a permitted pull identity/path. If ingress fails, inspect target port and listener as well as network exposure.

**Cleanup/cost:** registry storage, container execution, ACA environments/logging, ingress/networking and dependent services may persist. Live cleanup would inventory registry/images, apps/environments, groups/logs and retained data, not merely stop a process. None are created here. Optional inspection reads existing training **Revisions**, **Scale**, **Ingress**, and ACR repository properties only.

**Gate:** explain when ACI versus ACA fits, how to size/scale each appropriately, and why ACR success does not prove application startup. Retrieve A4's data persistence and A1's service identities. [Q7](#q7)

<a id="a8"></a>
## A8 — App Service separates the application from its hosting plan

**Re-entry:** PaaS manages more runtime infrastructure but leaves code/configuration/data/access to you. DNS resolution is not TLS identity or authorization. Read the plan and App Service modules in [A07](SOURCES.md#a07); official lab 09a is listed in [A10](SOURCES.md#a10).

An **App Service plan** defines hosting resources, region, OS compatibility, and feature/pricing tier. An **App Service web app** is the application/configuration running on a plan. Several apps can share plan capacity: scaling that plan affects available shared resources/cost and must consider all hosted apps.

**Scale up** changes plan tier/size; **scale out** changes instance count under supported settings. A plan with a tiny idle app can still incur baseline cost. Feature requirements such as deployment slots or backup support may require particular tiers; do not activate a paid tier to complete paper learning.

A **custom domain** is a name you control, mapped with appropriate DNS and ownership validation to the web app. **TLS (Transport Layer Security)** encrypts the connection and authenticates a server identity using a certificate. A **certificate** binds an identity/name to a public key under a trust model. A DNS record alone does not provide a valid certificate; expired/mismatched bindings can cause browser errors even when routing works.

**Inbound networking** determines who can reach the app, using supported access restrictions/private endpoints. **VNet integration** addresses outbound connectivity from the app to supported networks; it is not itself a private endpoint for inbound requests. Separate these directions on your diagram.

**Deployment slots** are separate live app environments within supported plans used for validation and swaps. They help release safely, but **slot-specific settings**, shared external databases, secrets, and schema compatibility determine whether rollback really works. Swapping application code does not undo a destructive database change.

**Backup** needs supported plan/configuration, storage/retention, and verification of what app content/configuration/data is included. External databases and unsupported features may require their own protection plan. A configured backup schedule is not evidence that a recoverable backup exists.

**Worked example A104-W8:** a catalogue app uses a staging slot on an appropriate training plan. Validate staging against nonproduction data, map the intended custom hostname with DNS ownership checks, confirm the matching TLS binding, and plan the swap. Preserve environment-specific secrets and connection strings through appropriate slot settings.

**Changed-condition retry A104-R8:** staging accidentally points at production data. A successful staging page is not a safe release test; repair configuration/data isolation first. Then the new release changes database schema incompatibly: swapping back the old code might fail, so review backward compatibility and data recovery before release.

**Paper exercise A104-E8:**

1. Draw plan → app → staging/production configuration, and list which features require checking plan support.
2. Draft scale-up and scale-out choices with effects on co-hosted apps.
3. Trace hostname → DNS record → app hostname ownership/binding → TLS certificate/binding → request.
4. Draw inbound private access separately from outbound VNet integration.
5. Write a backup/restore verification checklist and a slot-swap go/no-go checklist.

**Expected:** a hostname working over HTTP does not prove HTTPS certificate correctness. A stopped app does not necessarily remove plan charges. A slot swap is not a database rollback. **Failure diagnosis:** check tier/region/runtime support, DNS propagation/ownership, hostname binding, certificate name/expiry, access restrictions, outbound route, and application logs separately.

**Cleanup/cost:** a later live lab must account for plan, apps/slots, domain/certificates, backup storage, private endpoints, and logs. Delete no shared plan without checking its other apps. Paper/view-only has no new cloud cost; optional views are plan tier, custom domains/TLS, networking, backups and slots, without saving.

**Gate:** justify each of plan creation/scaling, app creation, TLS, domain, backup, networking, and slots under the changed-data scenario. Retrieve A3's DNS and A4's recoverability. [Q8](#q8)

<a id="a9"></a>
## A9 — prove telemetry exists before interpreting it

**Re-entry:** a **metric** is a numeric time series; a **log** contains timestamped records; **telemetry** is emitted operational evidence. No graph does not mean no fault. Read [monitoring path A09](SOURCES.md#a09) and [full monitoring lab A17](SOURCES.md#a17).

**Azure Monitor** provides metric/log collection, analysis, alerts, and related views. Metric interpretation needs scope, time window, aggregation, units, and dimensions. An hourly average can hide a one-minute CPU spike. **Dimensions** distinguish subseries, such as instances; a global total may hide one failing instance.

**Diagnostic settings** route supported resource logs/metrics to selected destinations such as a Log Analytics workspace or storage. **Azure Monitor Agent (AMA)** can collect guest data according to a **data collection rule (DCR)** and its resource associations. A **Log Analytics workspace** contains log tables and related configuration. Platform host metrics do not prove guest logs were collected.

**Kusto Query Language (KQL)** expresses tabular log analysis. The pipe sends one operation's result into the next. `where` filters; `summarize` aggregates; `project` selects columns. An unexecuted illustration for a supplied fictional table:

```kusto
LibraryRequests
| where TimeGenerated > ago(1h)
| where Result == "Failed"
| summarize Failures = count() by Component
```

`LibraryRequests` is **fictional**, not a standard Azure table. Given current-hour rows `(Web, Failed)`, `(Web, Succeeded)`, `(Storage, Failed)`, `(Storage, Failed)`, the result is Web=1 and Storage=2. A row outside the hour is excluded before aggregation. Real table/column names depend on the configured data source; find the actual schema before adapting a query.

**Worked example A104-W9:** the VM host CPU chart works, but the workspace query returns no heartbeat. Do not declare the agent healthy from the CPU chart. Check VM state, agent provisioning, DCR association, destination workspace, time window, and ingestion delay. The official lab requires confirming collected heartbeat and performance data before deleting the VM. [A17]

**Changed-condition retry A104-R9:** heartbeat exists but request errors do not. That proves only the heartbeat path, not application instrumentation or the requested log category. Then query the wrong workspace with valid syntax: a syntactically valid empty result is still weak evidence until scope/schema/collection are checked.

### Alerts have separate detection and delivery mechanisms

An **alert rule** selects scope, signal, condition, evaluation and severity. An **action group** defines notifications/actions. An **alert processing rule** can alter notification handling, such as suppression during maintenance; an alert can exist while notification is suppressed. A VM deletion is an **Activity Log** administrative event, not a CPU metric.

**Insights** provide curated monitoring for resources such as VMs, storage and networks; verify prerequisites/data collection rather than treating a dashboard as self-populating truth. **Network Watcher** supplies network troubleshooting/observation tools. **Connection monitor** repeatedly tests connectivity between supported endpoints; route/NSG evidence and observed reachability address different questions.

**Paper exercise A104-E9:**

1. Draw source → collection configuration/agent → workspace/table → query → alert rule → action group. Put processing-rule suppression on notification delivery, not on data collection.
2. Manually evaluate the sample KQL and add an older failed row. Expected totals stay Web=1, Storage=2.
3. Draft two alerts: sustained CPU usage and administrative VM deletion, using different signal types.
4. Simulate “alert fired, no email”: inspect action-group association/destination/test, suppression schedule/timezone, delivery issues and rule state.
5. Plan an Insights/Network Watcher/Connection monitor investigation for a storage timeout, retrieving A3's DNS/route/security steps.

**Expected:** absence of collected data is not evidence of healthy operation; detection and delivery can fail independently. **Failure diagnosis:** wrong scope/window/schema, missing collection, ingestion delay, disabled alert, unsupported metric dimension, or active suppression each suggests different next evidence.

**Cleanup/cost:** ingestion, retention, archive/query, alerting, tests, and notification types can cost money. A later live lab must remove only its own rules/action groups/DCR associations/test resources and apply an authorized log-retention decision. Deleting a VM does not automatically delete already-ingested records. Optional portal use reads existing metrics/log configuration/rules; do not run a potentially billable query or send a notification to real recipients here.

**Gate:** explain a missing log, a misleading average, a suppressed email, and a genuine route failure with discriminating evidence. Retrieve A1 identity, A3 network, and A5 deployment state. [Q9](#q9)

<a id="a10"></a>
## A10 — a recoverable backup is more than an enabled checkbox

**Re-entry:** replicas preserve availability/durability against infrastructure failure, while historical copies help reverse unwanted data changes. Read [A4](#a4) if needed. Continue [official backup path A09](SOURCES.md#a09), [data-protection lab A11](SOURCES.md#a11), and [Backup vault overview A23](SOURCES.md#a23).

A **backup** preserves recoverable data states. A **recovery point** is a retained state from which restoration can proceed. A **backup policy** chooses schedule/retention and supported settings; its timezone, workload and scope matter.

Azure uses more than one vault resource type. A **Recovery Services vault** supports workloads/features such as the VM backup and Site Recovery examples in the official lab. A **Backup vault** supports particular newer Azure Backup workloads. These are not merely two names for interchangeable storage: choose the vault type supported by the intended data source and protection mode. [A11, A23]

Creating a vault requires region, redundancy/storage, access/security, and supported encryption choices. Assign the needed protection identity/roles, attach the right data source and policy, then verify protection and job status. “Backup enabled” with a first job pending is not an available restore point. A restore can create new disks/resources and cost money.

**Recovery point objective (RPO)** is the maximum acceptable age/loss of data after a disruption; **recovery time objective (RTO)** is the acceptable time to restore service. They are business requirements, not automatic guarantees made true by typing a number into a plan.

**Worked example A104-W10:** a fictional daily backup succeeds at 01:00, the application writes all day, and corruption is detected at 16:00. Restoring that backup can lose valid changes since 01:00. If the requirement permits only one hour of lost work, a daily schedule alone is not enough. Verify actual successful recovery-point times, not just the intended schedule.

**Changed-condition retry A104-R10:** backups are frequent but the only restore attempt fails because a key/dependency is unavailable. Frequency cannot fix untested recovery prerequisites. Test restoring to an isolated nonproduction target, validate data/application behavior, record duration, and avoid overwriting the original source while investigating.

### Replication and failover are another recovery mechanism

**Azure Site Recovery (ASR)** replicates supported workloads toward a recovery location and orchestrates failover. **Failover** switches to the recovery instance/site. A **test failover** should validate a recovery point in an isolated test network without disrupting production; a planned/unplanned failover and eventual reprotection/failback have different operational consequences. **Failback** returns service to the intended primary location after recovery.

Replication health, recovery-point lag, target region capacity/networking, application dependencies, credentials/keys, and DNS/routing all affect whether recovery works. Healthy VM replication alone does not prove the entire application can run in another region. Replication can repeat a corrupted change, so backups and ASR solve related but different problems.

**Paper exercise A104-E10:**

1. Choose a supported vault type for a hypothetical VM backup and a different eligible Backup-vault workload; verify the workload matrix in official documentation before any real action.
2. Draft region/redundancy/access/security settings and a schedule/retention policy.
3. Draw backup now → job succeeds → recovery point visible → isolated restore → application/data verified. At each arrow name the confirming evidence.
4. Create an ASR plan: source/target dependencies → enable supported replication → check health/lag → isolated test failover → validate → clean up test → authorize real failover separately.
5. Draft backup reports/alerts covering failures, age of latest successful point, protected/unprotected items, and restore/test results. A green most-recent job does not prove every required data source is protected.

**Expected:** choose a supported vault, inspect successful recovery points, and compare actual potential data loss/time with requirements. A failed job may reflect vault/source permissions, agent/extension conditions, unsupported configuration, quota, key availability, or transient service failure; changing retention is not a universal repair.

**Cleanup/cost:** backup vaults/protected items, retained/soft-deleted recovery points, immutable retention, ASR replicas/disks/cache, target networks, and restored test resources can outlive the source VM. The official lab's vault-deletion notes have dependencies and security conditions. Do not disable protective features or erase backups solely to force deletion. Separately authorized live practice must plan retention and dependency teardown **before** protection is enabled; some retention cannot be bypassed.

No vault, backup, failover or restore is performed here. Optional portal inspection reads only existing training policies, jobs, recovery points, reports and replication health. **Gate:** explain how you would prove one restore point is usable, a test failover is isolated, and a recovery plan meets its RPO/RTO. Retrieve A8's database/slot rollback distinction. [Q10](#q10)

<a id="a11"></a>
## A11 — cumulative administration, not disconnected product recall

### Capstone A104-C1: defend a change

Without notes, design the library's next training environment. It needs a public web app with a staging slot; private cover storage; a guest reviewer with management read access but no data edit rights; a container worker from a private registry; a driver-dependent VM; an approved-region policy; cost notification; and recoverable data.

Produce seven artifacts on paper:

1. Identity/group/role/scope table, including direct/inherited access and a revocation plan.
2. Network/DNS/endpoint/route diagram, including inbound/outbound direction and a return path.
3. Storage protection/tier/retention design with data-access and network gates.
4. Interpreted infrastructure specification with final parameter values, partial-failure checks, and cost inventory.
5. VM/hosting/container/plan capacity choices with availability and scaling assumptions.
6. Monitoring pipeline with real-source/schema checks, alert/action/suppression distinction, and expected incident evidence.
7. Backup/ASR plan with actual-verification criteria, RPO/RTO, isolation, and retained-cost cleanup plan.

**Changed-condition retry A104-C2:** a deployment is partially successful; the container cannot pull its image; the application can resolve storage DNS but is denied access; a budget alert is late; and backups say “enabled” but have never succeeded. Order the investigations without weakening every boundary:

- Establish exact scope/current state and preserve evidence.
- Inspect image reference/registry authorization/reachability separately from scaling.
- Separate DNS/routing/firewall from storage data permission/token validity.
- Check budget delays and actual resource inventory rather than assuming a spending cap.
- Obtain a successful, verified recovery path before risky changes; do not claim “protected” from a setting alone.

**Rubric:** explain one confirming and one falsifying observation for each diagnosis; identify which action needs additional authorization; name a rollback that preserves data; list resources that survive cleanup of the visible app/VM. If you cannot, return to that section and retry with a different workload. This is a learning gate, not a Microsoft passing-score forecast.

### Revision that survives forgetting and changing roadmaps

Use your notebook and the [shared revision system](../REVISION_SYSTEM.md). Suggested intervals below are adjustable topic-specific defaults, not certification policy or a second compulsory calendar. Keep one review queue: merge these reminders into the shared schedule, combine overlaps, and shorten or lengthen gaps according to your recall and available time.

| When | Closed-book retrieval | Re-entry if forgotten |
|---|---|---|
| Next sitting after identity | Explain user/group/license/role and effective access. | [A0](#a0), [A1](#a1) |
| About 2 days after storage | Trace a private transfer; recover yesterday's file; change failure scope. | [A3](#a3), [A4](#a4) |
| About 7 days after compute | Diagnose an idle costly plan, high-disk-latency VM, and image-pull failure. | [A2](#a2), [A6](#a6), [A7](#a7), [A8](#a8) |
| About 21 days after completion | Rebuild C1, then attempt C2 with notes closed. | Any failed mechanism, not every page |
| Before a later Azure role/expert roadmap | Reconstruct hierarchy, identity versus data roles, packet path, template inputs, telemetry pipeline, and restore proof. | [AZ-900](../AZ900/ROADMAP.md), A0–A10 |
| After time on any other certification | Compare its service's identity, data boundary, deployment state, spending, monitoring and recovery to the library. Then redo A0. | [Hub](../README.md), shared revision |

A developer-focused route still needs permissions/network/configuration reasoning; a delivery-focused route still needs environment scope, secrets, IaC and rollback; an AI/data-focused route still needs storage, private access, cost and telemetry. These are transfer prompts, not claims about those exams' formal prerequisites. Choose the appropriate current roadmap through the hub rather than assuming one badge proves permanent retention.

### Booking and practical-readiness gate

Audit [every mapped objective](SOURCES.md#objective-map), including less visible ones such as Azure Files identity, container sizing, host encryption, stored access policies, both vault types, alert processing rules, and region moves. Give each a fresh example and a failure diagnosis.

Re-fetch [A01/A02](SOURCES.md#register) before scheduling: scope, status, duration, language, fees, identification/accommodations, and policies can change. If choosing practice assessment, use Microsoft's new **AI Skills Navigator** recommendation; the legacy Learn assessment is no longer updated. A practice pass, Learn completion, and an exam-interface sandbox are not proof of credential award or operational competence.

For a real administration role, plan separately authorized live training/supervision. This no-deployment roadmap intentionally cannot verify you can execute every portal/tool operation or recover a real workload. Do not hide that limitation when describing your experience.

<a id="questions"></a>
## Original questions — attempt without the worked examples

<a id="q0"></a>
**Q0.** The portal and command session show different subscriptions. Why is repeating a valid deployment command unsafe? [Answer](#ans0)

<a id="q1"></a>
**Q1.** A reviewer loses a group membership but can still alter a VM. List the authorization evidence to inspect; explain why resetting their password is not sufficient access design. [Answer](#ans1)

<a id="q2"></a>
**Q2.** An operator is Contributor, a region policy denies the requested region, and a deletion lock exists on the group. Which conditions can affect a new deployment, a deletion, and cost notification? [Answer](#ans2)

<a id="q3"></a>
**Q3.** A private name resolves correctly, an NSG permits TCP 443, and the connection still times out. Give three nonredundant next checks. [Answer](#ans3)

<a id="q3b"></a>
**Q3b — changed-prefix retry.** On paper, replace the proposed `10.20.10.0/24` subnet with two `/25` subnets covering the same overall range. Name both blocks and their first/last addresses. Do they overlap each other? Would either overlap an existing `10.20.10.0/24`? How many addresses can ordinary workload interfaces use in each new subnet after Azure's reservations, and why is their combined count not 251? This is a new allocation exercise, not permission to split an occupied live subnet. [Explained answer](#ans3b)

<a id="q4"></a>
**Q4.** A short-lived read-only SAS works from the office but not a hotel network. Does that prove the token changed? What else matters, and does geo-redundancy recover an overwritten file? [Answer](#ans4)

<a id="q5"></a>
**Q5.** You change a template's resource name and one dependent operation fails. Why might the old and new resources both incur charges? [Answer](#ans5)

<a id="q6"></a>
**Q6.** A slow VM has low CPU and high disk latency. Why may a bigger CPU size and more availability zones both miss the immediate problem? [Answer](#ans6)

<a id="q7"></a>
**Q7.** A container app can scale to zero under one rule. Can you generalize that to CPU-based scaling and zero total Azure cost? [Answer](#ans7)

<a id="q8"></a>
**Q8.** A staging slot uses a production database. After a destructive schema change, is swapping the old code back a sufficient recovery plan? [Answer](#ans8)

<a id="q9"></a>
**Q9.** The VM CPU chart has data, a log query is empty, and a known fired alert generated no email. Why are these three different investigations? [Answer](#ans9)

<a id="q10"></a>
**Q10.** A backup policy runs daily, the latest successful point is three days old, and ASR replication is healthy. Can you promise one-hour data-loss tolerance? [Answer](#ans10)

<a id="answers"></a>
## Explained answers — inspect the mechanism

<a id="ans0"></a>
**A0.** Tool syntax can be valid while its management context is wrong. The same group name may exist in different subscriptions. Establish tenant/account/subscription/scope and effective inputs before submission; afterward inspect deployment operations and resources in that exact scope. [Return Q0](#q0)

<a id="ans1"></a>
**A1.** Check direct role assignments, other group memberships, inherited assignments at group/subscription/management-group scope, and relevant restrictions/session effects. Removing one membership does not subtract independent rights. Password reset alone is not a substitute for correcting effective authorization and the approved access-revocation process. [Return Q1](#q1)

<a id="ans2"></a>
**A2.** RBAC authorization does not override region policy. The lock can block management deletion even when the operator otherwise has the action. Neither cap spend nor send the budget's notifications; budget scope, thresholds, delayed costs and delivery must be evaluated separately. [Return Q2](#q2)

<a id="ans3"></a>
**A3.** Check effective routes and the return path; all applicable subnet/interface NSGs plus service-side firewall; and the destination listener/port or private-endpoint approval/DNS target correctness. An allowed rule in one NSG and a DNS answer prove only those pieces. Inspect authentication/data permission once the appropriate request reaches the service. [Return Q3](#q3)

<a id="ans3b"></a>
**A3b.** `/25` fixes 25 bits, leaving seven to vary: `2^7 = 128` addresses per block.

| New subnet | Entire range, inclusive | Azure-reserved addresses | Assignable range |
|---|---|---|---|
| `10.20.10.0/25` | `10.20.10.0`–`10.20.10.127` | `.0`, `.1`, `.2`, `.3`, `.127` | `10.20.10.4`–`10.20.10.126` |
| `10.20.10.128/25` | `10.20.10.128`–`10.20.10.255` | `.128`, `.129`, `.130`, `.131`, `.255` | `10.20.10.132`–`10.20.10.254` |

The second range begins immediately after the first ends, so they do not overlap each other. **Both do overlap the original `/24`**, because every address they contain also belongs to that larger range. Do not retain that `/24` as another subnet alongside them. The reserved-address shorthand in the table always uses the same `10.20.10` prefix.

Each `/25` has `128 − 5 = 123` assignable addresses; together they have **246**, not 251. Splitting creates two subnets, so the five-address reservation applies twice: `256 − 10 = 246`. If you got 128 usable per subnet, you counted all bit patterns but forgot Azure's reservations; if you started the second block at `.127`, you included one address in both ranges. Service-specific requirements may further reduce practical capacity. [Source A26](SOURCES.md#a26) · [Return Q3b](#q3b)

<a id="ans4"></a>
**A4.** No. A network restriction can allow the office and deny the hotel, independently of token validity. Also inspect timing/scope/permission and requested operation. Geo-redundancy can propagate an overwrite; versions/snapshots/backups or other configured recovery features address historical states. [Return Q4](#q4)

<a id="ans5"></a>
**A5.** A changed name requests a different resource identity, not necessarily replacement/deletion of the old one. Some resources may succeed before the later failure, leaving partial state. Inventory both actual resources and dependency operations before retry/cleanup; a failed deployment is not an empty environment. [Return Q5](#q5)

<a id="ans6"></a>
**A6.** The evidence suggests an I/O bottleneck, not primarily CPU saturation. Inspect disk limits/capacity/cache and workload access pattern. Zones address a failure boundary; they do not automatically repair disk performance or distribute a single VM's I/O. [Return Q6](#q6)

<a id="ans7"></a>
**A7.** No. The fetched ACA overview excludes CPU/memory scaling from scale-to-zero behavior. Even where zero replicas are supported, registry/logging/networking/other dependent resources can still cost money; verify the chosen plan and full inventory. [Return Q7](#q7)

<a id="ans8"></a>
**A8.** No. A slot swap changes application deployment/configuration behavior, not an automatic reversal of database mutations. Isolate staging, design compatible schema transitions, and validate data recovery separately. A rollback must restore a mutually compatible application/data state. [Return Q8](#q8)

<a id="ans9"></a>
**A9.** Host metrics do not prove guest/application-log collection; inspect AMA/DCR/workspace/schema/time separately. A fired alert proves detection, not delivery. Check its action group, recipients, suppression rule/schedule and notification path without destroying collection evidence. [Return Q9](#q9)

<a id="ans10"></a>
**A10.** No. The daily intended schedule already fails to establish one-hour backup granularity, and failed jobs have left an even older recovery point. Healthy replication is a different mechanism and may reproduce corruption; inspect actual replication lag/recovery points, restore usability, workload consistency and requirements before making a claim. [Return Q10](#q10)
