# Report production contract

The canonical report inputs are `certz/2027/REPORT.md` and `certz/2027/EVIDENCE.md`.
The fixed allowlist does not traverse context stores, agent conversations,
downloaded third-party reports or arbitrary Markdown directories.

The optional local renderer uses the versions in
`site/tools/requirements-report.txt`, the installed Windows Microsoft Edge browser
and system Georgia/Segoe UI/Consolas fonts. No font or browser is downloaded.
These Python package pins are **not a complete transitive/environment lock**;
the generated manifest records actual browser and package versions. There is
no byte-reproducibility claim.

From the repository root, after those prerequisites are available:

```powershell
python site\tools\build_2027_report.py --output 2027\editions\<new-edition-name>
python -m unittest discover -s site\tests -p test_report.py
```

The HTML is responsive and self-contained, uses no scripts or remote assets,
and keeps local route links usable in a complete checkout. External source
links still need connectivity when deliberately opened. The PDF uses
public repository URLs instead of machine-local file URIs for route links.
PDF tagging and bookmarks do not establish PDF/UA accessibility.

An edition remains a **candidate** until semantic, offline HTML and native
PDF review are recorded. Inspect actual page images, dense tables, navigation,
text completeness and all-direction clipping; link counts alone do not prove
destinations. An output `review.json` freezes the edition: the renderer refuses
to overwrite it. Subsequent source changes need a new named edition and fresh
checksums/review. Do not copy an old receipt onto new bytes.

`manifest.json` binds the two source hashes, renderer hash, toolchain and exact
HTML/PDF hashes. A separate review receipt records actual coverage and limits.
The renderer converts an in-memory byte snapshot and hashes that same input;
source or renderer changes detected before manifest creation fail the build.
The installed Edge build repeated one moved heading's bookmark label without
repeating the visible text. The renderer reconciles only exact or exact-doubled
native labels against the HTML heading sequence; unknown differences fail.
It preserves the browser's page destinations, which need native-text checks.
Rendering is not publishing; remote delivery requires the existing explicit
commit/push authority and repository release gates.
