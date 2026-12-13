# Foundations: from files to accountable change

[Overview](README.md) | [Sources](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-a-miniature-change-record)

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
    R01["0. First action and returning-reader reset"]
    R02["1. Blueprint-to-teaching route"]
    R03["2. Worked scenario: a model-service configuration"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend practice and revision"]
    R06["Feedback"]
    R07["5. Exit and handoff"]
    R08["6. Cumulative case: a miniature change record"]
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
    click R01 "#0-first-action-and-returning-reader-reset"
    click R02 "#1-blueprint-to-teaching-route"
    click R03 "#2-worked-scenario-a-model-service-configuration"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-practice-and-revision"
    click R06 "#feedback"
    click R07 "#5-exit-and-handoff"
    click R08 "#6-cumulative-case-a-miniature-change-record"
```

**Text route and direct section links:**

1. [0. First action and returning-reader reset](#0-first-action-and-returning-reader-reset)
2. [1. Blueprint-to-teaching route](#1-blueprint-to-teaching-route)
3. [2. Worked scenario: a model-service configuration](#2-worked-scenario-a-model-service-configuration)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend practice and revision](#4-no-spend-practice-and-revision)
6. [Feedback](#feedback)
7. [5. Exit and handoff](#5-exit-and-handoff)
8. [6. Cumulative case: a miniature change record](#6-cumulative-case-a-miniature-change-record)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and returning-reader reset

On paper write `price = 10` in version A and `price = 12` in version B.
Write who proposed B and why. A **commit** is a recorded snapshot with
metadata, not merely a saved editor buffer. A **branch** names a line of
work. A **repository** contains files and history. A **pull request** asks
people to review a branch's proposed difference before integration.

Returning after a break? Explain why a local commit need not be visible on
GitHub, why a branch is not a second production service, and why review is
not deployment. If those distinctions are unclear, redraw the flow before
moving on:

```text
issue describes need -> branch proposes change -> pull request reviews diff
                     -> merge records integration -> release communicates delivery
```

The arrows represent decisions and records, not automatic guarantees.

## 1. Blueprint-to-teaching route

Official map: January 2026 GH-900 [G2](SOURCES.md).

| Official area and subskills, paraphrased | Teaching and evidence task | Primary resource |
|---|---|---|
| Git/GitHub basics, 25–30%: history, commits, branches; accounts, organizations, enterprise; Flow, Markdown, Desktop/Mobile | Label local history versus hosted collaboration. Write a three-line Markdown issue with expected/actual behavior. Explain which organization owns access and why a mobile client changes interface, not authority. | [Get started](https://docs.github.com/get-started) |
| Repositories, 10–15%: essential files, templates, branches, file maintenance, insights/stars/previews/metrics/dependencies | Design README, LICENSE, CONTRIBUTING, CODEOWNERS and SECURITY responsibilities for a fictional project. Compare template copying with continued shared history; distinguish popularity stars from operational health. | [Repositories](https://docs.github.com/repositories) |
| Collaboration, 10–15%: issues/PRs/discussions, links/templates/filters/assignees, notifications, Gists/Wikis/Pages | Route a bug to an issue, a question to discussion, and a proposed fix to a PR. Sketch filters and subscription scope; choose a documentation surface without publishing anything. | [Pull requests](https://docs.github.com/pull-requests), [Issues](https://docs.github.com/issues) |
| Modern development, 10–15%: Actions, Copilot plans/agents/models, Codespaces/devcontainers, github.dev | Explain automation as event-driven work and AI as fallible assistance. Compare browser editing with a hosted compute environment; hosted compute can have charges. | [Actions](https://docs.github.com/actions), [Copilot](https://docs.github.com/copilot), [Codespaces](https://docs.github.com/codespaces) |
| Projects, 5–10%: layouts, labels/milestones/workflows, replies/assignees, insights | Draw a board and table for the same three issues. A milestone groups an outcome; a label classifies; a view does not create another copy of the issue. | [Projects](https://docs.github.com/issues/planning-and-tracking-with-projects) |
| Privacy/security/admin, 10–15%: 2FA/passkeys, roles, EMU, Copilot policies, visibility/protection, teams | Separate authentication (who) from authorization (may do what). Draw read/write/admin permissions and explain why private visibility alone does not enforce review. | [Authentication](https://docs.github.com/authentication), [Organizations](https://docs.github.com/organizations) |
| Community, 5–10%: open source/Sponsors, following, Marketplace, InnerSource, forks/templates/discovery | Explain that a public repository is not automatically licensed for reuse; choose a fork for contribution versus template for an independent start. | [Exploring projects](https://docs.github.com/get-started/exploring-projects-on-github) |

Read the relevant page, then produce the named artifact in your own words.
A feature list alone is not evidence you can choose between features.

## 2. Worked scenario: a model-service configuration

A fictional team tracks its inference timeout in a repository. The issue
asks to raise 10 seconds to 12 because a documented model is slower.
The branch changes one configuration line. The PR links the issue and
explains latency and resource consequences. Reviewers check the diff and
test evidence; merging records agreement about that change.

Why not edit the production setting directly? That bypasses the proposed
change record and makes rollback reasoning harder. Why not put a real API
key in the issue? Visibility can broaden later and copies persist.
Use a placeholder, not a secret.

**Prediction F-Q1:** Does merging prove users are receiving the new timeout?
[Answer](#feedback).

## 3. Changed-condition retry

The contributor cannot write to the team's repository. Design a contribution
route without granting broad access. Also change the requirement: the
timeout must remain 10 seconds for one client. What belongs in the issue
and review now? Attempt before reading [feedback](#feedback).

## 4. No-spend practice and revision

Use the paper repository above. Create five index cards for commits, link
two competing changes, then write a review explanation and an access table.
Public documentation is sufficient; do not start Codespaces or Actions.
An existing authorized sandbox is optional and its quotas must be checked
separately. No signup or spend is necessary for this conceptual exercise.

After one day, redraw the flow without notes. After one week, explain all
seven map rows using the same project, and identify one misconception per
row. Before exam preparation, compare your artifacts against the live
study guide and try the official practice assessment linked from G1.
An assessment score is diagnostic, not a guaranteed exam result.

## Feedback

- **F-Q1:** No. Merge is a repository operation. Deployment and observation
  of the running configuration are separate evidence.
  [Return](#2-worked-scenario-a-model-service-configuration).
- **Retry:** A fork can host the contributor's branch; a PR proposes its
  integration. The team still controls merge permissions. Add the client
  exception and acceptance tests to the issue and PR rather than hiding
  it in chat. Forks do not remove licensing or secret-handling obligations.
  [Return](#3-changed-condition-retry).

## 5. Exit and handoff

You are ready to deepen the route when you can distinguish issue/PR/release,
fork/template/branch, account/organization/enterprise and browser editor/
compute workspace without a glossary. Carry your fictional repository to
[Actions](../Actions/README.md) for automation, or
[Copilot](../Copilot/README.md) for accountable AI assistance.

## 6. Cumulative case: a miniature change record

Everything below is fictional paper input, not a request to create a
repository. Here is the entire relevant repository at commit `c1`:

```text
model-demo/
  README.md       "# Model demo\nTimeout: 10 seconds"
  settings.txt    "timeout_default=10\ntimeout_legacy=10"
  LICENSE         "No license selected yet"
```

In the README, `#` introduces a Markdown heading; it does not create an
issue. `- [ ] Verify legacy client` renders an unchecked Markdown task.
An issue, pull request, permission grant or Project board is a GitHub
platform object, not automatically created by typing its description.
Markdown can link those objects once they actually exist.

The supplied platform records are:

| Record | Current value |
|---|---|
| Issue 7 | Default clients need 12 seconds; legacy clients must stay at 10; acceptance checks absent |
| Project view | `Todo: issue 7`; `In progress: issue 8 (update docs)`; `Done: issue 9 (fix spelling)` |
| Repository permission | Team owns merge access; contributor Jo has read access only |
| Proposed branch at `c2` | `timeout_default=12`; `timeout_legacy=12`; README still says 10 |
| Pull request 11 | Proposes `c2`; links issue 7; checks not yet run |
| Release/deployment | No release and no deployment record |

Worked decode: the branch changes both settings, so it violates the legacy
exception even though it satisfies the default. The stale README makes the
change confusing. A board column is planning state, not evidence that tests,
merge or deployment happened. The repository being publicly readable
would not turn “No license selected” into permission to redistribute it.

**F-M1 — attempt:** give Jo a contribution route, repair the two-file change,
write two acceptance checks, and state what should move on the board now
versus after merge. Can a screenshot of “Done” prove deployment?
Then retry with Jo needing an independent project rather than contributing
to this one: choose fork or template and identify the remaining license
question. [Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Jo can propose a fork branch and PR without receiving repository write
access. Keep `timeout_legacy=10`, set the default to 12, and document both.
Acceptance checks are default request → 12 and legacy request → 10.
Move issue 7 to In progress while repair/review is underway; mark completion
only against the team's stated completion rule, not because a PR exists.
Merge and deployment still need separate evidence. A template can start
independent history; a fork preserves the upstream contribution relationship.
Neither settles reuse rights: inspect the actual license before copying.
[Return to F-M1](#6-cumulative-case-a-miniature-change-record).
