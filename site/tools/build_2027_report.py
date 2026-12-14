"""Render the explicit public 2027 report inputs with local Markdown and Edge."""

import argparse
import hashlib
import html
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SOURCES = ("certz/2027/REPORT.md", "certz/2027/EVIDENCE.md")
PUBLIC_BASE = "https://github.com/Zanark/certzDesk/blob/main/"
CSS = """
@page {size:A4; margin:18mm 15mm 19mm}
* {box-sizing:border-box}
html {scroll-behavior:auto}
body {margin:0; background:#e9efed; color:#152e33; font:18px/1.65 Georgia,serif}
a {color:#006966; text-underline-offset:3px; overflow-wrap:anywhere}
a:focus-visible {outline:3px solid #ca7728; outline-offset:3px}
.cover {background:#102e36; color:#fff; padding:64px max(6vw,24px)}
.cover .inner, main {max-width:1000px; margin:auto}
.eyebrow {color:#a7ddd0; letter-spacing:.14em; font:700 13px/1.5 "Segoe UI",sans-serif}
.cover h1 {color:#fff; font-size:clamp(38px,6vw,68px); line-height:1.04; max-width:790px; margin:20px 0}
.cover p {max-width:670px; color:#d5e6e3}
.cover .rule {height:4px; background:#dc9a56; width:80px; margin:24px 0}
.cover .tag {display:inline-block; border:1px solid #648983; padding:7px 12px; margin:6px 6px 0 0;
  font:13px/1.5 "Segoe UI",sans-serif}
main {background:#fff; padding:48px 56px}
nav {border:1px solid #bccfca; padding:20px 28px; margin-bottom:40px; background:#f4f8f6}
nav h2 {margin-top:0}
nav ul {padding-left:22px}
nav ul ul ul {display:none}
h1,h2,h3,h4 {font-family:"Segoe UI",sans-serif; line-height:1.22; color:#153d42}
h1 {font-size:36px}
h2 {font-size:28px; border-top:2px solid #c6dbd5; padding-top:25px; margin-top:45px}
h3 {font-size:21px; margin-top:26px}
p,li {orphans:3; widows:3}
strong {color:#173e42}
table {width:100%; table-layout:fixed; border-collapse:collapse; font:14px/1.45 "Segoe UI",sans-serif;
  margin:22px 0; overflow-wrap:anywhere}
th {background:#183f45; color:#fff; text-align:left; font-weight:600}
td,th {border:1px solid #c6d6d1; padding:10px; vertical-align:top}
tbody tr:nth-child(even) {background:#f1f6f3}
pre {white-space:pre-wrap; overflow-wrap:anywhere; background:#eef4f2; border-left:4px solid #157b77;
  padding:18px; font:13px/1.6 Consolas,monospace}
code {font:0.87em Consolas,monospace}
blockquote {border-left:4px solid #d6974e; margin-left:0; padding-left:20px}
.evidence {border-top:5px solid #173f44; margin-top:55px}
.evidence table:has(th:nth-child(5)) th:first-child {width:6%}
.footer {font:14px/1.6 "Segoe UI",sans-serif; border-top:1px solid #c6d6d1; margin-top:40px; padding-top:18px}
@media(max-width:650px) {
  body {font-size:17px}
  main {padding:24px 16px}
  td,th {padding:6px; font-size:12px}
}
@media print {
  body {background:#fff; font-size:10.4pt; line-height:1.5}
  .cover {padding:22mm 10mm; margin:0; break-after:page; print-color-adjust:exact}
  .cover h1 {font-size:42pt; color:#fff}
  .cover p {font-size:13pt}
  main {padding:0; max-width:none}
  nav {padding:10px 18px; font-size:9pt}
  h1 {font-size:24pt}
  h2 {font-size:18pt; margin-top:24px; padding-top:16px}
  h3 {font-size:13pt}
  h1,h2,h3,h4 {break-after:avoid; break-inside:avoid}
  table {font-size:7.6pt; line-height:1.35; print-color-adjust:exact}
  td,th {padding:6px}
  tr,pre,blockquote {break-inside:avoid}
  thead {display:table-header-group}
  pre {font-size:8pt; line-height:1.4}
  .evidence {break-before:page}
}
"""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot_inputs():
    snapshot = {}
    for relative in SOURCES:
        source = ROOT / relative
        if source.is_symlink() or source.resolve() != source:
            raise ValueError(f"Unexpected source indirection: {relative}")
        snapshot[relative] = source.read_bytes()
    return snapshot


def verify_snapshot(snapshot):
    for relative, content in snapshot.items():
        if (ROOT / relative).read_bytes() != content:
            raise RuntimeError(f"Source changed during rendering: {relative}; rebuild the candidate")


def canonical_outline(existing, headings):
    if len(existing) != len(headings):
        raise ValueError("Native PDF outline does not match the reviewed HTML headings")
    result = []
    for (level, native_title, page), heading in zip(existing, headings):
        title = re.sub(r"\s+", " ", heading).strip()
        expected = re.sub(r"\W+", "", title).casefold()
        observed = re.sub(r"\W+", "", native_title).casefold()
        if observed not in (expected, expected * 2):
            raise ValueError(f"Unrecognized native outline label: {native_title}")
        result.append([level, title, page])
    return result


def rewrite_links(body, source, output):
    def replace(match):
        href = html.unescape(match.group(1))
        parts = urlsplit(href)
        if parts.scheme or parts.netloc or not parts.path:
            return match.group(0)
        target = (source.parent / unquote(parts.path)).resolve()
        if not target.is_relative_to(ROOT):
            raise ValueError(f"Local report link escapes repository: {href}")
        if target == ROOT / "certz" / "2027" / "REPORT.md":
            destination = "#" + (parts.fragment or "2027-build-the-architect-then-buy-the-right-credential")
        elif target == ROOT / "certz" / "2027" / "EVIDENCE.md":
            destination = "#" + (parts.fragment or "evidence-register-2027-certification-decisions")
        else:
            destination = Path(os.path.relpath(target, output)).as_posix()
            if parts.fragment:
                destination += "#" + parts.fragment
        return 'href="' + html.escape(destination, quote=True) + '"'

    return re.sub(r'href="([^"]+)"', replace, body)


def build(output, edge):
    output = output.resolve()
    editions = (ROOT / "certz" / "2027" / "editions").resolve()
    if not editions.is_relative_to(ROOT) or not output.is_relative_to(editions) or output == editions:
        raise ValueError("Output must be a named directory inside certz/2027/editions")
    if (output / "review.json").exists():
        raise ValueError("Frozen edition: choose a new output directory")
    if not edge.is_file():
        raise FileNotFoundError("Pass the installed Edge executable with --edge; no browser is downloaded")
    import markdown
    import fitz
    from playwright.sync_api import sync_playwright

    output.mkdir(parents=True, exist_ok=True)
    (output / "manifest.json").unlink(missing_ok=True)
    snapshot = snapshot_inputs()
    renderer_hash = digest(Path(__file__))
    bodies = []
    toc = ""
    for relative in SOURCES:
        source = ROOT / relative
        converter = markdown.Markdown(extensions=["tables", "fenced_code", "toc"])
        body = converter.convert(snapshot[relative].decode("utf-8"))
        bodies.append(rewrite_links(body, source, output))
        if not toc:
            toc = converter.toc
    reader = output / "report.html"
    reader.write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="referrer" content="no-referrer">'
        '<title>2027 Cloud and AI Architect Investment Report</title>'
        f"<style>{CSS}</style></head><body>"
        '<header class="cover"><div class="inner">'
        '<div class="eyebrow">CERTZDESK / RESEARCH EDITION / DECEMBER 2026</div>'
        '<h1>Build the architect.<br>Choose the credential.</h1><div class="rule"></div>'
        '<p>A practical 2027 investment report for cloud architecture, production AI, '
        'observability and safe operation.</p>'
        '<span class="tag">New credentials only</span><span class="tag">India-aware costs</span>'
        '<span class="tag">Evidence, not salary promises</span></div></header>'
        f'<main><nav aria-label="Report contents"><h2>Reading route</h2>{toc}</nav>'
        f'{bodies[0]}<section class="evidence">{bodies[1]}</section>'
        '<p class="footer">Research cutoff: December 12, 2026. A conditional 2027 plan, '
        'not observed 2027 hiring. Original prose and fictional exercises; third-party '
        'research stays at its source. Offline reader uses system fonts and no scripts.</p>'
        "</main></body></html>", encoding="utf-8",
    )
    with sync_playwright() as runtime:
        browser = runtime.chromium.launch(
            executable_path=str(edge), headless=True, chromium_sandbox=True,
        )
        context = browser.new_context(offline=True, viewport={"width": 1280, "height": 900})
        context.route("https://**/*", lambda route: route.abort())
        context.route("http://**/*", lambda route: route.abort())
        page = context.new_page()
        page.goto(reader.as_uri(), wait_until="load")
        headings = page.locator("h1,h2,h3,h4").all_inner_texts()
        page.evaluate(
            """base => {
              for (const a of document.querySelectorAll('a[href]')) {
                if (a.getAttribute('href').startsWith('#')) continue;
                if (a.href.startsWith('file:')) {
                  const target = new URL(a.href);
                  const path = decodeURIComponent(target.pathname);
                  a.href = base.public + path.slice(base.root.length) + target.hash;
                }
              }
            }""",
            {"public": PUBLIC_BASE, "root": ROOT.as_uri().removeprefix("file://") + "/"},
        )
        page.pdf(
            path=str(output / "report.pdf"), format="A4", print_background=True,
            display_header_footer=True, header_template="<span></span>",
            footer_template='<div style="font:9px Segoe UI,sans-serif;width:100%;'
            'text-align:center;color:#45616a">certzDesk / 2027 decisions / '
            '<span class="pageNumber"></span></div>',
            prefer_css_page_size=True, outline=True, tagged=True,
        )
        browser_version = browser.version
        browser.close()
    pdf_path = output / "report.pdf"
    with fitz.open(pdf_path) as document:
        # Edge can repeat a moved heading's bookmark label without repeating its body.
        document.set_toc(canonical_outline(document.get_toc(), headings))
        normalized_pdf = output / "report-outline.pdf"
        document.save(normalized_pdf)
    normalized_pdf.replace(pdf_path)
    verify_snapshot(snapshot)
    if digest(Path(__file__)) != renderer_hash:
        raise RuntimeError("Renderer changed during production; rebuild the candidate")
    manifest = {
        "edition": output.name,
        "research_cutoff": "2026-12-12",
        "inputs_sha256": {
            name: hashlib.sha256(content).hexdigest() for name, content in snapshot.items()
        },
        "renderer_sha256": renderer_hash,
        "toolchain": {
            "python": platform.python_version(), "Markdown": version("Markdown"),
            "playwright": version("playwright"), "edge": browser_version,
            "PyMuPDF": version("PyMuPDF"),
            "fonts": ["Georgia", "Segoe UI", "Consolas"],
        },
        "outputs_sha256": {name: digest(output / name) for name in ("report.html", "report.pdf")},
        "scope": "Two explicit public Markdown inputs; no third-party report redistribution",
        "outline": "Canonical HTML labels; native browser page destinations retained",
        "limits": "System font fallback and Edge version affect output. No byte-reproducibility or PDF/UA claim.",
    }
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Rendered {reader} and {output / 'report.pdf'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--edge", type=Path, default=Path(
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    ))
    args = parser.parse_args()
    build(args.output, args.edge)
