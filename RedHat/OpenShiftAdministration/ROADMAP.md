# OpenShift administration: reconcile application intent with platform policy

[Overview](README.md) | [Sources](SOURCES.md) | [Supplied mixed-stage case](#6-cumulative-case-ports-policy-dns-and-server-name)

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
    R02["1. Public 4.22 objective map"]
    R03["2. Worked example: model API has no reachable endpoint"]
    R04["3. Changed-condition retry"]
    R05["4. No-spend practice"]
    R06["Feedback"]
    R07["5. Revision and handoff"]
    R08["6. Cumulative case: ports, policy, DNS and server name"]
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
    click R02 "#1-public-422-objective-map"
    click R03 "#2-worked-example-model-api-has-no-reachable-endpoint"
    click R04 "#3-changed-condition-retry"
    click R05 "#4-no-spend-practice"
    click R06 "#feedback"
    click R07 "#5-revision-and-handoff"
    click R08 "#6-cumulative-case-ports-policy-dns-and-server-name"
```

**Text route and direct section links:**

1. [0. First action and refresher](#0-first-action-and-refresher)
2. [1. Public 4.22 objective map](#1-public-422-objective-map)
3. [2. Worked example: model API has no reachable endpoint](#2-worked-example-model-api-has-no-reachable-endpoint)
4. [3. Changed-condition retry](#3-changed-condition-retry)
5. [4. No-spend practice](#4-no-spend-practice)
6. [Feedback](#feedback)
7. [5. Revision and handoff](#5-revision-and-handoff)
8. [6. Cumulative case: ports, policy, DNS and server name](#6-cumulative-case-ports-policy-dns-and-server-name)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First action and refresher

Draw `image -> pod -> service -> route -> caller`.
An image **tag** can move; a **digest** identifies content. A **Service**
selects backend pods; an OpenShift **Route** exposes supported application
traffic. A **project** provides a namespace-like collaboration boundary.
A **controller** compares desired and observed resources and reconciles.

First action: label which box owns executable bytes, running processes,
stable internal access and external ingress. Returning readers: explain why
a ready pod does not prove a caller can reach the application.
**RBAC** grants API actions; a **Security Context Constraint (SCC)**
controls allowed workload security behavior. A Secret is not permission
to disclose its contents.

## 1. Public 4.22 objective map

Multiple versions are sold; recheck the selected version rather than using
this map as proof every older exam has these exact tasks.

| Official group/subskills | Teaching artifact and rationale | Primary resource |
|---|---|---|
| Platform management and troubleshooting | Compare console/CLI, projects, image lookup/tags/digests, querying/formatting/filtering, resource import/export/configuration, status/events/alerts/logs and health. Include baseline Technologist tasks and using product documentation. Build a read-only health decision tree. | [OpenShift documentation](https://docs.redhat.com/en/documentation/openshift_container_platform/4.22) |
| Declarative management | Trace manifests, YAML deployment/update, Kustomize bases/overlays, Secrets and ConfigMaps. A shared base reduces duplication; overlays deliberately capture differences. | Same: applications and configuration |
| Application deployment | Compare templates and Helm charts, deployments/replica sets, labels/selectors, Services and external access. Identify the owner/controller for each resulting object. | Same: building applications |
| Authentication/authorization | Model HTPasswd identity provider, user/password/group lifecycle and permissions. Distinguish an identity record from an authorized action. | Same: authentication/authorization |
| Network security | Draw networking/SDN diagnosis, routes/ingress, TLS for external/internal traffic, NetworkPolicy, non-HTTP/SNI traffic, load-balancer Services and external access. Explain why a Route is not a universal TCP proxy. | Same: networking/network security |
| Developer self-service | Design cluster/project quotas, resource requirements, LimitRanges and project templates. Separate a per-container default/limit from an aggregate project quota. | Same: resource quotas and project configuration |
| Operators | Plan installation/uninstallation/deletion and reconcile managed resources. Explain operator lifecycle ownership before manually changing a managed object. | Same: Operators |
| Application security and scheduled work | Trace service accounts, privileged applications, SCC grants, Secrets and Kubernetes API access; distinguish a one-time Job from CronJob schedule. Grant minimum authority, not blanket privilege. | Same: security and workloads |

## 2. Worked example: model API has no reachable endpoint

A fictional model gateway deploys two pods with label `app: model-api`.
The Service selects `app: inference`. Both pods are ready, but the Service
has no matching backends. A Route points to that Service, so an external
caller still cannot reach the application.

```text
request -> TLS/Route -> Service selector -> matching ready pods
                                         \-> empty match: no backend
```

Read the desired selectors and observed endpoint population before
restarting pods. Correcting a label/selector relationship is causal;
restarting healthy pods changes no matching rule. Afterwards check route
target, service port, backend readiness and an actual authorized request.
All values here are fictional; no cluster commands were executed.

**O-Q1:** Would granting the pod a privileged SCC fix this fault?
[Answer](#feedback).

## 3. Changed-condition retry

Labels are correct and backend endpoints exist. The request now times out
only from a separate project after a deny-by-default NetworkPolicy is added.
Propose the narrow policy change and a discriminating check. Then change
the application to a raw non-HTTP protocol: should the original Route
assumption remain? [Answer](#feedback).

## 4. No-spend practice

Make cards for Deployment, ReplicaSet, pods, Service, Route, ConfigMap,
Secret, service account, RoleBinding, quota and operator. Connect selectors,
references and ownership. Deliberately break one edge at a time and write
the observations you would seek.

Do not install OpenShift Local, buy a subscription, start a cloud cluster,
request trial resources or edit a live cluster. An existing authorized
isolated sandbox can later support real rehearsals with its own teardown,
access and cost constraints. Paper work verifies reasoning only.

## Feedback

- **O-Q1:** No. SCCs control allowed workload security behavior, not Service
  label matching. Extra privilege does not repair routing and introduces
  unnecessary risk. [Return](#2-worked-example-model-api-has-no-reachable-endpoint).
- **Retry:** Permit only the intended source identity/project and destination
  port under the cluster's supported policy behavior, then compare an allowed
  and disallowed source. Check DNS separately from transport. Raw protocols
  may need a supported load-balancer or other exposure method; choose from
  actual protocol/SNI requirements, not the label “external.”
  [Return](#3-changed-condition-retry).

## 5. Revision and handoff

Tomorrow redraw the request path and control-plane ownership. Next week
repeat with quota rejection, missing Secret and operator rollback cases.
For each objective row retain a diagnosis and postcondition check.
Before booking, validate independently in an authorized version-matched
hands-on environment, including lifecycle persistence. No desk exercise
can establish command fluency.

Continue to [Developer in AI](../OpenShiftAI/README.md). Remember that its
current 4.20 platform baseline differs from this page's 4.22 baseline;
do not assume version-identical behavior.

## 6. Cumulative case: ports, policy, DNS and server name

**DNS** resolves a name to an address. A TCP **port** selects a listener.
**SNI** is the server name a TLS client supplies during the handshake so
an endpoint can select the intended TLS virtual host/certificate; it is
not a replacement for DNS or authorization.

Use this supplied fictional platform inventory, without contacting it:

```text
project models; pod labels app=model-api; ready=true; listens TCP 8080
Service model-api: selector app=model-api; port 80 -> targetPort 8080
observed endpoints: 10.1.2.3:8080
Route host api.example.invalid -> Service port 80
TLS fixture: edge termination; router forwards plain HTTP to backend
caller project clients; pod label role=frontend
default-deny ingress selects model-api pods
client pods also have default-deny egress
approved DNS destination: observed cluster DNS endpoints, UDP/TCP 53
```

The addresses are teaching placeholders. The following table states the
desired policy, not universal labels for every OpenShift installation:

| Request path | Narrow allowance required | Supplied observation |
|---|---|---|
| Frontend → DNS | Client egress to verified DNS endpoints, UDP/TCP 53 | Name lookup times out |
| Frontend → Service HTTP | Client egress and destination ingress to model-api pods TCP 8080 | Not tested until DNS repaired; backend policy applies to pod port, not merely Service port 80 |
| Other client pod → model API | No corresponding allow | Must remain denied |
| Verified ingress router → backend | Destination ingress from actual router identity/network TCP 8080 | Missing; external requests fail despite populated endpoints |
| External TLS caller → Route | Correct DNS/address, SNI `api.example.invalid`, matching trusted certificate | Wrong-SNI test gets different certificate |

A NetworkPolicy peer combining namespace and pod selectors in **one peer**
requires both; separate peers are alternatives. Policies are additive:
check all policies, not just one newly added allow. Actual ingress-router
host-network behavior/source identity depends on cluster topology and must
be verified before choosing selectors or supported network restrictions.

**O-M1 — attempt:** choose diagnosis order and minimal changes for intended
frontend and router traffic, then name a negative check. Retry: the backend
becomes raw TCP without HTTP or TLS/SNI. Is this Route still the exposure
mechanism? [Explained feedback](#mixed-case-explained-feedback).

### Mixed-case explained feedback

Repair/verify bounded DNS egress first, then client egress and selected
backend ingress on 8080, without allowing every namespace. Confirm router
reachability separately and match TLS name/trust externally. An approved
frontend should succeed while an unapproved pod stays denied. Ready pods
and valid selectors do not bypass policies. SNI errors concern TLS routing/
identity, not container privilege. Arbitrary raw non-TLS TCP does not fit
this edge-terminated HTTP Route; choose a supported protocol-appropriate
exposure, access policy and verification plan instead.
[Return to O-M1](#6-cumulative-case-ports-policy-dns-and-server-name).
