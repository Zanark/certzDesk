# Source register — Azure developer routes

**Archive boundary, 2026-12-13:** this register preserves historical AZ-204
evidence and the earlier AI-200 transition crosswalk. It does not make AZ204
the current successor's folder. Current AI-200 has its own
[overview](../AI200/README.md), [roadmap](../AI200/ROADMAP.md) and
[source/objective register](../AI200/SOURCES.md). The older dated maps and
source IDs below are retained, not relabelled as fresh research.

**Actual access date for every entry below: 2026-12-12.** IDs are stable within this folder. Status/guide pages and named teaching pages were fetched and read, not merely inferred from search snippets. Implementation-reference landing pages were link-checked; they are navigation aids, not a claim that every nested article was read or every lab executed. No account-specific booking, entitlement or regional resource availability was tested.

## Credential evidence

| ID | Official title and URL | Claim scope |
|---|---|---|
| S01 | [Study guide for Exam AZ-204: Developing Solutions for Microsoft Azure](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-204) | Retirement warning; January 14, 2026 measured skills, weights and audience. Historical syllabus, not an available exam. |
| S02 | [Credential retirement](https://learn.microsoft.com/en-us/credentials/support/credential-retirement) | Azure Developer Associate retired July 31, 2026; earned credentials remain active until expiry, then historical. |
| S03 | [The AI job boom is here. Are you ready to showcase your skills?](https://techcommunity.microsoft.com/blog/skills-hub-blog/the-ai-job-boom-is-here-are-you-ready-to-showcase-your-skills/4494128) | Microsoft's replacement table explicitly pairs AZ-204 with AI-200. Its May-updated launch predictions are not evidence of present availability; reader comments are not policy. |
| S04 | [Microsoft Certified: Azure AI Cloud Developer Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-cloud-developer-associate/) | Current credential title, Python/back-end audience, AI-200 scheduling route and AI Skills Navigator assessment pointer. Current fetched page is not labelled beta. Generic “you've earned” UI text does not establish this reader's achievements. |
| S05 | [Study guide for Exam AI-200: Developing AI Cloud Solutions on Azure](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-200) | Current measured-objective bullets and weights; basis of A1–A4 mapping. The fetched guide gives no “skills measured as of” date heading; do not invent one. |
| S06 | [Course AI-200T00-A: Develop AI cloud solutions on Azure](https://learn.microsoft.com/en-us/training/courses/ai-200t00) | Official course overview and self-directed learning entry. Listed classroom duration is not a beginner completion estimate. |

## Foundations and practical learning

| ID | Official title and URL | Read/use for |
|---|---|---|
| S07 | [Introduction to Cloud Infrastructure: Describe cloud concepts](https://learn.microsoft.com/en-us/training/paths/microsoft-azure-fundamentals-describe-cloud-concepts/) | Cloud, shared responsibility and service models; first three modules in order. |
| S08 | [Get Started with Python Programming: Part 1 — Fundamentals](https://learn.microsoft.com/en-us/training/paths/get-started-with-python-fundamentals/) | First code, variables, data and decisions. Skip installation/Copilot-dependent work on paper; extend to functions, exceptions and tests before SDK work. |
| S09 | [Introduction to Git](https://learn.microsoft.com/en-us/training/modules/intro-to-git/) | Source control, snapshots and branches. Module exercises list account/editor prerequisites; paper tracing needs neither. |
| S10 | [AZ-204 official lab content directory](https://microsoftlearning.github.io/AZ-204-DevelopingSolutionsforMicrosoftAzure/) | Complete linked lab instructions: 01 App Service, 02 Functions, 03 Blob, 04 Cosmos DB, 05 containers, 06 identity, 07 secrets, 08 API Management, 09 Event Grid, 10 Service Bus, 11 monitoring. Legacy labs require compatibility review; not a current credential promise or a free sandbox. |
| S11 | [Triggers and Bindings in Azure Functions](https://learn.microsoft.com/en-us/azure/azure-functions/functions-triggers-bindings) | Exactly one trigger; optional input/output bindings; language/model differences. Choose current Python guidance for AI-200 rather than copying old .NET lab code blindly. |
| S12 | [Azure Container Apps overview](https://learn.microsoft.com/en-us/azure/container-apps/overview) | Revisions, ingress, event-driven scaling and connection to KEDA. Not every scaling configuration scales to zero. |
| S13 | [Integrated Vector Store — Azure Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/vector-search) | Vector policies, indexing, `VectorDistance`, approximate-versus-exact trade-offs and limitations. Avoid treating tiny artificial vectors as a performance benchmark. |
| S14 | [Vector Search in Azure Database for PostgreSQL Flexible Server](https://learn.microsoft.com/en-us/azure/postgresql/extensions/how-to-use-pgvector) | `vector` extension enablement, schema, insert/query examples and distance operators. Use the actual operator's distance semantics, not an assumed universal similarity scale. |
| S15 | [What is Azure Managed Redis?](https://learn.microsoft.com/en-us/azure/redis/overview) | Cache-aside, expiration, persistence, tiers and feature differences; not a blanket vector-search support claim for every tier. AI-200 names Managed Redis, not the old Azure Cache for Redis syllabus. |
| S16 | [Application Insights OpenTelemetry observability overview](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview) | Instrumentation, traces, metrics, logs, availability and troubleshooting; supported collection path depends on hosting/language. |

## Official implementation references

These are complete documentation entry points used by the objective matrix. Follow the named feature in their table of contents, not every article indiscriminately.

| ID | Official title and URL | Feature scope |
|---|---|---|
| S17 | [App Service documentation](https://learn.microsoft.com/en-us/azure/app-service/) | Web apps, settings, TLS, deployment, scale and slots |
| S18 | [Azure Blob Storage documentation](https://learn.microsoft.com/en-us/azure/storage/blobs/) | SDK operations, metadata/properties and lifecycle policies |
| S19 | [Azure Cosmos DB documentation](https://learn.microsoft.com/en-us/azure/cosmos-db/) | SDK CRUD, consistency, partitioning and change feed |
| S20 | [Microsoft identity platform documentation](https://learn.microsoft.com/en-us/entra/identity-platform/) | OAuth/OpenID Connect, access tokens, delegated/application permissions |
| S21 | [Azure Key Vault documentation](https://learn.microsoft.com/en-us/azure/key-vault/) | Secrets/keys/certificates, access and SDK use |
| S22 | [Azure API Management documentation](https://learn.microsoft.com/en-us/azure/api-management/) | Instances, APIs, products/access, OpenAPI and policies |
| S23 | [Azure Event Grid documentation](https://learn.microsoft.com/en-us/azure/event-grid/) | Event schemas, subscriptions, filters, retry/delivery |
| S24 | [Azure Event Hubs documentation](https://learn.microsoft.com/en-us/azure/event-hubs/) | Partitions, consumer groups and checkpoints |
| S25 | [Introduction to Azure Service Bus Messaging](https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-messaging-overview) | Queues, topics/subscriptions, sessions, settlement and dead letters |
| S26 | [Azure Queue Storage documentation](https://learn.microsoft.com/en-us/azure/storage/queues/) | SDK operations, visibility and retry processing |
| S27 | [Azure Kubernetes Service documentation](https://learn.microsoft.com/en-us/azure/aks/) | Manifests, deployments/services, identity, network and log troubleshooting |
| S28 | [Azure Container Registry documentation](https://learn.microsoft.com/en-us/azure/container-registry/) | Image build/push, tags/digests and ACR Tasks |
| S29 | [Azure Container Instances documentation](https://learn.microsoft.com/en-us/azure/container-instances/) | Legacy container execution objective |
| S30 | [Azure App Configuration documentation](https://learn.microsoft.com/en-us/azure/azure-app-configuration/) | Configuration retrieval, labels and feature management |
| S31 | [Microsoft Graph overview](https://learn.microsoft.com/en-us/graph/overview) | Graph resources, endpoints and permission-aware SDK requests |
| S32 | [Grant limited access to Azure Storage resources using shared access signatures](https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview) | SAS scope, permissions, duration, security and revocation considerations |
| S33 | [Kusto Query Language overview](https://learn.microsoft.com/en-us/kusto/query/) | Filtering, projection, grouping and time windows |

## Current AI-200 targeted teaching paths

These are substantive self-paced paths, not just an empty dynamic course syllabus. Read the indicated modules in order; an exercise may require accounts, paid resources, SDK dependencies or CLI tools. The paper alternatives in the roadmap require none of those.

| ID | Official title and URL | Read/use for |
|---|---|---|
| S34 | [Implement container application hosting on Azure](https://learn.microsoft.com/en-us/training/paths/implement-container-app-hosting-azure/) | ACR/image management/Tasks, App Service container configuration; sidecars are optional enrichment |
| S35 | [Deploy and manage apps on Azure Container Apps](https://learn.microsoft.com/en-us/training/paths/deploy-manage-apps-azure-container-apps/) | Deployment, revisions, health/log troubleshooting and KEDA scaling; dynamic sessions are optional enrichment |
| S36 | [Deploy containers by using Azure Kubernetes Service](https://learn.microsoft.com/en-us/training/paths/deploy-manage-containers-azure-kubernetes-service/) | Plan components/networking, deployment manifests, application deployment and scaling; real cluster exercise has substantial prerequisites |
| S37 | [Develop AI solutions with Azure Cosmos DB for NoSQL](https://learn.microsoft.com/en-us/training/paths/develop-ai-solutions-azure-cosmos-db/) | SDK/CRUD/SQL → vectors/filtering/change feed → indexes/consistency/RU optimization |
| S38 | [Develop AI solutions with Azure Database for PostgreSQL](https://learn.microsoft.com/en-us/training/paths/develop-ai-solutions-azure-database-postgresql/) | Schema/SQL/Python connection → pgvector/RAG → optimization/resources/connection pooling |
| S39 | [Enhance AI solutions with Azure Managed Redis](https://learn.microsoft.com/en-us/training/paths/enhance-ai-solutions-azure-managed-redis/) | Data operations and vector storage modules; Redis-specific event messaging is optional enrichment |
| S40 | [Implement vector storage in Azure Managed Redis](https://learn.microsoft.com/en-us/training/modules/implement-vector-storage-azure-managed-redis/) | Index/query, distance/index strategy, Hash versus JSON, Python semantic-search exercise |
| S41 | [Optimize vector search in Azure Database for PostgreSQL](https://learn.microsoft.com/en-us/training/modules/optimize-vector-search-azure-database-postgresql/) | Configuration/memory, indexes, data layout, scaling, connection/session pooling and complete optimization exercise |
| S42 | [Observe and troubleshoot apps on Azure](https://learn.microsoft.com/en-us/training/paths/observe-troubleshoot-apps/) | Python OpenTelemetry spans/export → KQL/logs/metrics/dashboards/alerts |
| S43 | [Integrate backend services for AI solutions](https://learn.microsoft.com/en-us/training/paths/integrate-backend-services-ai-solutions/) | Service Bus → Event Grid → Functions modules; Durable Functions and Web PubSub are optional enrichment beyond the explicitly mapped bullets |
| S44 | [Manage application secrets and configuration for AI solutions](https://learn.microsoft.com/en-us/training/paths/manage-app-secrets-configuration/) | Key Vault SDK/identity/rotation → App Configuration SDK/labels/secret references |
| S45 | [Tutorial — Create and manage budgets](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) | Budgets do not stop consumption; data/alert lag, scope/permissions and cleanup |
| S46 | [Optimize performance when using pgvector in Azure Database for PostgreSQL](https://learn.microsoft.com/en-us/azure/postgresql/extensions/how-to-optimize-performance-pgvector) | Query plans, index/operator matching, approximate-search trade-offs and partitioning; no third-party query-plan upload is needed |

## Verification boundaries and maintenance

- Status and objective pages were read as full pages. Training indexes and the lab directory were read; no lab completion is claimed. Implementation references are not a certification of every service's present pricing/features.
- AI-200's fetched “Study resources” table still includes an AZ-204 training link and legacy service pointers. This roadmap uses S04/S06 and its explicit AI-200 mapping rather than assuming that table is a complete new learning plan.
- At each new study cycle, re-open S02, S04 and S05; record changed status/objective version in your own notes. Do not retain retired scheduling instructions.
- Before optional deployment, re-open the exact lab and current service quickstart, inspect prerequisites, supported runtime, region/SKU, billing, identity, network exposure and cleanup. Stop if current instructions disagree; paper practice remains available.
- Own link checks returned HTTP 200 for every external destination in this folder, allowing documented redirects. Objective extraction from the official HTML independently counted 37 AZ-204 and 27 AI-200 measured-objective bullets, matching the crosswalk. Link health does not prove lab execution or mastery.
- This is original teaching and a concise objective crosswalk, not a copy of Microsoft's entire study guide. Related topics can be assessed beyond the guide's illustrative bullets. Mapped coverage does not establish exam readiness.
