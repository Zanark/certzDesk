# Azure credential inventory and coverage

**Verified discovery cutoff: 2026-12-13.** [Azure hub](README.md) · [Source evidence](official-inventory.json)

## What was actually inventoried

The English Microsoft Learn credential browse with **product=Azure** returned **49 rows**, reconciled as **25 certifications, 19 Applied Skills credentials and 5 standalone exams**. The exact first-party API filter is `(products/any(p: p eq 'azure'))`, with `$top=100` and `$skip=0`; the response count was 49, 49 unique UIDs were retrieved and no continuation link was returned. The HTML browse shell itself does not contain these cards; the API is the page's own data source.

This is complete coverage of that returned, dated facet, **not worldwide completeness**, not all Microsoft credentials, and not every Azure-related child-product tag. Two listed Applied Skills assessments explicitly say they are retired. Card presence alone is not active assessment evidence. Five exam rows are routes/evidence, not five additional credentials.

There are **48 records in certz/Azure/catalogue.json**, plus two already-existing Azure-folder records in **certz/2027/catalogue.json** (AI-300 and AB-100). Historical AZ-204/AI-102, Fabric DP-600/DP-700, SC-100 and AB-100 remain useful, clearly identified extras outside this exact browse facet. No existing record was deleted. AI-200 and AI-103 now have separate current folders; old paths remain historical.

**Exact distinction:** the Azure manifest has **29 professional-certification
records + 19 Applied Skills = 48**. The Azure family adds the two prior
2027-manifest records, giving **31 professional-certification records + 19
Applied Skills = 50**, with 50 distinct credential folders. Manifest statuses:
**42 active, 1 beta, 1 retiring, 4 retired**. Family statuses:
**44 active, 1 beta, 1 retiring, 4 retired**. These are stored catalogue
classifications, not 50 currently bookable certification exams. The official
browse subset is still 25 certifications + 19 Applied Skills = 44 credentials;
its five standalone exam rows are not additional awards.

## Certifications

| Official returned credential | Local route | Observed status / scope |
|---|---|---|
| [Microsoft Certified: Azure Network Engineer Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-network-engineer-associate/) | [AZ-700](AZ700/README.md) | active |
| [Microsoft Certified: Security, Compliance, and Identity Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/security-compliance-and-identity-fundamentals/) | [SC-900](SC900/README.md) | active |
| [Microsoft Certified: Azure for SAP Workloads Specialty](https://learn.microsoft.com/en-us/credentials/certifications/azure-for-sap-workloads-specialty/) | [AZ-120](AZ120/README.md) | active; January 12, 2027 fetched blueprint is announced, not yet effective. |
| [Microsoft Certified: Azure Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/) | [AZ-900](AZ900/README.md) | active |
| [Microsoft Certified: Azure AI Cloud Developer Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-cloud-developer-associate/) | [AI-200](AI200/README.md) | active |
| [Microsoft Certified: Azure Virtual Desktop Specialty](https://learn.microsoft.com/en-us/credentials/certifications/azure-virtual-desktop-specialty/) | [AZ-140](AZ140/README.md) | active |
| [Microsoft Certified: SQL AI Developer Associate](https://learn.microsoft.com/en-us/credentials/certifications/developing-ai-enabled-database-solutions/) | [DP-800](DP800/README.md) | active |
| [Microsoft Certified: Security Operations Analyst Associate](https://learn.microsoft.com/en-us/credentials/certifications/security-operations-analyst/) | [SC-200](SC200/README.md) | active |
| [Microsoft Certified: Azure Data Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/) | [DP-900](DP900/README.md) | active |
| [Microsoft Certified: Windows Server Administrator Associate](https://learn.microsoft.com/en-us/credentials/certifications/windows-server-hybrid-administrator/) | [AZ-802](AZ802/README.md) | active; Current award name Windows Server Administrator Associate; AZ-802. |
| [Microsoft Certified: DevOps Engineer Expert](https://learn.microsoft.com/en-us/credentials/certifications/devops-engineer/) | [AZ-400](AZ400/README.md) | retiring |
| [Microsoft Certified: Azure AI Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-fundamentals/) | [AI-901](AI901/README.md) | active |
| [Microsoft Certified: Azure Database Administrator Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-database-administrator-associate/) | [DP-300](DP300/README.md) | active |
| [Microsoft Certified: Multi-Agent AI Solutions Expert](https://learn.microsoft.com/en-us/credentials/certifications/multi-agent-ai-solutions-expert/) | [AI-500](AI500/README.md) | active |
| [Microsoft Certified: Azure Administrator Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-administrator/) | [AZ-104](AZ104/README.md) | active |
| [Microsoft Certified: Identity and Access Administrator Associate](https://learn.microsoft.com/en-us/credentials/certifications/identity-and-access-administrator/) | [SC-300](SC300/README.md) | active |
| [Microsoft Certified: Azure AI Apps and Agents Developer Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/) | [AI-103](AI103/README.md) | active |
| [Microsoft Certified: Cloud and AI Security Engineer Associate](https://learn.microsoft.com/en-us/credentials/certifications/cloud-and-ai-security-engineer-associate/) | [SC-500](SC500/README.md) | active |
| [Microsoft Certified: Azure Solutions Architect Expert](https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/) | [AZ-305](AZ305/README.md) | active |
| [Microsoft Certified: Agentic DevOps Engineer Expert (beta)](https://learn.microsoft.com/en-us/credentials/certifications/agentic-devops-engineer-expert/) | [AZ-401](AZ401/README.md) | beta |
| [Microsoft 365 Certified: Copilot and Agent Administration Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/copilot-and-agent-administration-fundamentals/) | [AB-900](AB900/README.md) | active |
| [Microsoft Certified: AI Agent Builder Associate](https://learn.microsoft.com/en-us/credentials/certifications/ai-agent-builder-associate/) | [AB-620](AB620/README.md) | active; December 18, 2026 fetched blueprint is announced, not yet effective. |
| [Microsoft Certified: Azure Cosmos DB AI Developer Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-cosmos-db-developer-specialty/) | [DP-420](DP420/README.md) | active |
| [Microsoft Certified: Machine Learning Operations Engineer Associate](https://learn.microsoft.com/en-us/credentials/certifications/operationalizing-machine-learning-and-generative-ai-solutions/) | [AI-300](MLOps-Engineer/README.md) | active |
| [Microsoft Certified: Azure Databricks Data Engineer Associate](https://learn.microsoft.com/en-us/credentials/certifications/implementing-data-engineering-solutions-using-azure-databricks/) | [DP-750](DP750/README.md) | active |

## Azure Applied Skills — separate from certifications

| Official returned credential | Local route | Observed status / scope |
|---|---|---|
| [Microsoft Applied Skills: Get started with cloud security and monitoring tasks](https://learn.microsoft.com/en-us/credentials/applied-skills/get-started-with-cloud-security-and-monitoring-tasks/) | [Task roadmap](Applied-get-started-with-cloud-security-and-monitoring-tasks/README.md) | active |
| [Microsoft Applied Skills: Develop a Generative AI Chat App Using the Microsoft Foundry SDK](https://learn.microsoft.com/en-us/credentials/applied-skills/build-a-generative-ai-chat-app/) | [Task roadmap](Applied-build-a-generative-ai-chat-app/README.md) | active |
| [Microsoft Applied Skills: Deploy cloud-native apps using Azure Container Apps](https://learn.microsoft.com/en-us/credentials/applied-skills/deploy-cloud-native-apps-using-azure-container-apps/) | [Task roadmap](Applied-deploy-cloud-native-apps-using-azure-container-apps/README.md) | active |
| [Microsoft Applied Skills: Secure AI solutions in the cloud](https://learn.microsoft.com/en-us/credentials/applied-skills/secure-ai-solutions-in-the-cloud/) | [Task roadmap](Applied-secure-ai-solutions-in-the-cloud/README.md) | active |
| [Microsoft Applied Skills: Implement knowledge mining with Azure AI Search](https://learn.microsoft.com/en-us/credentials/applied-skills/implement-knowledge-mining-with-azure-ai-search/) | [Task roadmap](Applied-implement-knowledge-mining-with-azure-ai-search/README.md) | retired |
| [Microsoft Applied Skills: Build AI-powered solutions by using Microsoft Azure Database for PostgreSQL](https://learn.microsoft.com/en-us/credentials/applied-skills/build-ai-powered-solutions-by-using-microsoft-azure-database-for-postgresql/) | [Task roadmap](Applied-build-ai-powered-solutions-by-using-microsoft-azure-database-for-postgresql/README.md) | active |
| [Microsoft Applied Skills: Get started with Azure management tasks](https://learn.microsoft.com/en-us/credentials/applied-skills/get-started-with-azure-management-tasks/) | [Task roadmap](Applied-get-started-with-azure-management-tasks/README.md) | active |
| [Microsoft Applied Skills: Integrate model context protocol tools with agents in Microsoft Foundry](https://learn.microsoft.com/en-us/credentials/applied-skills/integrate-model-context-protocol-tools-with-agents-in-microsoft-foundry/) | [Task roadmap](Applied-integrate-model-context-protocol-tools-with-agents-in-microsoft-foundry/README.md) | active |
| [Microsoft Applied Skills: Secure Azure services and workloads with Microsoft Defender for Cloud regulatory compliance controls](https://learn.microsoft.com/en-us/credentials/applied-skills/secure-azure-services-and-workloads-with-microsoft-defender-for-cloud-regulatory-compliance-controls/) | [Task roadmap](Applied-secure-azure-services-and-workloads-with-microsoft-defender-for-cloud-regulatory-compliance-controls/README.md) | active |
| [Microsoft Applied Skills: Configure secure access to your workloads using Azure networking](https://learn.microsoft.com/en-us/credentials/applied-skills/configure-secure-workloads-use-azure-virtual-networking/) | [Task roadmap](Applied-configure-secure-workloads-use-azure-virtual-networking/README.md) | active |
| [Microsoft Applied Skills: Configure and migrate to Azure Database for PostgreSQL](https://learn.microsoft.com/en-us/credentials/applied-skills/configure-and-migrate-to-azure-database-for-postgresql/) | [Task roadmap](Applied-configure-and-migrate-to-azure-database-for-postgresql/README.md) | active |
| [Microsoft Applied Skills: Develop an agent with integrated tools](https://learn.microsoft.com/en-us/credentials/applied-skills/develop-an-agent-with-integrated-tools/) | [Task roadmap](Applied-develop-an-agent-with-integrated-tools/README.md) | active |
| [Microsoft Applied Skills: Create an AI agent](https://learn.microsoft.com/en-us/credentials/applied-skills/create-an-ai-agent/) | [Task roadmap](Applied-create-an-ai-agent/README.md) | retired |
| [Microsoft Applied Skills: Secure storage for Azure Files and Azure Blob Storage](https://learn.microsoft.com/en-us/credentials/applied-skills/secure-storage-azure-files-azure-blob-storage/) | [Task roadmap](Applied-secure-storage-azure-files-azure-blob-storage/README.md) | active |
| [Microsoft Applied Skills: Deploy and configure Azure Monitor](https://learn.microsoft.com/en-us/credentials/applied-skills/deploy-and-configure-azure-monitor/) | [Task roadmap](Applied-deploy-and-configure-azure-monitor/README.md) | active |
| [Microsoft Applied Skills: Migrate SQL Server workloads to Azure SQL Database](https://learn.microsoft.com/en-us/credentials/applied-skills/migrate-sql-workloads-azure-sql-database/) | [Task roadmap](Applied-migrate-sql-workloads-azure-sql-database/README.md) | active |
| [Microsoft Applied Skills: Develop data-driven applications by using Microsoft Azure SQL Database](https://learn.microsoft.com/en-us/credentials/applied-skills/develop-data-driven-applications-by-using-microsoft-azure-sql-database/) | [Task roadmap](Applied-develop-data-driven-applications-by-using-microsoft-azure-sql-database/README.md) | active |
| [Microsoft Applied Skills: Get started developing agents in Microsoft Foundry](https://learn.microsoft.com/en-us/credentials/applied-skills/get-started-developing-agents-in-microsoft-foundry/) | [Task roadmap](Applied-get-started-developing-agents-in-microsoft-foundry/README.md) | active |
| [Microsoft Applied Skills: Implement security through a pipeline using Azure DevOps](https://learn.microsoft.com/en-us/credentials/applied-skills/implement-security-through-pipeline-using-devops/) | [Task roadmap](Applied-implement-security-through-pipeline-using-devops/README.md) | active |

## Standalone exam evidence — not additional awards

- [exam.az-400: Designing and Implementing Microsoft DevOps Solutions](https://learn.microsoft.com/en-us/credentials/certifications/exams/az-400/): route/blueprint evidence for its related credential.
- [exam.az-305: Designing Microsoft Azure Infrastructure Solutions](https://learn.microsoft.com/en-us/credentials/certifications/exams/az-305/): route/blueprint evidence for its related credential.
- [exam.ai-500: Designing and Implementing Multi-Agent AI Solutions](https://learn.microsoft.com/en-us/credentials/certifications/exams/ai-500/): route/blueprint evidence for its related credential.
- [exam.ai-901: Microsoft Azure AI Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/exams/ai-901/): route/blueprint evidence for its related credential.
- [exam.az-802: Administering Windows Server](https://learn.microsoft.com/en-us/credentials/certifications/exams/az-802/): route/blueprint evidence for its related credential.

## Current coverage and honest gaps

- Every returned certification and Applied Skills credential has a distinct local ROADMAP/SOURCES route; no browse credential is silently omitted.
- The 36 newly authored folders contain task- or domain-specific sequences, worked/changed-condition checks, short-memory revision and fetched issuer objective maps. Existing routes retain their previously researched teaching.
- Each new certification has a weighted-domain-to-local-competency mapping. Each Applied Skills route maps one-to-one to its evaluated tasks and preserves detailed subtasks.
- The new sources and exercises are authored preparation material, **not independently reviewed exam courses**. They have not been learner-tested and do not establish hands-on proficiency, exam readiness or human comprehension. Keep them outside any pre-existing independent-review totals until separately reviewed.
- The latest fetched AZ-120 and AB-620 guides show future-effective versions; earlier-delivered versions were not reconstructed. Re-fetch before an assessment and use the version effective on its date.
- Exact Azure facet coverage excludes other product-only tags and hidden/unlisted credentials; broader issuer/product discovery remains a coverage boundary, not a fabricated all-world claim.
- Pricing, taxes, waivers, checkout, individual prerequisites/eligibility, appointments, live labs and accounts remain unverified/deferred. No Azure CLI or cloud operations were performed.

## Local validation — not independent course review

On 2026-12-13:

- `python -m unittest discover -s tests -p test_catalog.py -q`: **11 existing tests passed**.
- The existing `site/tools/build_catalog.py` loader/schema validation accepted **188 global entries**, including all **48 Azure entries**; no root README rendering was performed.
- Focused read-only assertions verified **44/44 returned credential mappings**, five separate exam evidence rows, 49 unique browse UIDs, no research errors and no continuation.
- All **108 documents across 36 newly authored/current-route folders** passed local file and heading-anchor link checks and contained extracted objective bodies.
- Azure catalogue assertions verified 48 unique IDs, 48 unique roadmap paths, null monetary prices, deferred pricing status and separate AI200/AI103 paths.
- `git diff --check -- Azure` passed. Managed flow generation, artwork reconciliation, browser review and independent learner/exam-course review belong to separate integration work and are not claimed here.
