# Workstreams, issues and the Project

[Library](../../README.md) | [Local TODO index](../../TODO/00_INDEX.todo)
| [Project21](https://github.com/users/Zanark/projects/21)

The owner explicitly requested a Project and appropriate TODOs on
December 13, 2026. This supersedes the earlier repository-specific instruction
that a Project was unnecessary. The Project retains its default private
visibility; this repository and its six workstream issues are public.

## What is synchronized

The six numbered finite workstreams each have one real repository issue
and one Project item containing that issue. Stable IDs, paths, exact issue
URLs and item/field IDs are recorded in
[`TODO/github-sync-state.json`](../../TODO/github-sync-state.json).
The index and perpetual development ledger are navigation/history, not
feature issues.

Workstreams01-05 cover the completed Google/browser adoption. Workstream07
adds visual roadmaps as issue6 in the same Project;06 remains the perpetual
ledger, not a feature issue. Numbers are stable and are not renumbered to
match issue numbers.

Local workstreams are the source of truth for managed descriptions. Their
eight required fields separate purpose, tasks, dependencies, acceptance and
actual completion evidence. An authored guide, independent agent review,
passing test, successful push, live deployment and human acceptance are
different outcomes.

## Actual status mapping

| Local condition | Issue state | Existing Project Status |
|---|---|---|
| Pending or explicitly deferred | Open | Todo |
| In progress or awaiting bounded review | Open | In Progress |
| Complete with the stated evidence | Closed, completed | Done |
| Blocked | Open | Retain its stage and state the blocker in the description |

These are the Project's actual options, not a promise of custom Backlog,
Review or Blocked columns. No new fields or statuses are required.

## Updating without duplicates or lost notes

Synchronization is **manual and milestone-driven**; there is no installed
daemon, scheduler or two-way sync service. Update the local workstream,
inspect its existing issue and item, mirror the public-safe description,
align issue state and Project Status, then read all three back.

The issue body begins with `certzdesk-workstream: <stable-id>` inside a
Markdown comment and links the canonical local file through its repository
URL. It mirrors the workstream except for the self-referential `Issue:`
backlink. Before replacing a body, compare it with the last known source;
preserve human-authored changes and comments. If edits conflict, leave the
remote text unchanged until reconciled rather than using last-writer-wins.
Retries use the stored issue/item identities, not another create operation.

Never mirror private continuity, raw chats, credentials, learner personal
data or unreviewed research dumps. Approved GitHub credentials are discovered
through the development manual's existing runner, never embedded in this
repository or Pages workflow. Do not change global identity or authentication.

### Reproducible conflict baseline

Each mapping stores `last_verified_body_sha256` only after a successful
remote equality readback. Hash the complete issue body as UTF-8 with LF line
endings and trailing whitespace removed, including its marker/source link
but excluding the local `Issue:` backlink. Before another write, fetch the
remote body: it must match that saved hash or already equal the intended
new body. Otherwise stop for reconciliation and preserve the remote edit.
After a successful update, read back body, issue state and item status before
advancing the baseline. This is a manual conflict guard, not an atomic
two-way synchronization guarantee.

## Deliberate deferral

Books and development-journal PDF production are **deferred by the owner
until a later request**. Existing Markdown teaching and narrative remain
maintained. A future book request is not silently activated by this board.
