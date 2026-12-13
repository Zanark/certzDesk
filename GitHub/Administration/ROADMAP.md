# Administration: who can do what, and where?

[Overview](README.md) | [Evidence](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-reconcile-grants-not-just-login)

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
    R01["0. First action and reset"]
    R02["1. July 2026 objective map"]
    R03["2. Worked example: offboarding a contractor"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend practice"]
    R06["Feedback"]
    R07["5. Retention and handoff"]
    R08["6. Cumulative case: reconcile grants, not just login"]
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
    click R01 "#0-first-action-and-reset"
    click R02 "#1-july-2026-objective-map"
    click R03 "#2-worked-example-offboarding-a-contractor"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-practice"
    click R06 "#feedback"
    click R07 "#5-retention-and-handoff"
    click R08 "#6-cumulative-case-reconcile-grants-not-just-login"
```

**Text route and direct section links:**

1. [0. First action and reset](#0-first-action-and-reset)
2. [1. July 2026 objective map](#1-july-2026-objective-map)
3. [2. Worked example: offboarding a contractor](#2-worked-example-offboarding-a-contractor)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend practice](#4-no-spend-practice)
6. [Feedback](#feedback)
7. [5. Retention and handoff](#5-retention-and-handoff)
8. [6. Cumulative case: reconcile grants, not just login](#6-cumulative-case-reconcile-grants-not-just-login)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and reset

Draw three boxes: company identity provider, GitHub organization, repository.
An **identity provider (IdP)** asserts who a user is. **SAML SSO** federates
login; **SCIM** provisions/deprovisions identities; team synchronization maps
group membership. Successful login is not permission to merge a change.
A **ruleset** constrains repository behavior; an audit log records events,
not necessarily the complete business intent.

Returning reader: distinguish authentication, provisioning and authorization.
If a former employee cannot log in, can an old token or app still act?
Use that question to rebuild the access inventory, not to assume safety.

## 1. July 2026 objective map

| Area | Teach the included subskills with this artifact | Primary reading |
|---|---|---|
| Identities/access, 15–20% | Compare managed users and personal accounts; SAML/2FA, SCIM/team sync, IdP selection, authentication/authorization. Create enterprise/org/repository/team role and policy/ruleset matrix; document periodic access audit. | [Identity/authentication module](https://learn.microsoft.com/en-us/training/modules/authenticate-authorize-user-identities-github/) |
| Enterprise environment, 10–15% | Choose Cloud with EMU, data-residency Cloud with EMU, personal-account Cloud or Server based on boundaries. Write branching/review/release standards, admin/support escalation and diagnostic-bundle policy. Explain licensing/billing/consumption. | [Administration introduction](https://learn.microsoft.com/en-us/training/modules/github-introduction-administration/) |
| Secure development/compliance, 25–30% | Define enterprise/org policies, data protection, audit reports, vulnerability/secret/CodeQL and Dependabot/advisory response. Compare PAT, GitHub App and OAuth App permissions, rate limits and approval decisions. | [Security policies module](https://learn.microsoft.com/en-us/training/modules/manage-sensitive-data-security-policies/) |
| Actions, 20–25% | Govern component reuse, allowed actions/workflows, hosted/self-hosted runner groups, IP/network restrictions including Azure private networking, performance troubleshooting, org/repository secrets and external vault integration. | [Enterprise Actions module](https://learn.microsoft.com/en-us/training/modules/manage-github-actions-enterprise/) |
| Monitor/optimize, 10–15% | Interpret fictional audit/API events, escalate with minimal diagnostics, compare activity/adoption with underused licenses, and recommend metered-product cost/performance changes from reports. | [Enterprise documentation](https://docs.github.com/enterprise-cloud@latest) |

A deployment choice trades operational responsibility against hosting and
identity constraints. It is not a ranking where Server is always “more secure.”
An administrator must distinguish a customer-controlled setting from a
provider incident before escalating with sensitive diagnostic material.

## 2. Worked example: offboarding a contractor

Fictional contractor Mira belongs to `model-api-reviewers` and has a token
used by a personal script. First inventory user membership, team grants,
direct repository access, app installations, token authorizations and runner
reachability. Remove organizational access through the correct identity
path, then validate each surviving integration against an owner and purpose.

Why not just remove the team? Direct grants and independently installed
apps can survive that action. Why not disable every integration? An app
owned by the service team may support unrelated delivery. The desired state
is “no unauthorized access,” not “all integrations broken.”

```text
offboarding request -> identity lifecycle -> membership/role reconciliation
                    -> token/app review -> audit and negative-access evidence
```

**AD-Q1:** Why does an audit entry “removed from team” not close the request?
[Answer](#feedback).

## 3. Changed-condition retry

The company has acquired a team using Enterprise Server, and its service
account is shared by three pipelines. Design a migration/offboarding plan
that does not assume Cloud-only identity controls. Which ownership,
credential-rotation, runner and availability questions must be resolved?
[Answer](#feedback).

## 4. No-spend practice

Make six fictional access records: team grant, direct grant, read-only app,
write app, expired token and self-hosted runner group. Build a before/after
table with evidence you would request. Add three fake usage reports and
propose removing only an unused license supported by the report.
Do not create accounts, provision Enterprise trials or change real policies.
Do not collect actual users' tokens, logs or support bundles.

## Feedback

- **AD-Q1:** The event establishes one action, not the absence of other grants.
  Reconcile the complete inventory and verify denied access through the
  intended negative check; retain evidence without exposing credentials.
  [Return](#2-worked-example-offboarding-a-contractor).
- **Retry:** Confirm Server version and supported identity features, name the
  service owner, replace shared credentials with deliberately scoped identities
  where supported, test each pipeline, sequence rotation with rollback, and
  audit runner network access. Do not assume an IdP change revokes all app
  grants or that a blind rotation preserves availability.
  [Return](#3-changed-condition-retry).

## 5. Retention and handoff

After a day, redraw SAML/SCIM/team-sync responsibilities. After a week,
repeat the access reconciliation with a new direct grant and explain what
changed. Exit when you can trace every map row to an artifact and an
observable check; the official practice assessment can expose additional
gaps, not certify readiness.

Continue to [Actions](../Actions/README.md) for execution mechanics and
[Advanced Security](../AdvancedSecurity/README.md) for security-suite rollout.

## 6. Cumulative case: reconcile grants, not just login

Read this fictional inventory as rows of independent authority, not actual
credentials. A **PAT** is a user-associated personal access token.
A **GitHub App installation** has its own selected repositories/permissions;
it need not cease working when one human leaves.

| Before offboarding | Owner/scope | Proposed after-state and verification |
|---|---|---|
| Mira's IdP account | Human; company sign-in | Deprovision through supported lifecycle; denied sign-in |
| Team `model-api-reviewers` | Mira; read/write `model-api` | Remove membership; team-derived write absent |
| Direct repository grant | Mira; maintain `model-api` | Remove direct grant too; denied update |
| Fine-grained PAT `P1` | Mira; `model-api` contents write | Revoke known authorization/token as applicable; denied write using controlled test identity |
| OAuth authorization `O1` | Mira; user-delegated access | Revoke applicable authorization; denied delegated action |
| App installation `A1` | Platform team; checks write, contents read on `model-api` | Keep if still approved; named replacement owner and successful check publication |
| App private-key custody | Mira had a copy for `A1` | Owner coordinates key rotation/replacement; old key rejected |
| Runner group `R1` | Platform team; internal network | Retain approved repository allowlist; deny Mira's unauthorized dispatch path |

In this exercise the post-change observation is: IdP sign-in denied,
team membership absent, **direct maintain grant still present**, `P1`
not yet revoked, and `A1` still posts approved checks. Team removal alone
has therefore not reached the target state. A token's actual survival
depends on supported account/SSO/deprovisioning behavior; do not infer it
from this hypothetical omission—verify the negative result.

**AD-M1 — attempt:** identify incomplete rows and explain why stopping `A1`
would be a different decision from revoking `P1`. Propose a negative and a
positive test, plus evidence that avoids retaining secret values. Retry:
one legacy pipeline uses `P1`; its owner asks to postpone all offboarding
because a new scoped service identity is not ready.
[Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Remove the direct grant and reconcile/revoke `P1` and `O1`; check key custody,
not only installation ownership. Verify an attempted Mira-scoped repository
update is denied, while the platform-owned app still publishes an authorized
check. Record timestamp, actor/test identity, resource, action and decision,
never raw token/key material. App activity is not proof of Mira's access.
For the legacy pipeline, escalate availability and ownership, sequence a
scoped replacement with an approved cutover/rollback, and enforce the
offboarding deadline or an explicitly approved bounded exception. A
pipeline dependency is not blanket permission to preserve a former
contractor's authority. [Return to AD-M1](#6-cumulative-case-reconcile-grants-not-just-login).
