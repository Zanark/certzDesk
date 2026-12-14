# Workspace administration — preserve people, permissions and evidence

[Credential/fees](README.md) · [Primary sources](SOURCES.md)

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

**Excluded research - outside the reviewed catalogue.** Partial public objective map: source-truncated section6.3 prevents complete subordinate-objective verification; not evidence that the credential is retired.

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
    R01["0. First principles and returning-reader recovery"]
    R02["Complete official objective map"]
    R03["S1. Worked fictional fixture — Birch Studio"]
    R04["S2–S3. Explain settings by their failure modes"]
    R05["S4–S5. Changed-condition retry"]
    R06["Cumulative mixed-stage exercise"]
    R07["Questions, answers and revision"]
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
    R07 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#0-first-principles-and-returning-reader-recovery"
    click R02 "#complete-official-objective-map"
    click R03 "#s1-worked-fictional-fixture--birch-studio"
    click R04 "#s2s3-explain-settings-by-their-failure-modes"
    click R05 "#s4s5-changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#questions-answers-and-revision"
```

**Text route and direct section links:**

1. [0. First principles and returning-reader recovery](#0-first-principles-and-returning-reader-recovery)
2. [Complete official objective map](#complete-official-objective-map)
3. [S1. Worked fictional fixture — Birch Studio](#s1-worked-fictional-fixture--birch-studio)
4. [S2–S3. Explain settings by their failure modes](#s2s3-explain-settings-by-their-failure-modes)
5. [S4–S5. Changed-condition retry](#s4s5-changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Questions, answers and revision](#questions-answers-and-revision)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## 0. First principles and returning-reader recovery

A **domain** is an organization's internet name; verifying ownership is separate
from routing mail. A user account has identity, licenses and data. A group can
distribute mail or authorize a set of people. An **organizational unit (OU)** is
a hierarchy for applying settings; it is not interchangeable with every group.
A Shared Drive's organizational ownership differs from a user's My Drive.

**SSO** (single sign-on) delegates sign-in to an identity provider (**IdP**);
SAML is an identity-federation protocol. SSO does not automatically migrate mail,
provision licenses or assign correct permissions. **2SV** is two-step verification.
An administrative role grants specific management powers; Super Admin is not the
default role for a help-desk operator.

DNS maps names to records: **MX** selects mail servers, **SPF** lists permitted
senders, **DKIM** signs mail, and **DMARC** evaluates alignment/policy using
SPF/DKIM results. Passing SPF alone is not always aligned DMARC.
**DLP** means data loss prevention: detect sensitive content and take a configured
action. **eDiscovery** is lawful search/preservation/export for investigations.
A Vault hold preserves matching data; it is not a general-purpose backup.
A **HAR** file records browser network exchanges and can contain secrets; use
synthetic/redacted evidence, never upload raw user sessions by default.

Recovery check: an employee leaves during a legal hold. Expected: block access,
preserve the legally required identity/data/license relationship, transfer work
as authorized and consult the retention policy; do not delete the account merely
to remove sign-in. If unclear, separate **access**, **ownership**, **license** and
**retention** as four columns before continuing.

## Complete official objective map

All7pages of the linked guide were read. Approximate domain weights are preserved.
Each numbered row maps the subordinate considerations to a study stage/artifact;
edition availability and actual console behavior still require verification.

**Partial-source hold:** all26numbered objective IDs are represented, but the
official6.3audit-report bullet is incomplete. Its missing scope cannot be mapped
or declared covered; the Workspace map remains partial at that point.

| Official scope | Subordinate topics → learning artifact |
|---|---|
| 1. Accounts/domains/Directory ~20% | **S1** identity and organization plan. |
| 1.1 User lifecycle | Migration/tool choice, manual/automated provisioning/deprovisioning, third-party IdP/SAML, Directory Sync/GCDS, attributes/aliases/passwords, delete/suspend/restore/archive, Drive transfer, licenses → joiner/mover/leaver matrix. |
| 1.2 OUs | Hierarchy/design practices and management of users/objects → OU diagram and inherited-setting tests. |
| 1.3 Groups | Distribution lists, Collaborative Inbox, dynamic/security groups and settings → membership/manager/posting policy. |
| 1.4 Domains | Verify primary/secondary domains and aliases → verification versus mail-routing checklist. |
| 1.5 Buildings/resources | Bulk rooms/buildings, booking resources/permissions, accessibility/capacity features → room/resource fixture. |
| 2. Core services ~23% | **S2** collaboration settings with least exposure. |
| 2.1 Gmail | MX/routing, content compliance, spam/phishing/malware/gateways/allow-deny lists, attachment limits, forwarding/POP/IMAP, SPF/DKIM/DMARC, migration/delegation, footers/quarantine → mail trace and test headers. |
| 2.2 Drive/Docs | Default/external sharing, trust rules, target audiences, templates, Shared Drives, storage quotas, desktop client, ownership, labels/offline → file-access matrix. |
| 2.3 Calendar | Resource calendars/bookings/delegation, primary/secondary internal defaults, team calendars, external sharing, event transfer, unknown invitations → room booking/visibility cases. |
| 2.4 Meet | OU/service enablement, safety, video quality, recording/transcription/notes → role/edition-aware meeting policy. |
| 2.5 Chat | Service/OU enablement, history/spaces/external domains/moderation, invites/apps → internal/external conversation contract. |
| 2.6 GenAI | Data privacy, Gemini enablement by OU, Workspace extensions, usage reports → authorized pilot and data-boundary review. |
| 2.7 Development | AppSheet versus Apps Script automation and AppSheet enablement → bounded automation proposal. |
| 3. Governance/compliance ~15% | **S3** classify and preserve data lawfully. |
| 3.1 Vault | Archived-user licenses, retention/holds/rules, search/export/location/audit → hold-versus-expiry decision table. |
| 3.2 DLP | Gmail/Chat/Drive differences, content detectors/regex, actions/scope/notifications → detect-only pilot plus false-positive case. |
| 3.3 Trust rules | OU/group/domain/user and visitor/external allow/block → exception with explicit scope/expiry. |
| 3.4 Storage/export | Takeout controls, Data Export, geographic location, regulatory settings → authorized export/location plan. |
| 3.5 Classification | User/default/DLP/AI labels for files/messages → label vocabulary and enforcement tests. |
| 4. Security/access ~20% | **S4** delegated administration and investigation. |
| 4.1 User access | Password/recovery/2SV methods including passkeys, context-aware access, users/groups policies, predefined/custom roles and session signout → role matrix and lockout recovery. |
| 4.2 Audit/security | Audit/investigation tools, security center/health, activity rules/alerts → event timeline and finding. |
| 4.3 Apps | Marketplace allowlist, Workspace/Play apps, third-party SSO, additional services and connected-app removal → app access/revocation register. |
| 5. Browsers/endpoints ~10% | **S4** device policy, separate from account deletion. |
| 5.1 Mobile | Basic/advanced/third-party management choice, basic policies, company/BYOD visibility, leaver offboarding → device-scope and wipe-approval plan. |
| 5.2 Chrome | Enrollment, offline/update settings, OU/group extension/app allow/block/force-install → staged browser policy and rollback. |
| 6. Troubleshooting ~13% | **S5** observe before changing controls. |
| 6.1 Diagnose | Admin audit logs, error/pattern interpretation, status dashboard, mail-policy remedies → incident hypothesis/evidence table. |
| 6.2 Resolve | Accounts/passwords/2SV/service access; Email Log Search/headers/Toolbox/filters; Calendar sync/sharing/free-busy; Drive permissions/desktop/deletion/offline; Meet quality/access → one symptom, isolated cause, retest. |
| 6.3 Reports | App usage, storage, audit reports, device activity → scoped usage/health dashboard. The source bullet “Using the audit reports to check” is incomplete; no missing text is invented here. |
| 6.4 Support | Repro steps/log types/known issues/HAR, support-case practices, updates/status/release calendar → redacted escalation bundle. |

## S1. Worked fictional fixture — Birch Studio

Company rule: only Employees can share internally; Contractors cannot share
externally. No external sharing is permitted without a named, approved exception.
Legal-held records must remain preserved. A help-desk operator can reset ordinary
user passwords but cannot change retention or grant Super Admin.

```text
users:
alice@birch.example | Employees | active | manager=maya
ben@birch.example   | Contractors | active | contract_end=Dec15
cora@birch.example  | Employees | leaving=Dec13 | legal_hold=H9
documents:
D1 | owner=cora | label=confidential | location=MyDrive | external=no
D2 | owner=organization | label=public-draft | location=SharedDrive | external=no
groups:
staff | alice,cora | internal posting only
support | alice | delegated help-desk role
resources:
R1 | room=Oak | capacity=6 | accessible=yes | booking=staff
requests:
T1 ben requests D1 access
T2 alice asks to invite vendor@outside.example to D2
T3 manager asks to delete cora immediately
```

Walk it: T1 is not authorized by membership or business need, so hold for owner/
policy approval, not “add everyone to staff.” T2 needs an explicit sharing exception;
the label “public-draft” alone grants no permission. T3: suspend sign-in/revoke
sessions as approved, preserve H9 data and required licensing, transfer D1's
operational ownership to authorized maya where supported, and record each step.
Do not delete Cora or remove a required Vault license blindly. Shared Drive D2
does not need Cora-to-Maya ownership transfer.

OU design can separate Employees and Contractors, with explicitly tested inherited
service settings. Groups handle staff membership and delegated duties. Assign
Alice User Management-style limited powers as appropriate, not blanket Super Admin.
RoomR1's booking permission and free/busy visibility are separate settings.

## S2–S3. Explain settings by their failure modes

A missing MX route causes delivery failure even when an account exists. A blanket
spam allowlist can solve one symptom while increasing risk; inspect delivery
logs and authenticated headers first. Fictional mail trace:

```text
M1 | from=billing@birch.example | SPF=pass for relay.example
   | DKIM=pass d=birch.example | DMARC=pass via aligned DKIM
M2 | from=billing@birch.example | SPF=pass for relay.example
   | DKIM=fail | DMARC=fail (no aligned passing identifier)
```

Expected: M1 has an aligned passing signature; M2's SPF pass does not prove sender
alignment. Investigate configuration and authorized relays rather than disabling
DMARC for the entire domain. These are synthetic outcomes, not a live DNS test.

Vault exercise: fictional default retention365days, no custom rules; itemD3 is
400days old and under H9, itemD4 is400days old with no hold. Expected: preserveD3;
D4 is eligible under the configured expiry process, not proof it is instantly
irrecoverable at second365days. The inspected Vault documentation warns that
purge timing varies and holds override retention. Check all applicable custom
rules, owner/collaborator semantics and license requirements before acting.

DLP can identify sensitive content; Drive trust rules constrain who can share.
Test both allowed and denied documents: a false-positive detector must not be
“fixed” by opening sharing for all Contractors. Gemini usage should be piloted
with approved data/edition controls and audited access, not inferred safe from
the word “enterprise.” Apps Script suits code-based automation; AppSheet can
support low-code app workflows, with service enablement and data permissions checked.

## S4–S5. Changed-condition retry

**Explicit new exception E4:** Alice may share **D2 only**, view-only, with
vendor@outside.example for seven days, approved by the data owner. Contractor and
confidential-document rules stay unchanged. Expected: T2 now proceeds with that
specific approved scope/expiry; T1 remains held, T3 remains preservation-first.
Do not move Ben into Employees, relax the entire Shared Drive indiscriminately
or treat E4 as permission to share D1.

New evidence: Ben's BYOD phone was used for work and his contract endsDec15.
Write a device-specific offboarding plan: revoke work access/managed work data
where supported and authorized; do not wipe personal contents by default.
Enroll/update browser policies in a pilot OU before broad enforcement, with a
tested administrator recovery path so a bad 2SV/context rule does not lock out
every admin.

## Cumulative mixed-stage exercise

At09:00 Alice cannot send mail; Ben can still open cached work content after signout;
Cora's manager again requests deletion; Meet complaints affect one office only.
Supplied observations:

```text
mail: last MX change08:55; M1 sent08:50; M2 sent09:01
account: alice active, license assigned, password login succeeds
device: ben signed_out=yes, offline_file_cached=yes
hold: H9 active, not released by legal
meet: Oak office packet_loss=8%; remote staff packet_loss=0.2%
```

Expected bundle:

1. Check status and Email Log Search/headers/DNS change first; successful login
   rules out neither mail routing nor sender authentication. M2 needs aligned
   auth investigation. Do not force organization-wide password resets as a mail fix.
2. Signout is not evidence that local cached files were erased. Confirm managed
   device capabilities and authorized work-data removal/offline policy.
3. Preserve H9. A repeated manager request is not legal authority to remove a hold.
4. Use Meet quality/network evidence for the affected office. A global average
   cannot justify saying Oak is healthy; isolate local network conditions first.
5. Escalate with timestamps, affected scope, settings diff, sanitized logs,
   reproduction and current status. Redact HAR credentials before sharing.

## Questions, answers and revision

- Is Vault a backup for all user mistakes? **No.** Its legal retention/search
  semantics, licensing and deletion behavior differ from backup/recovery.
- Does SSO automatically remove old sessions/third-party tokens? **Do not assume it.**
  Inventory and revoke each access path under the offboarding policy.
- Can a file label grant external access? **No.** Classification informs controls;
  authorization and the approved exception still govern.
- Are all blueprint features available in Business Plus? **Not established.**
  The page recommends Business Plus experience plus Enterprise feature knowledge;
  verify the specific feature/edition before planning a tenant lab.

Day1: reconstruct the four-column access/ownership/license/retention matrix.
Day7: solve E4 and mail traces from blank paper. Day30: rehearse the cumulative
incident with one changed observation and explain which hypothesis changes.

Suggested stages: weeks1–2 identity;3–4 core services;5–6 governance;7–8 security/
endpoints;9–12 troubleshooting and lawful practical experience. For every objective,
retain an explained setting choice, expected deny case and recovery step.
Paper work is not console competence, exam clearance or a reason to create a paid
tenant. No domain registration, tenant edit, user-data collection or enrollment
is required by this route.
