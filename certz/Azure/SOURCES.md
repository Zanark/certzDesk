# Shared sources and research boundaries

[Azure catalogue](README.md) | [First session](00_START_HERE.md)

Access checkpoint: **2026-12-12**. These references support the shared entry
pages and revision method. Each certification folder has its own source
register and objective map. Public pages can change after this checkpoint;
check the live credential page and current study guide again before booking.

<a id="sh-01"></a>
## SH-01 - Cloud computing foundations

[Describe cloud computing, Microsoft Learn](https://learn.microsoft.com/training/modules/describe-cloud-compute/).
Read the module's overview, objectives, prerequisites, and unit navigation.
Supports the starting sequence: cloud definition, shared responsibility,
deployment models, and usage-based pricing. The module assumes basic IT
vocabulary; the shared primer supplies an earlier plain-language bridge.
The primer's bookshop is an original teaching example, not an official lab.
Also read the complete
[shared-responsibility unit](https://learn.microsoft.com/training/modules/describe-cloud-compute/4-describe-shared-responsibility-model)
for the customer/provider boundary and its dependence on the service model.

<a id="sh-02"></a>
## SH-02 - Azure's physical and management structure

[Describe the core architectural components of Azure, Microsoft Learn](https://learn.microsoft.com/training/modules/describe-core-architectural-components-of-azure/).
Read the overview, objectives, prerequisites, unit navigation, and the complete
[physical-infrastructure unit](https://learn.microsoft.com/training/modules/describe-core-architectural-components-of-azure/5-describe-azure-physical-infrastructure)
and
[management-infrastructure unit](https://learn.microsoft.com/training/modules/describe-core-architectural-components-of-azure/6-describe-azure-management-infrastructure).
Supports separating physical infrastructure from management containers and
the need to teach regions, zones, resources, resource groups, and subscriptions.
Also fetched and read the "What is a resource group" section of
[Manage resource groups using the portal](https://learn.microsoft.com/azure/azure-resource-manager/management/manage-resource-groups-portal)
for metadata location, resource location, and lifecycle, and the "Overview" of
[Azure subscriptions and Microsoft Entra tenants](https://learn.microsoft.com/entra/fundamentals/how-subscriptions-associated-directory)
for subscription-directory trust and the difference between directory and Azure
roles. The entry diagram is deliberately not a full hierarchy; service and
scope exceptions need the detailed administration sources.

<a id="sh-03"></a>
## SH-03 - Free-account limits and charges

[Avoid charges with your Azure free account, Microsoft Learn](https://learn.microsoft.com/azure/cost-management-billing/manage/avoid-charges-free-account).
Read the full article. Supports eligibility limits, time-limited credit,
service quantities, upgrade effects, and chargeable usage. The roadmaps do not
promise eligibility, a particular local-currency offer, or free resources for
every exercise. No account offer was activated.

<a id="sh-04"></a>
## SH-04 - Budgets are not spending caps

[Create and manage budgets, Microsoft Learn](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets).
Read the full article, including prerequisites, portal workflow, evaluation,
and cleanup. Supports the explicit warning that budgets do not stop consumption
and notifications are delayed. Optional automation discussed in that article
is not configured by these roadmaps.

<a id="sh-05"></a>
## SH-05 - Learning design

[Organizing Instruction and Study to Improve Student Learning, Institute of
Education Sciences / What Works Clearinghouse](https://ies.ed.gov/ncee/wwc/PracticeGuide/1).
Read the public recommendations page, including its evidence ratings and
expanded recommendation descriptions. It recommends spacing, worked examples
alternating with problems, graphics with verbal explanation, retrieval
quizzing, and deep explanatory questions.

This supports the learning-method direction, not a certification-specific
trial, a diagnosis of a reader's memory, or proof that this exact roadmap
works for every adult. The suggested 1/3/7/14/30-day schedule is an editorial
heuristic. The full linked PDF and its individual underlying studies were not
audited for this edition.

<a id="sh-06"></a>
## SH-06 - Current fundamentals starting point

[Microsoft Certified: Azure Fundamentals, Microsoft Learn](https://learn.microsoft.com/credentials/certifications/azure-fundamentals/).
Read the fetched overview, July 20, 2026 update date, recommended background,
and practice-assessment notice. It identifies a common starting point, not a
mandatory pass before every other Azure credential. The current page points
to AI Skills Navigator and says its legacy Learn assessments are no longer
being updated. Linked assessment services were not logged into.

<a id="sh-07"></a>
## SH-07 - DevOps retirement notice

[Microsoft Certified: DevOps Engineer Expert, Microsoft Learn](https://learn.microsoft.com/credentials/certifications/devops-engineer/).
Read the current fetched credential page. It explicitly states that the
certification, related exam, and renewal assessments retire February 1, 2027.
It describes experience in both Azure administration and development.
The first shared extraction did not fully expose the prerequisite cards.
The independent critic subsequently inspected the full page's "Certification
prerequisites" section: earn **at least one** of Azure Administrator Associate
or Azure Developer Associate, with AZ-400 separately listed as the required
exam. That inspected list does not include AI-200. Do not infer "earn both,"
permanent future eligibility, a required order for sitting the exam, or an
automatic successor substitution. The AZ-400 folder records the detailed
planning implications.

<a id="sh-08"></a>
## SH-08 - Renewal and retirement are different

[Frequently asked questions about renewal, Microsoft Learn](https://learn.microsoft.com/credentials/certifications/renew-your-microsoft-certification-faq).
Read the full FAQ. Fundamentals credentials do not expire under the stated
policy; renewable role-based credentials have their own renewal windows.
Retirement can shorten the available renewal period. No learner's credential
profile or expiry date was accessed.

## Interpretation and boundaries

Official credential pages establish requirements; full study guides establish
the dated exam blueprint. A course retirement is not automatically an exam
retirement. Community Q&A, search summaries, and an old third-party course
are not used as the authority for credential eligibility.

The source registers identify material actually consulted. A link to a lab is
a recommended exercise, not evidence that its entire deployment was executed.
Costs, regional availability, quotas, live portal labels, exam pricing,
accommodations, and a learner's eligibility require their own current checks.

The documents are Markdown learning guides. They do not claim a rendered PDF,
an installed offline course, a verified exam booking, live cloud qualification,
or a human learner's acceptance.

## Azure-facet inventory extension — December 13, 2026

The [full inventory](INVENTORY.md) and [structured source evidence](official-inventory.json)
extend the earlier register above. The English Learn **product=Azure** browse
was fetched through the first-party content-browser API using
`(products/any(p: p eq 'azure'))`, `$top=100`, `$skip=0`.
It returned 49 unique rows, reported count 49 and no continuation:
**25 certifications, 19 Applied Skills and 5 standalone exam evidence rows**.
All returned credential pages and their linked study/assessment guides were
read; browse inclusion alone was not used to decide active status.

Every newly added folder has its own source register and full factual
objective/task map. Weighted certification domains are mapped to local
competencies; Applied Skills retain both the credential-page task summary and
the detailed guide. These sources differ for SQL migration (an additional
instance-dependency group), Azure Monitor (page-only change analysis) and
Defender regulatory compliance (page-only Log Analytics workspace). The
differences are disclosed locally rather than treated as silently equivalent.

AZ-120's January 12, 2027 and AB-620's December 18, 2026 fetched blueprints are
future-effective at this cutoff. Knowledge-mining and create-an-AI-agent
Applied Skills explicitly say retired despite remaining in browse.
AI-200/AI-103 now have separate current folders; old AZ204/AI102 links remain
historical. Existing Fabric, SC-100 and AB-100 coverage remains an adjacent
extra, not evidence those rows occur in this exact Azure facet.

**Limits:** worldwide/all-product completeness, prices, waivers, checkout,
personal eligibility, booking readiness and live lab proficiency are not
established. New authored candidates have not received independent exam-course
or learner review; prior independent-review counts are unchanged.
