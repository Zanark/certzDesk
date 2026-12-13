# Advanced Security: prevention is not the same as remediation

[Overview](README.md) | [Sources](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-follow-the-actual-data-and-version)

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
    R01["0. First action and refresher"]
    R02["1. July 2026 blueprint map"]
    R03["2. Worked example: three findings, different remedies"]
    R04["3. Changed-condition retry"]
    R05["4. Safe no-spend practice"]
    R06["Feedback"]
    R07["5. Revision and exit"]
    R08["6. Cumulative case: follow the actual data and version"]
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
    click R01 "#0-first-action-and-refresher"
    click R02 "#1-july-2026-blueprint-map"
    click R03 "#2-worked-example-three-findings-different-remedies"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-safe-no-spend-practice"
    click R06 "#feedback"
    click R07 "#5-revision-and-exit"
    click R08 "#6-cumulative-case-follow-the-actual-data-and-version"
```

**Text route and direct section links:**

1. [0. First action and refresher](#0-first-action-and-refresher)
2. [1. July 2026 blueprint map](#1-july-2026-blueprint-map)
3. [2. Worked example: three findings, different remedies](#2-worked-example-three-findings-different-remedies)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. Safe no-spend practice](#4-safe-no-spend-practice)
6. [Feedback](#feedback)
7. [5. Revision and exit](#5-revision-and-exit)
8. [6. Cumulative case: follow the actual data and version](#6-cumulative-case-follow-the-actual-data-and-version)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and refresher

Write three fake findings: `PLACEHOLDER_KEY exposed`, `outdated parser`,
`untrusted text enters database query`. Classify credential, dependency and
code/dataflow risks. A **CVE** identifies a published vulnerability; a
**CWE** describes a weakness class; an **advisory** explains an affected
component and response. **SARIF** is an analysis-result interchange format.
An **SBOM** inventories software components; inventory alone does not fix them.

Returning readers: explain why removing a credential from today's source
does not revoke its authority, and why severity alone cannot establish
whether a vulnerable function is reachable in this workload.

## 1. July 2026 blueprint map

| Official area | Teaching/artifact and subskills | Primary resource |
|---|---|---|
| Suites/features/ecosystem, 15–20% | Compare suite architecture/navigation, Code Security versus Secret Protection and dependency tools; public/enterprise availability, Security Overview, secure SDLC, prevention versus gates, campaigns, mechanisms, alert lifecycle/ownership/access/dismissal and delegated bypass. Draw one risk through developer/security/admin roles. | [Advanced Security overview](https://docs.github.com/get-started/learning-about-github/about-github-advanced-security) |
| Secret Protection, 15–20% | Plan repo/org enablement, public/private availability, push protection, validity/high-confidence checks, lifecycle/remediation/dismissal, role-based bypass, recipients/exclusions and custom patterns. A blocked push is prevention, not rotation. | [Secret scanning](https://docs.github.com/code-security/secret-scanning) |
| Supply chain, 15–20% | Draw dependency graph and SBOM export/formats, databases, alerts/EPSS/prioritization, security updates/campaign PRs, auto-dismiss, premerge review/license rules, grouped update strategy, permissions/assignment and notifications/webhooks/integrations. | [Dependabot](https://docs.github.com/code-security/getting-started/dependabot-quickstart-guide), [Dependency Review](https://docs.github.com/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review) |
| Code Security, 10–15% | Compare native/third-party analysis and SARIF interoperability; configure Actions/external CI, templates/matrix/frequency; trace dataflow results, autofix and severity/category/dismissal; tune queries and troubleshoot scan performance. | [Code scanning](https://docs.github.com/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning) |
| Security operations, 15–20% | Connect CVE/CWE/advisory to remediation workflow, severity/time rules, campaigns/bulk work, documented dismissal, custom language queries/risk profiles, ownership/delegated exceptions and cross-suite prevention. | [Security introduction module](https://learn.microsoft.com/en-us/training/modules/introduction-github-advanced-security/) |
| Suite administration, 10–15% | Roll out enterprise/org/repo defaults and inheritance; compare Cloud/Server availability, rulesets/bypass/exceptions, admin/security-manager/developer roles, approved workflows, APIs and large-scale automation. Repeated CodeQL automation objectives map here once. | [Code security documentation](https://docs.github.com/code-security) |

## 2. Worked example: three findings, different remedies

A fictional model gateway uses a vulnerable parsing dependency, contains
a fake credential marker in history, and builds SQL by concatenating text.
Do not rank all three by alert count.

1. A real exposed credential would require immediate revocation/rotation,
   scoping review and investigation; deleting a line is insufficient.
2. The dependency needs affected-version and reachability analysis, a safe
   upgrade and regression checks. An update PR is a proposal, not deployment.
3. The code finding needs the source-to-sink path understood, a parameterized
   query fix and a test proving data is no longer interpreted as query syntax.

```text
finding -> validate exposure/context -> assign owner -> contain/fix
        -> regression + rollout evidence -> close with rationale
```

**AS-Q1:** Is dismissing a false positive equivalent to suppressing all
findings in that category? [Answer](#feedback).

## 3. Changed-condition retry

The dependency patch breaks the model tokenizer's required format, and
the vulnerable parser is reachable only in one disabled import path.
Design a temporary risk decision without calling it a permanent fix.
What changes if the import path is enabled tomorrow? [Answer](#feedback).

## 4. Safe no-spend practice

Create a paper SBOM with three fictional packages, versions and owners.
Create one alert record per finding with evidence, scope, owner, remedy,
validation and a review date. Use only obvious placeholders, never test
patterns that might be usable credentials. No live scan, repository push,
enterprise subscription or cloud spend is necessary.

For each blueprint row sketch both the developer experience and the admin
control. A rule with a bypass needs a named authority and an audit path.
Do not learn this route by disabling existing protections.

## Feedback

- **AS-Q1:** No. A reasoned dismissal is scoped to evidence and the alert's
  context. Global suppression can hide future true positives; preserve
  rationale and revisit when relevant inputs change.
  [Return](#2-worked-example-three-findings-different-remedies).
- **Retry:** Document the affected version, demonstrated disabled path,
  compensating access controls, accountable owner, expiry and upgrade test
  plan. Enabling that path invalidates the reachability assumption and
  requires reassessment before rollout. “Not currently reachable” is not
  “not vulnerable.” [Return](#3-changed-condition-retry).

## 5. Revision and exit

Tomorrow classify the findings without labels; next week rerun prioritization
after changing exposure and ownership. Exit when you can explain a prevention,
detection and remedy for each row and state what evidence closes the work.
Use the official practice assessment as a gap detector and recheck the current
guide before booking. Handoff to [Administration](../Administration/README.md)
for policy ownership and [Actions](../Actions/README.md) for trusted execution.

## 6. Cumulative case: follow the actual data and version

Use only these fictional records; package names/advisories are invented
teaching fixtures, not claims about real vulnerabilities.

| Inventory/observation | Supplied evidence |
|---|---|
| Runtime dependency | `toy-parser` 1.4; advisory affects 1.0–1.4 inclusive; fixed at 1.5 |
| Upgrade trial | Version 1.5 rejects legacy tokenizer format `T1`; production still requires `T1` |
| Call path | `/predict` uses `safe_decode`; `/import` calls vulnerable `parse_legacy` |
| Exposure today | `/import` feature disabled and ingress route absent; `/predict` enabled |
| Change proposal | Turn on `/import` tomorrow for partner uploads |
| Secret record | History contains `OBVIOUS_FAKE_NOT_A_KEY`; real incident response would verify/revoke any actual credential, not use this marker |

A **source** is where untrusted data enters; a **sink** is an operation where
interpreting that data can cause harm. This inert pseudocode shows a source
and SQL sink without supplying an attack payload:

```text
term = request.query["name"]                     # source
db.execute("SELECT id FROM models WHERE name='" + term + "'")  # unsafe sink

db.execute("SELECT id FROM models WHERE name = ?", [term])     # proposed fix
```

The fix uses the database driver's parameter binding contract so `term`
is a value rather than query syntax; the exact placeholder is driver-specific.
Escaping “a few dangerous characters” is not equivalent to binding.
It also does not authorize the caller to read every returned row.

**AS-M1 — attempt:** choose a dependency containment plan that preserves
`T1` compatibility, decide whether tomorrow's enablement is safe, and design
two regression checks for the query fix. Which records belong in the alert
closure versus a time-bounded risk acceptance?
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Version 1.4 is affected even when the path is currently unreachable.
Document tested disabled-route/feature controls, accountable owner, expiry,
monitoring and a format-migration/upgrade plan; this is temporary acceptance,
not proof the dependency is fixed. Block `/import` enablement until its
changed exposure is assessed and adequately controlled/remediated. Re-run
normal-name and quote-containing-name cases as data, asserting bound
parameters and intended result scope, then test caller authorization
separately. A source scan finding resolved by parameterization needs code,
regression and rollout evidence; dependency acceptance stays open under its
own decision. Do not dismiss an entire query category or downgrade all
alerts because one route is disabled. [Return to AS-M1](#6-cumulative-case-follow-the-actual-data-and-version).
