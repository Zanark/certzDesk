# DevOps from zero — AZ-400 skills roadmap

**Checked against official sources on 2026-12-12.** [Credential/deadline decision](README.md) · [Sources](SOURCES.md) · [Shared start](../00_START_HERE.md) · [Shared revision](../REVISION_SYSTEM.md)

**Retirement warning:** exam AZ-400, DevOps Engineer Expert and renewal assessments retire **February 1, 2027**. The beginner route below is a skills-acquisition sequence, **not a promise to reach expert readiness before that deadline**. If the deadline passes, keep learning and re-plan the credential separately.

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
    R01["Choose your destination, then follow the sequence"]
    R02["Stage 0 Words before tools"]
    R03["Stage 1 Know what the pipeline will build"]
    R04["Stage 2 Plan work, trace value and communicate"]
    R05["Stage 3 Source control as a recovery and collaboration system"]
    R06["Stage 4 Version packages and design meaningful tests"]
    R07["Stage 5 Build CI pipelines in two platforms"]
    R08["Stage 6 Deliver safely and recover deliberately"]
    R09["Stage 7 Infrastructure as code and configuration"]
    R10["Stage 8 Secure the delivery system"]
    R11["Stage 9 Instrument, investigate and maintain pipelines"]
    R12["Stage 10 Capstone — deliver a change and handle its failure"]
    R13["Stage 11 Credential decision and verified successor boundary"]
    R14["Optional practical modes and safety boundaries"]
    R15["Official AZ-400 objective crosswalk"]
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
    R09 --> R10
    R10 --> R11
    R11 --> R12
    R12 --> R13
    R13 --> R14
    R14 --> R15
    R15 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#choose-your-destination-then-follow-the-sequence"
    click R02 "#stage-0-words-before-tools"
    click R03 "#stage-1-know-what-the-pipeline-will-build"
    click R04 "#stage-2-plan-work-trace-value-and-communicate"
    click R05 "#stage-3-source-control-as-a-recovery-and-collaboration-system"
    click R06 "#stage-4-version-packages-and-design-meaningful-tests"
    click R07 "#stage-5-build-ci-pipelines-in-two-platforms"
    click R08 "#stage-6-deliver-safely-and-recover-deliberately"
    click R09 "#stage-7-infrastructure-as-code-and-configuration"
    click R10 "#stage-8-secure-the-delivery-system"
    click R11 "#stage-9-instrument-investigate-and-maintain-pipelines"
    click R12 "#stage-10-capstone--deliver-a-change-and-handle-its-failure"
    click R13 "#stage-11-credential-decision-and-verified-successor-boundary"
    click R14 "#optional-practical-modes-and-safety-boundaries"
    click R15 "#official-az-400-objective-crosswalk"
```

**Text route and direct section links:**

1. [Choose your destination, then follow the sequence](#choose-your-destination-then-follow-the-sequence)
2. [Stage 0 Words before tools](#stage-0-words-before-tools)
3. [Stage 1 Know what the pipeline will build](#stage-1-know-what-the-pipeline-will-build)
4. [Stage 2 Plan work, trace value and communicate](#stage-2-plan-work-trace-value-and-communicate)
5. [Stage 3 Source control as a recovery and collaboration system](#stage-3-source-control-as-a-recovery-and-collaboration-system)
6. [Stage 4 Version packages and design meaningful tests](#stage-4-version-packages-and-design-meaningful-tests)
7. [Stage 5 Build CI pipelines in two platforms](#stage-5-build-ci-pipelines-in-two-platforms)
8. [Stage 6 Deliver safely and recover deliberately](#stage-6-deliver-safely-and-recover-deliberately)
9. [Stage 7 Infrastructure as code and configuration](#stage-7-infrastructure-as-code-and-configuration)
10. [Stage 8 Secure the delivery system](#stage-8-secure-the-delivery-system)
11. [Stage 9 Instrument, investigate and maintain pipelines](#stage-9-instrument-investigate-and-maintain-pipelines)
12. [Stage 10 Capstone — deliver a change and handle its failure](#stage-10-capstone--deliver-a-change-and-handle-its-failure)
13. [Stage 11 Credential decision and verified successor boundary](#stage-11-credential-decision-and-verified-successor-boundary)
14. [Optional practical modes and safety boundaries](#optional-practical-modes-and-safety-boundaries)
15. [Official AZ-400 objective crosswalk](#official-az-400-objective-crosswalk)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Choose your destination, then follow the sequence

1. **Skills-first, recommended for a new learner:** stages 0–10. No booking required.
2. **Existing experienced practitioner considering AZ-400:** still do the recall gates; verify the [formal credential requirements](README.md#exam-is-not-credential), current objectives, transcript and available dates before planning an attempt.
3. **Future-facing credential:** learn stages 0–10, then use stage 11 to evaluate AZ-401 separately. Do not assume its exam or prerequisites are identical.

Sequence:

`vocabulary → simple app and tests → flow of work → Git strategy → packages/tests → CI pipelines → safe releases → infrastructure → security → observation/optimization → capstone → credential decision`

### A study slice that survives forgetting

Use a suggested 30–60-minute session: **5 minutes closed-note recall → one concept → one worked example → one changed-condition retry → explain the result → record evidence**. There is no prescribed number of sessions per stage.

Retrieve each concept immediately, next day, roughly 3 days, 1 week, 2 weeks and 1 month later. Mix questions from old stages rather than reviewing only the newest service. After another roadmap or a long gap, redo stage 0's eight-arrow diagram and stage 1's test by hand. If they fail, repair those stages before advanced YAML.

Maintain evidence labels: **explain / simulate / implement / troubleshoot / delayed recall**. Simulating a permission check is not actually configuring one. Reading a pipeline is not running it. Keep those distinctions visible beside the objective matrix.

## Stage 0 Words before tools

**First action:** draw a reading-list application change moving from a request to a user. Write “reject empty titles” as the request.

- A **program** is instructions processing input into output. **Source code** is the editable text; **build** prepares runnable output; an **artifact** is retained output such as a package/image/report.
- A **cloud** provides computing services over a network. **Compute** runs code, **storage** keeps data, **networking** connects components, **identity** controls who can act.
- A **client** asks; a **server** responds. **HTTP** is their request/response protocol: method/address/headers/body in, status/headers/body out. `POST /books` creates; `GET /books/1` retrieves.
- **Git** records file history. A **repository** stores that history; a **commit** is a snapshot; a **branch** points at a line of work; a **pull request (PR)** proposes merging changes after review.
- **DevOps** joins people, process and tools to deliver value continuously. It is not simply a pipeline product.
- **CI** continuously integrates and checks changes. **Continuous delivery** keeps changes releasable; **continuous deployment** automatically puts passing changes into production.
- **Deployment** installs a change; **release** exposes it to users. A **feature flag** can keep installed behavior off.
- A **pipeline** automates ordered work; a **job** groups steps; an **agent/runner** is the machine/process executing jobs; an **environment** names a deployment target and its controls.

Azure vocabulary: **resource** = managed service instance; **resource group** = management grouping; **subscription** = access/billing boundary; **tenant** = identity directory. A **secret** is confidential authentication/configuration material; never put one in an exercise example.

**Read:** S09 cloud-computing/service-type modules, then S10's version-control introduction. No portal steps.

**Worked example:** manually copy the app to a server after one developer tests it. It may work, but nobody can reliably say which source produced it or repeat the steps. A reviewed pipeline records source → tests → artifact → target, making the process more repeatable. Automation can still repeat mistakes quickly.

**Changed condition:** a pipeline is green but users cannot save books. Ask what tests and monitoring actually checked, not “why isn't green a guarantee?”

**Question:** is Azure DevOps the same thing as GitHub or Git? **Solution:** no. Git is version-control software; GitHub and Azure DevOps provide hosted collaboration/delivery services with overlapping but different features.

**Gate:** explain the eight opening bullets and draw request → code → review → tests → artifact → deploy → release → feedback from memory. Repeat tomorrow.

## Stage 1 Know what the pipeline will build

**Recall:** source versus artifact; HTTP request versus response.

Learn a small application before automating it. A **function** groups logic, a **variable** names a value, a **Boolean** is true/false, an **exception** represents a failure path. **JSON** encodes structured data. A **dependency** is external code your app uses; a **manifest** declares what you depend on.

Paper-trace this original Python; execute only if the interpreter is already available:

```python
def valid_title(value):
    return isinstance(value, str) and bool(value.strip())

assert valid_title("Cloud Notes")
assert not valid_title("")
assert not valid_title("   ")
assert not valid_title(9)
```

`isinstance` checks the type; `and` stops before `.strip()` when input is not a string; `bool` tests whether trimmed text remains. An assertion fails if its condition is false.

**Worked contract:** valid `POST /books` returns a created item; blank/numeric input returns a documented client error. A unit test checks `valid_title`; an integration test checks the API/storage boundary; a load test checks behavior under demand. A **test fixture** supplies controlled inputs/state; an **assertion** checks the expected outcome.

Trace a hypothetical command `run tests`: tool starts → tests execute → report created → exit status is success/failure. The pipeline must actually fail when a test fails; printing “tests passed” proves nothing.

**Read:** S12's CI concepts/strategy modules after the example; consult S16's Python or .NET sample description to see source/build/test/artifact separation. You do not need to fork, create accounts or run hosted builds yet.

**Changed condition:** tests pass on your machine but fail elsewhere. Compare runtime version, declared/locked dependencies, OS paths, environment settings, time zones, network assumptions and test isolation. Do not turn the failing test off merely to get a green badge.

**Question:** is 100% line coverage proof of correct behavior? **Solution:** no. It shows executed lines, not adequate assertions, inputs, concurrency/security coverage or business correctness.

**Gate:** explain all four assertions, add a missing-value case, describe unit/integration/load tests, and show how a failing result prevents an artifact's promotion. If you cannot, stay here.

## Stage 2 Plan work, trace value and communicate

**Recall:** a pipeline checks a change; it does not decide which user problem matters.

**Work items/issues** describe work; **acceptance criteria** describe observable success; **backlog** is ordered work; **work in progress (WIP)** is started but unfinished work. A **feedback cycle** connects observations to the next decision. **Traceability** links requirement → change → build/tests → release → outcome.

**Read:** S21 work items/queries/dashboards; S35 Boards/GitHub integration; S11 Markdown/history; S15 Basic 01, 02, 04, 05 complete lab instructions.

**Worked board:** columns Ready → Doing → Review → Done, with “reject empty titles” as one item. Link its acceptance tests to a PR, artifact ID, release note and observed outcome. GitHub Flow uses short-lived branches/PRs; GitHub Projects and Azure Boards track work, not the same object as a Git branch.

**Metrics paper exercise:** item entered Doing Monday 09:00 and Done Wednesday 09:00: **cycle time = 48 hours** under that definition. If requested Friday 09:00, lead time request-to-done is 120 hours. State the start/end definition and calendar/business-time convention; different tools/teams define boundaries differently. An incident restored at 11:10 after impact began 10:40 has 30 minutes restoration time under that definition.

Design seven views, each with a question, denominator, time window and action:

| Area | Useful question/example |
|---|---|
| Planning | How much started work is aging beyond our expectation? |
| Development | How long do reviews wait, and why? |
| Testing | Which tests fail intermittently or leave risk uncovered? |
| Security | How many high-risk findings remain overdue, by severity/owner? |
| Delivery | How often do changes fail or need recovery? |
| Operations | How fast is service restored, and which incidents recur? |
| Flow dashboard | Where does work queue, across the whole system? |

Configure saved queries rather than manually altering counts. On paper use six fake work items; filter state/owner/date and reproduce each count.

**Communication slices:** write a Markdown README and Mermaid process sketch; release notes explain user-visible changes/risks; API documentation specifies contract/errors. Git history can generate draft change notes only if commit/PR metadata is meaningful. A **webhook** sends an event to an endpoint; verify authenticity, restrict scope and handle duplicate delivery. Draw notification routes to Teams and Boards/GitHub integrations without posting to a real organization.

**Changed condition:** velocity rises because one item is split into ten. The metric changed without more user value; inspect definitions/flow instead of treating a dashboard as performance truth.

**Question:** should every failed unit test page the on-call engineer? **Solution:** usually no. Route developer feedback to the author; page on actionable service impact with a clear owner/runbook.

**Gate:** produce the board, four trace links, seven metric definitions, release/API notes and a webhook/notification flow with duplicate/authentication handling. Recalculate the times after a week.

## Stage 3 Source control as a recovery and collaboration system

**Recall:** Git records history; the hosted platform enforces repository policy.

**Read in order:** S10 basics → S11 PRs/conflicts/history/security → [Manage and configure repositories](https://learn.microsoft.com/en-us/training/modules/manage-git-repositories/) (S36), whose individual units cover Scalar/sharing, recovery/purge, automated documentation, permissions and tags. Use S22/S39 for feature details. S15 Basic 02/06 are optional full lab guides.

**Branch strategies:** trunk-based favors frequent small integrations; feature branches isolate short-lived work; release branches maintain a shipped version. Choose based on integration frequency, supported versions and release controls; no strategy automatically prevents conflicts.

**Worked history:** main `A → B`; feature `A → C`. Both change the same title-validation line. Merge requires understanding the intended behavior, not blindly choosing “ours.” A PR needs required reviews/checks, restricted direct pushes, controlled bypass and an updated test result against the intended integration target.

Keep the distinction: branch protection/policies specify review/validation/merge requirements; repository permissions control who can read/write/administer. A **tag** labels a point in history; a protected release tag should not silently move to different source.

**Repository scaling slices:**

- Large binary assets inflate history. Compare Git LFS and the guide's legacy git-fat option; external object storage introduces separate access/backup/retrieval needs. Do not install either just for this roadmap.
- Scalar optimizes large-repository workflows; it is not a replacement for deciding repository boundaries.
- Cross-repository sharing can use versioned packages, reusable templates, submodules/subtrees or controlled shared code. State update/version/recovery trade-offs.
- Recovery: use `log`, `show` and `reflog` conceptually to locate data; `restore` recovers working files; `revert` adds an inverse commit. `reset --hard` and force-push can discard work/rewrite shared history: paper-only here, never run in this repository.
- Removing a file in a later commit does **not** erase it from history. If a secret leaks, revoke/rotate first and follow an authorized history-removal process across clones/caches.

**Changed condition:** an urgent fix must reach both main and an older supported release. Trace the selected fix, test compatibility, record its application to each branch, avoid carrying unrelated unfinished changes, and merge/cherry-pick according to the agreed strategy.

**Question:** a PR author can edit YAML to skip all tests. Is “required pipeline name” alone a sufficient trust boundary? **Solution:** not necessarily. Protect pipeline/template definitions, permissions and resource checks; validate what the required check actually executes.

**Practice/gate:** draw/resolve the conflict on paper, design a permission matrix, label a release tag, recover a deleted fake file in a history diagram and explain secret revocation versus history cleanup. Actual local Git practice belongs in a separately authorized disposable repository, not this checkout.

## Stage 4 Version packages and design meaningful tests

**Recall:** source is not the same as a built artifact; line coverage is not correctness.

**Read:** [Dependency-management path](https://learn.microsoft.com/en-us/training/paths/az-400-design-implement-dependency-management-strategy/) (S37): dependencies → package management → secure artifacts → version strategy → GitHub Packages. Use S23 for feeds/views/upstreams; S12 testing/container strategy; S24 test-result/coverage tasks; S15 Intermediate 08–09.

A **package feed** stores dependencies; an **upstream** lets a feed use another source; a **view** exposes selected packages for a maturity/use case. A pipeline artifact stores a run's output; a package has its own versioning/distribution semantics. Prefer repeatable restoration with declared/locked versions and provenance.

**Worked versioning:** for a library using `major.minor.patch`, a backward-compatible bug fix might be `1.2.3 → 1.2.4`; incompatible public contract changes require the chosen policy's major change. **SemVer** expresses compatibility promises; **CalVer** reflects a calendar convention, not inherent compatibility. Choose and document one; don't infer compatibility from dates.

Build artifact `books-<source-id>-<run-id>` once and promote those same bytes. Record source, tool/dependency versions, test results and checksums; rebuilding separately for production can change the input even when source looks unchanged.

**Testing plan:** fast unit tests locally/PR; integration tests on controlled dependencies; smoke tests after deployment; load tests within explicit traffic/cost limits. Publish machine-readable results and coverage, preserve failure evidence and assign ownership. A **gate** decides whether evidence meets policy; a green scan with no files scanned should fail evidence validation, not pass by absence.

**Changed condition:** the upstream package publishes a compromised new version. Pinning, integrity/provenance checks, trusted sources, scanning and review reduce risk; a lockfile is not proof the pinned version is safe. Quarantine the package and evaluate impact before promotion.

**Question:** should a flaky test be retried until it passes? **Solution:** not as a substitute for diagnosis. Record flakiness, bound retry, preserve the original failure, assign repair and keep an explicit quarantine policy if necessary.

**Practice/gate:** paper feed/view diagram, compatible/breaking version examples, a test matrix with negative cases, artifact provenance record, coverage limitation and release-gate decision. Optional lab must show the expected package version/result report; clean up feeds/artifacts if created for practice and verify storage/quota.

## Stage 5 Build CI pipelines in two platforms

**Recall:** pipeline definition → runner/agent → job → step → result/artifact.

**Read:** S12 modules in listed order, S16 full first-pipeline guide, S24 YAML/triggers/templates and S31 Actions concepts. S15 Intermediate 04–07 and Advanced 03 provide complete implementation labs.

**YAML** is structured text using indentation to express mappings/lists. It is a configuration format, not a shell. Azure Pipelines and GitHub Actions have different schemas; do not paste one into the other.

**Original paper skeleton, Azure Pipelines style:**

```yaml
trigger:
  branches:
    include:
    - main
pool:
  vmImage: ubuntu-latest
jobs:
- job: Validate
  steps:
  - script: python -c "assert 2 + 2 == 4"
    displayName: Demonstrate failure-aware step
```

This tiny arithmetic step illustrates syntax only, **not meaningful application validation**. In a real authorized learning repository, replace it with stage 1's test command using an explicitly selected supported runtime, declared dependencies, reports and a deliberately failing test. `ubuntu-latest` is an example label whose image/tool inventory changes; inspect current agent images before relying on a tool.

**Worked dependency graph:** Build → UnitTests and StaticChecks in parallel → Package after both succeed → Integration → approved Deploy. Graph edges express required order; independent jobs can run concurrently if capacity exists. Translate the graph into GitHub Actions concepts: events, workflow, jobs, `needs`, steps, runner and artifacts. Add a reusable template/workflow with explicit inputs rather than copying mutable snippets.

**Trigger slices:** main push, PR validation, tag release, scheduled dependency check and manual run. Provider-specific PR behavior matters: Azure Repos PR validation uses branch policy, whereas GitHub-supported YAML trigger behavior differs. Avoid duplicate runs, untrusted-fork secret exposure and accidental production triggers.

**Agent design:** compare hosted ephemeral convenience with self-hosted control/maintenance/network reach. Inventory OS/tools/licenses, capacity/concurrency, patching, identity, network routes, disk cleanup and cost. Hybrid/private-network jobs or VM-template builds need network and trust design; do not run untrusted PR code on a privileged self-hosted runner.

Variables carry configuration; variable groups share configuration under controlled access; secrets require distinct protection. Azure Pipelines classic task groups and YAML templates are not the same representation. Integrating a GitHub repository with Azure Pipelines needs scoped installation/access and event delivery, not only a URL.

**Approvals nuance:** YAML references the deployment environment; **Azure Pipelines resource owners configure approval/check policy outside YAML** (S17). A pipeline author should not be able to remove independent production approval simply by changing the file.

**Changed condition:** a job waits forever or cannot fetch the repo. Check available parallel capacity, agent pool status/demands, connectivity and scoped repository/service-connection authorization before rewriting the app. A new organization may not have hosted parallel capacity automatically.

**Question:** should a failing dependency be ignored so later stages still deploy? **Solution:** not by default. Specify conditions deliberately, publish failure reports safely, and prevent promotion when required validation is absent or failed.

**Gate:** annotate every skeleton line, translate the job graph across both systems, design trigger/permission tests and diagnose missing agent capacity. Paper-only is valid; hosted runs require separate account/usage authorization.

## Stage 6 Deliver safely and recover deliberately

**Recall:** deployment installs bits; release exposes behavior. An immutable artifact links them to tested source.

**Read:** S13 in order, S17, S27 feature management, S24 deployment strategies/database tasks; S15 Advanced 04/06 and Intermediate 07.

- **Blue-green:** maintain old/new environments and switch traffic.
- **Canary/progressive exposure:** route a limited share first, measure, then expand.
- **Rings:** release to defined cohorts in order.
- **Rolling deployment:** replace subsets of instances while others remain.
- **Feature flag:** control behavior separately from deployment.
- **A/B test:** compare variants for an outcome; not automatically a safety rollout.

**Worked release:** deploy books v2 to staging, smoke-test, approve, route a small synthetic cohort, observe error/latency thresholds for a defined window, expand or return traffic. A load balancer directs traffic; a deployment slot can stage/swap versions if the chosen plan supports it. A rolling update needs readiness/capacity controls to avoid taking all instances down.

Order dependencies: add compatible database schema → deploy tolerant app → migrate data → expose new feature → only later remove old schema. Deploy containers, binaries and scripts with versioned inputs and checked exit statuses. Database migrations must be reviewed/tested, have backups/recovery plans and avoid exposing credentials in scripts/logs.

**Hotfix plan:** classify urgency, pick the production-compatible baseline, make the smallest fix, run required tests, use an authorized expedited approval path, observe and reconcile source branches afterward. “Urgent” is not permission to silently disable security. Resiliency includes timeouts, retries that are safe to repeat, partial-failure recovery and tested rollback/roll-forward.

**Changed condition:** rollback code v2 after a destructive schema change. It may fail: the data/schema v1 needs no longer exists. Use backward-compatible expand/contract migrations and a tested recovery choice rather than promising every deployment is reversible.

**Question:** a feature flag is off, so does the deployed code have zero risk? **Solution:** no. Startup, shared dependencies, migrations, background jobs and disabled-path bugs can still affect service.

**Practice/gate:** create a release run sheet containing artifact identity, dependency order, approver, acceptance window, stop thresholds, recovery action, database compatibility and feature-flag cleanup owner. Paper-simulate one partial failure. Optional lab expected result: staged version, controlled exposure and observed recovery; remove plans/containers/databases/monitoring and flag/configuration artifacts when finished.

## Stage 7 Infrastructure as code and configuration

**Recall:** an app artifact is not the infrastructure that hosts it.

**IaC** represents infrastructure in versioned definitions; **configuration management** maintains machine/application settings. **Declarative** means describe desired state; **idempotence** means repeating the intended operation does not repeatedly add unwanted changes. A **Bicep** file is a higher-level declarative Azure resource language compiled into ARM templates.

**Read:** S25 parameters/resources/modules/validation/what-if; S26 desired-state configuration; S19 on-demand environments; S15 Advanced 02/07. Also inspect the current lifecycle notices for each legacy technology before implementation.

**Worked paper specification:** development environment contains a web app, storage and monitoring; parameterize region/names/size, keep secrets out of the definition, separate reusable modules and verify outputs do not reveal sensitive information. Review a proposed change before apply. Tests check names/types/policy constraints and a safe deployment in a disposable scope when authorized.

Choose tools by target scope, agent requirements, drift detection/remediation, support, language, governance and maintenance cost. Distinguish:

- ARM/Bicep for Azure resource declarations.
- Azure Machine Configuration for auditing/configuring supported machine guest settings.
- Azure Automation State Configuration as the explicitly listed legacy desired-state option. Its current overview says **retirement September 30, 2027**, with transition to Machine Configuration (S38); do not copy its older Linux/OS examples as new adoption guidance.
- Azure Deployment Environments for governed on-demand environment definitions. **The service retires February 22, 2027 (S19).** Learn the AZ-400 objective's model, but do not adopt it as an unquestioned new long-lived platform.

**Changed condition:** someone changes a setting manually after deployment. Detect **drift** (actual differs from declared), identify intent/ownership and review the plan; blindly overwriting may destroy an intentional incident mitigation. Another retry: a template deletion removes stateful storage—design protection, backups and deliberate deletion authorization.

**Question:** does what-if/plan guarantee a deployment cannot fail? **Solution:** no. It previews intended changes; permissions, capacity, network, concurrency and runtime errors still matter.

**Practice/gate:** annotate a resource graph, write parameter/output contracts, compare desired-state choices and review an intentionally dangerous change. No CLI, deployment or tool installation is required. A real self-service lab needs template/catalog/project/subscription/identity cleanup as well as workload deletion.

## Stage 8 Secure the delivery system

**Recall:** source, runner, package source, deployment identity and target are separate trust boundaries.

**Authentication** establishes identity; **authorization** grants allowed actions. A **service principal** represents an application identity in Entra; managed identities are Azure-managed workload identities. A **system-assigned** identity is tied to one resource lifecycle; a **user-assigned** identity has an independent lifecycle and may be reused deliberately. Neither automatically receives deployment permission.

**Read:** S14 in order, S18 service connections, S28 secret management, S29/S30 security integrations, S31 authentication/OIDC and S34 roles/access. S15 Advanced 05 is an optional full lab, not a reason to grant broad rights.

**Identity comparison exercise:**

| Mechanism | Understand before choosing |
|---|---|
| GitHub App | Installation/repository permissions, token lifetime and ownership |
| `GITHUB_TOKEN` | Per-workflow/job permissions and event-dependent restrictions |
| Personal access token (PAT) | User association, expiry, minimal scope, storage/revocation |
| Azure DevOps service connection | Which pipeline may use it; target identity and resource scope |
| Workload identity federation / OIDC | Trust on issuer/subject/audience plus target roles; avoids stored long-lived secret, not all trust configuration |
| Managed identity | Host association, independent/tied lifecycle and explicit roles |

**Worked least-privilege model:** PR validation reads code and uploads safe test results; packaging writes only the intended feed; production deployment gets access to one environment through an independently controlled connection. Untrusted PR code receives no production credentials. Prefer scoped per-pipeline authorization over “all pipelines.” Current S18 recommends workload identity federation; use current issuer/trust instructions instead of copying old constants.

**Organization slices:** model Azure DevOps project/team/security groups and access levels; distinguish entitlement/access level from permission. A Stakeholder or GitHub outside collaborator is not simply “admin with another name.” Design the minimum read/contribute/admin rights and test explicit denials on both platforms.

**Sensitive information:** keys, secrets and certificates have distinct uses; store/retrieve through Key Vault under least privilege, rotate/revoke and check consumers reload the intended version. Use controlled secure-file facilities when a certificate/file is truly needed; remove local copies after use. Masking does not reliably prevent leakage through transformed values, command arguments, debug logs, artifacts or malicious scripts.

**Scanning plan:** dependency/SCA, code/static analysis, secret detection, license compliance, container image scanning and CodeQL in the supported build/container context. Dependabot alerts identify dependency risks; prioritize and verify remediations instead of assuming automated updates are safe. Connect authorized GitHub/ADO security sources to Defender for Cloud for visibility; check feature/license requirements before enablement. “No findings” without known scope/coverage is not a clean bill of health.

**Changed condition:** a token leaks in a build log. Revoke/rotate, contain access, investigate usage, remove exposed copies through an approved process, fix the logging/control gap and retest. Deleting the log alone does not invalidate the token.

**Question:** does secretless authentication permit arbitrary forked PR code to deploy? **Solution:** no. Restrict trust subject, workflow/branch/environment and role scope; isolate untrusted builds from privileged jobs.

**Practice/gate:** threat-boundary diagram, identity/access comparison, denied-operation tests, fake-secret response runbook and scan-coverage matrix. Do not generate real credentials or enable paid scanners for paper learning.

## Stage 9 Instrument, investigate and maintain pipelines

**Recall:** a successful deployment is only the start of observing user impact.

A **metric** is a numeric time series; a **log** records events; a **distributed trace** relates operations across components; **instrumentation** emits those observations. **KQL** queries Azure Monitor data. CPU, memory, disk and network are infrastructure signals; user success and latency require application context too.

**Read:** S20 collection/traces/availability, S32 filtering/aggregation, S33 VM/Container/Storage/Network monitoring, S24 analytics/retention/concurrency; S15 Basic 03 and Advanced 08. Load-testing a real service is optional and may be costly/disruptive; use fake data first.

**Worked fake pipeline data:**

| Run | Duration | Outcome | Test note |
|---|---|---|---|
| 1 | 6 min | success | stable |
| 2 | 20 min | failure | dependency download timeout |
| 3 | 7 min | success | stable |
| 4 | 19 min | failure | same test alternates pass/fail |

Failure fraction = 2/4, but first distinguish infrastructure failure from a reproducible code failure and a flaky test. Don't hide failures by counting only retries' final outcomes. Compare queue wait versus execution time.

**Collection slices:** Azure Monitor/Logs can feed operational workflows; Application Insights traces app/dependency spans; VM/Container/Storage/Network insights target different components. Configure GitHub insights/charts for repository/work data and notifications for Actions/ADO pipeline events. Every alert needs a responsible owner, useful condition, runbook and recovery behavior.

**Original conceptual KQL:**

```kusto
AppRequests
| where TimeGenerated > ago(1h)
| summarize Total=count(), Failed=countif(Success == false)
    by bin(TimeGenerated, 5m)
```

Check the actual workspace schema; table names vary with ingestion path. For three success rows and one failure in a bucket, expect Total 4, Failed 1. A trace showing 50 ms application work and 2,000 ms database wait directs investigation to that dependency, not automatically to runner CPU.

**Maintenance sequence:** measure → identify critical path → change one bottleneck → compare cost/time/reliability. Cache keys must reflect dependency inputs; don't restore stale/poisoned outputs. More concurrency can increase runner cost and overload a shared test database. Set retention for evidence/compliance and package consumers; deleting all old artifacts can destroy rollback capability.

**Classic-to-YAML migration:** inventory tasks, triggers, variables/secrets, approvals, permissions, artifacts and deployment targets; translate explicitly, run a non-production comparison, validate failure behavior, cut over deliberately and disable duplicate triggers. Exporting YAML alone does not migrate all external policies.

**Changed condition:** no telemetry appears. Check actual traffic, time range, destination/schema, instrumentation/exporter, sampling, network and ingestion delay. “No rows” is not proof of health. Another retry: parallelization cuts duration but doubles spend and increases flakiness. Keep the change only if the complete trade-off is justified.

**Question:** should retention delete the previous production artifact immediately? **Solution:** not if the recovery/compliance plan still needs it. Define retention by explicit requirements and verified recovery paths.

**Gate:** compute the fake failure rate, diagnose two different failures, write/explain a KQL query, define resource/application alerts and produce a retention/concurrency/migration plan. Revisit stage 2 metrics after one week.

## Stage 10 Capstone — deliver a change and handle its failure

**Re-entry recap:** explain stage 0's diagram without notes. Re-run stage 1's logic mentally, then retrieve source/artifact/identity/observation distinctions.

Build or paper-simulate a reading-list release in **both Azure Pipelines and GitHub Actions concepts**:

1. One user story with acceptance criteria and linked source/test/release evidence.
2. Branch/PR policy, permission table, reviewed version and recovery scenario.
3. Versioned dependency/feed decision and build-once artifact provenance.
4. Unit/integration/security checks, published results and meaningful failure gates.
5. Explicit trigger graph, reusable pipeline parts, agent/capacity/network design.
6. Staging/approval/canary or ring design, feature flag, database dependency order and hotfix path.
7. IaC review/test plan, drift response and time-bounded environment cleanup.
8. Scoped secretless deployment identity, secret/file handling and scanning coverage.
9. User-impact dashboard, trace/KQL diagnosis, alert, retention and optimization rationale.

**Worked failure:** PR passes; production errors rise because a new query scans too much data. Stop exposure, examine request/dependency traces, compare version/configuration, choose an authorized rollback or roll-forward, check recovery and link the incident to a regression test. Do not secretly change success criteria to keep the release “green.”

**Changed conditions:** production artifact is missing; runner is compromised; database migration is not backward-compatible; required approver is unavailable. For each, state the stop condition, evidence to inspect, authorized recovery path and new prevention. A hotfix must not become an undocumented permanent bypass.

**Original review question:** can you demonstrate recovery by narrating the happy path confidently? **Solution:** no. Demonstrate a failed check, denied permission, unready deployment and restoration decision, with observable outcomes. A paper rehearsal establishes reasoning, not operational execution.

**Gate:** explain the whole change to a fresh reader, defend each service/tool decision and redo one failure without notes after a week. Keep uncertain or unimplemented objectives open.

## Stage 11 Credential decision and verified successor boundary

Recheck [S01–S07](SOURCES.md#credential-and-transition-evidence), not a remembered retirement date:

- If pursuing **DevOps Engineer Expert**, confirm both the AZ-400 exam and one accepted prerequisite certification can actually apply before retirement. The current listed options are Azure Administrator Associate or the already-retired Azure Developer Associate; **AI-200 is not listed**. Existing holders must verify current transcript/validity/application; no personal eligibility is inferred.
- A complete beginner can keep acquiring skills after retirement; do not compress a serious administrator/developer background into a deadline promise.
- Use the **current AI Skills Navigator assessment linked from S02** when appropriate. The legacy Learn assessment is not being updated. Analyze each wrong answer against the objective matrix and create a concrete repair task; do not equate any practice score with guaranteed readiness.
- For **Agentic DevOps Engineer Expert / AZ-401**, the announcement names AZ-401 plus GH-300 or AZ-104; the fetched credential page is still beta and less clear about prerequisites. Verify the live requirement and booking status with Microsoft. Do not infer that the announcement's anticipated December release already happened.
- Compare S06 separately: AI-assisted documentation/queries, agents/skills/loops, MCP integrations, AI-generated pipelines, GitHub Agentic Workflows, agent-based observability and SRE workflows add substantial work. **This folder does not claim full AZ-401 objective coverage or automatic credential conversion.**
- Only at an informed booking decision check local price/taxes, identification, accommodations, delivery method, appointment availability, retake policy and the retirement cutoff. No accounts or bookings are created by this roadmap.

## Optional practical modes and safety boundaries

| Mode | What you do | What it proves / does not prove |
|---|---|---|
| Paper, always available | Draw history/job graphs; trace fake tests/metrics/tokens; write decision/run sheets | Reasoning and recall; not actual platform operation |
| Existing local tools, optional | Run the tiny pure function/test logic in an already-present interpreter | Local behavior only; no dependencies, CLI/cloud login or repository commits required |
| Hosted non-deployment lab, optional | Use S15 Basic/CI labs only after account, role, repository and runner allowance review | Hosted permissions/runs within that lab; not free universal entitlement |
| Cloud lab, optional | Follow the selected **complete** S15 lab after explicit authorization and current billing/security review | Real implementation if verified; not a promise of production readiness |

For **every optional hosted/cloud lab**, write this before starting:

1. **Scope/authority:** authorized non-production project/subscription; exact identities/permissions; synthetic data; no employer production tenant by default.
2. **Cost:** inventory runner minutes/parallel jobs, licenses, artifacts, compute plans, disks, registries, databases, logs and network resources. Check live prices/quotas. Budgets **do not stop consumption**; alerts/usage records can lag (S40). Set an end-of-session reminder and inspect retained resources.
3. **Expected result:** one observable outcome, e.g. a deliberately failing test blocks promotion; an approver-controlled environment waits; an unauthorized identity is denied; the specified artifact reaches staging.
4. **Debug path:** inspect the first meaningful failure, runtime/tool version, trigger, identity/scope, available agent capacity, network and dependency. Do not create repeated resources, broaden permissions or bypass checks simply to make the lab pass.
5. **Cleanup:** disable schedules/triggers, cancel unwanted runs, remove lab agents/registrations/connections/secrets/role assignments, delete exact owned resources and external dependencies. A stopped VM can retain billable disks/IPs; deleting a web app can retain its plan; logs/artifacts/packages can consume retained capacity.
6. **Verification:** inventory the scope after cleanup, verify no unintended jobs can redeploy it, revoke temporary credentials and inspect delayed usage later. Do not delete shared resources or claim all charges vanish immediately.

S15 lab-specific expectations: Basic 04/05 → traceable work/wiki; Intermediate 05 → observed CI and a failing-test check; Intermediate 08 → published test results; Intermediate 09 → versioned package; Advanced 04 → real approval/gate behavior; Advanced 07 → reviewed template/deployment result; Advanced 05 → successful permitted secret access **without displaying the secret**. Use paper versions whenever permissions, capacity, license or cost are unknown.

## Official AZ-400 objective crosswalk

**Baseline:** S01, skills measured **July 27, 2026**, fetched 2026-12-12. Each row represents one official measured-objective bullet, paraphrased; all examples/subitems within that bullet remain included. “Read” refers to stable IDs in [SOURCES.md](SOURCES.md); use the specified topic in the linked guide/module/lab. Mark evidence per row rather than treating a link as completion.

### Processes and communications — 10–15%

| ID | Objective scope | Stage | Read |
|---|---|---|---|
| O01 | Flow-of-work structure, including GitHub Flow | 2, 3 | S11; S15 Basic01/02 |
| O02 | Feedback cycles, notifications, GitHub Issues | 2 | S11; S21 |
| O03 | Integrated work tracking: GitHub Projects, Boards, repositories | 2 | S21; S35; S15 Basic01/04 |
| O04 | Source, bug and quality traceability | 2, 10 | S21; S35 |
| O05 | Flow dashboard: cycle time, recovery time, lead time | 2, 9 | S21; S33 |
| O06 | Planning metrics/queries | 2 | S21 |
| O07 | Development metrics/queries | 2 | S21; S22 |
| O08 | Testing metrics/queries | 2, 4, 9 | S24 |
| O09 | Security metrics/queries | 2, 8 | S29; S30 |
| O10 | Delivery metrics/queries | 2, 6, 9 | S24 |
| O11 | Operations metrics/queries | 2, 9 | S20; S33 |
| O12 | Wikis/process diagrams using Markdown/Mermaid | 2 | S11; S15 Basic05 |
| O13 | Release notes/API documentation | 2, 6 | S11; S13 |
| O14 | Automate documentation from Git history | 2, 3 | S36 |
| O15 | Webhook integration | 2 | S13; S35 |
| O16 | Boards/GitHub repository integration | 2 | S35; S21 |
| O17 | Teams integration with GitHub/ADO | 2 | S13; S34 |

### Source control — 10–15%

| ID | Objective scope | Stage | Read |
|---|---|---|---|
| O18 | Trunk-based, feature and release branch strategy | 3 | S11; S22 |
| O19 | PR workflow with branch policies/protection | 3 | S11; S22 |
| O20 | Merge restrictions via policies/protection | 3 | S22 |
| O21 | Large files: LFS and git-fat | 3 | S36; S39; S01 |
| O22 | Repository scale/optimization: Scalar, cross-repository sharing | 3 | S36; S22 |
| O23 | Repository permissions | 3, 8 | S22; S34 |
| O24 | Repository tags | 3 | S11; S22 |
| O25 | Recover specific data using Git | 3 | S10; S22 |
| O26 | Remove specific data from source control | 3, 8 | S22; S11 |

### Build and release pipelines — 50–55%

| ID | Objective scope | Stage | Read |
|---|---|---|---|
| O27 | Recommend GitHub Packages/Azure Artifacts | 4 | S37; S23 |
| O28 | Feeds/views with local/upstream packages | 4 | S37; S23; S15 Intermediate09 |
| O29 | Dependency versions: SemVer and CalVer | 4 | S37; S01 |
| O30 | Version pipeline artifacts | 4, 5 | S24 |
| O31 | Quality/release gates, security/governance | 4, 6, 8 | S17; S14 |
| O32 | Local/unit/integration/load testing strategy | 1, 4 | S12; S15 Intermediate08 |
| O33 | Pipeline tests: tasks, agents, result integration | 4, 5 | S24; S12 |
| O34 | Code coverage analysis | 1, 4 | S24 |
| O35 | Choose Actions/Azure Pipelines automation | 5 | S12; S31 |
| O36 | Runner/agent infrastructure: cost, tools, licenses, connectivity, maintenance | 5 | S12; S15 Intermediate04 |
| O37 | GitHub repository/Azure Pipelines integration | 5 | S16; S35 |
| O38 | Trigger rules | 5 | S24; S31 |
| O39 | YAML pipeline development | 5 | S12; S24 |
| O40 | Job order, parallelism and multiple stages | 5 | S12; S24 |
| O41 | Hybrid pipelines, VM templates, self-hosted runners/agents | 5, 7 | S12; S15 Intermediate04 |
| O42 | Reuse: YAML templates, task groups, variables/groups | 5 | S13; S24 |
| O43 | YAML-referenced environments, checks/approvals | 5, 6 | S17; S13 |
| O44 | Blue-green/canary/ring/progressive/flags/A-B strategies | 6 | S13; S24 |
| O45 | Reliable dependency-deployment ordering | 6 | S13; S24 |
| O46 | Minimize downtime: load balancing, rolling, slots/swap | 6 | S13; S24 |
| O47 | High-priority hotfix path | 6 | S13; S22 |
| O48 | Deployment resiliency | 6, 10 | S13; S24 |
| O49 | App Configuration Feature Manager feature flags | 6 | S27; S15 Advanced06 |
| O50 | Deploy containers, binaries and scripts | 5, 6 | S24; S15 Intermediate07 |
| O51 | Deployment with database tasks | 6 | S24; S13 |
| O52 | Recommend infrastructure configuration technology | 7 | S25; S26 |
| O53 | Implement infrastructure configuration strategy | 7 | S25; S26 |
| O54 | IaC source-control, testing and deployment strategy | 7 | S25; S15 Advanced07 |
| O55 | Desired state: Automation State Configuration, ARM, Bicep, Machine Configuration | 7 | S25; S26; S38 |
| O56 | Azure Deployment Environments on-demand self-service | 7 | S19, including retirement notice |
| O57 | Pipeline health: failure rate, duration, flaky tests | 9 | S24; S12 |
| O58 | Optimize cost/time/performance/reliability | 9 | S24; S12 |
| O59 | Optimize concurrency for performance/cost | 5, 9 | S12; S24 |
| O60 | Artifact/dependency retention | 4, 9 | S23; S24 |
| O61 | Classic-to-YAML Azure Pipelines migration | 9 | S24; S15 Advanced03 |

### Security and compliance — 10–15%

| ID | Objective scope | Stage | Read |
|---|---|---|---|
| O62 | Service principals versus system/user-assigned managed identities | 8 | S18; S28 |
| O63 | GitHub Apps, GITHUB_TOKEN and PAT authentication | 8 | S31; S11 |
| O64 | ADO service connections and PAT management | 8 | S18; S34 |
| O65 | GitHub permissions/roles | 3, 8 | S11; S30 |
| O66 | ADO permissions/security groups | 8 | S34 |
| O67 | Access levels: ADO Stakeholder, GitHub outside collaborator | 8 | S34; S11 |
| O68 | Configure ADO projects/teams | 2, 8 | S34; S15 Basic04 |
| O69 | Key Vault keys/secrets/certificates | 8 | S28; S15 Advanced05 |
| O70 | Secrets and WIF/OIDC secretless auth in Actions/Pipelines | 8 | S18; S31 |
| O71 | Sensitive-file strategy, including ADO secure files | 8 | S24 |
| O72 | Prevent pipeline information leakage | 8 | S14; S31 |
| O73 | Dependency/code/secret/license scanning strategy | 8 | S14; S30 |
| O74 | Defender for Cloud DevOps Security configuration | 8 | S29 |
| O75 | GitHub Advanced Security on GitHub and ADO | 8 | S14; S30; S22 |
| O76 | Integrate GH Advanced Security with Defender for Cloud | 8 | S29; S14 |
| O77 | Container image scans and CodeQL analysis in a container | 8 | S14; S30 |
| O78 | Dependabot open-source vulnerability alerts | 8 | S14; S30 |

### Instrumentation — 5–10%

| ID | Objective scope | Stage | Read |
|---|---|---|---|
| O79 | Azure Monitor/Logs integration with DevOps tools | 9 | S33; S13 |
| O80 | Collection: Application/VM/Container/Storage/Network insights | 9 | S20; S33 |
| O81 | GitHub monitoring: insights/charts | 2, 9 | S11; S31 |
| O82 | Actions/Pipelines event alerts | 2, 9 | S13; S24; S31 |
| O83 | CPU/memory/disk/network performance indicators | 9 | S33 |
| O84 | Telemetry usage/application-performance analysis | 9 | S20 |
| O85 | Application Insights distributed tracing | 9 | S20 |
| O86 | Basic KQL interrogation | 9 | S32; S20 |

**Completeness:** 17 + 9 + 35 + 17 + 8 = **86 measured-objective bullets** mapped. Weights describe the exam, not a beginner's time allocation. The stage evidence gates and capstone are the learning route; this matrix is the audit trail, not a replacement for teaching or actual implementation.
