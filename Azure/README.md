# Azure certification roadmaps

**First time here? Read [Start from zero](00_START_HERE.md), then start with
[AZ-900](AZ900/README.md).** Learn the foundation before choosing a specialist
branch. You do not have to buy or pass a fundamentals exam to study the next
subject.

Azure is Microsoft's collection of cloud services: computing, storage,
networking, identity, and other capabilities you can use without owning the
physical datacentre. The first guide explains those words before asking you to
choose services.

## The five folders and their meaning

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
