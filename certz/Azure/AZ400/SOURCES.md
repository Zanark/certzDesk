# Source register — DevOps roadmap

**Actual access date: 2026-12-12 for every entry.** IDs are stable within this folder. Full credential/status pages, current study guides and named learning/lab indexes were fetched and read. Implementation-reference landing pages are link-checked navigation for the mapped feature; this is not a claim that every nested page was read or every exercise was executed.

## Credential and transition evidence

| ID | Official title and URL | Claim scope |
|---|---|---|
| S01 | [Study guide for Exam AZ-400: Designing and Implementing Microsoft DevOps Solutions](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-400) | July 27, 2026 measured skills/weights/audience, retirement of exam/credential/renewal assessments on February 1, 2027. |
| S02 | [Microsoft Certified: DevOps Engineer Expert](https://learn.microsoft.com/en-us/credentials/certifications/devops-engineer/) | Formal credential requirements: AZ-400 plus at least one of Azure Administrator Associate or Azure Developer Associate. Current page does not list AI-200 as a substitute. Current AI Skills Navigator practice assessment; legacy Learn assessment no longer updated. |
| S03 | [Credential retirement](https://learn.microsoft.com/en-us/credentials/support/credential-retirement) | DevOps Engineer Expert scheduled retirement; Azure Developer Associate already retired July 31, 2026; transcript/expiry consequences. Dates are subject to change. |
| S04 | [New Microsoft Certified: Agentic DevOps Engineer Expert](https://techcommunity.microsoft.com/blog/skills-hub-blog/new-microsoft-certified-agentic-devops-engineer-expert/4528356) | Official October announcement: AZ-401 successor, additional GH-300 or AZ-104 requirement, AZ-400 retirement. December GA is a prediction in that post, not a verified current state. Expired promotional offer intentionally not recommended. |
| S05 | [Microsoft Certified: Agentic DevOps Engineer Expert (beta)](https://learn.microsoft.com/en-us/credentials/certifications/agentic-devops-engineer-expert/) | Fetched page still says beta, required AZ-401, no immediate beta scoring. Page lacks a clear prerequisite-alternatives section and has inconsistent assessed-skill UI text; not resolved by inventing policy. |
| S06 | [Study guide for Exam AZ-401: Designing and Implementing Microsoft Agentic DevOps Solutions](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-401) | Successor scope comparison: AI assistance, MCP, GitHub Agentic Workflows and agent-based observability. Not the target of the AZ-400 completeness claim. |
| S07 | [Microsoft Certified: Azure Administrator Associate](https://learn.microsoft.com/en-us/credentials/certifications/azure-administrator/) | Administrator prerequisite alternative, required skills, AZ-104 route and live scheduling entry. Generic “you've earned” UI is not evidence this learner earned it. |

## Official teaching sequence and complete lab guides

| ID | Official title and URL | Use |
|---|---|---|
| S08 | [Course AZ-400T00-A: Design and Implement Microsoft DevOps solutions](https://learn.microsoft.com/en-us/training/courses/az-400t00) | Course overview/self-directed study entry. Its classroom duration is not a beginner time-to-readiness estimate. |
| S09 | [Introduction to Cloud Infrastructure: Describe cloud concepts](https://learn.microsoft.com/en-us/training/paths/microsoft-azure-fundamentals-describe-cloud-concepts/) | Cloud, shared responsibility and service models |
| S10 | [Introduction to Git](https://learn.microsoft.com/en-us/training/modules/intro-to-git/) | Snapshots, branches, history; hosted exercise prerequisites differ from paper practice |
| S11 | [Manage source control](https://learn.microsoft.com/en-us/training/paths/az-400-manage-source-control/) | Modules on GitHub, pull requests, conflicts, history, Markdown and secure repositories |
| S12 | [AZ-400: Implement CI with Azure Pipelines and GitHub Actions](https://learn.microsoft.com/en-us/training/paths/az-400-implement-ci-azure-pipelines-github-actions/) | Agents/pools, concurrency, pipeline strategy/integration, YAML and Actions/container builds |
| S13 | [AZ-400: Design and implement a release strategy](https://learn.microsoft.com/en-us/training/paths/az-400-design-implement-release-strategy/) | Release pipeline, environments, reusable elements and health checks |
| S14 | [AZ-400: Implement security and validate code bases for compliance](https://learn.microsoft.com/en-us/training/paths/az-400-implement-security-validate-code-bases-compliance/) | Secure DevOps, open-source licensing, composition analysis and security governance |
| S15 | [MicrosoftLearning DevOps and Platform engineering exercises](https://microsoftlearning.github.io/mslearn-devops/) | Current official directory linking complete instructions: Basic 01–06; Intermediate 01, 04–09; Advanced 02–08. Each lab has additional prerequisites; directory explicitly requires appropriate subscription permissions/quota for Azure resources. Agentic labs are optional successor exploration, not required AZ-400 coverage. |
| S16 | [Create your first pipeline — Azure Pipelines](https://learn.microsoft.com/en-us/azure/devops/pipelines/create-first-pipeline?view=azure-devops) | Complete setup/run/log guide. Hosted parallel capacity may require a grant or purchase; account availability is not a promise of free execution. Choose Azure DevOps Services instructions rather than old Server-specific tabs. |
| S17 | [Pipeline deployment approvals — Azure Pipelines](https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals?view=azure-devops) | Resource-owner approvals/checks, configured outside YAML; environments are referenced by YAML. |
| S18 | [Use an Azure Resource Manager service connection](https://learn.microsoft.com/en-us/azure/devops/pipelines/library/connect-to-azure?view=azure-devops) | Workload identity federation recommendation, options/permissions, per-pipeline authorization; current issuer/migration guidance. No conversion script was run. |
| S19 | [What is Azure Deployment Environments?](https://learn.microsoft.com/en-us/azure/deployment-environments/overview-what-is-azure-deployment-environments) | On-demand governed templates; **service retires February 22, 2027**. Teach the still-listed AZ-400 objective without prescribing a new long-lived investment. |
| S20 | [Application Insights OpenTelemetry observability overview](https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview) | Supported instrumentation paths, metrics/logs/traces, investigations and availability |

## Feature-specific official implementation references

| ID | Official title and URL | Matrix scope / where to navigate |
|---|---|---|
| S21 | [Azure Boards documentation](https://learn.microsoft.com/en-us/azure/devops/boards/) | Work items, queries, dashboards, analytics and GitHub integration |
| S22 | [Azure Repos documentation](https://learn.microsoft.com/en-us/azure/devops/repos/) | Branch policies, permissions, Git recovery/history, large repositories |
| S23 | [Azure Artifacts documentation](https://learn.microsoft.com/en-us/azure/devops/artifacts/) | Feeds, views, upstreams, package/version/retention policies |
| S24 | [Azure Pipelines documentation](https://learn.microsoft.com/en-us/azure/devops/pipelines/) | Triggers, YAML schema, tests/coverage, agents, environments, retention and classic migration |
| S25 | [Bicep documentation](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/) | Declarative IaC, modules, parameters, validation and what-if |
| S26 | [Azure Machine Configuration documentation](https://learn.microsoft.com/en-us/azure/governance/machine-configuration/) | Guest configuration, desired-state auditing/enforcement; compare with legacy Automation State Configuration rather than treating products as identical |
| S27 | [Azure App Configuration documentation](https://learn.microsoft.com/en-us/azure/azure-app-configuration/) | Feature Manager and feature flags |
| S28 | [Azure Key Vault documentation](https://learn.microsoft.com/en-us/azure/key-vault/) | Keys, secrets, certificates and access/rotation |
| S29 | [Defender for Cloud DevOps security overview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-devops-introduction) | DevOps security connections, posture/findings and integrations |
| S30 | [GitHub Advanced Security documentation](https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security) | Code/secret/dependency security and feature availability; check licensing before enabling |
| S31 | [GitHub Actions documentation](https://docs.github.com/en/actions) | Workflows, runners, events, permissions, OIDC, environments and security |
| S32 | [Kusto Query Language overview](https://learn.microsoft.com/en-us/kusto/query/) | Log filtering, aggregation and time windows |
| S33 | [Azure Monitor documentation](https://learn.microsoft.com/en-us/azure/azure-monitor/) | Logs/metrics/alerts, VM/Container/Storage/Network monitoring |
| S34 | [Azure DevOps organizations documentation](https://learn.microsoft.com/en-us/azure/devops/organizations/) | Projects, teams, access levels, groups, audit and permissions |
| S35 | [Work with Azure DevOps and GitHub](https://learn.microsoft.com/en-us/azure/developer/github/integrate-azure-devops) | Integration across repositories, planning and delivery |
| S36 | [Manage and configure repositories](https://learn.microsoft.com/en-us/training/modules/manage-git-repositories/) | Read module units on large repositories, Scalar/cross-repository sharing, Git recovery/purge, changelog, API/Git-history documentation, permissions and tags |
| S37 | [AZ-400: Design and implement a dependency management strategy](https://learn.microsoft.com/en-us/training/paths/az-400-design-implement-dependency-management-strategy/) | Package dependencies → feed management → secure artifacts → versions/views → GitHub Packages |
| S38 | [Azure Automation State Configuration overview](https://learn.microsoft.com/en-us/azure/automation/automation-dsc-overview) | Full overview/notice: retirement September 30, 2027, recommended transition to Machine Configuration; do not copy old Linux/OS support lists as current adoption advice |
| S39 | [Manage and Store Large Files in Git](https://learn.microsoft.com/en-us/azure/devops/repos/git/manage-large-files?view=azure-devops) | Current large-file storage decisions, LFS pointer model and limitations |
| S40 | [Tutorial — Create and manage budgets](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) | Budgets do not stop consumption; delayed data/evaluation/alerts; scope and permissions |

## Source-quality decisions and rechecking

- The old [AZ-400 course repository](https://github.com/MicrosoftLearning/AZ400-DesigningandImplementingMicrosoftDevOpsSolutions) is archived and points to **mslearn-devops**. Its old GitHub Pages site returned 404 during this check. Use S15, not a dead lab link or a claim that the archive is actively maintained.
- Current S02 points to AI Skills Navigator for the updated assessment. It explicitly says the legacy Microsoft Learn assessment is no longer updated. Practice results are diagnostic, not a promised pass.
- S04/S05 disagree in freshness/clarity about successor launch/prerequisites. Preserve that uncertainty; consult live Microsoft Credentials pages/support before a credential purchase. A blog's forecast, a Q&A answer, a blank dynamic field or a course listing cannot settle personal eligibility.
- Re-open S01–S07 when resuming and immediately before scheduling. Recheck exact test/lab prerequisites, role permissions, available runner capacity, billing and supported runtimes before implementation.
- No paid plan, license entitlement, practice sandbox, appointment availability, personal eligibility or execution result was verified. The crosswalk covers S01's explicit bullets, which are illustrative rather than an exhaustive guarantee of exam content.
- Own external-link check returned HTTP 200 for every destination in this folder, allowing expected redirects. Independent extraction of S01's official HTML counted 86 measured-objective bullets, matching the 86 distinct matrix IDs. Link health and objective counts do not verify laboratory completion or mastery.
