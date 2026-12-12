# Evidence register: 2027 certification decisions

[Report](REPORT.md) | [Edition entry](README.md)

**Inspected December 12, 2026.** The sources below support named claims, not a
worldwide certification ranking. Page numbers are one-based PDF pages, not an
assumption that printed folios match them. Original explanations in this
repository paraphrase findings; third-party reports are not redistributed.

## Market sources

| ID | Original source and date | What was actually read | Supports | Important limits |
|---|---|---|---|---|
| M1 | [Linux Foundation, 2026 State of Tech Talent](https://www.linuxfoundation.org/hubfs/Research%20Reports/LFTraining_Tech_Talent_Report_Global_2026_web.pdf); survey February 2026 | PDF pp. 6, 13-14, 16-17, 24, 27-28; p14 denominator independently checked by critic | 400 valid responses; AI security/risk and AI operations/monitoring gaps each 57%; candidate assessment importance: prior hands-on experience 93%, portfolio/project work 87%, certification of skills 76% | Community outreach plus a panel provider; 1,077 starts, 530 completions, 400 after quality screening. Capability-gap questions exclude Not Applicable (7-10%); assessment-importance questions exclude don't-know (1-3%), so not every percentage uses all 400. Global hiring/training stakeholders, not all employers or an India-only sample. The issuer also sells training/certification; this is not disinterested proof of exam ROI. |
| M2 | [CNCF Annual Cloud Native Survey](https://www.cncf.io/wp-content/uploads/2026/01/CNCF_Annual_Survey_Report_final.pdf); September 2025 survey, released January 2026 | PDF pp. 5-6, 11, 14-16, 19, 22-23; [release and denominator clarification](https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/) | 628 respondents; 82% production Kubernetes among the relevant container-user population; 66% Kubernetes usage for generative-AI hosting in the relevant AI-hosting subgroup; OpenTelemetry 49% production/26% evaluating in the relevant incubating-project question | Q41 AI-hosting subgroup n=213, don't-know excluded. Q33 project-specific denominators vary, n=395-502. Community/familiarity-screened sample, not all companies. Introductory prose sometimes shortens the 66% denominator; the question/footnote and release are more specific. Adoption is not certification demand or causation. |
| M3 | [foundit Insights Tracker, December 2025](https://www.foundit.in/career-advice/wp-content/uploads/2026/01/foundit-Insights-Tracker-Dec25-Trends.pdf); published January 2026 | PDF pp. 3, 6, 18-20, 22, 30-31 | India job-posting signal: GenAI/LLM skills 22% of 2025 AI postings/58% YoY growth; MLOps/model deployment 10%/42%; end-to-end AI engineering 9%/35% | Proprietary job-platform analysis, not a national vacancy census or certification study. Skill categories overlap. ~382K for 2026 is the report's projection, not a verified 2026 outcome and not a 2027 forecast. Public material inspected does not establish a reproducible deduplicated employer-level microdataset. |
| M4 | [WEF Future of Jobs Report 2025](https://reports.weforum.org/docs/WEF_Future_of_Jobs_Report_2025.pdf); January 2025, survey 2024 | PDF pp. 5-6, 35-37 | Over 1,000 employers, 14 million+ workers, 22 industry clusters, 55 economies; AI/big data, networks/cybersecurity and technological literacy lead expected skill growth through 2030 | Employer expectations, not measured 2027 vacancies or proof of a credential premium. Older contextual forecast; it cannot substitute for December 2026 role inspection. |
| M5 | [PwC 2026 Global AI Jobs Barometer release](https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-jobs-barometer.html); June 15, 2026 | Full substantive HTML release, including About the Barometer | More than one billion ads across 27 countries/territories; reported 62% AI-skill wage premium; demand for judgement and AI skills | Observational association, not the causal return from an exam, not an individual's expected raise and not an India-specific premium. The linked standalone methodology PDF returned HTTP 403 here; the detailed model was not independently reproduced. Do not mix the 2025 57% headline with this edition's 62%. |

These are five complementary publications, **not five independent certification
demand datasets**. M1 and M2 share Linux Foundation ecosystem links; PwC and
foundit are commercial research publishers. Different denominators and time
periods must not be pooled into one fabricated market-share chart.

## Employer-posting inspection

Purposeful sample, not random sampling. Searches targeted production AI
architecture, agentic systems and observability in India, plus exact new exam
codes. Search-result hit counts were not treated as vacancies. The unit below
is one distinct employer posting ID with substantive content accessible at
inspection. Reading content does not establish that applications remain open.

| ID | Employer / posting | Geography and date actually visible | Skill evidence | Certification wording |
|---|---|---|---|---|
| J1 | [AWS AI Solution Architect, 10587332](https://www.amazon.jobs/en/jobs/10587332/ai-solution-architect) | Bengaluru/Mumbai/Gurugram; posted October 23, 2026 | Production LLM deployment; Bedrock/AgentCore/SageMaker; RAG; private networking; security, cost and operations; substantial prior experience | Cloud technology certification or AWS Professional-level certification **preferred**. It does not name AIP-C01 or make a certification sufficient. |
| J2 | [Capgemini Agentic AI Architect, 1455377533 / reference 532869](https://careers.capgemini.com/job/-/1455377533/) | Bangalore; posted December 6, 2026 | RAG, Python, LangGraph, MCP, enterprise integration, evaluation and governance; 10-17 years overall software experience requested | No specific certification in the inspected requirements. Access to employee certifications is a benefit, not a hiring prerequisite. |
| J3 | [T-Systems Architect, 744000098342192](https://jobs.smartrecruiters.com/T-SystemsICTIndiaPvtLtd1/744000098342192-architect) | India employer; no reliable posting date or specific role city visible | OpenTelemetry Collector, golden signals, production operation, Kubernetes, CI/CD, Azure and infrastructure as code; 11-13 years experience | CKA or CKAD **nice to have**; both are already excluded existing routes. No OTCA/CNPE requirement in this posting. |
| J4 | [LinkedIn Staff Software Engineer, Observability Engineering, 744000164037345](https://jobs.smartrecruiters.com/LinkedIn3/744000164037345-staff-software-engineer-systems-infrastructure-observability-engineering) | Bangalore, hybrid; no reliable posting date visible | Telemetry SDK/collection pipelines, OpenTelemetry, distributed systems, concurrency, scaling and resource efficiency; 8+ years development | No specific certification in the inspected requirements. Observability experience itself is expressly not a prerequisite; strong systems fundamentals matter. |

**Sample result:** four accessible employer descriptions, two with a
certification preference, zero with a verified requirement for one of this
edition's seven new exact credentials. That is a statement about this small,
targeted corpus only. It is not proof that no employer asks for them, a
representative percentage, a popularity ranking or a reason to dismiss the
underlying skills.

### Attempts excluded from the accessible-content corpus

| Source | Actual inspection result | Disposition |
|---|---|---|
| Amazon posting ID 10456171 | Employer page unavailable during inspection | Search snippet retained only as discovery; not counted as current accessible job evidence |
| Capgemini Hyderabad AI Technical Architect, posting ID 1446795033 | Employer page says position filled | Not counted; no reconstruction of full requirements from snippets |
| [EY AI Research Manager 1459485233](https://careers.ey.com/ey/job/Hyderabad-EY-GDS-Consulting-AIA-AI-Research-Manager-TG-500081/1459485233/) | Employer page says job no longer available | Not counted; a search match containing AI security did not establish AAISM demand |
| Exact AIP-C01 / AB-100 / AI-300 searches | No sufficiently verified exact-code employer requirement admitted to this corpus | No worldwide absence claim; vendor pages and training-provider articles do not become employer evidence |

Historical Cisco job search results dated 2024/2025 were not counted as a
current 2026 India sample. Aggregator result counts, training-company salary
claims, affiliate rankings, question dumps and candidate anecdotes were not
used to manufacture certification popularity or guaranteed ROI.

## Reproducible search and inference boundary

Suggested repeatable follow-up queries (not an exact export of search history):

```text
site:amazon.jobs India "Generative AI" "Solutions Architect" certification
site:careers.capgemini.com India AI Architect certifications
site:jobs.smartrecruiters.com India OpenTelemetry Architect
"AI-300" "AB-100" certification jobs India
site:careers.accenture.com India "AIP-C01"
site:careers.ey.com India AI AAISM
```

Results and page availability change. This is a bounded research exercise,
not a continuous job monitor. The raw third-party PDFs and private research
scratch files are not publication inputs. Each new roadmap has its own
issuer-level source register for the exam's syllabus, fee and award rules.

**Inference chain:** source observation -> relevant capability -> credential
whose inspected syllabus develops that capability -> conditional recommendation.
The last step is editorial judgement, never a statistic measured by the source.
The report makes no assumption that the owner holds existing credentials or
meets the experience requirements in these senior-role examples.
