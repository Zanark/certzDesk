# AI-901: concepts, small implementations and honest boundaries

[Entry](README.md) · [Sources](SOURCES.md)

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
    R01["Stage 0: a beginner's local restart"]
    R02["Stage 1: responsible AI, models and workloads"]
    R03["Stage 2: generative applications and a single agent"]
    R04["Stage 3: text and speech"]
    R05["Stage 4: vision and image generation"]
    R06["Stage 5: information extraction"]
    R07["Blueprint-to-teaching map"]
    R08["Worked example and meaningful retry"]
    R09["Revision and readiness"]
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
    R09 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#stage-0-a-beginners-local-restart"
    click R02 "#stage-1-responsible-ai-models-and-workloads"
    click R03 "#stage-2-generative-applications-and-a-single-agent"
    click R04 "#stage-3-text-and-speech"
    click R05 "#stage-4-vision-and-image-generation"
    click R06 "#stage-5-information-extraction"
    click R07 "#blueprint-to-teaching-map"
    click R08 "#worked-example-and-meaningful-retry"
    click R09 "#revision-and-readiness"
```

**Text route and direct section links:**

1. [Stage 0: a beginner's local restart](#stage-0-a-beginners-local-restart)
2. [Stage 1: responsible AI, models and workloads](#stage-1-responsible-ai-models-and-workloads)
3. [Stage 2: generative applications and a single agent](#stage-2-generative-applications-and-a-single-agent)
4. [Stage 3: text and speech](#stage-3-text-and-speech)
5. [Stage 4: vision and image generation](#stage-4-vision-and-image-generation)
6. [Stage 5: information extraction](#stage-5-information-extraction)
7. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
8. [Worked example and meaningful retry](#worked-example-and-meaningful-retry)
9. [Revision and readiness](#revision-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Stage 0: a beginner's local restart

An **AI model** maps input to output using learned patterns. **Inference** runs a model; **training** changes learned parameters. A **generative** model produces content. An **agent** combines a model with instructions, state and tools to pursue a task; permission to generate text is not permission to change the world.

An **API** is an interface for a program to request behavior. An SDK is a language library that helps call APIs. A CLI is a command-line interface. REST commonly uses HTTP requests; HTTP is a request/response protocol. A status such as an authorization failure is a service response, not a model's opinion.

An Azure **resource** is a managed cloud object with identity, configuration, permissions and possible cost. A **deployment** makes a supported model/configuration available through a service endpoint. Reading Learn does not create one or guarantee model access.

Python basics, traced without running code:

```python
messages = ["package late", "thank you"]
for message in messages:
    if "late" in message:
        print("review delivery")
    else:
        print("review general")
```

The list holds two strings; the loop processes one at a time; the condition chooses a branch. Output is `review delivery`, then `review general`. This is a fixed rule, not learned AI. Change the second string to `"late thanks"` and both outputs become delivery. A function packages a task; a dictionary associates named keys with values; exceptions signal failures. Read an error rather than assuming a failed API call returned valid content.

Returning reader: explain model/API/resource and trace the loop with one new input. Refresh [AI102's canonical beginner route](../AI102/README.md) if programming vocabulary is still unfamiliar.

Use the [official AI-901 course outline](https://learn.microsoft.com/en-us/training/courses/ai-901t00) and [study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901), including official study-resource links for supported Foundry SDK/service examples.

Primary beginner continuation: [Python fundamentals](https://learn.microsoft.com/en-us/training/paths/get-started-with-python-fundamentals/), reading and tracing before optional setup; [What is Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry) connects models, tools, agents and developer surfaces for Stages 1–5. Neither reading requires this roadmap to install software or create an account.

## Stage 1: responsible AI, models and workloads

Fairness asks whether performance/impact differs across relevant groups. Reliability/safety asks how failures are handled. Privacy/security restrict data disclosure and abuse. Inclusiveness considers different users and access needs. Transparency explains appropriate capabilities/limits; accountability assigns human responsibility.

For each principle write a risk, control and test, not just its name. For example, an inaccessible voice-only assistant needs an alternative interaction; a disclaimer alone does not make it inclusive.

Generative models produce likely content, not guaranteed true facts. Tokens are units of model input/output; context length is bounded. Select models from required modality, quality, latency, deployment options, data constraints and supported configuration. Temperature-like sampling settings can affect variability but do not grant factual knowledge or fix missing authorization.

Match workloads deliberately: text analysis can extract keywords/entities, classify sentiment or summarize; speech recognition turns speech into text, synthesis turns text into speech; vision interprets images, image generation creates images. Information extraction produces structured fields from supported text/image/audio/video inputs. Agentic systems can invoke tools, introducing authorization and action-safety requirements beyond chat.

Exercise: a customer wants invoice totals, not a fluent story about the invoice. **Answer:** design information extraction with a defined output schema and validation, not unconstrained narrative generation alone.

## Stage 2: generative applications and a single agent

A **system prompt** sets application behavior; a **user prompt** carries the current request. Neither is a secure authorization boundary. Separate trusted instructions from untrusted retrieved content.

For a future authorized implementation, the current blueprint asks you to deploy/interact with a model in Foundry, create a lightweight chat client using the Foundry SDK, create/test a single agent in the portal and build a lightweight agent client. Read the official examples before choosing the SDK package/API version; do not assume older Azure AI project code works unchanged.

The request lifecycle is: configure the supported endpoint/model → authenticate with an appropriate identity → send messages → check service errors → read supported response fields → present output with limits → record safe operational evidence. Keep credentials out of code. Bound retries, timeouts and allowed tool actions.

### Annotated request/response before the mock exercise

An **envelope** is the surrounding structured record carrying a request or result. JSON uses `{}` for an object, quoted property names, `[]` for a list and quoted text for strings. The following is an **invented local teaching contract**, not a Foundry endpoint, SDK payload or copyable live API recipe. There is no URL, credential or model call.

Mock request:

```json
{
  "request_id": "practice-1",
  "operation": "chat",
  "messages": [
    {"role": "system", "content": "Answer only using the supplied public shop facts."},
    {"role": "user", "content": "Shop facts: closes at 18:00. When does it close?"}
  ]
}
```

- `request_id` helps match a reply to this request.
- `operation` names the task in this mock contract.
- `messages` is an ordered list: a system instruction followed by the user's question and supplied facts.
- `role` identifies the message's purpose; `content` holds its text. A role label does not authenticate a caller or authorize data access.

A fixed mock success response:

```json
{
  "request_id": "practice-1",
  "status": 200,
  "output_text": "The shop closes at 18:00."
}
```

`status` is a simulated HTTP-like result; 200 means success in this teaching contract. `output_text` is the candidate answer, not proof it is true. The client first matches the request ID, checks status, verifies that `output_text` is a nonempty string, then compares it with the supplied facts before displaying it.

Now compare a fixed failure:

```json
{
  "request_id": "practice-1",
  "status": 401,
  "error": {"code": "unauthorized", "message": "Mock identity not accepted."}
}
```

This has no `output_text`. **Expected behavior:** stop the answer path and report an authentication problem; do not treat the error message as the model's answer or repeatedly retry the same rejected identity. Actual APIs use their own documented status codes, response fields and authentication flows.

**No-spend exercise with answers:** copy these fictional envelopes into an existing editor or onto paper. Change success to each case below and trace the client's next action.

| Changed mock result | Expected action and reason |
|---|---|
| `status: 429`, `retry_after_seconds: 2` | Simulate waiting at least the indicated interval, then a bounded retry; stop after the chosen limit rather than loop forever. No real request or wait is needed here. |
| Missing a closing `}` | JSON is malformed: report a parsing failure, do not read an answer field that was never parsed. |
| `status: 200`, `output_text: ""` | Treat as an empty result requiring a safe fallback/error path, not a useful answer. |
| Valid success text says “19:00” | Structure is valid but the answer contradicts the supplied 18:00 fact; flag it rather than silently accepting it. |

Label every record **mock**. No deployment, SDK execution or service behavior has been verified by this paper exercise.

## Stage 3: text and speech

Text analysis recognizes entities, sentiment and other supported features; it does not necessarily verify whether a statement is true. Define expected categories and inspect error cases, including sarcasm and ambiguous wording.

The blueprint separately expects responding to spoken prompts with a deployed multimodal model and building a lightweight app with Azure Speech in Foundry Tools. Speech recognition, speech synthesis and multimodal reasoning are related but distinct operations. A textual transcript is not evidence that an assistant heard the original audio.

Paper exercise: synthetic transcript “do not cancel my order.” A naive keyword rule sees “cancel.” **Answer:** evaluate intent and negation; require confirmation and authorization before a consequential action. Keep original/transcript provenance and uncertainty rather than pretending transcription is perfect.

## Stage 4: vision and image generation

Visual interpretation takes an image plus a task; image generation creates new imagery from instructions/inputs. Define expected supported formats, safety constraints, data rights and output validation. A model's description can be plausible and wrong.

For a future authorized lab, implement visual prompts with a deployed multimodal model, generate visual output, and create a lightweight vision-capable app using current official examples. Paper alternative: write an image's known synthetic facts and compare three fictional model outputs: correct, partly unsupported, unsafe. Do not claim an unseen image was inspected.

Exercise: a vision model reads a medicine label with low confidence. **Answer:** route to an appropriate human/safe workflow; do not turn an uncertain visual estimate into high-stakes instructions. Quality thresholds depend on the task and evidence.

## Stage 5: information extraction

Define a schema before extracting: `invoice_id`, `currency`, `total`, optional fields and validation rules. Content Understanding in Foundry Tools supports information extraction for relevant documents/forms, images, audio and video; verify the current supported model/region/API before use.

Extraction differs from summarization: a field must conform to a contract. Preserve source evidence where available, validate types and totals, flag missing values and use human review for consequential ambiguous results. Build a lightweight client only after understanding request, asynchronous/polling behavior if applicable, errors and output schema from current official documentation.

Paper practice: compare source values against a fixed mocked JSON response. A syntactically valid JSON response can still contain the wrong total. No cloud account is necessary to learn that distinction.

## Blueprint-to-teaching map

Snapshot **April 15, 2026**. All seven official subskill groups map to original teaching; individual implementation bullets require later real evidence if pursuing implementation readiness.

| Domain / official group | Teaching evidence |
|---|---|
| Concepts/capabilities, 40–45%: responsible AI | Stage 1: fairness, safety/reliability, privacy/security, inclusiveness, transparency, accountability; risk/control/test table |
| Model components/configuration | Stage 1/2: generative behavior, capability-based model choice, deployment/configuration; selection and request contract |
| Workloads | Stage 1/3/4/5: generative/agentic, keyword/entity/sentiment/summary, speech recognition/synthesis, vision/generation, multimodal extraction; workload-choice sheet |
| Foundry implementation, 55–60%: apps/agents | Stage 2: system/user prompts, model deployment/portal, Foundry SDK chat client, single agent/agent client; mock lifecycle plus explicit live gaps |
| Text/speech | Stage 3: text app, spoken prompts through multimodal model, Azure Speech app; negation and uncertainty tests |
| Vision/image generation | Stage 4: visual prompts, generated output, vision app; expected-output/error matrix |
| Extraction | Stage 5: documents/forms, images, audio/video with Content Understanding and lightweight extraction client; schema-validation trace |

### Individual-objective traceability

The official outline contains **29 measured-objective bullets** across seven groups, excluding audience, summaries and change history. G01 is the first table group and suffixes follow source order. Every ordinal in an inclusive range maps to the linked local teaching and primary continuation. Read [I3](SOURCES.md) for original wording; the complete syllabus is not copied here.

| Group / objective identifiers | Teaching / evidence | Primary continuation |
|---|---|---|
| G01.01–G01.06 | [Stage 1](#stage-1-responsible-ai-models-and-workloads): risk/control tests | I3, I5, I10 |
| G02.01–G02.03 | [Stage 1](#stage-1-responsible-ai-models-and-workloads): model/deployment choice | I3, I5, I10 |
| G03.01–G03.05 | [Stage 1](#stage-1-responsible-ai-models-and-workloads): workload comparison | I3, I5, I10 |
| G04.01–G04.05 | [Stage 2](#stage-2-generative-applications-and-a-single-agent): prompt/chat/agent lifecycle | I3, I5, I9, I10 |
| G05.01–G05.03 | [Stage 3](#stage-3-text-and-speech): text/speech intent tests | I3, I5, I10 |
| G06.01–G06.03 | [Stage 4](#stage-4-vision-and-image-generation): visual-output rubric | I3, I5, I10 |
| G07.01–G07.04 | [Stage 5](#stage-5-information-extraction): multimodal extraction contract | I3, I5, I10 |

The implementation domain cannot be signed off from mocks: deployment, SDK clients, portal agent and modality-specific applications require separate actual implementation evidence.

## Worked example and meaningful retry

A fictional helpdesk extracts an invoice total from a supplied document. Ground truth is `currency=INR, total=1200`; the mock response says `currency=INR, total=12000`.

1. A successful HTTP response means the request completed, not that extraction is correct.
2. Validate schema and compare source-supported values; keep the discrepancy for review.
3. If fields include line amounts, compute an independent consistency check where the business rule permits it.
4. Route uncertain/high-impact results to a human instead of silently posting them to accounting.

**Retry:** the input becomes an audio conversation mentioning an original invoice and a later revised total. The problem now includes speech/transcription and temporal meaning. Preserve which amount refers to which version, extract with explicit schema/context, and obtain confirmation before a downstream write. Simply increasing model size does not define the business rule.

**Exercise:** can setting randomness low replace a grounded evaluation set? **Explained answer:** no. Repeatedly producing the same wrong answer is consistent, not correct. Evaluate representative valid, ambiguous, unsupported and unsafe cases.

**Exercise:** does a prompt “never reveal secrets” authorize uploading private documents to a model? **Answer:** no. Data-use permission, deployment/privacy requirements and actual access controls must be satisfied independently.

## Revision and readiness

At the end of each session, trace one request, explain one limitation and solve a changed input. Repeat next session, about a week and a month later. Rebuild forgotten Python/API terms here before opening advanced examples. Split each stage across as many sessions as needed; a foundation credential now includes nontrivial implementation.

Portfolio: workload decisions, risk/control tests, model/request design, mock chat/agent errors, text/speech intent tests, visual-output rubric and extraction validation. Track each live-guide objective as explain/mock/implemented/troubleshoot; never mark portal deployment or SDK implementation complete from paper work. Current official practice assessments can expose gaps, not guarantee a pass.

Safe route uses fixed synthetic text/records, paper and an existing editor only. No packages, recordings, model calls, accounts, trials or resources are created. Later cloud implementation needs separate authorization, privacy/permissions, supported model/region, quota and a cost/cleanup plan; no sandbox or zero-bill claim is made.

Continue implementation through the canonical [AI-103](../AI102/README.md) route or AI back ends through [AI-200](../AZ204/README.md). For system trade-offs use [AZ305](../AZ305/README.md); for organizational threat/control strategy use [SC100](../SC100/README.md).
