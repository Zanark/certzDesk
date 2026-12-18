# Resume from a fresh clone

You need the **full Git repository**, not only the context ZIP or a source ZIP.
The public project can continue without the old computer's checkout or chat;
private originals listed in README are not included.

## 1. Discover the handoff

Root `AGENTS.md` points here. Read this guide, README, STATE, MEMORY and JOURNAL,
then `site/README.md`, `TODO/00_INDEX.todo` and the relevant workstream.
`CONTEXT-BACKUP.zip` is a single-file copy of these five continuity documents.
Its source files stay readable without extraction or special installed skills.

## 2. Reconstruct the environment

Install Git, Python 3.12 or 3.13 and Node.js. The hosted workflow uses Python3.12;
Python packages are pinned in `site/tools/requirements-site.txt`.
No external database, secret, paid API, machine-local helper or JavaScript
package installation is needed for the static build/core tests.

On Windows, choose a **short checkout path** such as `C:\dev\certzDesk`.
Deep session/user-profile paths can exceed MAX_PATH in the real-corpus test's
temporary nested source tree. No registry/global long-path change is required.
For the complete local Windows suite, install Microsoft Edge normally; tests
use `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe`.

In PowerShell, from a short parent directory of your choice:

```powershell
git clone https://github.com/Zanark/certzDesk.git
Set-Location certzDesk
git log -1 --format="%H %s"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-cache-dir -r site\tools\requirements-site.txt
.\.venv\Scripts\python.exe -m pip install --no-cache-dir -r site\tools\requirements-report.txt
.\.venv\Scripts\python.exe -m unittest discover -s site\tests -v
.\.venv\Scripts\python.exe site\tools\build_catalog.py --check
.\.venv\Scripts\python.exe site\tools\prepare_badges.py --check
.\.venv\Scripts\python.exe site\tools\build_roadmap_flows.py --check
.\.venv\Scripts\python.exe site\tools\build_site.py --ref HEAD
.\.venv\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1 --directory site\_site
```

Open `http://127.0.0.1:8000/`. Stop your server with Ctrl+C.
The existing report dependency manifest also pins Playwright1.61 and PyMuPDF.
It is needed for the complete local suite above: some browser tests skip when
Playwright is missing, but others import it directly when Edge is present.
Do not assume the whole suite skips safely. It adds development/test tools,
not website runtime dependencies. Non-Windows/absent-Edge browser skips are not
browser qualification; use the documented Windows environment for that coverage.
Node-backed tests require the actual `node` executable. Full history is mandatory
for historical artwork lineage; do not use `--depth 1`.

The build reads committed blobs. Uncommitted edits will not change `--ref HEAD`
output. Fixture tests cover working changes; commit an exact reviewed candidate
before qualifying its generated release. Do not deploy just to preview.
The virtual environment is disposable and should remain ignored.

## 3. Smoke and continue

Verify library/FREE/cases and one real roadmap open, with local artwork and
193/46 catalogue counts. Fresh achievements show only the documented owner
self-report baseline, not a new visitor's earned credentials.

Continuation rehearsal: locate `site/tour.js`'s FREE step and explain why it
targets `.library-help`, not its summary; locate `collection.js`'s library
IntersectionObserver and explain why offscreen images replace model planes.
Then identify the two incomplete research workstreams from STATE and their
permission boundary. This checks handoff usability without mutating achievements,
starting a crawler or inventing a feature.

For later editing, follow the selected workstream's acceptance criteria,
targeted tests and publication scope. A full core suite/committed build is not
a replacement for actual browser checks when UI behavior changes.

## 4. GitHub operations after recovery

Git reads/clones are public. Authenticate normally for writes, verify account
and effective author/committer identity, and use only intended public paths.
Do not import old credentials, host inboxes, private root history or permissions.
`TODO/github-sync-state.json` retains exact issue/item identities and body
conflict baselines; `site/docs/GITHUB_TRACKING.md` explains guarded manual sync.

`.github/workflows/pages.yml` publishes main automatically on an authorized
push. Publication is a separate action, not implicit authority from this guide.
Use normal fast-forward Git, verify the expected remote parent immediately before
pushing, watch the exact resulting Actions run and verify actual remote bytes.

## 5. Restore proof and limits

On December18 a separate full HTTPS clone of source9db61c9 independently
verified all1183 public Git blobs and the archive's five canonical members.
Fresh pinned dependencies, generator checks, the committed911-file build,
HTTP library/FREE/cases/AZ900-roadmap and the continuation exercise succeeded.
The complete102-case cold run produced101passes and one stale legacy help test.
That scenario used old paragraph selectors and tried clicking controls covered
by the enlarged native popover. Its corrected entire scenario passes using the
actual help-panel, verified outside gutter and visible in-help tutorial control;
no force-click, product assertion or OS-setting workaround was used.
The corrected scenario is independently fetched and passed at sourcef57a6ea,
not copied from the old working checkout into the restore.
The original failed run is retained, not relabelled as a full green run.

Workstream40/issue39 records public recovery and the separately verified local
ordinary-file backup. The latter is outside the checkout/native session folder,
not on GitHub: keep it to recover held originals and private context/Git history.
Use its included standard-library Python restore helper and private verification
receipt. The public clone alone does not contain those files. That same-drive
backup protects folder deletion, not computer/drive failure; external native
chat/browser state and Windows ACL/ADS restoration are not claimed.
No loss is accepted and no directory deletion is performed by these instructions.

The final private manifest preserves19,566ordinary files/691,295,631logical
bytes. When the owner also designated the independent clone and original
backup directory for deletion, the complete recovery package was copied and
hash-verified in the separately designated durable project home, outside all
three paths. A fresh source inventory found no changes since the proven
snapshot, and a full-history public checkout was recreated in that home.
Use that package's current-location receipt and README, not historical
absolute paths embedded in older proof. Its canonical context overlay contains
only late owned updates; full private restoration requires the archived
foundation as well. This public GitHub edition deliberately remains narrower.
