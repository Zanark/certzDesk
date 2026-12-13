# RHCE in Ansible: repeat the intent, not the keystrokes

[Overview](README.md) | [Sources](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-inventory-formats-and-a-health-stop)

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
    R02["1. Current EX294 blueprint map"]
    R03["2. Worked example: configure three model servers"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend practice"]
    R06["Feedback"]
    R07["5. Revision, readiness and handoff"]
    R08["6. Cumulative case: inventory, formats and a health stop"]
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
    click R02 "#1-current-ex294-blueprint-map"
    click R03 "#2-worked-example-configure-three-model-servers"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-practice"
    click R06 "#feedback"
    click R07 "#5-revision-readiness-and-handoff"
    click R08 "#6-cumulative-case-inventory-formats-and-a-health-stop"
```

**Text route and direct section links:**

1. [0. First action and refresher](#0-first-action-and-refresher)
2. [1. Current EX294 blueprint map](#1-current-ex294-blueprint-map)
3. [2. Worked example: configure three model servers](#2-worked-example-configure-three-model-servers)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend practice](#4-no-spend-practice)
6. [Feedback](#feedback)
7. [5. Revision, readiness and handoff](#5-revision-readiness-and-handoff)
8. [6. Cumulative case: inventory, formats and a health stop](#6-cumulative-case-inventory-formats-and-a-health-stop)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and refresher

Write desired state: “service account exists, model directory is read-only,
service is enabled and running.” Contrast with “run these commands once.”
An **idempotent** operation converges to the same target state when repeated.
That does not mean every task is automatically safe: a shell task can append
the same line on every run.

A control node coordinates work; managed nodes receive operations.
An **execution environment** packages the automation runtime and content.
A **handler** performs a notified follow-up, such as a restart after a real
configuration change. **Vault** encrypts sensitive content at rest; it does
not make careless runtime logging safe.

Returning readers: explain inventory versus variables versus facts, and
why command success is weaker than a verified postcondition.

## 1. Current EX294 blueprint map

The public page uses the latest available product objectives rather than
pinning one version in its readable overview. Confirm the purchased version
before practical rehearsal.

| Official objective group | Teaching, included subskills and evidence | Primary resource |
|---|---|---|
| RHCSA tasks and script understanding | Rebuild essential tools, running systems, storage/filesystems, deployment, users/security and simple script analysis; turn each into an explicit postcondition. | [RHCSA route](../RHCSA/ROADMAP.md), [RHEL docs](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10) |
| Core Ansible | Explain inventory, modules, variables/facts, loops/conditions, plays/playbooks, failure handling, config and roles; use provided module docs to choose an operation. | [Ansible documentation](https://docs.ansible.com/) |
| Control configuration | Design ansible.cfg, ansible-navigator.yml, static inventory and host groups. Explain scope/precedence rather than duplicating conflicting values blindly. | [AAP documentation](https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform) |
| Managed nodes | Draw SSH keys, least-necessary privilege escalation and deployed files. Separate transport authentication from permission to perform a task. | Same AAP documentation |
| Running playbooks | Compare ansible-playbook/navigator, module discovery in collections, inventory/environment configuration and reproducible execution. | Same |
| Git and VS Code | Plan clone/add and editor authoring/push, navigator configuration and development containers. These are exam skills to rehearse later, not instructions to push this repository. | [GitHub Foundations](../../GitHub/Foundations/ROADMAP.md), AAP docs |
| Plays/playbooks | Select modules, register command results, use conditions and explicit error handling, then verify specified state rather than a list of green task statuses. | Ansible module/playbook docs |
| Roles/collections | Design reusable roles, role installation and content collections; identify version/dependency boundaries and use related supplied content. | Ansible docs |
| Automate system tasks | Model packages/repos, services/firewalls, filesystems/storage, file content/archives/scheduling/security/users/groups. Add destructive-operation guards and post-reboot checks. | RHEL and AAP docs |
| Manage content | Render templates from variables and keep secrets in appropriately protected Vault data; test output without exposing plaintext. | Ansible docs |

## 2. Worked example: configure three model servers

Assume three authorized disposable nodes need a configuration value
`timeout_seconds: 12`. One already has 12; two have 10.

```text
inventory -> gather required facts -> render desired configuration
          -> notify restart only if changed -> verify service and reboot persistence
```

A template-driven file operation should change two nodes and leave the
matching one alone. A restart handler avoids needless interruption on the
matching node. A second run with unchanged inputs should not rewrite
configuration unnecessarily. That is evidence of convergence for this
task, not proof all external effects are idempotent.

A tempting command appends `timeout_seconds: 12` to every file. Repeating
it creates duplicate keys and leaves parser-specific behavior. A successful
command exit can therefore produce an invalid service configuration.

**AN-Q1:** Why is a no-change second run insufficient by itself?
[Answer](#feedback).

## 3. Changed-condition retry

One node has a configuration format incompatible with the new template.
The deployment must maintain two healthy servers. Design validation,
batching and failure behavior before deciding to “ignore errors.”
What changes if the first batch fails its health check? [Answer](#feedback).

## 4. No-spend practice

Create a paper inventory of three nodes with fake facts and current files.
Write inert YAML or pseudocode outside any auto-running workflow. Predict
`changed`, `ok` and failure results for each operation. Repeat with the
same inputs, then with one version mismatch.

Use no real SSH keys, Vault secrets or service hosts. An existing authorized
isolated lab is optional; do not install Ansible, provision machines, buy
subscriptions or create accounts as part of this route.

## Feedback

- **AN-Q1:** The target could be consistently wrong or the task could have
  skipped silently. Independently inspect the intended file, service
  behavior and persistence after reboot. Convergence and correctness are
  different claims. [Return](#2-worked-example-configure-three-model-servers).
- **Retry:** Validate format before replacing live content, deploy in a
  bounded batch, verify health and stop subsequent batches on failure.
  Keep an understood rollback path. Ignoring errors can spread invalid
  state; retry only after resolving the version assumption.
  [Return](#3-changed-condition-retry).

## 5. Revision, readiness and handoff

Tomorrow trace handlers and second-run behavior without notes. Next week
replay with an unreachable host and a missing variable. Retain one
postcondition, failure and verification plan per objective row.
Before booking, demonstrate timed hands-on work and that playbooks apply
to fresh nodes, not only previously configured ones. The exam evaluates
outcomes and persistence; paper prediction is not practical qualification.

Bring the same reconciliation model to
[OpenShift administration](../OpenShiftAdministration/README.md), where a
controller continuously reconciles resource declarations.

## 6. Cumulative case: inventory, formats and a health stop

All hostnames, data and templates below are inert teaching fixtures. An
**inventory** lists managed hosts/groups. A **variable** supplies desired
input; a **fact** describes an observed host. Neither overrides the need
to validate the real application format.

```ini
[model]
node1 config_format=json
node2 config_format=yaml
node3 config_format=yaml
```

```text
group variable: timeout_seconds = 12
gathered OS facts: all hosts distribution=RedHat
observed application facts: node1 API=v1; node2,node3 API=v2
v1 validator accepts exactly JSON key timeoutSeconds
v2 validator accepts exactly YAML key timeout_seconds
```

Identical OS facts do not imply identical application schemas. These are
the two valid rendered candidates from the same desired variable:

```text
node1: {"timeoutSeconds": 12}
node2: timeout_seconds: 12
node3: timeout_seconds: 12
```

A template choice can express `if config_format == "json"` to render the
first form, `elif ... == "yaml"` for the second, and fail preflight for an
unknown format; do not silently guess. Use the application's validation
interface against a candidate before replacing active content.

Here is the actual miniature Jinja2 template as inert text:

```jinja
{% if config_format == "json" %}
{"timeoutSeconds": {{ timeout_seconds }}}
{% elif config_format == "yaml" %}
timeout_seconds: {{ timeout_seconds }}
{% endif %}
```

Its required precondition is `config_format in ["json", "yaml"]` and
`timeout_seconds` is a validated positive integer. An explicit preflight
assertion must fail otherwise; the empty output an unmatched branch would
produce is not a valid fallback. Standard OS fact collection does not
magically discover the application's API version: the supplied API facts
must come from a separately defined read-only application probe.

| Supplied rollout observation | Healthy count | Required decision |
|---|---:|---|
| Before change: all healthy, timeout 10 except node3 already 12 | 3 | Preflight every intended format; update at most one node at a time |
| Faulty universal YAML candidate on node1 | 3 | v1 validator rejects before replacement; stop, retain old file |
| After format repair: node1 replaced/restarted, health fails | 2 | Stop subsequent batches; investigate/restore known-good node1 |
| Tempting next step: restart node2 while node1 unhealthy | Would be 1 | Prohibited by minimum-two-healthy contract |
| Node1 rollback healthy; node3 file already matches | 3 | Reassess; node3 should not restart merely because a loop visited it |

**AN-M1 — attempt:** identify variables versus facts, render both candidates,
name when a handler should run, and describe second-run evidence. Retry:
node1's validation passes but health fails as above; does `ignore_errors`
meet the availability contract? [Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

`timeout_seconds` is desired group input; OS/API observations are facts;
inventory host variables select a deliberately verified format. A handler
is notified by a real relevant configuration change, not by an unchanged
file. Validate before replacement and test health afterwards: syntax-valid
can still be operationally wrong. Enforce a one-host batch **and** an
explicit fatal-health gate for the play, such as a correctly scoped
`any_errors_fatal`/failure policy; `serial: 1` alone need not stop later
batches. Ignoring errors violates the gate. A no-change second run plus
independent file/health/reboot checks supports this task's convergence and
correctness, not universal safety. [Return to AN-M1](#6-cumulative-case-inventory-formats-and-a-health-stop).
