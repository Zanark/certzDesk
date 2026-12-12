# AZ-104 — first-party evidence and objective-by-objective map

[Home](README.md) · [Roadmap](ROADMAP.md) · [Azure start](../00_START_HERE.md) · [Revision system](../REVISION_SYSTEM.md)

<a id="register"></a>
## Source register: accessed 2026-12-12

Every successful source below was **actually fetched** on that date. These are Microsoft Learn or MicrosoftLearning official materials, not search snippets. Page metadata update dates are distinct from the access date. URLs are living sources; facts are cutoff-bound. “Lab read” does not mean “lab executed,” and a module index establishes a reading route rather than verification of every linked unit.

<a id="a01"></a>
**A01 — [Microsoft Certified: Azure Administrator Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-administrator/).** Credential page read, metadata updated 2026-11-03, displayed last updated **04/17/2026**. Supports credential name, intermediate level, expected background, 100-minute assessment, 12-month renewal, country/region-dependent fee, scheduling route, and new-vs-legacy practice notice. Limits: booking/login not exercised; dynamic “Prepare” area had no expanded paths in fetched text. Generic “you've earned” UI is not evidence that the author/reader holds a credential.

<a id="a02"></a>
**A02 — [Study guide for Exam AZ-104: Microsoft Azure Administrator](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-104).** Complete objectives, audience and change log read; metadata updated 2026-11-30; skills measured **as of April 17, 2026**. Supports all domain weights, the 82 mapped leaf bullets, 700 passing scaled score, practice recommendation, and annual-renewal summary. Limits: guide says related topics may be assessed and localized versions can lag; a generic statement about two versions is not a second actual list in the fetched text.

<a id="a03"></a>
**A03 — [Credential expiration policies](https://learn.microsoft.com/en-us/credentials/support/credential-expiration-policy).** Full policy read; metadata updated 2026-11-30. Accessed through the older certification-expiration-policy path, redirected here. Supports one-year role-based certification validity, renewal before expiry, fundamentals non-expiry, and potential retirement. Limits: does not prove a specific person's renewal eligibility; current renewal instructions must be checked before acting.

<a id="a04"></a>
**A04 — [AZ-104: Prerequisites for Azure administrators](https://learn.microsoft.com/en-us/training/paths/az-104-administrator-prerequisites/).** Learning path and two module descriptions read; metadata updated 2026-10-28. Points to introductory Cloud Shell and JSON ARM deployment modules and lists the three fundamentals learning paths as educational prerequisites. Supports A0/A5's bridge. Limit: recommended training order is not a requirement to hold the AZ-900 credential.

<a id="a05"></a>
**A05 — [AZ-104: Manage identities and governance in Azure](https://learn.microsoft.com/en-us/training/paths/az-104-manage-identities-governance/).** Path and six module descriptions read; metadata updated 2026-11-04. Includes Entra concepts, identity management, core Azure architecture, Policy initiatives, RBAC, and SSPR. Supports A1/A2 reading selections. Limits: current index retains some old “Azure Active Directory” wording; the roadmap uses Microsoft Entra ID. Not proof that every module covers every guide bullet in equal depth.

<a id="a06"></a>
**A06 — [AZ-104: Implement and manage storage in Azure](https://learn.microsoft.com/en-us/training/paths/az-104-manage-storage/).** Path and four module descriptions read; metadata updated 2026-10-28. Modules: storage accounts, Blob Storage, storage security, Azure Files. Supports A4's official reading route, including account endpoints, replication, tiers, object replication, SAS and files. Limit: current per-feature support/licensing must be verified before deployment.

<a id="a07"></a>
**A07 — [AZ-104: Deploy and manage Azure compute resources](https://learn.microsoft.com/en-us/training/paths/az-104-manage-compute-resources/).** Path and five module descriptions read; metadata updated 2026-10-28. Includes VM introduction/availability, App Service plans/apps, and ACI. Supports A6–A8. Important limit: **the fetched index does not list a Container Apps module**; use A15/A16 rather than assume this path alone covers the current compute objectives.

<a id="a08"></a>
**A08 — [AZ-104: Configure and manage virtual networks for Azure administrators](https://learn.microsoft.com/en-us/training/paths/az-104-manage-virtual-networks/).** Path and eight module descriptions read; metadata updated 2026-10-28. Includes VNet/subnet, NSG, DNS, peering, routes, Load Balancer, Application Gateway, Network Watcher. Supports A3 and networking investigation in A9. Limit: Application Gateway appears in the path but is not a separate leaf objective in this cutoff's AZ-104 list; do not inflate its weight or substitute it for Load Balancer.

<a id="a09"></a>
**A09 — [AZ-104: Monitor and back up Azure resources](https://learn.microsoft.com/en-us/training/paths/az-104-monitor-backup-resources/).** Path and three module descriptions read; metadata updated 2026-10-28. Covers Backup introduction, VM backup, and VM diagnostic monitoring. Supports A9/A10 route. Limit: supplement the index for the current guide's newer/detailed objectives using A11/A17/A23; course completion does not prove restore success.

<a id="a10"></a>
**A10 — [AZ-104 Microsoft Azure Administrator — Content Directory](https://microsoftlearning.github.io/AZ-104-MicrosoftAzureAdministrator/).** Full official lab/demo index read. Labs 01, 02a/b, 03, 04–08, 09a/b/c, 10 and 11 cover identity, governance, templates, networking, storage, VMs, hosting, protection, monitoring. Supports follow-on lab selection in the map. Limits: public instructions do not supply a subscription. Specific failed lab fetches are recorded below rather than mislabelled as read.

<a id="a11"></a>
**A11 — [Lab 10 — Implement Data Protection](https://microsoftlearning.github.io/AZ-104-MicrosoftAzureAdministrator/Instructions/Labs/LAB_10-Implement_Data_Protection.html).** Entire lab read. Supports subscription requirement, VM/vault creation sequence, backup-policy and first-job states, diagnostics, ASR replication health, and cleanup dependencies/security cautions. Limits: live deployment not run; lab teaches replication setup more directly than full restore/failover execution, so roadmap explicitly adds paper verification/isolated-test planning instead of claiming executed recovery.

<a id="a12"></a>
**A12 — [Lab 03 — Manage Azure resources by using Azure Resource Manager Templates](https://microsoftlearning.github.io/AZ-104-MicrosoftAzureAdministrator/Instructions/Labs/LAB_03b-Manage_Azure_Resources_by_Using_ARM_Templates.html).** Tasks through deployment/Bicep and cleanup read, ending in the key-takeaways section. Supports template export/edit, separate parameter files, portal/PowerShell/CLI interfaces, Bicep reading, deployment verification, and explicit shell subscription-context warnings. Limits: commands were only read, never executed; examples create multiple billable disks and are not this roadmap's required practice.

<a id="a13"></a>
**A13 — [Lab 04 — Implement Virtual Networking](https://microsoftlearning.github.io/AZ-104-MicrosoftAzureAdministrator/Instructions/Labs/LAB_04-Implement_Virtual_Networking.html).** Tasks, NSG/ASG example, public/private DNS and cleanup read; trailing additional-learning section not fully read. Supports non-overlapping address planning, normal-subnet five-address reserve, template/portal choices, lower-priority-number rule examples, DNS and private-zone links. Limits: lab deploys no VMs in the ASG section, so its rule creation alone does not demonstrate real allowed traffic. No network resources or DNS zones were created here.

<a id="a14"></a>
**A14 — [Lab 07 — Manage Azure Storage](https://microsoftlearning.github.io/AZ-104-MicrosoftAzureAdministrator/Instructions/Labs/LAB_07-Manage_Azure_Storage.html).** Entire lab read. Supports account/network/protection settings, private blob expected failure, limited SAS access, file-share management, VNet restriction failure, lifecycle rule example, and cleanup. Limits: example contains long immutable retention and key-access changes; these must not be blindly executed in a disposable/production lab. Some lab summary phrasing is simplified; the roadmap does not equate blob containers with compute containers or backups with redundancy.

<a id="a15"></a>
**A15 — [Lab 09c — Implement Azure Container Apps](https://microsoftlearning.github.io/AZ-104-MicrosoftAzureAdministrator/Instructions/Labs/LAB_09c-Implement-Azure-Container-Apps.html).** Entire lab read. Supports portal app/environment creation decisions, ingress/sample-app verification, and explicit subscription requirement. Includes links to configure/implement Container Apps modules as further reading. Limits: quickstart success is not proof of registry authentication, production scale behavior, or current feature availability for every plan; no app was deployed.

<a id="a16"></a>
**A16 — [Azure Container Apps overview](https://learn.microsoft.com/en-us/azure/container-apps/overview).** Full fetched overview/features read; metadata updated 2026-07-07. Supports managed hosting, ingress, revisions, registry integration, scaling triggers, and important exception: CPU/memory-based scaling cannot scale to zero. Limits: pricing, quotas, and workload-profile-specific constraints need separate review before actual sizing.

<a id="a17"></a>
**A17 — [Lab 11: Implement monitoring](https://microsoftlearning.github.io/AZ-104-MicrosoftAzureAdministrator/Instructions/Labs/LAB_11-Implement_Monitoring.html).** Entire lab read. Supports AMA/DCR/workspace flow, heartbeat/performance evidence before VM deletion, Activity Log versus VM metrics, alert/action group/processing-rule separation, notification delays and retained logs. Limits: deletion-based trigger and CLI fallback are **not executed** or prescribed here; the roadmap's KQL example uses an explicitly fictional table.

<a id="a18"></a>
**A18 — [What is Bicep?](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/overview).** Introductory model/features and start of processing explanation read; metadata updated 2026-12-08. Supports declarative desired state, ARM compilation, references/dependencies, preview/what-if and export/decompile reading routes. Limits: experimental/advanced extensions, installation, and linked tooling were not exercised; the roadmap's sample is illustrative/uncompiled.

<a id="a19"></a>
**A19 — [Tutorial — Create and manage budgets](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets).** Introductory behavior, prerequisites/scopes, configuration, alerts, evaluation, and action-group sections read; metadata updated 2026-11-18. Supports **no consumption stop**, typical **8–24-hour** data delay, **24-hour** evaluation, scope/access and actual/forecasted notification distinction. Limits: tutorial uses EA examples; agreement/scope/new-subscription differences exist; an action group does not magically create a guaranteed instant spending cap.

<a id="a20"></a>
**A20 — [Data redundancy — Azure Storage](https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy).** Primary/secondary sections through start of GZRS detail read; metadata updated 2026-12-01. Supports local/zone/geo distinctions, asynchronous loss risk, read-access variants, archive compatibility and deletion/overwrite propagation. Limits: later feature matrices were not fully read; real service/region compatibility must be checked.

<a id="a21"></a>
**A21 — [Allow users to reset their password with Microsoft Entra self-service password reset](https://learn.microsoft.com/en-us/training/modules/allow-users-reset-their-password/).** Module description/objectives/prerequisites and unit index read; metadata updated 2026-10-28. Supports SSPR teaching route and this module's P1-capable tenant/Authentication Policy Administrator exercise prerequisites. Limit: not a universal licensing claim for every SSPR mode; units and a real tenant were not exercised.

<a id="a22"></a>
**A22 — [Microsoft Learn frequently asked questions (FAQs)](https://learn.microsoft.com/en-us/training/support/faq).** General/profile sections read; metadata updated 2026-07-29. Supports free public training, no profile required for reading, achievements versus credentials and account-dependent features. Limit: does not establish a free subscription/sandbox for these individual labs.

<a id="a23"></a>
**A23 — [Overview of the Backup vaults](https://learn.microsoft.com/en-us/azure/backup/backup-vault-overview).** Full fetched overview read; metadata updated 2026-10-27. Supports distinct Backup vault workload support, policy/recovery-point storage, redundancy/encryption/RBAC and protection identity considerations. Limits: exact source/protection-mode matrix and region support must be checked before real use; not all workloads use the same vault type.

<a id="a24"></a>
**A24 — [Use the Azure portal to enable end-to-end encryption using encryption at host](https://learn.microsoft.com/en-us/azure/virtual-machines/disks-enable-host-based-encryption-portal).** Successfully fetched through the Microsoft Learn documentation tool after the initial web-fetch transport failure. Introductory behavior, restrictions, supported sizes, subscription feature registration and platform-managed-key portal procedure read. Supports A6's host-encryption mechanism, deallocation/reallocation and prior-Azure-Disk-Encryption restriction. Limits: no registration or maintenance performed; later customer-managed-key setup was not fully reviewed and no complete supported-size inventory is claimed.

<a id="a25"></a>
**A25 — [Grant limited access to Azure Storage resources using shared access signatures (SAS)](https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview).** Successfully fetched through the Microsoft Learn documentation tool after the initial web-fetch transport failure. Types, stored-policy compatibility, signing/authorization and token behavior read. Supports A4's distinction between user delegation, service and account SAS; stored policies apply to supported service SAS, not user delegation/account SAS. Limits: current page describes user delegation across more than Blob Storage; check exact target-service/API support rather than relying on older Blob-only summaries. No SAS or credential was generated.

<a id="a26"></a>
**A26 — [Azure Virtual Network FAQ](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-faq).** Accessed **2026-12-12**; metadata updated 2026-07-09. Configuration questions on address ranges, subnet non-overlap, reserved addresses and minimum size read directly. Supports A3's ordinary IPv4 subnet rule: first four plus last address reserved, smallest supported prefix `/29`, and subnet address spaces cannot overlap. The annotated `/24` and `/25` examples apply those rules to original teaching addresses. Limits: this is generic VNet guidance, not a promise that a specific service fits a `/29`; services may require larger subnets/additional capacity. IPv6 and unrelated legacy FAQ behavior are outside this calculation; no subnet was deployed.

### Failed fetches and research limits

Attempts to fetch official labs **01 (identities), 08 (VMs), 09a (web apps)** failed with transport/DNS errors late in research. They are **not counted as successful page reads**. Their successfully fetched official guide/path/index routes are available above; the roadmap keeps operational-support cautions rather than claiming exact portal labels, supported-size lists, license purchases, or verified command recipes from unavailable lab pages. Host-encryption/SAS page reads were subsequently recovered through the Microsoft Learn tool as A24/A25.

An initial budget URL missing `/azure/` and an old credential-policy URL under `/certifications/` returned 404; the successful canonical sources are A19 and A03. No search snippets supplied weightings/status facts. Individual live service support, actual portal behavior, assessment sign-in, exam booking, deployment/restore and human mastery remain unverified.

<a id="objective-map"></a>
## Every current study-guide leaf objective mapped

The map has **82 rows**, one for each leaf objective under skills measured in A02: identities/governance 15 + storage 17 + compute 24 + networking 13 + monitor/maintain 13. Audience-profile lists and change-log rows are not exam-objective leaf rows. Wording is deliberately condensed/original; consult A02 for the authoritative formulation.

Each row supplies a teaching/practice section and an official resource route. Indexed labs not individually fetched are labelled **index**; they are future optional references, not evidence of live or detailed lab verification. The local explanation is a learning scaffold, not a substitute for service documentation or operational experience.

### Manage Azure identities and governance — 20–25%

| ID | Objective, concise paraphrase | Roadmap section | Official resource route |
|---|---|---|---|
| I01 | Create users/groups | [A1](ROADMAP.md#a1) | [A05](#a05), create/configure/manage identities; [A10](#a10), lab 01 index |
| I02 | Manage user/group properties | [A1](ROADMAP.md#a1) | [A05](#a05), identities |
| I03 | Manage Entra licenses | [A1](ROADMAP.md#a1) | [A05](#a05), identities/Entra concepts |
| I04 | Manage external users | [A1](ROADMAP.md#a1) | [A05](#a05), identities |
| I05 | Configure SSPR | [A1](ROADMAP.md#a1) | [A21](#a21) |
| I06 | Manage built-in Azure roles | [A1](ROADMAP.md#a1) | [A05](#a05), RBAC |
| I07 | Assign roles at varying scopes | [A1](ROADMAP.md#a1) | [A05](#a05), RBAC; [A10](#a10), lab 02a index |
| I08 | Interpret access assignments | [A1](ROADMAP.md#a1) | [A05](#a05), RBAC |
| I09 | Implement/manage Policy | [A2](ROADMAP.md#a2) | [A05](#a05), Policy initiatives; [A10](#a10), lab 02b index |
| I10 | Configure locks | [A2](ROADMAP.md#a2) | [A05](#a05), core architecture; [A10](#a10), governance lab index |
| I11 | Apply/manage tags | [A2](ROADMAP.md#a2) | [A05](#a05), core architecture/Policy |
| I12 | Manage resource groups | [A2](ROADMAP.md#a2) | [A05](#a05), core architecture |
| I13 | Manage subscriptions | [A2](ROADMAP.md#a2) | [A05](#a05), core architecture; [A10](#a10), lab 02a index |
| I14 | Costs: alerts, budgets, Advisor recommendations | [A2](ROADMAP.md#a2), [safety](ROADMAP.md#safety) | [A19](#a19); [A05](#a05), governance route |
| I15 | Configure management groups | [A2](ROADMAP.md#a2) | [A05](#a05), core architecture |

### Implement and manage storage — 15–20%

| ID | Objective, concise paraphrase | Roadmap section | Official resource route |
|---|---|---|---|
| S01 | Storage firewall/VNet access | [A4](ROADMAP.md#a4), [A3](ROADMAP.md#a3) | [A06](#a06), storage security; [A14](#a14), network-restriction task |
| S02 | Create/use SAS | [A4](ROADMAP.md#a4) | [A25](#a25); [A14](#a14), limited-access task |
| S03 | Stored access policies | [A4](ROADMAP.md#a4) | [A25](#a25), SAS/policy compatibility; [A06](#a06), storage security |
| S04 | Manage access keys | [A4](ROADMAP.md#a4) | [A06](#a06), storage security; [A14](#a14), account-key settings |
| S05 | Identity-based Azure Files access | [A4](ROADMAP.md#a4) | [A06](#a06), Azure Files/security |
| S06 | Create/configure accounts | [A4](ROADMAP.md#a4) | [A06](#a06), accounts; [A14](#a14), task 1 |
| S07 | Storage redundancy | [A4](ROADMAP.md#a4) | [A20](#a20) |
| S08 | Object replication | [A4](ROADMAP.md#a4) | [A06](#a06), Blob Storage |
| S09 | Account encryption | [A4](ROADMAP.md#a4) | [A06](#a06), accounts/security; [A14](#a14), encryption choices |
| S10 | Storage Explorer/AzCopy data management | [A4](ROADMAP.md#a4) | [A06](#a06), storage route; [A02](#a02), official tool/documentation links |
| S11 | Create/configure Azure file shares | [A4](ROADMAP.md#a4) | [A06](#a06), Azure Files; [A14](#a14), task 3 |
| S12 | Create/configure Blob containers | [A4](ROADMAP.md#a4) | [A06](#a06), Blob Storage; [A14](#a14), task 2 |
| S13 | Configure tiers | [A4](ROADMAP.md#a4) | [A06](#a06), Blob Storage; [A14](#a14), tier choices |
| S14 | Blob/container soft delete | [A4](ROADMAP.md#a4) | [A06](#a06), Blob Storage; [A14](#a14), protection settings |
| S15 | Files snapshots/soft delete | [A4](ROADMAP.md#a4) | [A06](#a06), Azure Files |
| S16 | Blob lifecycle management | [A4](ROADMAP.md#a4) | [A06](#a06), Blob Storage; [A14](#a14), lifecycle example |
| S17 | Blob versioning | [A4](ROADMAP.md#a4) | [A06](#a06), Blob Storage; [A14](#a14), protection settings |

### Deploy and manage Azure compute resources — 20–25%

| ID | Objective, concise paraphrase | Roadmap section | Official resource route |
|---|---|---|---|
| C01 | Interpret ARM JSON or Bicep | [A5](ROADMAP.md#a5) | [A12](#a12), [A18](#a18), [A04](#a04) |
| C02 | Modify existing ARM template | [A5](ROADMAP.md#a5) | [A12](#a12), task 2 |
| C03 | Modify existing Bicep | [A5](ROADMAP.md#a5) | [A12](#a12), task 5; [A18](#a18) |
| C04 | Deploy via ARM/Bicep | [A5](ROADMAP.md#a5) | [A12](#a12), deployment tasks |
| C05 | Export ARM deployment or convert ARM to Bicep | [A5](ROADMAP.md#a5) | [A12](#a12), export; [A18](#a18), decompile route |
| C06 | Create a VM | [A6](ROADMAP.md#a6) | [A07](#a07), VM introduction; [A10](#a10), lab 08 index |
| C07 | VM encryption at host | [A6](ROADMAP.md#a6) | [A24](#a24), portal procedure and restrictions |
| C08 | Move VM across group/subscription/region | [A6](ROADMAP.md#a6) | [A07](#a07), VM introduction; [A02](#a02), Azure documentation route |
| C09 | Manage VM sizes | [A6](ROADMAP.md#a6) | [A07](#a07), VM introduction/availability |
| C10 | Manage VM disks | [A6](ROADMAP.md#a6) | [A07](#a07), VM introduction; [A12](#a12), managed-disk examples |
| C11 | Place VMs in zones/sets | [A6](ROADMAP.md#a6) | [A07](#a07), availability |
| C12 | Deploy/configure VMSS | [A6](ROADMAP.md#a6) | [A07](#a07), availability; [A10](#a10), lab 08 index |
| C13 | Create/manage ACR | [A7](ROADMAP.md#a7) | [A16](#a16), registry integration; [A02](#a02), container objective/documentation routes |
| C14 | Provision ACI | [A7](ROADMAP.md#a7) | [A07](#a07), ACI; [A10](#a10), lab 09b index |
| C15 | Provision ACA | [A7](ROADMAP.md#a7) | [A15](#a15), app/environment task; [A16](#a16) |
| C16 | Size/scale ACI and ACA | [A7](ROADMAP.md#a7) | [A07](#a07), ACI; [A16](#a16), scaling |
| C17 | Provision App Service plan | [A8](ROADMAP.md#a8) | [A07](#a07), plans |
| C18 | Scale App Service plan | [A8](ROADMAP.md#a8) | [A07](#a07), plans |
| C19 | Create App Service | [A8](ROADMAP.md#a8) | [A07](#a07), App Service; [A10](#a10), lab 09a index |
| C20 | Certificates/TLS | [A8](ROADMAP.md#a8) | [A07](#a07), App Service |
| C21 | Custom DNS name | [A8](ROADMAP.md#a8) | [A07](#a07), App Service; [A08](#a08), DNS |
| C22 | App Service backup | [A8](ROADMAP.md#a8) | [A07](#a07), App Service |
| C23 | App Service networking | [A8](ROADMAP.md#a8) | [A07](#a07), App Service |
| C24 | Deployment slots | [A8](ROADMAP.md#a8) | [A07](#a07), App Service |

### Implement and manage virtual networking — 15–20%

| ID | Objective, concise paraphrase | Roadmap section | Official resource route |
|---|---|---|---|
| N01 | Create/configure VNets/subnets | [A3](ROADMAP.md#a3), [prefix retry](ROADMAP.md#q3b) | [A08](#a08), VNets; [A13](#a13), task 1; [A26](#a26), subnet rules |
| N02 | Configure VNet peering | [A3](ROADMAP.md#a3) | [A08](#a08), peering; [A10](#a10), lab 05 index |
| N03 | Public IP configuration | [A3](ROADMAP.md#a3) | [A08](#a08), network foundations |
| N04 | User-defined routes | [A3](ROADMAP.md#a3) | [A08](#a08), routes |
| N05 | Diagnose network connectivity | [A3](ROADMAP.md#a3), [A9](ROADMAP.md#a9) | [A08](#a08), Network Watcher |
| N06 | Configure NSGs/ASGs | [A3](ROADMAP.md#a3) | [A08](#a08), NSG; [A13](#a13), task 3 |
| N07 | Evaluate effective NSG rules | [A3](ROADMAP.md#a3) | [A08](#a08), NSG; [A13](#a13), priorities example |
| N08 | Implement Bastion | [A3](ROADMAP.md#a3) | [A02](#a02), Bastion documentation route; [A08](#a08), network route |
| N09 | PaaS service endpoints | [A3](ROADMAP.md#a3), [A4](ROADMAP.md#a4) | [A13](#a13), further-learning route; [A14](#a14), service-endpoint task |
| N10 | PaaS private endpoints | [A3](ROADMAP.md#a3), [A4](ROADMAP.md#a4) | [A02](#a02), networking guide/documentation route; [A08](#a08) |
| N11 | Azure DNS | [A3](ROADMAP.md#a3) | [A08](#a08), DNS; [A13](#a13), public/private DNS tasks |
| N12 | Internal/public load balancer | [A3](ROADMAP.md#a3) | [A08](#a08), Load Balancer; [A10](#a10), lab 06 index |
| N13 | Diagnose load balancing | [A3](ROADMAP.md#a3) | [A08](#a08), Load Balancer; [A10](#a10), lab 06 index |

### Monitor and maintain Azure resources — 10–15%

| ID | Objective, concise paraphrase | Roadmap section | Official resource route |
|---|---|---|---|
| M01 | Interpret Monitor metrics | [A9](ROADMAP.md#a9) | [A09](#a09), monitoring; [A17](#a17) |
| M02 | Configure log settings | [A9](ROADMAP.md#a9) | [A17](#a17), AMA/DCR/workspace; [A11](#a11), diagnostics |
| M03 | Query/analyze Monitor logs | [A9](ROADMAP.md#a9) | [A17](#a17), heartbeat/performance queries |
| M04 | Alert rules, action groups, processing rules | [A9](ROADMAP.md#a9) | [A17](#a17), tasks 3–6 |
| M05 | Insights for VMs/storage/networks | [A9](ROADMAP.md#a9) | [A09](#a09), diagnostics; [A17](#a17), performance data; [A02](#a02), Monitor route |
| M06 | Network Watcher/Connection monitor | [A9](ROADMAP.md#a9), [A3](ROADMAP.md#a3) | [A08](#a08), Network Watcher; [A02](#a02), official network-watcher route |
| M07 | Create Recovery Services vault | [A10](ROADMAP.md#a10) | [A11](#a11), task 2 |
| M08 | Create Backup vault | [A10](ROADMAP.md#a10) | [A23](#a23) |
| M09 | Create/configure backup policy | [A10](ROADMAP.md#a10) | [A09](#a09), backup; [A11](#a11), task 3 |
| M10 | Backup/restore operations | [A10](ROADMAP.md#a10) | [A09](#a09), VM backup; [A11](#a11), job/point setup; no restore executed |
| M11 | Configure ASR for Azure | [A10](ROADMAP.md#a10) | [A11](#a11), task 5 |
| M12 | ASR failover to another region | [A10](ROADMAP.md#a10) | [A11](#a11), test-failover documentation link and replication prerequisite; no failover executed |
| M13 | Backup reports/alerts | [A10](ROADMAP.md#a10) | [A11](#a11), monitoring task; [A09](#a09), backup route |

## What this evidence does and does not establish

The guide and credential pages establish dated official exam facts and scope. The path/index reads establish a relevant **official learning route**; detailed lab/overview reads ground the illustrated mechanisms and failure states. They do not establish exhaustive feature-support verification for every SKU, region, license, portal form, or workload.

The manuscript gives original explanations, simulations, changed-condition retries, gates and answer feedback for the whole mapped scope. Full live administration would require separately authorized practical experience. No installation, local Azure CLI, account creation, cloud deployment, exam booking, practice login, restore/failover, commitment purchase, commit or push occurred. No PDF/offline reader or human acceptance is claimed.
