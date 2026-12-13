# Actions: automation is a trust boundary

[Overview](README.md) | [Evidence](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-events-outputs-and-a-failed-gate)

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
    R01["0. Reset from zero"]
    R02["1. Map the real blueprint to decisions"]
    R03["2. Worked example: validate before release"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend laboratory"]
    R06["Feedback"]
    R07["5. Revision and exit"]
    R08["6. Cumulative case: events, outputs and a failed gate"]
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
    R08 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-reset-from-zero"
    click R02 "#1-map-the-real-blueprint-to-decisions"
    click R03 "#2-worked-example-validate-before-release"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-laboratory"
    click R06 "#feedback"
    click R07 "#5-revision-and-exit"
    click R08 "#6-cumulative-case-events-outputs-and-a-failed-gate"
```

**Text route and direct section links:**

1. [0. Reset from zero](#0-reset-from-zero)
2. [1. Map the real blueprint to decisions](#1-map-the-real-blueprint-to-decisions)
3. [2. Worked example: validate before release](#2-worked-example-validate-before-release)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend laboratory](#4-no-spend-laboratory)
6. [Feedback](#feedback)
7. [5. Revision and exit](#5-revision-and-exit)
8. [6. Cumulative case: events, outputs and a failed gate](#6-cumulative-case-events-outputs-and-a-failed-gate)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. Reset from zero

**Continuous integration (CI)** checks proposed changes. **Continuous
delivery/deployment (CD)** prepares or executes releases. YAML is an
indentation-sensitive data format, not a security mechanism. A runner
executes commands; permissions determine the damage those commands can do.
An artifact is an output worth retaining; a cache is disposable acceleration.

First action: on paper draw `event -> workflow -> job -> steps -> result`.
Label which machine executes a step and which identity authorizes it.
Returning readers: explain why a successful build is not permission to
deploy, and why an untrusted pull request must not inherit production secrets.

## 1. Map the real blueprint to decisions

GH-200 January 2026 objectives, paraphrased from A2.

| Area | Local teaching/practice and included subskills | Primary reading |
|---|---|---|
| Author/manage workflows, 20–25% | Draw scheduled/manual/webhook/repository event cases; validate typed dispatch inputs and reusable-call secret mappings. Trace jobs/needs/steps/if, commands/env, service ports and health checks. Expand matrix include/exclude, fail-fast/max-parallel and runner-image changes. Expand anchors/aliases before review. Distinguish parse-time from runtime expressions and github/runner/env/vars/secrets/inputs/matrix/needs/steps contexts. Explain immutable action pinning, editor validation, caches/artifacts/retention, outputs/env files, job summaries, badges and protected environments. | [Workflow syntax](https://docs.github.com/actions/writing-workflows/workflow-syntax-for-github-actions) |
| Consume/troubleshoot, 15–20% | Work backward from a failed job to its event and logs, expanding aliases and matrix axes. Design UI/API log/artifact retrieval. Compare copied starter templates (including private ones), reusable workflows, composite actions, disabling and deleting. | [Actions documentation](https://docs.github.com/actions) |
| Author/maintain actions, 15–20% | Sketch metadata, inputs/outputs and files for JavaScript, Docker and composite actions. Identify where commands execute, how errors propagate, immutable packaging implications, public/private/Marketplace distribution, versions and releases. | [Release/maintain actions](https://docs.github.com/actions/sharing-automations/creating-actions/releasing-and-maintaining-actions) |
| Enterprise management, 20–25% | Draw component reuse/access policies; compare hosted and self-hosted runners, groups, network/IP restrictions, image tools/toolcache and deliberate runtime setup. Map organization/repository/environment secrets and variables and their REST management. | [Enterprise learning](https://learn.microsoft.com/en-us/training/modules/manage-github-actions-enterprise/) |
| Secure/optimize, 10–15% | Explain approvals, trustworthy actions, input injection, token scopes/lifecycle versus PATs, OIDC federation, SHA pins, allow/deny rules, attestations/provenance, cache and retention costs. A trusted action name does not sanitize an untrusted argument. | [Secure use](https://docs.github.com/actions/security-guides/security-hardening-for-github-actions) |

For each row produce a flow, a failure explanation and one observable check.
Resources supplement this route; they do not replace the explanations below.

## 2. Worked example: validate before release

A fictional model-serving repository has three jobs:

```text
untrusted change -> test (read-only token, no release secret)
                 -> build candidate (on authorized trusted event)
                 -> release (protected environment approval)
```

The test job reads source and produces a result. The trusted build produces
an artifact tied to the source revision. Release checks that identity and
approval rather than accepting any similarly named archive. Job dependencies
order work; they do not themselves establish that the earlier artifact is
trustworthy. A test failure should prevent dependent release work.

A matrix with two operating systems and three runtimes expands to six jobs
before exclusions. If one unsupported pair is excluded, five remain.
An artifact must identify the pair it came from to avoid accidental collisions.

**A-Q1:** Why not restore a cache and call it the signed release?
[Feedback](#feedback).

## 3. Changed-condition retry

The repository now accepts external forks and runs on a self-hosted runner
connected to an internal network. Which earlier assumption breaks? Design
a safe event/runner split, then decide what evidence must cross into release.
Do not solve it by granting the fork a broader token. [Feedback](#feedback).

## 4. No-spend laboratory

Do not create a repository or dispatch jobs. On paper write an event table
for push, fork PR, schedule and manual dispatch, with token scopes, allowed
runner, outputs and deployment permission. Make fictional logs:
`test failed`, `build skipped`, `release skipped`. Diagnose the first cause
rather than rerunning the last job.

If you already have an authorized local editor, draft YAML as inert text;
do not place it where it can auto-execute. Predict matrix expansion by hand.
Existing local tools are optional; no install or hosted minutes are required.

## Feedback

- **A-Q1:** A cache is mutable/reusable acceleration and may be stale or
  influenced by an inappropriate trust context. A release needs a deliberate
  build, source identity and verifiable provenance; a signature alone still
  needs an authorized signer and policy.
  [Return](#2-worked-example-validate-before-release).
- **Retry:** Untrusted code on a network-connected self-hosted runner can
  reach resources outside the repository token's scope. Isolate that work
  from privileged infrastructure and build trusted release candidates in a
  separate approved context. Transfer only validated, revision-bound outputs,
  not secrets or assumed trust from a green status.
  [Return](#3-changed-condition-retry).

## 5. Revision and exit

Tomorrow reconstruct token scopes and the five-job matrix. Next week debug
a changed event, poisoned-cache hypothesis and unavailable service container.
For every blueprint row, retain a small artifact and an explanation of how
to verify it. Use the official practice assessment diagnostically, then
recheck the live blueprint before booking.

Handoff to [Administration](../Administration/README.md) for organization-wide
controls and [Advanced Security](../AdvancedSecurity/README.md) for alert
ownership. Neither passing a quiz nor writing YAML proves production readiness.

## 6. Cumulative case: events, outputs and a failed gate

This is **inert teaching text**, not a runnable release pipeline. Do not
save it under `.github`, dispatch it, or add credentials. Echo placeholders
do not test/build/deploy software; the supplied result table below is the
fictional execution evidence to diagnose.

```yaml
name: paper-only
on: [push, pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - run: echo "placeholder for real tests"
  build:
    needs: test
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    outputs:
      revision: ${{ steps.ident.outputs.revision }}
    steps:
      - id: ident
        run: echo "revision=$GITHUB_SHA" >> "$GITHUB_ENV"
  release:
    needs: [test, build]
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    environment: production
    runs-on: ubuntu-latest
    steps:
      - run: echo "placeholder; inspect needs.build.outputs.revision"
```

| Event/context | Test | Build/release authority in this example |
|---|---|---|
| External fork PR | Isolated hosted runner; read-only token; no release secret | Both skipped; never use an internal-network self-hosted runner |
| Push to trusted protected main | Read-only test | Build after success; release additionally needs configured environment approval and revision-bound artifact verification |
| Schedule | Not subscribed by this YAML | No jobs; adding an event is a deliberate change |
| Manual dispatch | Test only | Current conditions deny build/release even if a human clicked Run |

`needs` names required jobs; `steps.ident.outputs` reads the named step's
output; `GITHUB_ENV` sets later step environment values in the same job.
It does **not** create that step output. An environment name also does not
magically install reviewers: the corresponding protection must be configured.

**A-M1 — attempt:** diagnose both supplied runs. Run A: main push,
`test=failure`, `build=skipped`, `release=skipped`. Run B: main push,
`test=success`, `build=success`, `build.outputs.revision=""`; approval is
pending. Repair the output handoff and state the release stop conditions.
Retry with a fork PR offering an archive named `release.zip`.
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Run A starts with the failed test; rerunning release cannot repair it.
Run B needs `revision` written to `GITHUB_OUTPUT`, not `GITHUB_ENV`, so the
declared job output can propagate. Check the actual nonempty revision,
artifact identity/provenance, successful prerequisites and configured
approval before release; an empty output must fail closed in a real
pipeline. A fork's archive name does not authorize promotion. Rebuild or
validate only through an approved trusted boundary; do not broaden token,
runner network or secret access. [Return to A-M1](#6-cumulative-case-events-outputs-and-a-failed-gate).
