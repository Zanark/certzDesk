# certzDesk static website

The site publishes a **committed snapshot**, not the current working tree.
Run from the repository root:

```powershell
python tools\build_site.py --ref HEAD
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open `http://127.0.0.1:8000/`. An exact commit SHA or tag can replace `HEAD`.
The selected ref must already contain the website assets and the existing
`tools/build_catalog.py` contract. Uncommitted website changes are exercised
by the isolated fixture tests, not silently substituted into a release build.

The sole Python dependency is pinned in `tools\requirements-site.txt`.
If Python reports a missing Markdown module, install with
`python -m pip install -r tools\requirements-site.txt`.
There is no JavaScript package manager or external asset dependency.

## Validation

```powershell
python -m unittest discover -s tests -p test_site.py -v
```

Tests create and remove a synthetic Git fixture and an allowlisted real
committed-corpus rehearsal under `tests\`.
Their fixture-only commits never touch this checkout's index, branches or refs.
When Node.js is available, the same command executes the actual filter predicate.
CI requires Node.js (available on GitHub's Ubuntu runners); tests fail in CI if
it is absent. Browser visual/accessibility acceptance is a separate review, not
proved by generator tests.

## Publication boundary

- Read only regular Git blobs at the resolved commit. Symlinks, submodules,
  ignored files, dirty edits and untracked drafts cannot become inputs.
- Admit manifests only through `data/catalogue-release.json`; reuse the
  selected ref's validator, release deferrals, enums and Decimal INR rules.
- Render only those credentials' README/ROADMAP/SOURCES trios, provider-level
  navigation trios, and the explicit `PUBLIC_DOCS` list in the generator.
- Show deferred guides on a separate **partial / not reviewed** shelf, excluded
  from reviewed and FREE counts and enhanced filters.
- Expose only selected public JSON reference files, local site CSS/JS and the
  explicitly listed frozen 2027 HTML/PDF. Frozen files are copied byte-for-byte,
  never rendered again. Their original edition styling remains intact. Its
  original relative Markdown links use directory aliases with native HTML
  redirects and ordinary fallback links to the readable site pages.
- Convert Markdown to sanitized readable HTML, with guide tabs, heading anchors
  and a TOC. Rewrite only allowlisted local destinations. Unsupported/private
  destinations and unavailable anchors lose their `href`, rather than exposing
  arbitrary repository paths. `_site\.site-build.json` lists omissions for review.
- Raw HTML scripts, remote images, event handlers, embeds and styles are removed
  from Markdown. The site has no tracking, account flow, fetch requests, remote
  assets, enrolment or purchasing. Official source links remain outbound links.
- Source evidence dates, status, fee/subscription basis, waivers, prerequisites,
  mandatory extras and renewal conditions remain visible. FREE describes dated
  standing assessment/issuance, not guaranteed free total learning/runtime.

Generated output is `_site\`, with its own all-files ignore rule. The parent
also owns the repository-level ignore policy. Rebuilds remove only obsolete
paths recorded in the previous generation manifest; unrelated output files
are not recursively deleted.

## Enhancement and accessibility

All credential cards and full documents are present without JavaScript.
The dedicated `free.html` shelf works without JavaScript too. Search (all
words), provider, credential type and cost filters combine with AND semantics.
Filter state is shareable in the URL; partial guides are deliberately separate.
Native labels, buttons, selects, details and links support keyboard/mobile use.
Theme switching includes both sun and moon icons, system preference, optional
browser-local storage and a usable storage-denied fallback. There is no motion
dependency; reduced motion is explicitly respected.

## GitHub Pages Actions

The workflow builds/tests on main push or manual dispatch of main only.
Build has read-only contents permission; only the deploy job receives
`pages: write` and `id-token: write`. No PR deployment, secret or custom token
is used. Action revisions are pinned to the parent-supplied verified SHAs.
The parent configures Pages and performs publication/review; authoring this
workflow does not enable Pages, create a commit or deploy anything.
