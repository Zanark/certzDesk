# Learning Kyverno Certified Associate (KCA)

[Credential/cost boundary](README.md) · [Sources](SOURCES.md)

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
    R01["Outcome and route"]
    R02["Local refresher"]
    R03["Blueprint-to-teaching map"]
    R04["Stage 1 — Fundamentals of Kyverno — 18%"]
    R05["Stage 2 — Installation, Configuration, and Upgrades — 18%"]
    R06["Stage 3 — Kyverno CLI — 12%"]
    R07["Stage 4 — Applying Policies — 10%"]
    R08["Stage 5 — Writing Policies — 32%"]
    R09["Stage 6 — Policy Management — 10%"]
    R10["Worked decision — trace before choosing"]
    R11["Changed-condition retry"]
    R12["Original exercises — attempt before answers"]
    R13["No-spend practice"]
    R14["Revision and local returning-reader route"]
    R15["Study pacing and readiness evidence"]
    R16["Explained answers"]
    R17["Cross-roadmap retrieval"]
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
    R15 --> R16
    R16 --> R17
    R17 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#outcome-and-route"
    click R02 "#local-refresher"
    click R03 "#blueprint-to-teaching-map"
    click R04 "#stage-1--fundamentals-of-kyverno--18"
    click R05 "#stage-2--installation-configuration-and-upgrades--18"
    click R06 "#stage-3--kyverno-cli--12"
    click R07 "#stage-4--applying-policies--10"
    click R08 "#stage-5--writing-policies--32"
    click R09 "#stage-6--policy-management--10"
    click R10 "#worked-decision--trace-before-choosing"
    click R11 "#changed-condition-retry"
    click R12 "#original-exercises--attempt-before-answers"
    click R13 "#no-spend-practice"
    click R14 "#revision-and-local-returning-reader-route"
    click R15 "#study-pacing-and-readiness-evidence"
    click R16 "#explained-answers"
    click R17 "#cross-roadmap-retrieval"
```

**Text route and direct section links:**

1. [Outcome and route](#outcome-and-route)
2. [Local refresher](#local-refresher)
3. [Blueprint-to-teaching map](#blueprint-to-teaching-map)
4. [Stage 1 — Fundamentals of Kyverno — 18%](#stage-1--fundamentals-of-kyverno--18)
5. [Stage 2 — Installation, Configuration, and Upgrades — 18%](#stage-2--installation-configuration-and-upgrades--18)
6. [Stage 3 — Kyverno CLI — 12%](#stage-3--kyverno-cli--12)
7. [Stage 4 — Applying Policies — 10%](#stage-4--applying-policies--10)
8. [Stage 5 — Writing Policies — 32%](#stage-5--writing-policies--32)
9. [Stage 6 — Policy Management — 10%](#stage-6--policy-management--10)
10. [Worked decision — trace before choosing](#worked-decision--trace-before-choosing)
11. [Changed-condition retry](#changed-condition-retry)
12. [Original exercises — attempt before answers](#original-exercises--attempt-before-answers)
13. [No-spend practice](#no-spend-practice)
14. [Revision and local returning-reader route](#revision-and-local-returning-reader-route)
15. [Study pacing and readiness evidence](#study-pacing-and-readiness-evidence)
16. [Explained answers](#explained-answers)
17. [Cross-roadmap retrieval](#cross-roadmap-retrieval)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Outcome and route

You should be able to explain and defend specialist Kubernetes policy-as-code for governed, repeatable AI-platform delivery. The route goes from vocabulary to decisions, then changed-condition reasoning and independent retrieval. It does not award the provider credential.

## Local refresher

### Local relationship capsule — container, Pod, node and namespace

A **container** runs an application's processes in an isolated environment. A **Pod** groups one or more containers that share a network address and can share storage; Kubernetes schedules them together onto one **node**, a physical or virtual machine. A node can host many Pods. A **namespace** scopes the names and access rules of many Kubernetes objects, including Pods; it is not a machine. Pods in different namespaces can share a node, so a namespace alone does not guarantee network or security isolation.

### Prerequisite cards — what the policy engine evaluates

- **API type:** a category of Kubernetes object with defined fields, such as a `Pod`. A CustomResourceDefinition (CRD) registers an additional type; Kyverno's `ClusterPolicy` is not a built-in Pod field.
- **YAML:** structured text using indentation, keys and lists. `spec.containers[0].image` means the first container's image field, not a command to run.
- **OCI image:** a packaged container artifact following Open Container Initiative formats. A tag is a movable name; a digest identifies particular bytes. Neither alone proves who built them.
- **Helm:** a package/template tool that renders Kubernetes objects from charts and values. Installing a policy engine also installs identities and admission connections, not merely a local executable.
- **RBAC:** role-based permissions such as “this controller may read Pods.” The policy engine needs permissions to work, but those permissions must not be broader than its design requires.
- **Webhook:** a configured call from Kubernetes admission processing to another service for a decision or mutation. That service's availability and failure configuration affect whether requests proceed.

### Filled first-ten-minute example

**Actor:** a fictional developer creating a Pod in namespace `ai`. **Request:** run `registry.example.test/ai/summary:v1`. **State and owner:** the platform team owns a ClusterPolicy and its webhook configuration; the developer owns the Pod manifest. **Failure:** a misspelled resource kind means the policy never matches, so a clean report does not mean the image was checked. **Check:** first confirm matching namespace/kind and a negative fixture that should fail. In ten minutes, draw manifest → API admission webhook → Kyverno rule → verdict. Label “policy/controller configuration” and “requested Pod fields” as different state owners. The small concrete pair below shows what “fixture” means: sample input with a predicted verdict.

Admission is a decision point on an API request. A CRD defines a new API type. Mutation rewrites; validation checks; generation creates. Audit/reporting and enforcement differ. Rebuild these distinctions before memorizing policy syntax.

**First ten minutes:** Write the refresher terms on one page. Draw an actor, a request, the component that owns the state and a failure boundary. Label what you know versus what needs verification. If any term remains unclear, keep its plain-language definition next to your diagram; no prior roadmap completion is assumed.

```mermaid
flowchart TD
    A[Purpose and constraints] --> B[Identify state and responsible owner]
    B --> C[Choose a mechanism and explain its limits]
    C --> D[Predict and check observable evidence]
    D --> E[Change one important condition]
    E --> B
```

This is the learning/decision loop, not a claim that every provider product has this architecture. The backward arrow means revise assumptions when conditions change.

## Blueprint-to-teaching map

The stage titles retain official domain names, weights or subskill ranges where recovered. Their prose and exercises are original teaching, not copied exam questions. S1 and the additional blueprint source in SOURCES establish scope; explicit access gaps remain gaps, not completed audits.

## Stage 1 — Fundamentals of Kyverno — 18%

**Question:** What decision does this part of the blueprint help you make?

An admission controller evaluates API requests before resources are accepted. Kyverno expresses policy in Kubernetes-style YAML and can also inspect existing resources. A rule has resource matching and a desired decision/transformation. OCI images are artifacts whose identity and provenance require distinct checks.

**Do and check:** Explain the path from a Pod creation request to a policy verdict. Distinguish a validation rule from a mutation.

**Primary reading:** [official blueprint/technical reference](https://kyverno.io/docs/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 2 — Installation, Configuration, and Upgrades — 18%

**Question:** What decision does this part of the blueprint help you make?

Helm installation creates controllers, CRDs, permissions and webhooks, not merely a command-line executable. Controller flags, RBAC and high availability affect whether policy can run when a node fails. An upgrade requires version compatibility and review of changed policy behavior. Failure policy is a deliberate availability/security trade-off.

**Do and check:** Draw admission, background and reporting responsibilities; list permissions and upgrade tests. This is a design exercise, not installation instructions.

**Primary reading:** [official blueprint/technical reference](https://kyverno.io/docs/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 3 — Kyverno CLI — 12%

**Question:** What decision does this part of the blueprint help you make?

The CLI lets you evaluate policy against supplied resources before sending them to a cluster. apply evaluates policies, test organizes expected outcomes and jp explores JSON data using the supported expression tooling. CLI success only covers the chosen inputs and context; admission identity and live API data may differ.

**Do and check:** Design a three-case fixture set: allowed, denied and excluded. Record expected verdicts before evaluating anything.

**Primary reading:** [official blueprint/technical reference](https://kyverno.io/docs/kyverno-cli/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 4 — Applying Policies — 10%

**Question:** What decision does this part of the blueprint help you make?

Resource matching selects kinds, namespaces and labels; common rule settings decide when and how evaluation happens. Preconditions narrow when a rule is relevant. Overbroad exceptions may turn a useful control into no control, while overbroad enforcement can stop critical system resources.

**Do and check:** Match only fictional application namespaces. Explain a reviewed system exception and how you would notice if it expanded.

**Primary reading:** [official blueprint/technical reference](https://kyverno.io/docs/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 5 — Writing Policies — 32%

**Question:** What decision does this part of the blueprint help you make?

Validation checks acceptability; mutation changes content; generation creates related resources; image verification evaluates artifact trust. Variables/API context, JSON patches and autogen change the effective rule scope. Background scans inspect existing resources but cannot retroactively reject an old admission. Cleanup removes resources under policy. CEL is another expression mechanism, not permission to mix arbitrary syntaxes.

**Do and check:** Build a paper policy table covering validate, mutate, generate, verifyImages and cleanup, then annotate preconditions, background behavior, variables, autogen and a version-specific CEL check.

**Primary reading:** [official blueprint/technical reference](https://kyverno.io/docs/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Stage 6 — Policy Management — 10%

**Question:** What decision does this part of the blueprint help you make?

PolicyReports aggregate results; metrics show behavior over time. A PolicyException is a governed bypass with scope and lifecycle, not proof of compliance. An audit result is observation, whereas enforcement can block a future request. Monitor both policy violations and policy-engine availability.

**Do and check:** Design an exception record with owner, reason, narrow target and review/expiry process. Include one metric proving the engine is evaluating requests.

**Primary reading:** [official blueprint/technical reference](https://kyverno.io/docs/). Use this stage's terms to find the corresponding section rather than reading a complete external course before starting.

**Retrieval check:** Close the reference. Explain the mechanism, a plausible failure and what evidence would distinguish it from a neighboring failure. If your explanation only lists product names, return to the causal paragraph and revise the artifact.

## Worked decision — trace before choosing

A fictional AI namespace must reject unsigned images from unapproved registries. Start with observation to inventory legitimate images; write negative and positive fixtures; review signature trust roots; then propose enforcement in a disposable scope. Require matching digest/provenance evidence, not a tag called 'trusted'. Expected result: compliant workloads pass and a deliberately invalid fixture is denied without stopping unrelated namespaces.

### Concrete policy and fixture pair — registry gate only

The following is original illustrative Kyverno YAML, not an executed installation. It deliberately tests **ordinary Pod containers in namespace `ai` only**. Autogeneration is disabled to keep the example's scope visible. It does not cover init/ephemeral containers, other namespaces or signature verification, so it is not the whole signed-image requirement.

```yaml
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata:
  name: ai-approved-registry
  annotations:
    pod-policies.kyverno.io/autogen-controllers: none
spec:
  background: false
  rules:
    - name: ordinary-containers-use-ai-registry
      match:
        any:
          - resources:
              kinds:
                - Pod
              namespaces:
                - ai
      validate:
        failureAction: Enforce
        message: "Ordinary containers must use the approved AI registry path."
        pattern:
          spec:
            containers:
              - image: "registry.example.test/ai/*"
```

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: summary-fixture
  namespace: ai
spec:
  containers:
    - name: summary
      image: registry.example.test/ai/summary:v1
```

**Predicted test pair:** this fixture matches the rule and should pass its registry-pattern check. Change only the image to `unapproved.example.test/summary:v1`: it still matches the namespace/kind but should fail the pattern. Change the namespace to `other`: the rule is not applicable, which must not be reported as “image signature trusted.” These are reasoned expectations, not observed CLI results; validate syntax/behavior against the installed Kyverno version before any authorized use.

### Trust-root decision — what the registry gate cannot prove

Suppose the release owner approves the team's signing public key **K-TEAM**, obtained through the organization's reviewed release-key record. K-TEAM is a symbolic teaching identifier, not a usable cryptographic key. Merely downloading a key from the same untrusted image publisher would let that publisher choose its own supposed proof of trust.

| Image/signature situation | Registry gate | Additional signature decision under a K-TEAM-only trust policy |
|---|---|---|
| Approved path; digest D; valid K-TEAM signature covering D | Pass | Accept this provenance check |
| Approved path; digest D; valid signature by unrelated K-VENDOR | Pass | Reject: valid signature, wrong trusted signer |
| Approved path; digest D2; K-TEAM signature covers D1 | Pass | Reject: signed bytes do not match requested bytes |
| Approved path; no signature | Pass | Reject: required signature evidence is absent |

An actual `verifyImages` rule must configure supported key/keyless trust and digest checks; the registry YAML above does not implement that rule. A trusted release can still contain vulnerabilities, and a rotated/revoked key requires a controlled trust-policy update. See the [Kyverno image-verification reference](https://kyverno.io/docs/policy-types/cluster-policy/verify-images/) before writing a version-specific implementation.

**How to check the reasoning:** Identify the input requirement, the state owner, a rejected alternative, the chosen control/mechanism and the observable result. A choice without a falsifiable observation is only a proposal. Record a trade-off: what becomes harder, slower or more expensive?

## Changed-condition retry

Now the admission controller is unavailable during a release. Fail-open preserves availability but may admit unchecked resources; fail-closed protects the gate but can block workloads. Choose deliberately for the documented threat and availability requirements, use high availability, and test recovery. A broad permanent exception is not a recovery strategy.

Before reading your earlier answer, redraw the boundary and state what stayed invariant and what must change. The goal is not to repeat the first solution with new names. Compare the consequences of keeping the old solution versus changing it.

## Original exercises — attempt before answers

<a id="mixed-case"></a>
**[Mixed-stage case](#answer-mixed-case) — Matching is not trusting**

The Pod fixture uses the approved registry and passes the registry rule, but its digest is signed only by K-VENDOR. The team trusts only K-TEAM. A developer proposes a namespace-wide exception after the admission service becomes unavailable. Explain the two independent reasons not to call this image trusted, a useful fixture to add and the availability/security decision that must be authorized separately.

<a id="q1"></a>
**[Q1](#answer-q1) — Will changing a policy to Enforce delete all existing violating Pods?**

Write your answer and the reason a tempting alternative fails before continuing.

<a id="q2"></a>
**[Q2](#answer-q2) — All local fixtures pass. Is production behavior proved?**

Write your answer and the reason a tempting alternative fails before continuing.

## No-spend practice

Create a handwritten fixture matrix with namespace, image registry, signature state and expected verdict. Include an explicit exception and a missing-context case. No engine install is required. If a CLI already exists locally, use only a disposable directory and synthetic YAML; do not connect to a real cluster or apply enforcement.

**Stop rule:** if a step asks for payment details, a cloud account, software installation, a public endpoint, real data or privileged access, stop and use the paper version. 'Free tier' is not a hard spend cap. Read-only commands are only optional examples for a pre-existing, owned disposable environment, not executed results.

## Revision and local returning-reader route

After the first session, write three cards: a term you confused, a decision you could not justify and a failure you misdiagnosed. On the next day, rebuild the diagram without notes. After about a week, redo the changed-condition retry. After a longer gap, begin here at the refresher rather than assuming the previous guide is retained.

Keep a small mistake log with date, incorrect prediction, evidence, corrected mechanism and a new test case. Review weak stages more often; stop rereading what you can already explain. Compare two related terms in each revision session and say what observation distinguishes them.

## Study pacing and readiness evidence

Suggested planning, not a pass promise: take one or two stages per week at roughly four to six focused hours weekly; beginners may need extra weeks for the refresher and terminology. This is a starting cadence, not a validated completion-time estimate. Split dense domains into separate sessions and repeat until the evidence is reproducible.

Readiness means you can produce every stage artifact, explain each worked decision without copying, handle the changed condition, and answer the exercises with reasons. For practical exams, paper reasoning is not enough: separately obtain authorized disposable hands-on practice before booking. For knowledge exams, use current official sample questions and blueprint to find gaps; these few exercises do not cover every exam item or predict a score.

Immediately before any booking, re-read the current official blueprint and compare its subskills to your artifacts; record additions, retired items and unresolved gaps. Reconfirm eligibility, permitted resources, exam delivery, fees, tax and maintenance rather than using this dated guide as a checkout quote.

## Explained answers

<a id="answer-mixed-case"></a>
**[Mixed-stage answer](#mixed-case):** The existing rule checks a name pattern, not signatures; even a real signature check should reject an unapproved signer under K-TEAM-only trust. Add a negative “approved registry, wrong signer” case and a positive matching-digest/K-TEAM case to the intended image-verification tests. An unavailable webhook creates a separate fail-open/fail-closed decision; it cannot turn missing or invalid provenance into verified provenance. Use the approved recovery/failure policy and a narrowly reviewed exception only if authorized, recording which controls were bypassed. A namespace-wide permanent exception would hide unrelated future violations.

<a id="answer-q1"></a>
**[Q1 answer](#q1):** No. Admission rejection acts on applicable future requests; existing resources, background reporting and cleanup behavior must be evaluated separately.

<a id="answer-q2"></a>
**[Q2 answer](#q2):** No. Live identity, API context, engine/version and webhook configuration may differ. Add controlled integration evidence before rollout.

## Cross-roadmap retrieval

[CKS](../CKS/README.md) explains broader defense boundaries; [Vault Associate](../../HashiCorp/VaultAssociate/README.md) covers secrets identity. Neither is required to buy KCA.

At the handoff, carry your diagram, mistake log and decision rationale. Ask the next guide what it changes about the state owner, trust boundary or evidence; do not buy a preceding exam merely because its skills are useful.
