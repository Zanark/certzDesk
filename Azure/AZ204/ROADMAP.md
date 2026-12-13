# Developer roadmap — learn the system before the service names

**Evidence/status date: 2026-12-12.** [Start and credential warning](README.md) · [Sources](SOURCES.md) · [Shared start](../00_START_HERE.md) · [Shared revision](../REVISION_SYSTEM.md)

AZ-204 is retired. **D1–D6 preserve its useful historical developer curriculum.**
A1–A4 and the AI-200 crosswalk below remain dated transition references, not the
canonical current route. Current credential learning belongs to the distinct
[AI-200 folder](../AI200/README.md), [roadmap](../AI200/ROADMAP.md) and
[objective map](../AI200/SOURCES.md). Historical maps are preserved; this is
not “take the old course and book a renamed exam.”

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
    R01["Route, pace and memory"]
    R02["B0 Rebuild the basics"]
    R03["B1 Programming, HTTP, Git and tests"]
    R04["D1 Host code and trigger work"]
    R05["D2 Persist and retrieve data"]
    R06["D3 Establish identity and protect configuration"]
    R07["D4 Connect services without coupling every failure"]
    R08["D5 Observe and investigate"]
    R09["D6 Legacy developer capstone and revision checkpoint"]
    R10["How AI-200 differs — make the choice explicit"]
    R11["A1 Python back end and container orchestration"]
    R12["A2 AI data — vectors before vector databases"]
    R13["A3 Resilient AI integration, secrets and telemetry"]
    R14["A4 Current AI-200 capstone and assessment decision"]
    R15["Optional-cloud safety contract — applies to every lab"]
    R16["Official objective crosswalk"]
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
    R16 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#route-pace-and-memory"
    click R02 "#b0-rebuild-the-basics"
    click R03 "#b1-programming-http-git-and-tests"
    click R04 "#d1-host-code-and-trigger-work"
    click R05 "#d2-persist-and-retrieve-data"
    click R06 "#d3-establish-identity-and-protect-configuration"
    click R07 "#d4-connect-services-without-coupling-every-failure"
    click R08 "#d5-observe-and-investigate"
    click R09 "#d6-legacy-developer-capstone-and-revision-checkpoint"
    click R10 "#how-ai-200-differs--make-the-choice-explicit"
    click R11 "#a1-python-back-end-and-container-orchestration"
    click R12 "#a2-ai-data--vectors-before-vector-databases"
    click R13 "#a3-resilient-ai-integration-secrets-and-telemetry"
    click R14 "#a4-current-ai-200-capstone-and-assessment-decision"
    click R15 "#optional-cloud-safety-contract--applies-to-every-lab"
    click R16 "#official-objective-crosswalk"
```

**Text route and direct section links:**

1. [Route, pace and memory](#route-pace-and-memory)
2. [B0 Rebuild the basics](#b0-rebuild-the-basics)
3. [B1 Programming, HTTP, Git and tests](#b1-programming-http-git-and-tests)
4. [D1 Host code and trigger work](#d1-host-code-and-trigger-work)
5. [D2 Persist and retrieve data](#d2-persist-and-retrieve-data)
6. [D3 Establish identity and protect configuration](#d3-establish-identity-and-protect-configuration)
7. [D4 Connect services without coupling every failure](#d4-connect-services-without-coupling-every-failure)
8. [D5 Observe and investigate](#d5-observe-and-investigate)
9. [D6 Legacy developer capstone and revision checkpoint](#d6-legacy-developer-capstone-and-revision-checkpoint)
10. [How AI-200 differs — make the choice explicit](#how-ai-200-differs--make-the-choice-explicit)
11. [A1 Python back end and container orchestration](#a1-python-back-end-and-container-orchestration)
12. [A2 AI data — vectors before vector databases](#a2-ai-data--vectors-before-vector-databases)
13. [A3 Resilient AI integration, secrets and telemetry](#a3-resilient-ai-integration-secrets-and-telemetry)
14. [A4 Current AI-200 capstone and assessment decision](#a4-current-ai-200-capstone-and-assessment-decision)
15. [Optional-cloud safety contract — applies to every lab](#optional-cloud-safety-contract--applies-to-every-lab)
16. [Official objective crosswalk](#official-objective-crosswalk)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Route, pace and memory

`B0 vocabulary → B1 code/HTTP/Git → D1 compute → D2 data → D3 identity → D4 integration → D5 observation → D6 legacy capstone → A1 orchestration → A2 AI data → A3 integration/diagnostics → A4 AI-200 capstone`

For AI-200, D stages deliberately include legacy breadth. Use the comparison and matrix at the end to distinguish shared work from additional AI-200 work. For a skills-only destination, stop after D6 or continue selectively.

Each study session is a **suggested 30–60-minute slice**, not a completion guarantee:

1. Close the notes; reconstruct yesterday's diagram and answer two old questions.
2. Read the named official section; explain it in ordinary language.
3. Do the small example, then change a condition without copying.
4. Compare with the explanation, record the error and schedule a retry.

Suggested retrieval intervals: immediately, next day, roughly 3 days, 1 week, 2 weeks and 1 month after first learning. Missed an interval? Resume from today's recall, not guilt or a fake “completed” checkmark. After a gap or another roadmap, **repeat B0**, then the B1 request example. If you cannot explain a prerequisite, repair that section before advancing.

Use five evidence labels: **E** explain unaided; **P** paper/local simulation; **I** real implementation; **T** troubleshoot a changed condition; **R** delayed retrieval. A paper-only learner can achieve E/P/R, but should not label the Azure deployment objectives I/T without actual implementation.

## B0 Rebuild the basics

**Immediate first action:** draw a reading-list service receiving “save this book.” No account needed.

- **Cloud:** using computing services supplied over a network; not a magic place where software runs without machines.
- **Program:** ordered instructions that transform inputs into outputs. A **variable** names a value; a **function** groups reusable instructions.
- **Client/server:** the requester and the program responding. A browser can be a client; another service can be one too.
- **HTTP:** rules for a client to send a request and a server to send a response. The **method** names the action; the **address** identifies the destination/resource; **headers** are named pieces of metadata, such as the content format; the **body** is the actual submitted or returned content. A response's **status code** summarizes its outcome. B1 builds a complete fictional exchange from these parts.
- **Git:** a tool that records file-history snapshots. GitHub hosts repositories; it is not Git itself.
- **Delivery:** moving a tested change toward users. **Deployment** installs it; **release** exposes the feature. They need not happen together.

Azure vocabulary, in that order: a **resource** is a managed service instance; a **resource group** groups resources for management; a **subscription** is an access/billing boundary; a **tenant** is an identity directory; a **region** is a geographic deployment area. **Compute** runs instructions, **storage** keeps data, **networking** connects components, **identity** establishes who may do what. A managed service still leaves you responsible for your code, data and access configuration.

**Read:** S07, the cloud-computing, benefits and service-types modules. First read concepts; skip deployment prompts.

**Worked example:** your laptop runs a reading-list program. Moving it to App Service changes hosting responsibility; it does not automatically make a bad password safe or your database correct. IaaS gives more machine responsibility; PaaS manages more hosting; SaaS provides an application.

**Changed condition:** the internet fails. Which pieces can still run? Local code and a local file can; a request to a remote Azure service cannot complete until connectivity returns or an offline design handles it.

**Original question:** “Serverless means no servers and no bill.” Correct? **Explanation:** no. It describes an abstraction in which the provider manages server allocation; execution, storage, network and other resources may still cost money.

**Gate:** explain the six opening words, distinguish subscription from tenant, and draw request → code → data → response from memory. Repeat tomorrow before B1.

## B1 Programming, HTTP, Git and tests

**Recall:** what survives a disconnected network? What does a response contain?

**Learn in slices:** S08 first-code → data → decisions; then practice functions, lists/dictionaries, loops, exceptions and assertions using the example below. An **SDK** is a library exposing service operations in your language. **JSON** represents structured data as objects, arrays and primitive values. **Async** code can wait for network I/O without occupying the same execution path doing nothing; a failed network operation still needs handling.

Paper-trace this original Python; execute only if Python is already available:

```python
def accept_book(body):
    title = body.get("title", "").strip()
    if not title:
        return 400, {"error": "title is required"}
    return 201, {"id": "book-1", "title": title}

assert accept_book({"title": "Cloud Notes"})[0] == 201
assert accept_book({"title": " "})[0] == 400
```

`def` declares a function; `body` is its input dictionary; `.get` supplies a default; `.strip` removes surrounding whitespace; `if` selects a branch; `return` produces a status/body pair. `assert` checks a condition and fails if false. This is **not yet an HTTP server or durable storage**.

**Worked HTTP contract:** a contract says what a caller sends and what the service promises to return. Here the fictional service accepts a nonblank text title and creates a book. Read this simplified HTTP/1.1 sketch on paper; `books.example.invalid` is deliberately not a real service. Transport details and some headers are omitted; do not send it anywhere.

Client sends:

```http
POST /books HTTP/1.1
Host: books.example.invalid
Content-Type: application/json

{"title":"Cloud Notes"}
```

- The first line says **POST** (submit data to create something here), resource path **/books**, and protocol version. Together with a scheme such as `https` and the host, the path identifies the destination.
- `Host` names the destination service. `Content-Type` tells the recipient how to interpret the body: `application/json` means JSON, not ordinary prose.
- The **blank line separates headers from body**. The JSON body contains the submitted title; the header does not contain the book itself.
- The server parses JSON into an input dictionary, then calls validation logic like `accept_book`. Invalid JSON must be rejected before that function runs. A real server must also save the accepted book; our function alone does not.

Server sends:

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /books/book-1

{"id":"book-1","title":"Cloud Notes"}
```

- The first line reports **201**, meaning the resource was created. `Created` is explanatory text; the number is the status.
- Response headers describe this response: `Content-Type` describes its body, and `Location` identifies the newly created resource's path.
- After the blank line, the response body supplies the ID/title. This is a new message back to the client, not the original request body.
- A later request, `GET /books/book-1`, asks to read that resource without creating another one; this fictional service returns `200 OK` with its JSON representation if it exists. TLS encrypts communication in transit; DNS translates service names to network addresses.

**Status reading card:** these meanings guide diagnosis; each API documents its precise contract.

| Status | Meaning and first response |
|---|---|
| `200 OK` | Request succeeded; inspect the returned result. |
| `201 Created` | A resource was created; keep its identifier/location. |
| `202 Accepted` | Work was accepted, not necessarily finished; use the documented progress check. |
| `400 Bad Request` | The request is invalid; fix syntax or validation errors before retrying. |
| `401 Unauthorized` | Valid authentication credentials are missing or unacceptable; repair sign-in/token handling. |
| `403 Forbidden` | The request is understood but access is refused; check permissions/policy rather than turning security off. |
| `404 Not Found` | Resource is not found or its existence is hidden; check the identifier, route and access context. |
| `409 Conflict` | The request conflicts with current state; inspect that state before resolving/retrying. |
| `429 Too Many Requests` | A limit was exceeded; respect any documented retry delay and reduce request rate. |
| `5xx` | A family of server-side failures, such as `500`; investigate and retry only under a bounded, duplicate-safe policy. |

**Malformed-input retry — predict first, then check:** keep the same headers but change the request body to `{"title":"Cloud Notes"` (missing closing brace). Our fictional API replies `400` with `{"error":"invalid JSON"}`. Why does repeating the unchanged request not help? **Feedback:** parsing fails every time; restore the brace, not the credentials. Next send `{"title":" "}`. It is valid JSON but returns `400` with `{"error":"title is required"}` because trimming spaces leaves no title. Finally send `{"title":"Cloud Notes"}`: validation returns `201` in our model. A real server must persist the book before claiming creation. This distinguishes **syntax repair**, **application validation** and **success**; none requires disabling authentication. Cover the feedback and reconstruct all three outcomes tomorrow.

**Git paper exercise:** draw `A → B` on main and `A → C` on a feature branch; merge C after reviewing its difference. A **commit** is a snapshot, **branch** a movable history pointer, **pull request** a proposal to review/merge, **remote** another repository. Read S09's concepts/basic commands; its hosted exercises have additional prerequisites.

**Changed condition:** input is `{"title": 7}`. The current function fails because an integer has no `.strip()`. Write a type check before trimming; add that test and a missing-title test. Then simulate a timeout: should a blind retry create two books? Introduce a stable request ID and recorded result before retrying.

**Question:** does passing a unit test prove the cloud service connection works? **Solution:** no. A unit test isolates logic; an integration test exercises a real boundary; a load test explores behavior under demand. Retest failures as well as happy paths.

**Gate:** write and explain the function, repair the integer case, label method/path/headers/blank line/body/status in the exchange, explain both `400` retries and reconstruct the branch diagram. If code remains opaque, stay here; advanced cloud samples will otherwise hide the difficulty.

## D1 Host code and trigger work

**Recall:** program versus SDK; deployment versus release; a request body versus an environment setting.

An **image** is a packaged application/runtime filesystem; a **container** is a running isolated process based on an image; a **registry** stores images. A tag is a human-readable reference; a digest identifies particular image content. ACR stores images, ACI runs container groups, Container Apps manages application hosting/revisions/scaling. App Service hosts web applications; Functions runs event-triggered functions. Choose by execution model and operational responsibility, not brand familiarity.

**Read/build sequence:** S10 lab 01 → lab 02 → lab 05; S17 deployment/settings/slots; S11 triggers/bindings; S12 and S28–S29. Read complete lab prerequisites before any action. Paper alternatives use the same decisions.

**Worked design:** host the reading-list API as a web app; keep the database address in configuration, not code. Keep secrets in the D3 mechanism. Send a reminder on a timer-triggered Function. A **trigger** starts a function; an optional **binding** supplies/receives data. One function has exactly one trigger; several functions can share a function app.

For a container image, write a recipe: choose a maintained base, copy the application, install declared dependencies in a future authorized environment, run a non-privileged process, expose the intended port. Specify an immutable version, registry pull permission and startup health check. Do not assume packaging supplies identity or internet access.

**Deployment walkthrough on paper:** build image v1 → registry → staging slot/revision → health test → route traffic → watch errors → return traffic if unhealthy. App Service slots and autoscale are plan-dependent: inspect current support before purchase. TLS settings protect transport; API/CORS settings control browser interoperability but are not user authentication. Logging must not print secrets. A **service connection** supplies an authorized integration path, not a universal password.

**Changed condition:** traffic grows tenfold. Scaling adds capacity, but a database bottleneck or a single non-thread-safe variable can still fail. Choose a metric, threshold and maximum; test scale-in and cost effects, not only scale-out. If a revision fails readiness, inspect startup command, listening port, image pull, environment variables and dependency connectivity before increasing capacity.

**Question:** why test a slot before swapping rather than overwrite production? **Solution:** it separates installation from traffic exposure and gives a recovery path. It does not roll back an incompatible database schema; D6 must handle that.

**Optional cloud task:** S10 lab 01 or 05, not both initially. Expected result: a known version responds and logs the request. Debug as above. Apply the safety/cleanup checklist below, including deleting the hosting plan and registry if created solely for the lab.

**Gate/evidence:** hosting comparison with reasons, trigger/binding diagram, startup failure diagnosis, scaling limit and rollback explanation. Rebuild the diagram next day.

## D2 Persist and retrieve data

**Recall:** an in-memory Python dictionary disappears when the process restarts. A container filesystem is not automatically shared durable storage.

**Blob Storage** holds objects such as uploaded book-cover files. **Properties** include service-defined values such as content type; **metadata** is application-defined key/value information. A **lifecycle policy** transitions/deletes eligible objects; it is not an application transaction. **Cosmos DB** stores JSON items in containers. A **partition key** distributes data and affects query scope; an **item ID** identifies an item within that scope. **Consistency** describes what reads can observe after writes.

**Read:** S10 labs 03–04; S18 metadata, SDK operations and lifecycle; S19 SDK CRUD, consistency and change feed. Learn a request's authentication and partition key before copying SDK code.

**Worked model:** store `{"id":"b1","readerId":"r7","title":"Cloud Notes"}` in a container partitioned by `readerId`. A point read supplies both `"b1"` and `"r7"`. Put the cover in a blob with content type `image/png`, application metadata identifying a synthetic book, and no personal data. On paper implement create → read → update → delete; write what a not-found or conflict outcome means.

Trace consistency with a timeline: write at t1 → immediate read through another client at t2. “The write succeeded” is not a sufficient explanation for what every read can see under every consistency choice. Compare strong, bounded staleness, session, consistent prefix and eventual consistency using S19; draw each permitted outcome rather than memorizing names. The **change feed** records item changes for downstream processing; a processor must cope with retries and maintain progress.

**Changed condition:** every reader shares a single partition value `"all"`. It may concentrate work and limit scaling. Propose a key based on actual access/distribution, then test cross-reader queries and hot users. Another retry: a lifecycle policy removes a cover still referenced by an item. Explain retention and referential cleanup instead of assuming Cosmos and Blob update atomically.

**Question:** can two clients safely “read counter, add one, overwrite” concurrently? **Solution:** not without concurrency control. Both may write the same new value. Model an optimistic version/ETag precondition, detect conflict and retry the calculation; do not blindly resend an obsolete overwrite.

**Practice:** use a paper item ledger and blob-property table. Optional local files simulate persistence but not Cosmos consistency, partition limits or Azure access control. Optional S10 lab 03 should show an uploaded object and retrieved properties; investigate endpoint/credential/scope and case-sensitive names on failure. Clean up data and resource dependencies.

**Gate:** demonstrate CRUD with error cases, select a partition key and consistency for a stated requirement, and explain one replay-safe change-feed consumer. Retrieve this reasoning a week later.

## D3 Establish identity and protect configuration

**Recall:** TLS protects the connection, not permission to read every book.

**Authentication** establishes an identity; **authorization** checks permission. Microsoft Entra ID is an identity service. OAuth supplies access-token authorization flows; OpenID Connect adds sign-in identity. An **access token** has an intended audience, issuer, scopes/roles and lifetime. An ID token is not a generic API-access token. A **managed identity** is an Azure-managed workload identity; it still needs a role at an appropriate scope.

**Read:** S10 labs 06–07, S20–S21, S30–S32. For Graph, use S31's overview then an SDK example with the least required permission. Do not consent to tenant-wide permissions merely to make a demonstration work.

**Worked table:**

| Caller | Resource | Minimum intended operation | How to prove denial |
|---|---|---|---|
| Signed-in reader | Reading-list API | Own list only | Reader r7 cannot fetch r8's list |
| API workload | Secret store | Retrieve the one required secret | Cannot write/delete secrets |
| Upload client | One blob | Short-lived constrained upload | Cannot list unrelated objects |

App Configuration holds settings; Key Vault protects secrets, keys and certificates. A **secret** is confidential data; a **key** performs cryptographic operations; a **certificate** binds an identity to a public key. Rotation requires callers to use the intended new version, not simply creating an unused replacement.

A **SAS** delegates constrained Storage access; scope it by resource, operation, expiry and transport. Treat its URL as a credential. Prefer the appropriate identity-based design; when using SAS, understand the particular SAS type's revocation options. Microsoft Graph accesses Microsoft 365/directory resources through permission-controlled APIs; delegated and application permissions are not interchangeable.

**Changed condition:** a valid token receives denial. Check audience, expiry, tenant, assigned role/scope, delegated/app mode and resource firewall. Do not paste tokens into online decoders, screenshots or this repository. A role on the management plane does not automatically authorize all data-plane operations.

**Question:** “The app has a managed identity, so remove all role assignments.” **Solution:** incorrect. Managed identity removes your need to distribute that workload's password; it does not grant authorization. Keep an explicit least-privilege assignment and a negative test.

**Practice:** fill the permission table and annotate a fake token payload using invented values. Optional identity labs require permission to create registrations/assign roles; skip if unavailable. Expected result: authorized access succeeds and a deliberately out-of-scope access fails. Remove lab-specific role assignments, registrations, credentials and resources after verifying ownership.

**Gate:** explain sign-in versus authorization, predict two denials, and design secret rotation without logging the secret. Revisit B1 HTTP statuses and D2 data scope.

## D4 Connect services without coupling every failure

**Recall:** an HTTP timeout does not tell you whether the other side completed its work.

An **API** is an interaction contract. **API Management** is a gateway for exposing/documenting APIs and applying policies; the backend still implements business authorization. An **event** says something happened; a **message/command** asks for work. Event Grid routes event notifications; Event Hubs ingests partitioned event streams; Service Bus brokers business messages with queues/topics; Queue Storage provides simpler queueing.

**Read:** S10 labs 08–10; S22 API creation/documentation/access/policies; S23 filtering/retries; S24 partitions/consumer groups/checkpoints; S25 settlement/DLQ; S26 visibility/SDK.

**Worked flow:** client POST → API gateway checks token/rate policy → API saves book → message asks a worker to build a thumbnail → worker records completion. Publish a separate event “cover uploaded” for other subscribers. Use a stable operation ID; store the completed outcome so a repeated message does not send duplicate notifications. A successful receive is not the same as successfully completing business work.

Make a four-column paper trace: message ID, delivery attempt, side effect, acknowledgement. Simulate the worker crashing **after** writing the result **before** acknowledging. Delivery may happen again; the ID makes the handler **idempotent**, meaning repetition does not change the intended final effect.

APIM practice: describe an OpenAPI operation, backend route, token validation and throttling policy; test a valid request, invalid token and excessive rate. A subscription key alone is not a user's identity. For Event Hubs, simulate two consumers in different consumer groups reading independently; a checkpoint records progress, not deletion of a business message.

**Changed condition:** the thumbnail service stays down. Apply bounded retries, backoff and poison-message handling. Service Bus's DLQ preserves messages needing investigation; Queue Storage needs an application-level poison strategy/appropriate trigger behavior. Do not silently drop malformed work or loop forever.

**Question:** “We need independent analytics to replay a telemetry stream; choose a Service Bus queue because it deletes after completion.” **Solution:** the replay/independent-reader requirement points toward a retained event-stream design such as Event Hubs. Choose by semantics, retention and operational needs, not generic “both send data.”

**Practice:** paper queue/topic/stream cards; optional S10 lab 10 should produce and consume a synthetic message once in the happy path. On failure check send/receive roles, entity name, network and settlement. Clean up namespaces, subscriptions and supporting compute; keep no credentials.

**Gate:** justify all four service choices, explain duplicate handling, and diagnose a DLQ entry before resubmission. Recall the crash window next day.

## D5 Observe and investigate

**Recall:** a request can fail at the gateway, app, database or worker. More CPU is not a universal fix.

A **metric** is a numeric time series; a **log** is a recorded event; a **trace** connects operations across components. **Instrumentation** adds collection to code/runtime. A **span** records one operation within a distributed trace; a trace/operation ID correlates the path. **Availability tests** probe behavior externally; **alerts** notify on chosen conditions.

**Read:** S10 lab 11; S16 instrumentation/experiences; S33 filtering and `summarize`. Select the supported OpenTelemetry path for your language and hosting rather than mixing incompatible legacy SDK recipes.

**Worked incident:** after v2, requests take 3 seconds. On paper draw 50 ms gateway + 100 ms app + 2,850 ms database. First investigate the dependency and query pattern, not a random hosting upgrade. Compare before/after, request count, error rate and tail latency; a low mean can hide bad slow requests.

Practice this conceptual workspace-table query; names differ with the chosen data schema:

```kusto
AppRequests
| where TimeGenerated > ago(1h)
| summarize Requests=count(), Failures=countif(Success == false)
    by bin(TimeGenerated, 5m)
```

`where` selects rows, `summarize` aggregates, `bin` groups time windows. On a paper table with three successes and one failure in one bucket, the result is 4 requests and 1 failure. Check the actual table/schema first; telemetry is not guaranteed to appear instantaneously.

**Changed condition:** no logs appear. Check whether traffic exists, time range, destination/connection configuration, exporter/network access, sampling and ingestion delay. “No data” is not proof of no incident. Do not log request bodies, tokens, private prompts or personal data merely for convenience.

**Question:** an availability probe passes but users cannot sign in. Why? **Solution:** a probe of a public health endpoint does not test the authenticated journey. Design a safe, scoped synthetic check or correlated signals; never embed real-user passwords in tests.

**Gate:** write an incident timeline, one hypothesis, a falsifying check, an alert with an owner/action and a privacy/cost limit. Reproduce the query result from fake rows a week later.

## D6 Legacy developer capstone and revision checkpoint

**Recall without notes:** HTTP → compute → data → identity → messages → telemetry. Repair any missing arrow using the relevant earlier D stage.

**Build/simulate:** a private reading-list service with authenticated CRUD, cover storage, an asynchronous thumbnail worker, a gateway policy and correlated diagnostics. Keep a versioned design and tests, not only screenshots.

Required evidence:

1. Valid/malformed/unauthorized HTTP exchanges; scoped data access and concurrency conflict.
2. Hosting/image/revision decision and deployment rollback procedure.
3. Blob metadata and lifecycle decision; Cosmos key, consistency and change-feed decision.
4. Least-privilege table; configuration/secret separation; SAS and Graph use-or-do-not-use reasoning.
5. Queue replay and poison handling; contrast Event Grid and Event Hubs.
6. Trace-based incident investigation, alert and verified cleanup plan.

**Worked release:** v2 adds `category`. First add an optional field while v1 still reads old data, deploy code tolerating missing values, backfill carefully, then consider stricter validation. **Changed condition:** v2 deletes/renames a field v1 requires. A slot swap alone cannot recover lost data; design backward compatibility, a tested backup/restore strategy or roll-forward. Explain what data loss/recovery time is acceptable.

**Original review question:** can this portfolio earn retired AZ-204? **Solution:** no. It demonstrates selected skills, not a currently available exam or Microsoft's assessment. Keep the legacy mapping as a gap checklist, then choose current AI-200 or skills-only learning.

**Gate:** a second person should be able to follow your diagram, ask “what if this dependency fails?” and find your test evidence. On paper alone, mark deployment operations as simulated. Repeat the capstone explanation after another roadmap before A1.

## How AI-200 differs — make the choice explicit

| Topic | Legacy AZ-204 | Current AI-200 |
|---|---|---|
| Containers | Images, ACR, ACI, Container Apps | ACR Tasks, containerized App Service, Container Apps/KEDA, **AKS manifests and troubleshooting** |
| Data | Cosmos operations/consistency/change feed; Blob SDK/metadata/lifecycle | Cosmos **vector retrieval/RU optimization**, **PostgreSQL/pgvector**, **Azure Managed Redis** |
| Integration | APIM, Event Grid, Event Hubs, Service Bus, Queue Storage | Service Bus including DLQ/topics/subscriptions, Event Grid, Functions |
| Security/operations | User/app identity, SAS, Graph, Key Vault, configuration, Application Insights | Explicit secrets/configuration, **OpenTelemetry and KQL**; foundational identity remains operationally necessary |
| Language/role | General Azure application developer; audience expected experience | Explicit **Python**, containerized **AI back-end** development |

S01/S05 supply the actual objectives; a topic absent from the new list is **not** a claim it is useless or impossible to assess indirectly. AI-200 does not explicitly preserve every Blob/APIM/Graph/Event Hubs/ACI objective; old AZ-204 preparation alone also misses new AI data/orchestration work.

## A1 Python back end and container orchestration

**Re-entry recap:** a Python function transforms inputs; HTTP connects callers; an image packages code; a container runs it; a registry stores the image. Repeat B1 if any term is missing.

**Read:** S06 course overview, then these current self-paced slices:

1. [Container application hosting](https://learn.microsoft.com/en-us/training/paths/implement-container-app-hosting-azure/) (S34): registry/image management and ACR Tasks, then App Service containers/settings.
2. [Container Apps lifecycle](https://learn.microsoft.com/en-us/training/paths/deploy-manage-apps-azure-container-apps/) (S35): deploy → manage/revisions/diagnostics → scale/KEDA. Dynamic sessions are optional enrichment.
3. [AKS path](https://learn.microsoft.com/en-us/training/paths/deploy-manage-containers-azure-kubernetes-service/) (S36): planning/components/network concepts → application manifests/deployment → scaling. Its actual cluster project is optional and not automatically no-cost.

Use S28/S12/S27 for feature-specific reference. Reuse D1's App Service settings/secret-injection plan.

**Teach:** an **orchestrator** maintains desired running application state. In Kubernetes, a **Pod** runs containers; a **Deployment** manages replicas/updates; a **Service** offers stable access to selected Pods; a manifest declares that state in YAML. AKS manages Kubernetes infrastructure components, but you still own workload/security choices. Container Apps abstracts more orchestration; KEDA scales with event-driven signals.

Before manifests, decode **YAML** as indented structured configuration, **CPU** as processing capacity, **memory** as working space and a **port** as a numbered application endpoint on a host. A **virtual network/subnet** is a private address space/subdivision; **ingress** brings requests into a workload. Trace name resolution → allowed network path → correct port → listening app → dependency before troubleshooting a cluster.

**Worked manifest on paper:** Deployment `books`, two replicas, image `registry/books@sha256:<invented-digest>`, container port 8000, readiness probe `/health`, CPU/memory requests and limits. Service selects label `app: books` and forwards its service port to 8000. This is a specification exercise, not copy-paste deployment YAML.

Trace ACR Task build → immutable version → pull authorization → workload → readiness → service endpoint. In App Service, configure settings/secrets outside the image. In Container Apps, create a revision and deliberately choose traffic weights.

**Changed condition:** Pods are running but service calls fail. Check selectors, endpoint readiness, target port, app listening address, DNS/network rules and dependency logs. If a Pod cannot start, distinguish image-pull failure, invalid configuration and crash loops. If queue depth stays high, check scaler permissions/thresholds and downstream capacity before adding replicas.

**Question:** does a KEDA rule guarantee zero cost when idle? **Solution:** no. Scale-to-zero eligibility depends on the configuration; supporting services/storage/networking can still incur charges.

**Practice/gate:** annotate the manifest, show a failed label match, repair it and explain rolling recovery. Paper is the default. AKS is not a beginner “free lab”; defer real deployment until cost, quota, permissions and cleanup are explicitly reviewed.

## A2 AI data — vectors before vector databases

**Recall:** D2 documents versus blobs, index versus data, consistency versus authorization.

An **embedding** is a numeric representation of content; a **vector** is that ordered list of numbers; **similarity search** retrieves nearby vectors. An **index** accelerates lookup with storage/build/update costs. **RAG** retrieves relevant material and supplies it to a generation step; retrieval is not model training and does not guarantee truthful output.

**Read in order:** [Cosmos AI path](https://learn.microsoft.com/en-us/training/paths/develop-ai-solutions-azure-cosmos-db/) (S37): SDK/queries → vectors/change feed → optimization. Then [PostgreSQL AI path](https://learn.microsoft.com/en-us/training/paths/develop-ai-solutions-azure-database-postgresql/) (S38): schema/SQL/Python → pgvector → optimization; [the optimization module](https://learn.microsoft.com/en-us/training/modules/optimize-vector-search-azure-database-postgresql/) (S41) explicitly covers resource sizing and connection pooling. Finish [Managed Redis data/vector modules](https://learn.microsoft.com/en-us/training/paths/enhance-ai-solutions-azure-managed-redis/) (S39/S40). Redis event messaging is optional enrichment.

Use S13 concepts → vector policies → indexing → query/limitations; S14 extension/schema/operators; S15 feature/tier checks; S46 query plans as implementation references.

**Worked paper retrieval:** no AI-102 knowledge is assumed. Think of two-number vectors as points on graph paper. **Euclidean distance** is the straight-line separation: subtract matching coordinates, square each difference, add the squares, then take the square root (the nonnegative number whose square gives that sum).

For query vector `(1,0)`, book A `(0.9,0.1)` and book B `(0,1)`:

- Distance to A = `sqrt((1-0.9)^2 + (0-0.1)^2)` = `sqrt(0.01 + 0.01)` = `sqrt(0.02)` ≈ `0.141`.
- Distance to B = `sqrt((1-0)^2 + (0-1)^2)` = `sqrt(1 + 1)` = `sqrt(2)` ≈ `1.414`.
- Lower distance means nearer under this metric, so asking for the nearest **one** result selects A. Squaring prevents positive/negative differences from cancelling.

**Changed numbers — try before reading:** move the query to `(0,1)` but keep both books unchanged. Which wins? **Explained answer:** distance to A is `sqrt((0-0.9)^2 + (1-0.1)^2)` = `sqrt(0.81 + 0.81)` ≈ `1.273`; distance to B is `sqrt(0^2 + 0^2)` = `0`. B now wins. A result is near a particular query, not universally “best.” These invented two-dimensional values teach arithmetic, **not actual language-model quality**. Real vectors must use compatible model/dimensions; evaluate against expected results.

**Retrieval recall is not lesson recall.** Lesson recall means remembering what you studied. Retrieval **recall** measures how many of the relevant items a search found: `relevant items returned / all relevant items in the evaluated collection`. Decide relevance against a stated question using a checked answer set, independently of what the search happened to return. Apply the same user's authorization scope to the evaluated collection and results.

**Worked evaluation:** for a question about cloud costs, a human checks three authorized books: A and C answer the question; B does not. Search returns A and B. One relevant book was returned (A); two relevant books exist (A and C), so recall is `1/2 = 50%`, **not** `1/2 because two results were returned`. The total result count is instead the denominator for **precision**: relevant returned / all returned. It coincidentally also equals `1/2` here.

**Changed result — predict and explain:** return A, B and C instead. **Answer:** recall becomes `2/2 = 100%` because both relevant books were found; precision is `2/3` (about 67%) because B adds irrelevant material. Perfect recall does not mean every returned item is useful or that a generated answer is true. Separately, vector-index benchmarks may call overlap with an exact nearest-neighbor top-k result set “recall@k”; then that exact set is the stated denominator/reference, not a human relevance label. Record which definition you measured rather than mixing them.

**Cosmos slice:** use the Python SDK to model connection/query/point-read/error handling; define a vector path/dimensions and suitable index. A **Request Unit (RU)** measures request resource work. Compare point reads, partition-scoped queries and broad scans; observe RU and latency before changing indexing or consistency. Change-feed processing updates derived embeddings idempotently; account for deletions and source-version changes in the design.

**PostgreSQL slice:** a relational **table** contains typed columns/rows; a **primary key** identifies a row; a **schema** defines structure. Design `books(id, owner_id, text, embedding)` and parameterized, owner-filtered queries. The Azure extension is named `vector`, even though the project is pgvector. Explain vector indexes, recall/latency trade-offs, index-build/memory/storage costs and connection pooling (reuse bounded connections rather than reconnecting on every request). Compare resources using measurements, not “bigger is always better.”

**Redis slice:** cache-aside means look in cache → read source on miss → cache with expiry. A TTL is a time-to-live, not proof cached content is current. Explicitly invalidate/version cache entries when source data changes. For vector search, design a compatible vector field/index and check current tier/module support in S15; don't substitute an old Redis exam guide.

**Changed condition:** an unauthorized user's book is the nearest vector. Apply owner/tenant authorization filtering during retrieval; never rely on prompt instructions to hide it. Another retry: model dimension changes from N to M. Version embeddings/index policy and re-embed/reindex safely; do not mix dimensions and hope similarity still means the same thing.

**Question:** an approximate index is faster but misses an expected source. Is the answer “buy more CPU”? **Solution:** first evaluate recall versus a small exact baseline, filters, embedding quality, metric, index/query settings and workload; resources are only one hypothesis.

**Gate:** produce a query/result ledger, Cosmos RU experiment plan, PostgreSQL schema/index/connection design and Redis expiry/invalidation test. Define “no relevant source” behavior and a small set of correct/incorrect retrieval examples.

## A3 Resilient AI integration, secrets and telemetry

**Re-entry recap:** queue = requested work; event = fact; trigger = start; binding = data connection; secret = protected value; trace = connected operations. Retrieve D3–D5 before proceeding.

**Read:** [Integrate backend services](https://learn.microsoft.com/en-us/training/paths/integrate-backend-services-ai-solutions/) (S43), first three modules: Service Bus → Event Grid → Functions. Durable Functions/Web PubSub are optional extensions, not silently added exam requirements. Then [secrets/configuration](https://learn.microsoft.com/en-us/training/paths/manage-app-secrets-configuration/) (S44) and [observability](https://learn.microsoft.com/en-us/training/paths/observe-troubleshoot-apps/) (S42). Use S25/S23/S11/S21/S30/S16/S33 for exact API/schema reference.

**Worked workflow:** accept a synthetic document → queue an indexing job → Function validates it → create embedding through a mocked model boundary → store it → publish “indexed” event. A Service Bus topic gives independent subscribers their own work stream; an Event Grid filter routes the relevant event types. Link the ingest request, queued job and storage call with correlation information. Keep private prompts/documents out of logs.

On paper list three failures: transient service timeout, permanently invalid input, valid operation redelivered. Assign respectively bounded backoff, dead-letter investigation, and idempotent result reuse. A DLQ is not a retry engine; investigate the reason before redriving. Ensure Functions trigger/binding configuration names match the intended resource, and test deployment-time settings as well as pure functions.

**Secrets slice:** rotate the mocked model credential; make retrieval fail gracefully if permission is revoked. Store ordinary settings separately, and ensure the running revision actually reloads the required change.

**Telemetry slice:** create spans for ingest, embedding, query and persistence; record durations/status and safe correlation identifiers. Write a KQL query counting failures by operation/time using the **actual table schema**; use D5's fake rows for no-cost practice.

**Changed condition:** embedding retries cost more and produce duplicate data. Add a content/version operation ID and persisted status, bounded retry/time budget, observability and a recovery policy. Do not claim exactly-once end-to-end effects from a broker feature alone.

**Question:** does storing a key in Key Vault solve secret leakage if code prints it? **Solution:** no. Storage, access, runtime handling, log redaction and rotation are separate controls.

**Gate:** trace two success paths and three failure paths, show a malformed-message investigation and a no-secret telemetry sample. Real implementation is optional; do not relabel a simulated Function/SDK call as deployed.

## A4 Current AI-200 capstone and assessment decision

Build/simulate a **private semantic reading assistant** using synthetic text:

1. Python API with validated requests, typed error handling and tested business functions.
2. Containerized deployment design for App Service and Container Apps; a separate AKS manifest/troubleshooting exercise; ACR image version and Task build plan.
3. Cosmos SDK/query/change feed/vector plan; PostgreSQL typed schema, vector search, indexing, resource-sizing and connection tests; Redis caching/invalidation/vector-index design. These may be separate focused experiments, not three unnecessarily paid databases in one app.
4. Service Bus work/topics/DLQ, Event Grid routing/retries, Functions trigger/binding/deployment.
5. Secret rotation/configuration, OpenTelemetry trace and KQL diagnosis.

**Worked evaluation:** five synthetic queries, expected source IDs, an intentionally irrelevant query and a cross-owner query. Record retrieved IDs, relevance, latency and resource-work observations. **Changed-condition retry:** delete a source and invalidate its cache/derived representation; prove it does not remain an authorized answer source. Define recovery if indexing partially fails.

**Original question:** is a polished generated answer enough evidence? **Solution:** no. You need correct authorized retrieval, defensible evaluation, failure handling, deployment/security knowledge and practical troubleshooting. Fluency can conceal a wrong source.

**Credential decision:** re-read S04/S05; use the **current AI Skills Navigator assessment linked from S04**, then explain why each wrong answer was wrong and map it to a concrete repair task. A practice score is not a guarantee. Confirm current exam availability, format, identification, accommodations, local price, retake policy and scheduling conditions only when you elect to book. No AZ-204 booking or automatic upgrade is implied.

## Optional-cloud safety contract — applies to every lab

Default to the paper trace if any item is unknown:

- Confirm an authorized personal/training subscription and the minimum roles; do not use a production or employer tenant casually. This roadmap does not create accounts or authorize changes.
- Read the **complete** selected official lab first. Inventory compute plans, storage, databases, registries, monitoring, identities and external dependencies. Check current region/SKU/runtime support and the live pricing estimate.
- Set a personal spend ceiling and an end-of-session reminder; inspect actual usage. **Budgets do not stop consumption** and cost data/alerts can lag (S45). Do not assume a sandbox, trial eligibility, free tier or free quota.
- Use synthetic data, least privilege and short-lived/secretless access where supported. No sample shared passwords, public secrets, “allow all networks” shortcuts or production tokens.
- Write the expected result and one negative test **before creation**. On failure, inspect logs/settings/identity/network; stop rather than repeatedly provisioning more resources.
- Clean up only the exact lab-owned resources after verifying their contents. Include hosting plans, registries, databases, storage, monitoring workspaces, public IP/disks/network artifacts where applicable, role assignments and app registrations outside the resource group. Deleting an app alone may leave billable dependencies.
- Re-open the resource inventory and billing views later to check for leftovers/lag; remove local secret files and revoke temporary credentials. Document what was deleted and any retained dependency. Cleanup does not retroactively erase charges.

## Official objective crosswalk

Each row below represents **one measured-objective bullet**, paraphrased to avoid reproducing an entire study guide. “Section” points to a teaching/practice stage above; “read” identifies the corresponding official resource in [SOURCES.md](SOURCES.md). Treat each row as an evidence task: explain → simulate → implement when authorized → troubleshoot → delayed recall. Subitems in a bullet remain part of that row, not optional omissions.

### Legacy AZ-204 — S01, skills measured January 14, 2026

| ID | Objective scope | Section | Read |
|---|---|---|---|
| L01 | Create/manage container images | D1 | S10 lab05; S28 |
| L02 | Publish image to ACR | D1 | S10 lab05; S28 |
| L03 | Run containers in ACI | D1 | S10 lab05; S29 |
| L04 | Build with Container Apps | D1 | S12 |
| L05 | Create App Service web app | D1 | S10 lab01; S17 |
| L06 | Configure diagnostics/logging | D1, D5 | S17; S16 |
| L07 | Deploy code and containers | D1 | S10 labs01/05; S17 |
| L08 | Configure TLS, API settings and service connections | D1, D3 | S17 |
| L09 | Implement autoscaling | D1 | S17 |
| L10 | Configure deployment slots | D1, D6 | S17 |
| L11 | Create/configure Function app | D1 | S10 lab02; S11 |
| L12 | Input/output bindings | D1 | S11 |
| L13 | Data-operation, timer and webhook triggers | D1 | S11 |
| L14 | Cosmos container/item SDK operations | D2 | S10 lab04; S19 |
| L15 | Choose consistency per operation | D2 | S19 |
| L16 | Change-feed notifications | D2 | S19 |
| L17 | Blob properties/metadata set/retrieve | D2 | S10 lab03; S18 |
| L18 | Blob data SDK operations | D2 | S18 |
| L19 | Storage policies/lifecycle | D2 | S18 |
| L20 | User auth with Microsoft identity platform | D3 | S10 lab06; S20 |
| L21 | User/app auth with Entra ID | D3 | S20 |
| L22 | Create/implement SAS | D3 | S32 |
| L23 | Microsoft Graph interaction | D3 | S31; S20 |
| L24 | Secure configuration with App Configuration/Key Vault | D3 | S10 lab07; S21; S30 |
| L25 | Code using Key Vault keys/secrets/certificates | D3 | S21 |
| L26 | Managed identities | D3 | S21; S20 |
| L27 | Analyze metrics/logs/traces | D5 | S10 lab11; S16 |
| L28 | Availability tests and alerts | D5 | S16 |
| L29 | Instrument app/service with Application Insights | D5 | S16 |
| L30 | Create APIM instance | D4 | S10 lab08; S22 |
| L31 | Create/document APIs | D4 | S22 |
| L32 | API access configuration | D4, D3 | S22 |
| L33 | API policies | D4 | S22 |
| L34 | Event Grid solutions | D4 | S10 lab09; S23 |
| L35 | Event Hubs solutions | D4 | S24 |
| L36 | Service Bus solutions | D4 | S10 lab10; S25 |
| L37 | Queue Storage solutions | D4 | S26 |

Domain weights in S01: compute 25–30%; storage 15–20%; security 15–20%; monitoring/troubleshooting 5–10%; integration 20–25%. These are **historical exam allocations**, not recommended beginner study-time percentages.

### Current AI-200 — S05, fetched 2026-12-12

| ID | Objective scope | Section | Read |
|---|---|---|---|
| A01 | ACR image build/store/version/manage | D1, A1 | S34; S28 |
| A02 | ACR Tasks build/run | A1 | S34; S28 |
| A03 | Containerized App Service with environment variables/secrets | D1, D3, A1 | S34; S44; S17 |
| A04 | Container Apps deployment, environments and revisions | A1 | S35; S12 |
| A05 | Container Apps KEDA event scaling | A1 | S35; S12 |
| A06 | AKS application deployment/management via manifests | A1 | S36; S27 |
| A07 | AKS/Container Apps logs, events, end-to-end connectivity troubleshooting | A1 | S36; S35; S27 |
| A08 | Cosmos NoSQL SDK connection/query | D2, A2 | S37; S19 |
| A09 | Cosmos query/RU optimization using index/consistency choices | A2 | S37; S13 |
| A10 | Cosmos embeddings/vector semantic retrieval | A2 | S37; S13 |
| A11 | Change-feed processor for inserted/updated items | D2, A2 | S37; S19 |
| A12 | PostgreSQL SDK connection/query | A2 | S38 |
| A13 | PostgreSQL schema, tables, data types and indexing | A2 | S38; S14 |
| A14 | PostgreSQL query latency/pgvector compute index optimization | A2 | S41; S46 |
| A15 | Vector-workload compute/memory/storage configuration | A2 | S41 |
| A16 | PostgreSQL embedding storage/search, semantic retrieval, metadata-filtered RAG | A2 | S38; S14 |
| A17 | Connection throughput/latency optimization | A2 | S41 |
| A18 | Managed Redis operations, caching, expiry/invalidation | A2 | S39; S15 |
| A19 | Redis vector indexing/similarity search | A2 | S40; S15 |
| A20 | Service Bus back-end work, DLQ, messages/topics/subscriptions | D4, A3 | S43; S25 |
| A21 | Event Grid workflows, filters/custom events/retries | D4, A3 | S43; S23 |
| A22 | Serverless APIs with triggers/bindings | D1, A3 | S43; S11 |
| A23 | Configure/deploy Function apps | D1, A3 | S43; S11 |
| A24 | Key Vault secret retrieval/rotation | D3, A3 | S44; S21 |
| A25 | App Configuration settings storage/retrieval | D3, A3 | S44; S30 |
| A26 | OpenTelemetry distributed tracing SDKs | D5, A3 | S42; S16 |
| A27 | KQL log/metric analysis | D5, A3 | S42; S33 |

Domain weights in S05: containerized solutions 20–25%; AI data 25–30%; service integration 20–25%; security/monitoring/troubleshooting 20–25%. All **37 legacy + 27 current measured-objective bullets** are mapped; the audience profiles remain prerequisite expectations, not measured-bullet substitutes.

**Coverage is not mastery.** Some reference pages lead to feature-specific articles; follow the mapped topic and produce evidence. If a row cannot be explained and retried under a changed condition, keep it open regardless of how many links you have read.
