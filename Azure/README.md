# Azure certification roadmaps

**First time here? Read [Start from zero](00_START_HERE.md), then start with
[AZ-900](AZ900/README.md).** Learn the foundation before choosing a specialist
branch. You do not have to buy or pass a fundamentals exam to study the next
subject.

Azure is Microsoft's collection of cloud services: computing, storage,
networking, identity, and other capabilities you can use without owning the
physical datacentre. The first guide explains those words before asking you to
choose services.

## The original five folders and their meaning

Research checkpoint: **December 12, 2026**. Recheck the linked live pages before
paying for an exam. These status notes are dated findings, not an availability
monitor.

| Existing folder | Subject | Important status and route |
|---|---|---|
| [AZ900](AZ900/README.md) | AZ-900, Azure Fundamentals: learn what cloud services do | Beginner starting point. Use the current official study guide linked in the folder. |
| [AZ104](AZ104/README.md) | AZ-104, Azure Administrator: manage resources and access safely | Continue after you can explain the foundations; a separate AZ-900 pass is not the learning gate. |
| [AZ204](AZ204/README.md) | AZ-204, Azure Developer: build applications using Azure | **Retired July 31, 2026.** Keep its useful developer-skills route; use the documented AI-200 transition for current credential planning, not an AZ-204 booking. |
| [AI102](AI102/README.md) | AI-102, Azure AI Engineer: build AI-enabled applications | **Retired June 30, 2026.** Read the legacy-skills route and current AI-103 transition. The original `AI012` folder name was a typo, corrected at the owner's request. |
| [AZ400](AZ400/README.md) | AZ-400, DevOps: make software delivery repeatable and observable | **Certification, exam, and renewal assessments retire February 1, 2027.** Understand the credential's requirements and transition notices before making an exam plan. |

AI means artificial intelligence: software methods used for tasks such as
recognising patterns, processing language, or generating content. DevOps means
people and engineering practices working together to deliver and operate
software; it is not just a pipeline tool.

## Additional routes for architecture and AI systems

The expanded library has **14 Azure folders**. Its catalogue also identifies
the current AI-200 and AI-103 transitions taught inside the two historical
folders: **16 credential or historical-exam entries**, not 16 separate awards
you must earn. Azure fee research remains deferred for this edition.

| Route | What you learn to decide | When to approach it |
|---|---|---|
| [AZ-305: Azure Solutions Architect Expert](AZ305/README.md) | How identity, applications, networks, data, and recovery fit into one design | After administration foundations and realistic design practice. The award requires the **Azure Administrator Associate credential**, not merely AZ-104 study, as well as AZ-305. |
| [SC-100: Cybersecurity Architect Expert](SC100/README.md) | How access, monitoring, infrastructure, applications, AI, and data share a security strategy | After operational security foundations. Read the folder's formal prerequisite alternatives; learning this roadmap is not the same as meeting them. |
| [AZ-700: Azure Network Engineer Associate](AZ700/README.md) | How systems communicate privately, across networks, and through application entry points | After the local addressing and networking refresher; it is a specialist branch, not compulsory before every other route. |
| [DP-900: Azure Data Fundamentals](DP900/README.md) | Why different data shapes and workloads need different storage and analysis choices | Start here for unfamiliar data vocabulary; the exam itself is not a mandatory prerequisite for later data credentials. |
| [AI-901: Azure AI Fundamentals](AI901/README.md) | How to recognise AI workloads, model choices, responsible use, and current implementation concepts | Use the roadmap's programming bridge before code-based exercises; the word fundamentals does not make every activity code-free. |
| [DP-600: Fabric Analytics Engineer Associate](DP600/README.md) | How to prepare trustworthy data and reusable analytical models | After the data refresher and the local language/modeling bridges. |
| [DP-700: Fabric Data Engineer Associate](DP700/README.md) | How to ingest, transform, schedule, monitor, and govern data workflows | After the data refresher and the local query/programming bridges. |
| [AI-300: Machine Learning Operations Engineer Associate](MLOps-Engineer/README.md) | How ML/GenAI evaluation, reproducible releases, monitoring and recovery connect | After the route's local Python, Git, model and cloud bridge. It is not proof of prior experience or an exam pass. |
| [AB-100: Agentic AI Business Solutions Architect Expert](Agentic-AI-Business-Solutions-Architect/README.md) | How agentic workflows fit business processes, data boundaries and Microsoft's business-solutions ecosystem | This route maps announced **January 11, 2027 English** skills. Full award also needs a qualifying Associate; issuer prerequisite lists disagree on two alternatives. |

For an AI-capable architect, data quality, network boundaries, and security are
connected design concerns. They are not reasons to book every exam.
Choose a branch when your practical project exposes that knowledge gap, then
carry its short revision notes into the next folder.

The [2027 report](../2027/README.md) compares the new AI-300/AB-100 choices with
non-Azure alternatives. New records live in its [supplement manifest](../2027/catalogue.json);
Azure monetary prices and initial-exam waiver research remain deferred.

## Choose a learning route, not a row of exams

```mermaid
flowchart TD
    A["Start from zero: words, safety, and first exercise"]
    B["AZ-900 skills: explain cloud choices"]
    C["AZ-104 skills: administer Azure"]
    D["AZ-204 skills and current developer transition"]
    E["AI-102 skills and current AI transition"]
    F["AZ-400 skills: delivery, security, and feedback"]
    A --> B
    B --> C
    B --> D
    B --> E
    C --> F
    D --> F
```

*Figure AZ-HUB-01: suggested learning dependencies, not mandatory certification
prerequisites. DevOps benefits from both administration and development
understanding; the arrows do not mean you must earn every credential.*

Text route: first learn the foundations. Choose administration, development,
or AI application development according to the kind of work you want to do.
Approach DevOps once you understand both running an application and changing
its code. AI study also needs the programming bridge described in its roadmap.

The course numbers are identifiers, not a difficulty score. AZ-104, AZ-204, and
AI-102 are different branches, not levels 104, 204, and 102 of the same subject.
Do not treat the whole catalogue as a compulsory checklist.

## What is inside each folder?

| File | Use it for |
|---|---|
| `README.md` | Identity, exam status, prerequisites, and the first action |
| `ROADMAP.md` | Learning stages, examples, exercises, revision, and readiness gates |
| `SOURCES.md` | Official references, objective mapping evidence, dates, and limits |

Each route includes a restart path because understanding a topic last month
does not guarantee remembering it today. Before switching folders, use the
[cross-roadmap handoff](REVISION_SYSTEM.md#cross-roadmap-handoff).

## Readiness is more than finishing a checklist

For each stage, explain the decision in your own words, solve a changed example,
and revisit it after a delay. A paper exercise demonstrates reasoning, not
hands-on Azure operation. A successfully completed lab demonstrates that scoped
task, not comprehensive job readiness or guaranteed exam performance.

Exams can change or retire even when the underlying skills remain valuable.
Keep those two goals separate. The roadmap status notes and
[shared source register](SOURCES.md) explain the distinction.
