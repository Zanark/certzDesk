# AZ-900 roadmap — a small system, understood completely

[Home](README.md) · [Azure start](../00_START_HERE.md) · [Revision system](../REVISION_SYSTEM.md) · [Objective map and sources](SOURCES.md#objective-map)

**Source cutoff: 2026-12-12.** Source IDs refer to the [register](SOURCES.md#register). The teaching scenario is an independently fictional community library. It has a catalogue website, staff accounts, book-cover pictures, and a monthly spending limit. You will repeatedly change its requirements rather than memorize a product list.

<a id="route"></a>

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
    R01["How to use the route"]
    R02["M0 — what is a computer service?"]
    R03["M1 — why use a cloud, and who still does the work?"]
    R04["M2 — where Azure resources belong"]
    R05["M3 — choose compute, then trace the network"]
    R06["M4 — store the right data, survive the right failure"]
    R07["M5 — identify the caller, then authorize the action"]
    R08["M6 — estimate costs and govern resources"]
    R09["M7 — make a repeatable change and notice a failure"]
    R10["M8 — integrate, retrieve, and decide whether to book"]
    R11["Original retrieval questions — attempt before opening answers"]
    R12["Explained answers — compare reasoning, not just keywords"]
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
    R12 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#how-to-use-the-route"
    click R02 "#m0--what-is-a-computer-service"
    click R03 "#m1--why-use-a-cloud-and-who-still-does-the-work"
    click R04 "#m2--where-azure-resources-belong"
    click R05 "#m3--choose-compute-then-trace-the-network"
    click R06 "#m4--store-the-right-data-survive-the-right-failure"
    click R07 "#m5--identify-the-caller-then-authorize-the-action"
    click R08 "#m6--estimate-costs-and-govern-resources"
    click R09 "#m7--make-a-repeatable-change-and-notice-a-failure"
    click R10 "#m8--integrate-retrieve-and-decide-whether-to-book"
    click R11 "#original-retrieval-questions--attempt-before-opening-answers"
    click R12 "#explained-answers--compare-reasoning-not-just-keywords"
```

**Text route and direct section links:**

1. [How to use the route](#how-to-use-the-route)
2. [M0 — what is a computer service?](#m0--what-is-a-computer-service)
3. [M1 — why use a cloud, and who still does the work?](#m1--why-use-a-cloud-and-who-still-does-the-work)
4. [M2 — where Azure resources belong](#m2--where-azure-resources-belong)
5. [M3 — choose compute, then trace the network](#m3--choose-compute-then-trace-the-network)
6. [M4 — store the right data, survive the right failure](#m4--store-the-right-data-survive-the-right-failure)
7. [M5 — identify the caller, then authorize the action](#m5--identify-the-caller-then-authorize-the-action)
8. [M6 — estimate costs and govern resources](#m6--estimate-costs-and-govern-resources)
9. [M7 — make a repeatable change and notice a failure](#m7--make-a-repeatable-change-and-notice-a-failure)
10. [M8 — integrate, retrieve, and decide whether to book](#m8--integrate-retrieve-and-decide-whether-to-book)
11. [Original retrieval questions — attempt before opening answers](#original-retrieval-questions--attempt-before-opening-answers)
12. [Explained answers — compare reasoning, not just keywords](#explained-answers--compare-reasoning-not-just-keywords)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## How to use the route

Follow M0 → M1 → M2 → M3 → M4 → M5 → M6 → M7 → M8. Before each new milestone, close the previous page and explain its main decision aloud. If you cannot, use that milestone's **Re-entry** paragraph, retry its exercise, and continue only after the gate. This is repair, not starting the entire course again.

For every milestone, make a four-line note: **requirement → choice → rejected alternative → evidence that would change my mind**. Mark a failed prediction with the mechanism you misunderstood. Avoid copying definitions as your only evidence of learning.

The local revision convention is: retrieve once at the next sitting, again about **2, 7, and 21 days later**, and after switching roadmaps. These intervals are adjustable topic-specific defaults, not Microsoft exam policy, a scientifically guaranteed schedule, or a second compulsory calendar. Later milestones include cumulative prompts; the shared [revision system](../REVISION_SYSTEM.md) coordinates the wider collection. Keep one review queue, merge overlapping reminders, and adjust gaps to your recall and available study time.

<a id="m0"></a>
## M0 — what is a computer service?

**Question:** when you open a catalogue page, what actually happens?

A **computer** runs instructions and stores data. An **application** is a program doing a useful job. Its **operating system** manages hardware, files, and running programs. A **server** is a computer or program serving requests; a **client** asks for something. A **network** carries messages between them. The **internet** connects many networks. A **datacenter** is a building containing computers, networking, power, and cooling. Azure is Microsoft's cloud platform: many services using this infrastructure, exposed through interfaces that customers can request and manage.

Your browser is a client. It asks a remote web application for a catalogue page. The application reads stored book records and sends a response. **Compute** means processing instructions; **storage** means keeping data; **networking** means connecting the participants. Renting one does not automatically supply a correctly designed version of the others.

```mermaid
flowchart TD
    A[Reader's browser] -->|request| B[Library web application]
    B -->|read book records| C[Stored catalogue]
    C -->|records| B
    B -->|page response| A
```

**Figure F900-0:** one request, three responsibilities. Plain text: browser requests page → application reads storage → storage returns records → application returns page. The arrows are messages, not a claim that the browser can access all data directly.

**First exercise — paper, 15–25 minutes.**

1. Draw that route without looking. Label where instructions run and where records survive between requests.
2. Cross out the application's computer. Predict what fails. Restore it and cross out storage.
3. Write one question for each failure: “Is the application running?” and “Can it read the catalogue?”

**Expected result:** compute failure prevents normal responses; storage failure can leave the application running but unable to answer data-dependent requests. If you wrote “the internet is down” for both, separate a connection failure from a processing or data failure. **Retry:** a cached opening page still loads while book searches fail. A **cache** is a stored copy used to avoid repeating work; success of one page no longer proves the database is healthy.

**Safety boundary for this whole roadmap.** All required exercises can be done on paper or with public documentation/calculator pages. Optional portal inspection means using an **already authorized** environment, viewing settings only, and cancelling any creation form. Do not create an account, attach a card, activate a trial, start Cloud Shell, enable a paid tier, or select **Create**, **Deploy**, **Save**, or **Purchase** merely to finish a chapter. If your environment or permissions are unclear, stay on paper.

Microsoft Learn reading is free, but that is not a promise that Azure resources are free. The introductory paths advertise guided exercises and account offers; current availability depends on the specific exercise and offer. Neither an exam-interface sandbox nor a Learn achievement proves that a cloud subscription or lab environment has been supplied. [F04–F08, F10]

**Cost and cleanup:** paper/doc reading creates no cloud resources. Close calculator/portal tabs and discard fictional notes if unwanted; there is no cloud resource to delete. If you independently run an official deployment exercise later, read its entire cleanup procedure and pricing first. A stopped virtual machine can leave chargeable disks and networking. A budget is an alerting mechanism, not a hard spending cap.

**Gate:** explain the difference between compute, storage, network, and a learning webpage without product names. See [Q0](#q0) before proceeding.

<a id="m1"></a>
## M1 — why use a cloud, and who still does the work?

**Re-entry:** a server processes requests; storage persists records; networking moves requests. Draw those three before reading. Start the official [cloud concepts path, F04](SOURCES.md#f04) alongside this milestone.

**Cloud computing** supplies computing services over a network, with resources that can be requested rather than bought as individual physical machines. In a **consumption-based** model, usage influences the bill. This converts some up-front purchasing into ongoing spending; it does not mean every service bills per request or every idle resource is free.

A **public cloud** offers provider-operated services to many customers with logical separation. A **private cloud** is cloud infrastructure dedicated to one organization. **Hybrid cloud** connects private/on-premises infrastructure and public cloud services. “Public” describes the delivery model, not permission to read your files. A library may use public Azure for its website while keeping a legally constrained archive on premises; that is a hybrid design only when those environments are meaningfully connected.

### Service types and shared responsibility

The **shared responsibility model** divides operational duties between provider and customer. It is not a transfer of accountability for the customer's data.

| Type | What you obtain | Library example | Important customer work |
|---|---|---|---|
| **Infrastructure as a service (IaaS)** | Virtual computing, network, and disks | A virtual machine running a legacy catalogue | Patch the guest operating system and application; configure access, data protection, and network exposure. |
| **Platform as a service (PaaS)** | A managed runtime/platform | Host a web application with Azure App Service | Maintain code, configuration, identities, data, and appropriate access; Microsoft manages more of the runtime infrastructure. |
| **Software as a service (SaaS)** | A finished application | Subscribe to a hosted collaboration tool | Manage permitted users, data, settings, and safe use; do not assume the provider chooses these correctly for you. |

**Serverless** means the customer does not manage the underlying servers for that workload; servers still exist. Functions can run code in response to an event. Billing and scaling depend on the plan and workload, not on the word “serverless.”

### Benefits are design possibilities, not automatic outcomes

**High availability** aims to keep a service usable despite component failures. **Reliability** is the broader ability to perform correctly and recover as required. **Scalability** is the ability to handle changing demand. **Vertical scaling** makes an instance larger; **horizontal scaling** adds instances. **Elasticity** adjusts capacity with demand. More compute does not necessarily remove a slow database.

**Predictability** concerns expected performance and cost under known assumptions. Cloud monitoring and tools help measure both, but unmeasured traffic can upset an estimate. **Security** protects systems and data. **Governance** supplies organizational rules and oversight. **Manageability** includes configuring and operating resources through interfaces and automation. Tools enable these benefits; somebody must choose and operate them.

**Worked example F900-W1:** catalogue traffic is modest except during enrolment. A small App Service deployment avoids maintaining a guest OS. Horizontal scaling can help independent web requests when demand rises. The library still protects staff accounts and backs up the right data. Its cost model includes baseline hosting and data transfer, not only clicks.

**Changed-condition retry F900-R1:** the catalogue requires an unsupported operating-system driver. A managed web runtime cannot simply install any driver. Re-evaluate IaaS, accepting guest patching and recovery duties. Now change the requirement again: staff only need a finished email service. Buying SaaS may remove application development, but not account protection or data governance.

**Paper exercise:** create a responsibility grid for “building power, physical server, guest OS, application code, staff accounts, catalogue data” under the three service types. Expected result: power and physical hosts remain provider-operated in these cloud examples; your responsibility for data and access does not disappear. Failure diagnosis: if you assigned every responsibility to Microsoft under SaaS, distinguish operating the software from controlling how your organization uses it. No cloud cost or cleanup.

**Gate:** justify public/private/hybrid and IaaS/PaaS/SaaS separately for the driver and email cases. Explain why adding two instances is not automatically reliability. [Q1](#q1)

<a id="m2"></a>
## M2 — where Azure resources belong

**Re-entry:** service type describes the operational boundary; cloud model describes how infrastructure is provided. Neither tells you where Azure places a resource. Read the core architecture module in [F05](SOURCES.md#f05).

A **resource** is a manageable Azure item, such as a virtual machine or storage account. A **resource group** holds related resources for management and lifecycle. A **subscription** is an Azure management and billing boundary under which resource groups exist. A **management group** organizes subscriptions so rules and access can be applied across them.

```mermaid
flowchart TD
    M[Management group] --> S[Subscription]
    S --> G[Resource group]
    G --> R[Resource]
```

**Figure F900-2:** simplified management hierarchy. Plain text: management group → subscription → resource group → resource. It describes scope and inheritance, not physical containment in a building. Resource groups are not nested inside other resource groups.

A **region** is a geographic area containing Azure datacenters connected by a network. An **availability zone** is a distinct datacenter grouping within a supported region, designed with independent power, cooling, and networking. A **region pair** is a relationship between particular regions used by some platform capabilities. Pairing is not universal automatic replication for your application. **Sovereign regions/clouds** address particular legal or governmental requirements; do not assume services and access match the global cloud exactly.

A resource group's selected region stores its management metadata; resources in it can be in other regions. This is why “move it to a new resource group” does not by itself mean “move the data to another country.”

**Worked example F900-W2:** put the catalogue web resources into a `catalogue-test` resource group and the production resources into a separately controlled group. Both can sit in one subscription for a small organization. A larger organization can separate subscriptions and group them under a management group. Place production compute across supported zones only after checking the service's configuration.

**Changed-condition retry F900-R2:** a rule now requires data to remain in a specified jurisdiction. Resource-group naming cannot enforce physical residency. Investigate service-specific regional placement, replication destinations, and policy; a paired secondary region might matter. Availability-zone resilience alone does not cover destruction of an entire region.

**Paper exercise:** draw two subscriptions, two groups in each, and a storage account in each group. Mark a subscription-wide read permission and predict its scope. Then mark one group for deletion. Expected: subscription scope reaches its descendants; deletion affects resources in that group, not every resource sharing their region. If you drew a zone as a child of a resource group, separate physical placement from management scope.

Optional **view-only** portal equivalent: in an authorized subscription inspect **Resource groups**, select an existing training group, and compare the group's location with its resources' locations. Do not alter anything or delete a real group. Missing groups can mean the wrong directory, subscription filter, or insufficient access, not an empty Azure platform. No new resource means no exercise-created cloud cleanup.

**Gate:** draw both the management hierarchy and the regional failure boundary from memory, and explain why they are different diagrams. [Q2](#q2)

<a id="m3"></a>
## M3 — choose compute, then trace the network

**Re-entry:** a resource is managed under a group/subscription, but has service-specific physical placement. Review [M0's request](#m0). Continue the compute and networking modules in [F05](SOURCES.md#f05).

### Compute: what runs the instructions?

A **virtual machine (VM)** is a software-defined computer with its own guest operating system. Typical supporting resources include a virtual network, network interface, operating-system disk, and possibly data disks and public IP address. An **image** is a starting operating-system/application package. An **IP address** identifies a network interface for communication. A public IP is not mandatory for every VM.

**Virtual Machine Scale Sets** manage groups of VM instances for repeated deployment and scaling. An **availability set** spreads VMs over hardware/update groupings within a datacenter context; it is not the same as placing them in separate zones. **Azure Virtual Desktop** supplies managed desktop/application virtualization for user sessions; it is not the default way to host a public website.

A **container** packages an application and dependencies while sharing a host's operating-system kernel. It is not a complete VM and still needs a hosting service. **Azure Functions** hosts event-triggered code. **Web apps** in App Service host web applications on a managed platform. Choose based on needed control, workload shape, and operating burden, not on which label sounds newest.

**Worked example F900-W3:** the library hosts its web catalogue as a web app, a short book-cover resize step as a function, and an old driver-dependent system on a VM. Containers help package a portable catalogue implementation, but they do not choose its scaling policy, network exposure, or data persistence.

**Changed-condition retry F900-R3:** image processing now runs for hours and needs a special runtime. Re-evaluate hosting limits and the execution model rather than blindly retaining a short event handler. If staff instead require full remote desktops, consider Azure Virtual Desktop rather than confusing user desktops with a web server.

### Networking: how does the request find the service?

A **virtual network (VNet)** is a logically isolated network in Azure. A **subnet** divides its address space. **Peering** connects VNets using Azure networking; connections are not an unrestricted promise of every network reaching every other network. The **Domain Name System (DNS)** translates names into records such as IP addresses; Azure DNS hosts DNS zones. Name resolution is not permission to access the destination.

A **VPN (virtual private network) gateway** connects networks through encrypted tunnels, commonly over the internet. **ExpressRoute** provides private connectivity to Microsoft cloud services through a connectivity provider; it is not simply a faster name for a VPN and should not be assumed encrypted by default.

An **endpoint** is an address/interface at which a service can be reached. A **public endpoint** can be reached over public addressing, subject to access and network controls. A **private endpoint** uses a private address in your VNet for a supported service. “Has an address” and “is authorized to read the data” are separate questions.

**Paper network trace:** write `reader → DNS answer → public website → private data service`. On each arrow ask (1) can the name resolve, (2) is there a route, (3) do network rules allow it, and (4) does the service authorize the caller? These are distinct checks.

Expected: a working DNS lookup does not prove a successful application request. **Retry:** the website resolves correctly, but staff can reach the private data service only from an approved network. Do not make storage anonymous to “fix DNS.” Investigate where the client is connecting from and which name/address it resolves.

**Safe exercise:** make a choice table for VM/web app/container/function/virtual desktop, then redraw the request with a private endpoint. Use public module diagrams only; no VM or gateway deployment is required. If a VM exercise asks you to permit internet administration ports, do not implement it here. Gateways, desktops, VMs, disks, and public IPs can incur continuing charges; there are none to clean up in paper practice.

**Gate:** name every component a VM needs without assuming a public IP; explain DNS versus connectivity versus authorization. Retrieve M1's shared responsibility model for your chosen host. [Q3](#q3)

<a id="m4"></a>
## M4 — store the right data, survive the right failure

**Re-entry:** compute executes; storage persists. A region and a resource group are different boundaries. Read the storage module in [F05](SOURCES.md#f05) and redundancy details in [F11](SOURCES.md#f11).

A **storage account** is the Azure resource providing a namespace and settings for supported storage services. **Blob Storage** holds objects such as pictures, videos, and documents. A **blob container** groups blobs; this “container” is not a running compute container. **Azure Files** provides managed shared file storage. **Queue Storage** holds messages for components to process later. **Table Storage** stores nonrelational structured entities. A VM's **managed disk** supplies block storage for its operating system/data, rather than a shared catalogue picture service.

General-purpose v2 accounts support common storage services, while premium/specialized options target particular workloads. Choose account type, performance, redundancy, and service support together. “Storage account” is not one universal performance level.

### Access frequency and failure scope

Blob **access tiers** trade storage price against retrieval/access costs and latency: hot for frequent access, cool/cold for less frequent online access, archive for offline data requiring rehydration before normal use. **Rehydration** returns archived data to an online tier. Minimum-retention and early-deletion charges can matter. Cheapest storage per gigabyte is not necessarily cheapest total use.

**Redundancy** keeps multiple copies for infrastructure failures:

- **LRS**, locally redundant storage: copies within a primary datacenter setting.
- **ZRS**, zone-redundant storage: synchronous copies across zones in the primary region.
- **GRS**, geo-redundant storage: primary local redundancy plus asynchronous copying to a second region.
- **GZRS**, geo-zone-redundant storage: primary zone redundancy plus asynchronous copying to a second region.
- The **RA** prefix adds read access to a geo-secondary; it does not make the secondary generally writable.

**Synchronous** means the write waits for the required copies. **Asynchronous** means another copy follows later, so recent writes may be missing after a disaster. Region/service support varies. Current documentation says archive is not supported on ZRS/GZRS/RA-GZRS accounts. Most importantly, replicas can repeat a deletion: redundancy is not a substitute for recoverable historical copies.

**Worked example F900-W4:** store frequently displayed covers as hot blobs. Use a queue to request resizing without forcing every reader to wait for the worker. Use Azure Files if a legacy tool needs a shared file path. For a required single-zone outage tolerance, investigate ZRS rather than relying on LRS. Preserve deleted-file recovery separately.

**Changed-condition retry F900-R4:** seven-year records are rarely read but must be retrievable within minutes. Archive's offline access may violate that requirement; consider an online tier despite its higher storage cost. Now make regional loss the failure requirement: ZRS alone is insufficient, and geo-copying still does not promise zero lost recent writes.

### Moving and migrating are different jobs

**AzCopy** is a command-line data-transfer tool; **Azure Storage Explorer** is a graphical storage-management tool; **Azure File Sync** synchronizes/caches Azure file-share content with supported Windows servers. You do not need to install or execute any of these here. **Azure Migrate** helps discover, assess, and migrate workloads. **Azure Data Box** uses a physical appliance to move large data sets when network transfer is unsuitable. Copying a folder is not the same as assessing a whole server migration.

**Paper exercise:** design the cover store and historical archive with columns for access pattern, service, tier, failure scope, and recovery method. Predict an accidental deletion and a zone failure separately. Expected: a historical recovery feature handles the former; redundancy addresses the latter. Failure diagnosis: if your only answer is “more replicas,” ask whether all replicas accepted the same wrong deletion.

Optional inspection: use the official [lab directory F07](SOURCES.md#f07) to read the blob exercise without executing it. No upload, public access change, SAS generation, or paid storage is required. Paper cleanup is none. Real independent practice would also incur transaction, retention, recovery, replication, and data-transfer costs.

**Gate:** defend service and tier choices under changed retrieval time and changed failure scope; recall M3's distinction between network access and data permission. [Q4](#q4)

<a id="m5"></a>
## M5 — identify the caller, then authorize the action

**Re-entry:** DNS supplies names/addresses; networking supplies a path; neither proves permission. Read the identity/security module in [F05](SOURCES.md#f05).

An **identity** represents a user, application, or device. A **directory** organizes identities and related settings. **Microsoft Entra ID** supplies cloud identity and access capabilities; a **tenant** is an organization's directory instance. **Microsoft Entra Domain Services** provides managed traditional domain capabilities such as domain join and familiar legacy protocols. These are related products, not interchangeable names for every directory service.

**Authentication** establishes who the caller is. **Authorization** determines what that identity may do. **Single sign-on (SSO)** lets a signed-in identity access multiple authorized applications without repeatedly entering credentials. **Multifactor authentication (MFA)** combines different categories of proof, such as knowledge and possession; two passwords are not two independent factors. **Passwordless** authentication avoids a typed password using methods such as approved passkeys or security keys.

**External identities** support collaboration with people outside your organization; a guest does not need employee-wide rights. **Conditional Access** evaluates signals such as user, device, and risk to make access decisions, for example requiring MFA. Feature licensing and policies matter; do not create or alter tenant-wide sign-in rules as a beginner exercise.

**Azure role-based access control (RBAC)** grants permissions using a **role assignment**: principal (who), role (allowed actions), and scope (which resources). Broader assignments are inherited by descendants. Directory roles and Azure resource roles control different planes; being a tenant administrator is not a reason to grant everyone subscription ownership.

```mermaid
flowchart TD
    A[Caller presents identity] --> B[Authentication checks identity]
    B --> C[Authorization checks action and scope]
    C --> D[Allowed request reaches resource]
```

**Figure F900-5:** conceptual checks, not a complete protocol diagram. Plain text: identify caller → verify identity → check permitted action/scope → allow permitted request. A network restriction can still prevent the request from arriving.

**Zero Trust** means verify explicitly, use least privilege, and assume breach. **Least privilege** gives only the permissions needed. **Defense in depth** places controls at multiple layers so one failure need not expose everything: staff MFA, restricted network paths, tightly scoped roles, protected data, and monitoring address different risks. **Microsoft Defender for Cloud** helps assess cloud security posture and provide workload protection; it is neither an automatic guarantee of compliance nor a replacement for configuring access. Features may have paid plans.

**Worked example F900-W5:** invite a visiting catalogue reviewer as an external identity. Give resource Reader access only to the training group if the task is inspection of settings. Staff editing catalogue data need appropriate application/data permissions; broad subscription Contributor is not a precise substitute.

**Changed-condition retry F900-R5:** the reviewer signs in successfully but cannot read blobs. Authentication succeeded. Check the intended data permission, scope, and network path before resetting passwords or granting Owner. If they can modify settings outside the group, look for a broader inherited assignment: adding a narrower role does not remove a wider grant.

**Paper exercise:** write three access requests as `(who, action, scope)`: inspect training resources, edit one application's data, manage role assignments. Pick different rights for each and state a revocation action. Expected: inspection is narrower than modification; changing others' access is its own sensitive duty. Failure diagnosis: “MFA permits editing” confuses authentication strength with authorization.

No live user creation, invitation, license purchase, policy change, or access assignment is required. Paper practice costs nothing and has no cloud cleanup; an independent live identity lab would require removing only its test identities/assignments and checking license effects.

**Gate:** explain a failed request using authentication, authorization, scope inheritance, and network reachability separately. Retrieve M1's customer responsibilities. [Q5](#q5)

<a id="m6"></a>
## M6 — estimate costs and govern resources

**Re-entry:** subscriptions organize billing/management; roles grant permitted actions. A **policy** checks resource rules; it is not an identity role. Read the cost and governance modules in [F06](SOURCES.md#f06), the calculator exercise [F08](SOURCES.md#f08), and the budget caution [F12](SOURCES.md#f12).

### A bill is a consequence of choices and time

Cost can depend on region, service tier, duration, capacity, transactions, licenses, redundancy, and data leaving a region/service. Pay-as-you-go trades flexibility for usage charges. Reservations and savings-plan commitments can reduce eligible predictable compute cost but introduce commitment constraints. Spot capacity can be cheaper but interruptible. None is automatically best for every workload or removes all associated costs.

The **pricing calculator** estimates selected services under your assumptions; it does not create resources or charge you for selecting products. **Cost Management** helps analyze actual spending, allocate it, and set budgets/alerts. **Tags** are metadata key/value labels such as `CostCentre=Library`; they help organization and cost allocation, not authorization or automatic inheritance in every situation.

**Worked example F900-W6:** use illustrative, invented rates of 0.10 currency units per VM-hour and 3 units per disk-month. Two VMs running 100 hours each cost `2 × 100 × 0.10 = 20` compute units; two retained disks add `2 × 3 = 6`, giving 26 before networking, tax, and other services. Stopping use of the VM CPU does not explain away retained disks.

**Changed-condition retry F900-R6:** the service must run continuously and traffic leaving it grows tenfold. Shorter compute hours are no longer your main savings option; review right-sizing, commitments only if justified, and data-transfer charges. A storage price reduction may be irrelevant to the new largest cost.

**Public calculator exercise, no sign-in/purchase required:**

1. Open the calculator through [F08](SOURCES.md#f08). Start with an empty estimate and add one VM.
2. Record region, operating system, size, purchase model, quantity, hours, currency, and date. Read the displayed estimate; do not copy this roadmap's invented rates as Azure prices.
3. Change only hours, then restore them and change quantity. Explain which subtotal changed.
4. Add disks/networking if the calculator item does not include them. List remaining omissions rather than calling the subtotal a complete bill.

Expected: changes in the assumptions change the estimate, with some costs independent of VM running time. If nothing changes, check whether you edited a different item, selected a commitment model, or are reading the previous total. **Cleanup:** remove calculator items or close the tab; no Azure resources were deployed.

**Budget warning:** budgets **do not stop consumption**. Current guidance describes normal cost-data delays of roughly **8–24 hours**, with budget evaluation every **24 hours**. An alert is not an instant fuse. Free training content and trial offers do not turn an ordinary subscription into an unlimited free lab.

### Governance: grant, constrain, protect, classify

**Azure Policy** evaluates resource configuration against rules; effects can audit, deny, or help remediate supported settings. A policy requiring a region does not grant anyone permission to deploy there. **Resource locks** guard against accidental changes/deletion at the management layer: **CanNotDelete** blocks deletion; **ReadOnly** can block modifications and operations you might not expect. Locks are not backups or data-plane access rules.

**Microsoft Purview** provides data governance, discovery, classification, and related compliance capabilities; understand the purpose rather than assuming it enforces every Azure configuration. A metadata tag saying `Sensitive=true` alone neither encrypts nor restricts a file.

**Paper exercise:** classify four requirements: “May inspect” → RBAC; “Only allowed regions” → Policy; “Do not accidentally delete this group” → lock; “Discover/classify sensitive data” → Purview. Add tags for cost attribution and a budget for notification. Expected: multiple controls coexist because their jobs differ.

**Retry:** a permitted deployment is denied even though its operator is Contributor. Investigate policy, locks, scope, and exact error; do not immediately increase privileges. No portal changes are required. Independent live governance work can affect unrelated resources through inheritance; keep it outside this roadmap's practice boundary.

**Gate:** calculate the fictional total and explain its omissions, then distinguish a budget, tag, lock, role, and policy without looking. Retrieve M2's inheritance model. [Q6](#q6)

<a id="m7"></a>
## M7 — make a repeatable change and notice a failure

**Re-entry:** RBAC authorizes; Policy evaluates rules; locks protect management operations. Read management/deployment and monitoring modules in [F06](SOURCES.md#f06).

### Management tools share a destination

The **Azure portal** is a graphical management interface. **Azure CLI** is a command-line tool; **Azure PowerShell** supplies command-based administration through PowerShell. **Azure Cloud Shell** is a browser-accessible shell environment that can run these tools. A shell is an interface for issuing commands, not a separate free Azure subscription. Do not launch it for this route: startup/storage and commands can have effects.

**Azure Resource Manager (ARM)** is Azure's resource-management/deployment service. **Infrastructure as code (IaC)** describes infrastructure in reviewable files instead of only manual clicks. **ARM templates** are declarative JSON documents: they describe the requested resource state rather than every mouse click. **JSON** is a structured text format of named properties and values. Reusing an appropriately parameterized template reduces configuration drift; it does not exempt changes from access control, policy, quota, price, or service limitations.

**Azure Arc** extends Azure management capabilities to supported resources beyond Azure, including on-premises/multicloud systems. Registering something with Arc is not automatically moving its compute/data into an Azure region.

**Worked example F900-W7:** the library records a desired training group, storage resource, permitted region, and tags in an infrastructure specification. A reviewer can compare desired settings before deployment. Both a portal deployment and a template deployment still face the same applicable policy and permissions.

**Changed-condition retry F900-R7:** an operator changes a setting manually after deployment. The file no longer necessarily matches the live resource. Compare desired state and observed state before reapplying; do not assume “IaC” means no drift can happen.

**Paper exercise:** describe three deployment steps in plain English, then rewrite them as desired properties: name, region, tag, access setting. Expected: declarative properties describe the result, not a recording of clicks. Failure diagnosis: a successful submission is not proof every dependent resource succeeded. No code execution, installations, or deployments are required.

### Choose the right monitoring question

**Monitoring** means collecting signals and using them to understand a system. A **metric** is a numeric time series, such as request count each minute. A **log** contains timestamped event/record details. An **alert** evaluates a condition and can trigger notification/action.

- **Azure Monitor** collects and analyzes telemetry. **Log Analytics** lets you query log data in workspaces. A **workspace** is a logical container for log data/configuration.
- **Application Insights** supplies application observability such as failed requests, dependencies, and response times. A **dependency** is another service an application calls.
- **Azure Service Health** reports relevant Azure service incidents, planned maintenance, and advisories affecting your services/subscriptions.
- **Azure Advisor** recommends improvements such as reliability, security, performance, operational, and cost changes. A recommendation is not an automatically implemented fix.

**Worked diagnosis:** users report slow searches. Azure service health information can reveal a platform issue, while application response times and dependency failures help localize an application/data problem. A CPU metric alone cannot tell you which book search failed; a request log may. Advisor is not the first place to find a particular failed request.

**Changed-condition retry:** requests have normal latency but many staff report sign-in failures. Revisit identity/access signals and recent configuration rather than scaling web compute simply because it is available.

**Paper exercise:** create four incident cards: Azure regional incident, one failed catalogue query, sustained high CPU, oversized unused resource. Match Service Health, application/log telemetry, metric alert, and Advisor respectively; give one reason each is not interchangeable. Expected: signal selection follows the question, not a memorized service slogan.

Optional view-only portal exercise: read an existing authorized resource's **Metrics** graph and **Activity log**. Change only view filters, not alert rules or diagnostic settings. Missing data can mean the wrong time window, no activity, missing collection, or wrong scope. Do not infer “healthy” from an empty graph. Paper cleanup is none; independent live monitoring can charge for ingestion, retention, queries, and alerting.

**Gate:** trace desired-state submission through permissions/policy to a resource, then select evidence for a failed application request. Retrieve M4's recoverability distinction. [Q7](#q7)

<a id="m8"></a>
## M8 — integrate, retrieve, and decide whether to book

**First, close the notes.** Draw the library's browser, web host, identity checks, data store, network boundary, management hierarchy, cost attribution, and monitoring signal. Explain each arrow and who owns its configuration.

**Capstone F900-C1 — paper only:** the public catalogue serves covers, an external reviewer may inspect training configuration but not edit production, records must remain in an approved geography, and the budget owner needs spending warnings. Choose hosting, storage/tier, identity/scope, policy/locks/tags, monitoring, and a calculator model. State one customer responsibility and one failure your design does not yet survive.

**Changed-condition retry:** the region fails, a staff account is compromised, and a cover is accidentally deleted. These are three different events; one redundancy setting does not solve all of them. Add a recovery plan, identity containment, and recoverable historical copies where appropriate. State new cost/operating consequences instead of claiming free resilience.

**Rubric:** a defensible answer separates access from reachability, management scope from geography, redundancy from backup, estimates from invoices, and warnings from hard caps. If one distinction fails, return to its milestone and repeat using a different workload. This is a learning gate, not a predicted exam score.

### Spaced and cross-roadmap retrieval

| When | Closed-book task | Repair route |
|---|---|---|
| Next sitting after M2 | Explain SaaS responsibilities, then draw resource hierarchy. | [M1](#m1), [M2](#m2) |
| After M4, about day 2 | Trace DNS → host → storage; change frequency and failure scope. | [M3](#m3), [M4](#m4) |
| After M6, about day 7 | Explain why successful MFA, Contributor, and a budget still do not guarantee safe/cheap deployment. | [M5](#m5), [M6](#m6) |
| After M8, about day 21 | Redesign the capstone without notes, then use the objective map to find omissions. | [SOURCES.md](SOURCES.md#objective-map) |
| Before AZ-104, however recently you finished | Solve [AZ-104's entry diagnostic](../AZ104/ROADMAP.md#a0); no automatic skip for holding AZ-900. | Its linked repair sections |
| While studying another certification | Explain that service's identity, network path, data persistence, spending, and monitoring using this library model. | [Hub](../README.md), [shared revision system](../REVISION_SYSTEM.md) |

Other role-based roadmaps may emphasize application development, architecture, AI, security, or delivery. Carry the model, not an assumption that all exams require the same products. When a later roadmap uses a familiar acronym, reconstruct its meaning and responsibility boundary before skipping anything.

### Exam readiness is a separate decision

1. Reopen current official [credential and guide sources](SOURCES.md#register); compare effective date and every objective with the [map](SOURCES.md#objective-map). Update for your actual exam date/language.
2. Explain each mapped objective with a fresh example and reject a plausible alternative. Revisit weak sections rather than simply rereading the entire document.
3. Use the **new AI Skills Navigator practice assessment** linked by Microsoft, if you choose to sign in separately. Treat results as feedback, not a guarantee or credential. Do not rely on the explicitly no-longer-updated legacy assessment as current coverage.
4. Explore the exam-interface sandbox linked by Microsoft if desired; it is not an Azure lab. Check current booking requirements, identification, accommodations, region-specific price, and policies directly before committing money.

No exam registration or account creation is part of this document. The formal assessment is proctored; original questions below are teaching exercises, not recalled live exam questions. [F01–F03]

<a id="questions"></a>
## Original retrieval questions — attempt before opening answers

<a id="q0"></a>
**Q0.** The opening page loads but each catalogue search fails. Why is “the server works” insufficient evidence? [Answer A0](#ans0)

<a id="q1"></a>
**Q1.** A vendor operates your SaaS application. A former employee can still sign in. Which responsibility did outsourcing fail to remove, and why is adding more application instances irrelevant? [Answer A1](#ans1)

<a id="q2"></a>
**Q2.** An operator moves a storage resource into a resource group whose metadata region is different. Has the operator proved that its data moved there? [Answer A2](#ans2)

<a id="q3"></a>
**Q3.** A private data-service name resolves, yet requests fail. Give two distinct next checks and explain why changing to anonymous access is not a diagnostic shortcut. [Answer A3](#ans3)

<a id="q4"></a>
**Q4.** A team enables geo-redundancy and puts every document in archive. Why can a mistaken deletion and a five-minute retrieval requirement both still be problems? [Answer A4](#ans4)

<a id="q5"></a>
**Q5.** A reviewer gets Reader on one group but still edits another group. What access evidence should you inspect before blaming MFA? [Answer A5](#ans5)

<a id="q6"></a>
**Q6.** A budget warning arrives after the threshold was exceeded. Is that alone evidence of a malfunction? What would you change in your safety plan? [Answer A6](#ans6)

<a id="q7"></a>
**Q7.** A successful template submission is followed by slow search requests. Which two different questions do deployment evidence and application telemetry answer? [Answer A7](#ans7)

<a id="answers"></a>
## Explained answers — compare reasoning, not just keywords

<a id="ans0"></a>
**A0.** One request may use a cached/static page while searches require a working application-to-storage path. Observe the failed request and its dependencies; the partial success narrows the failure but does not prove all components healthy. [Return Q0](#q0)

<a id="ans1"></a>
**A1.** Managing authorized organizational users remains a customer duty. Disable/revoke the inappropriate access through the approved identity process; adding compute changes capacity, not that user's authorization. [Return Q1](#q1)

<a id="ans2"></a>
**A2.** No. Management grouping and data location are different. Inspect the resource's actual region and service-specific replication settings; moving data can require a separate supported migration. [Return Q2](#q2)

<a id="ans3"></a>
**A3.** Check the client's network route/rules and the caller's data permission/scope separately. DNS only proved a name produced a record. Anonymous access changes the security requirement rather than identifying which legitimate check failed. [Return Q3](#q3)

<a id="ans4"></a>
**A4.** Replication can propagate an unwanted change; recoverable versions/backups address historical recovery. Archive is offline and requires rehydration, so it may violate fast retrieval even when its storage rate is low. [Return Q4](#q4)

<a id="ans5"></a>
**A5.** Inspect direct and inherited role assignments, including group membership and broader subscription scopes. A narrow Reader grant does not subtract a broader write grant. MFA addresses authentication proof, not the effective permission set. [Return Q5](#q5)

<a id="ans6"></a>
**A6.** Not by itself. Costs and budget evaluation are delayed, and budgets do not stop resources. Use conservative estimates, explicit resource lifetimes, independent authorization before paid work, review of all retained resources, and alerts as one layer rather than a guaranteed cap. [Return Q6](#q6)

<a id="ans7"></a>
**A7.** Deployment evidence asks whether the requested configuration was accepted/applied, including dependent operations. Application telemetry asks how requests behave after deployment. Both matter: neither a successful deployment nor a quiet platform-status page proves searches are healthy. [Return Q7](#q7)
