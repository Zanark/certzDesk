# AIP-C01 source register

**Actually fetched and read December 12, 2026.** Current observation, not guaranteed 2027 facts. No search snippet is used as primary evidence. Summaries and fictional exercises are original teaching, not copied exam questions.

## Official source register

| ID | Official page read | Evidence used |
|---|---|---|
| A1 | [Credential](https://aws.amazon.com/certification/certified-generative-ai-developer-professional/) | Existence, Professional level, standard 180-minute/75-question/USD 300 presentation; target experience; no required prior certification. |
| A2 | [AIP-C01 guide](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01.html) | Five domains/weights; 65 scored + 10 unscored; 750 scaled score; role and out-of-scope job tasks. |
| A3 | [Domain 1](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01-domain1.html) | Tasks 1.1–1.6; 28 numbered skills, including deployment/lifecycle of customized models. |
| A4 | [Domain 2](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01-domain2.html) | Tasks 2.1–2.5; 25 skills, including MCP, human approval, API/enterprise integration. |
| A5 | [Domain 3](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01-domain3.html) | Tasks 3.1–3.4; 15 skills; safety, privacy, governance, responsible AI. |
| A6 | [Domain 4](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01-domain4.html) | Tasks 4.1–4.3; 16 skills; cost, performance, monitoring. |
| A7 | [Domain 5](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01-domain5.html) | Tasks 5.1–5.2; 14 skills; evaluation and troubleshooting. |
| A8 | [Before testing](https://aws.amazon.com/certification/policies/before-testing/) | No specific prerequisites; age/identity/account rules; USD 300 tier's INR 25,659 Mindhub-only voucher price; taxes; one-attempt basis. |
| A9 | [FAQ](https://aws.amazon.com/certification/faqs/) | Proctored exam versus issued certification; training optional; three-year validity; 14-day failure retake wait/full registration fee; conditional US-veteran reimbursement. Read through the exam/content sections; later sections not used. |
| A10 | [Certified benefits](https://aws.amazon.com/certification/benefits/) | 50% voucher for already-certified individuals; not a free first exam. |
| A11 | [Recertification](https://aws.amazon.com/certification/recertification/) | Exact Generative AI Developer Professional row: latest exam, 50% voucher, three-year extension. Parsed text drops row names, so the page's HTML data was also read to associate this row correctly. AIP has no subscription option in that inspected row. |
| A12 | [Bedrock overview](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html) | Managed foundation-model access and inference APIs; reading only, no API invocation. |
| A13 | [Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html) | RAG, citations, retrieval/reranking; managed versus customer-managed responsibilities and differing permission capabilities. |
| A14 | [Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html) | Input/output filters, sensitive information, contextual grounding, versioning, ApplyGuardrail; not proof of complete security or factuality. |
| A15 | [Concept inventory](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01-technologies-concepts.html) | Non-exhaustive technologies; ordering not weighting. |
| A16 | [In-scope services](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/aip-01-in-scope-services.html) | Cross-service inventory, including AgentCore, Kiro, Bedrock, SageMaker, IAM, OpenSearch and integration services; not a list of separate objectives or services executed here. |

## Blueprint accounting and interpretation

| Domain | Weight | Tasks | Individually mapped skills |
|---|---:|---:|---:|
| 1 | 31% | 6 | 28 |
| 2 | 26% | 5 | 25 |
| 3 | 20% | 4 | 15 |
| 4 | 12% | 3 | 16 |
| 5 | 11% | 2 | 14 |
| Total | 100% | 20 | **98** |

Every numbered skill has an original short description and lesson pointer in [ROADMAP](ROADMAP.md#complete-blueprint-map). Read A3–A7 for the complete issuer wording and examples; the guide explicitly says the outline is not comprehensive. References to fine-tuning/LoRA lifecycle are retained despite model training being an excluded target job task: integrating and managing customized artifacts is not the same as inventing training algorithms. Reasoning-pattern objectives are taught with observable steps, evidence and tool outcomes, not demands for private model reasoning.

A separate read of the five live official Markdown domain sources matched the complete ordered set of **98 skill IDs** to the local rows. That is an inventory check, not execution of every service example.

## Source conflicts and gaps

- The generic FAQ's statement that AWS does not publish passing scores conflicts with the specific AIP guide's explicit 750. Use the **exam-specific guide**, not a guessed raw percentage.
- Policy/FAQ FX update wording is inconsistent (April versus May in different FAQ passages). We quote the current **Before testing** native table and do not infer a 2027 fee.
- No retirement/version-transition notice identified in these scoped sources. This is not an exhaustive audit of every AWS announcement.
- Exact checkout taxes, local appointment capacity, language availability at a chosen location, candidate eligibility, voucher stacking/redemption, account-specific benefits and payment-processor costs were not tested.
- No general full-fee waiver verified. Reimbursement/discount eligibility is not a standing free credential. Optional training subscription and later prices are not included in the initial attempt.
- No independent job-market survey or employer posting was researched in this author scope. AWS marketing statistics are not repeated as independent demand evidence.
- The entire numbered blueprint is mapped, but paper artifacts do not establish hands-on mastery of every named service, all service/version differences, or exam readiness.

## Refresh trigger

Before a 2027 purchase, re-read A1–A11, compare **all 98 IDs and current guide version**, then revise affected lessons and record the changed condition. Recheck A13's managed/customer-managed feature boundary before implementing permission filtering. Never infer that a product's latest feature is necessarily an assessed feature.
