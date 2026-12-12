# Copilot: make assistance testable

[Overview](README.md) | [Sources](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-a-complete-fake-endpoint-contract)

## 0. First action and refresher

Write a fictional requirement: “Given two whole numbers, return their sum;
reject missing inputs.” Write examples `(2,3)->5` and `(2,missing)->error`.
You have separated **intent** from **implementation** and defined something
an assistant's answer can be checked against.

A language model can produce plausible falsehoods. A tool call can change
files or external systems, so generated text and authorized execution are
different boundaries. An **agent** loops through tasks/tools; **MCP** is
a tool/context integration protocol, not a trust certificate. A **test
assertion** compares an observed result to an expected result.

Returning readers: explain prompt versus context, suggestion versus execution,
and completion versus verified success. Rebuild any distinction you cannot
explain using the sum example.

## 1. Blueprint-to-teaching map

The August 2026 official guide repeats its features heading and weighting.
This route maps the substantive feature material once; it does not invent
an extra domain or normalize the inconsistent printed percentages.

| Official area | Teach/practice its subskills | Primary resource |
|---|---|---|
| Responsible use, 15–20% | Identify hallucination, bias, privacy and misuse risks; separate ethical judgment from output validation and human accountability. Create a risk/mitigation pair for each. | [Responsible AI module](https://learn.microsoft.com/en-us/training/modules/responsible-ai-with-github-copilot/) |
| Features, printed 25–30% twice | Compare IDE inline/chat, CLI and agent mode, Edits, MCP, sessions/subagents, review/coding assistance, Spaces, Spark, PR summaries, instructions and reusable prompts. Sketch setup/installation steps as a plan only; distinguish plan capabilities. Add organization feature/review policies, audit events and REST subscription management. | [Copilot documentation](https://docs.github.com/copilot), [plans](https://docs.github.com/copilot/about-github-copilot/plans-for-github-copilot) |
| Data/architecture, 10–15% | Draw input selection, prompt assembly, service/model processing, filtering and suggestion return. Identify what was shared, what remains local and the limits of LLM output. Do not assume one product path's controls cover every agent/tool. | [Trust center](https://github.com/trust-center) |
| Prompt/context, 10–15% | Compare zero-shot instructions with few-shot examples. Supply task, constraints, relevant files and acceptance checks; explain history selection, iterative refinement and why excess unrelated context can hurt. | [Prompt engineering](https://docs.github.com/copilot/using-github-copilot/copilot-chat/prompt-engineering-for-copilot-chat) |
| Productivity, 10–15% | Use a fictional refactor/documentation task, sample data and legacy modernization plan. Generate unit/integration test ideas, edge cases and assertions; review performance/security suggestions rather than trusting them. | [Developer use cases](https://learn.microsoft.com/en-us/training/modules/developer-use-cases-for-ai-with-github-copilot/), [testing](https://learn.microsoft.com/en-us/training/modules/develop-unit-tests-using-github-copilot-tools/) |
| Privacy/safeguards, 10–15% | Explain editor privacy settings, content exclusion configuration and coverage limits, ownership/output limitations, public-code matching filters and troubleshooting. Test the scope of a safeguard instead of treating its name as an absolute guarantee. | [Content exclusions](https://docs.github.com/copilot/managing-copilot/configuring-and-auditing-content-exclusion) |

## 2. Worked example: retries in a model client

A fictional client calls an inference endpoint. Requirement: retry a transient
unavailable response at most twice; never retry an invalid-input response;
do not log the request body. The prompt includes a fake response table and
these acceptance checks, not customer data.

An illustrative assistant proposes “retry every exception forever.”
Walk the states: first failure -> second attempt -> another failure -> third
attempt -> failure returned. There are at most three calls, not three retries
after the first. Validation also checks that invalid input produces only
one call and no body appears in logs.

Why is “looks idiomatic” insufficient? The generated loop can violate an
operational bound even when syntax is valid. Why not let the same generated
test blindly approve it? Tests can share the implementation's misconception.

**C-Q1:** What independent evidence would disprove the infinite-loop proposal?
[Answer](#feedback).

## 3. Changed-condition retry

Now the endpoint creates a billable job, and the response can be lost after
the server accepted it. Is bounded retry alone safe? Design a changed
requirement and a test. Also assume the only available agent tool sends
file content remotely: what must be excluded from this practice?
[Answer](#feedback).

## 4. No-spend practice

Use the deliberately flawed prose above as a simulated AI response.
Write the prompt, a review comment and a table of expected call counts.
No account, actual model call or paid plan is needed. If an already approved
local language runtime exists, a test double is optional; do not install
one for this route. Never submit private repositories or secrets for practice.
Live Copilot usage must separately satisfy current plan quotas and policy.

## Feedback

- **C-Q1:** A fake endpoint that always returns unavailable plus a counted
  call budget exposes unbounded behavior. A second invalid-input fixture
  verifies the nonretry case. Expected outputs come from the requirement,
  not from the generated loop. [Return](#2-worked-example-retries-in-a-model-client).
- **Retry:** A lost response creates an ambiguous outcome; another call may
  duplicate a job. Require a supported idempotency key and server-side
  deduplication/status lookup, or stop for reconciliation. Test an accepted
  request with a lost response and ensure only one job exists. Remote tools
  receive only approved fictional inputs; a content exclusion is not
  permission to send private data through another tool.
  [Return](#3-changed-condition-retry).

## 5. Revision and handoff

Next day rebuild the call-count trace. Next week compare two prompts with
different context quality and explain the privacy boundary for each.
Retain a prompt, acceptance table, flawed output critique and exception
case for each blueprint area. Use the official practice assessment as a
gap detector, not proof of job capability.

Carry the verified retry contract into [Actions](../Actions/README.md) tests
and [Advanced Security](../AdvancedSecurity/README.md) review. This route
teaches assistance governance, not model-serving or model-quality certification.

## 6. Cumulative case: a complete fake endpoint contract

These are local paper endpoints, not internet addresses or model requests.
`GET /fake/predict` has no side effect; `POST /fake/jobs` creates a job.
For GET, retry only `503 unavailable`, at most twice after the initial call.
Stop on `400 invalid_input`; do not log bodies. A timeout is separately
classified: this fixture permits bounded GET timeout retries but does not
assume a POST timeout means no job exists.

| Fixture | Responses in call order | Expected calls/result |
|---|---|---|
| G1 | 503, 503, 200 | 3 calls; return success |
| G2 | 503, 503, 503, 200 | 3 calls; return unavailable; never consume fourth response |
| G3 | 400, 200 | 1 call; return invalid input |
| G4 | timeout, 200 | 2 GET calls; success under the stated timeout policy |
| G5 | 503, 400, 200 | 2 calls; stop on invalid input |

Worked trace G1: attempts used = 1, 2, 3; retries used = 0, 1, 2.
This makes the off-by-one visible. The fake server keeps a separate POST
table with a documented deduplication contract:

| Step | Request / server action | Durable job state / client observation |
|---|---|---|
| J1 | POST key `lesson-7`, payload `{"model":"toy"}` | Create job `J7`; response lost; client sees timeout |
| J2 | Repeat same key and payload during retained-key window | Return existing `J7`; no second job |
| J3 | Status lookup for `J7` | `queued`; one job total |
| J4 | Same key, different payload | Conflict; no second job |

The key is stable for **one logical request**, not regenerated on every
retry. This guarantee depends on the server's atomic deduplication,
payload comparison and retention window; the client cannot invent it.

**C-M1 — attempt:** review the simulated suggestion “retry every error three
times, use a fresh key, log the full request.” Use G2/G5/J1 to disprove it;
write a better prompt with required counts, privacy and job-state assertions.
Retry when the POST service has no deduplication contract and its status
lookup cannot identify the accepted job.
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

G2 must stop at three total calls, not four; G5 stops after the second
call because 400 is nonretryable. A new key after J1 can create a second
job, and body logging violates the requirement. Ask for the supplied
contract plus tests asserting counts, terminal error, one durable `J7`
and redacted logs; review independently of generated tests. Without
deduplication/reconciliation, stop the ambiguous POST and escalate rather
than treating bounded repetition as safe. A remote agent tool receives
none of this user's private data; authorization and exclusions still govern
any future execution. [Return to C-M1](#6-cumulative-case-a-complete-fake-endpoint-contract).
