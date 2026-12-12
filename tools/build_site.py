"""Build the public site from allowlisted blobs in a committed Git snapshot."""

import argparse
from collections import Counter
import html
from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
from urllib.parse import quote, unquote, urlsplit, urlunsplit
import uuid

import markdown
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor


ROOT = Path(__file__).resolve().parents[1]
FLOW_SPEC = importlib.util.spec_from_file_location("roadmap_flow", ROOT / "tools" / "roadmap_flow.py")
flows = importlib.util.module_from_spec(FLOW_SPEC)
FLOW_SPEC.loader.exec_module(flows)
PUBLIC_DOCS = (
    "README.md", "ARCHITECT_PATH.md", "Azure/00_START_HERE.md",
    "Azure/REVISION_SYSTEM.md", "FreeLearning/GAPS.md",
    "docs/README.md", "docs/PRICING.md", "docs/COVERAGE.md",
    "docs/RESEARCH_GAPS.md", "docs/REVIEW.md", "docs/CATALOGUE_MAINTENANCE.md",
    "docs/JOURNAL.md", "2027/README.md", "2027/REPORT.md",
    "2027/EVIDENCE.md", "2027/PRODUCTION.md",
    "Google/README.md", "Google/ROADMAP.md", "Google/SOURCES.md",
)
FROZEN_ASSETS = (
    "2027/editions/2026-12-12/report.html",
    "2027/editions/2026-12-12/report.pdf",
)
SITE_ASSETS = ("site.css", "site.js")
SOURCE_FILES = ("README.md", "ROADMAP.md", "SOURCES.md")


def git(root, *args, input=None):
    return subprocess.check_output(
        ["git", "-C", str(root), *args], stderr=subprocess.PIPE, input=input
    )


def public_path(value):
    """Reject alternate separators, dot paths and private/hidden path components."""
    if not isinstance(value, str) or "\\" in value or ":" in value:
        raise ValueError(f"Unsafe public path: {value!r}")
    path = PurePosixPath(value)
    if (path.is_absolute() or str(path) != value
            or any(p.startswith(".") for p in path.parts)):
        raise ValueError(f"Unsafe public path: {value!r}")
    return value


class Snapshot:
    def __init__(self, root, ref):
        self.root = Path(root)
        self.commit = git(root, "rev-parse", "--verify", "--end-of-options",
                          ref + "^{commit}").decode().strip()
        self.files = {}
        for item in git(root, "ls-tree", "-rz", "--full-tree", self.commit).split(b"\0"):
            if not item:
                continue
            header, name = item.split(b"\t", 1)
            mode, kind, oid = header.decode().split()
            if mode == "100644" or mode == "100755":
                self.files[name.decode("utf-8")] = oid
        self.cache = {}

    def read(self, path):
        public_path(path)
        if path not in self.files:
            raise ValueError(f"Required public file absent at {self.commit[:12]}: {path}")
        if path not in self.cache:
            self.cache[path] = git(self.root, "cat-file", "blob", self.files[path])
        return self.cache[path]

    def json(self, path):
        return json.loads(self.read(path).decode("utf-8-sig"))

    def preload(self, paths):
        missing = sorted(set(paths) - self.cache.keys())
        for path in missing:
            public_path(path)
            if path not in self.files:
                raise ValueError(f"Required public file absent at {self.commit[:12]}: {path}")
        if not missing:
            return
        data = git(self.root, "cat-file", "--batch",
                   input=("".join(self.files[p] + "\n" for p in missing)).encode())
        offset = 0
        for path in missing:
            end = data.index(b"\n", offset)
            _oid, kind, size = data[offset:end].split()
            if kind != b"blob":
                raise ValueError(f"Expected regular Git blob: {path}")
            start = end + 1
            offset = start + int(size) + 1
            self.cache[path] = data[start:offset - 1]


def load_catalogue(snapshot, workspace):
    """Use the selected revision's existing validator and Decimal fee rules."""
    source = snapshot.read("tools/build_catalog.py")
    validator_path = workspace / "tools" / "build_catalog.py"
    validator_path.parent.mkdir(parents=True)
    validator_path.write_bytes(source)
    spec = importlib.util.spec_from_file_location("site_catalogue", validator_path)
    catalogue = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(catalogue)
    release = snapshot.json("data/catalogue-release.json")
    required = {"data/catalogue-release.json", "data/fx-reference.json"}
    manifests = release["manifests"]
    all_entries = []
    for path in manifests:
        public_path(path)
        parts = PurePosixPath(path).parts
        if len(parts) != 2 or parts[-1] != "catalogue.json":
            raise ValueError(f"Invalid released manifest path: {path}")
    snapshot.preload(manifests)
    for path in manifests:
        required.add(path)
        for entry in snapshot.json(path)["credentials"]:
            roadmap = public_path(entry["roadmap"])
            if PurePosixPath(roadmap).name != "README.md":
                raise ValueError("Credential roadmap must identify README.md")
            for name in SOURCE_FILES:
                required.add(str(PurePosixPath(roadmap).with_name(name)))
            all_entries.append(entry)
    snapshot.preload(required)
    for path in required:
        target = workspace.joinpath(*PurePosixPath(path).parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(snapshot.read(path))
    fx = snapshot.json("data/fx-reference.json")
    entries = catalogue.load_entries(workspace, fx["units_per_eur"])
    deferred = {e["id"]: e["reason"] for e in release.get("deferred_credentials", [])}
    partial = [dict(e, deferral_reason=deferred[e["id"]])
               for e in all_entries if e["id"] in deferred]
    return catalogue, entries, partial, fx, required


def document_url(path):
    return "read/" + str(PurePosixPath(path).with_suffix(".html"))


def publication_paths(snapshot, required, entries, partial):
    documents = {p for p in required if p.endswith(".md")}
    documents.update(p for p in PUBLIC_DOCS if p in snapshot.files)
    providers = {PurePosixPath(p).parts[0] for p in required if p.endswith("catalogue.json")}
    providers.update(PurePosixPath(e["roadmap"]).parts[0] for e in entries + partial)
    for provider in providers:
        for name in SOURCE_FILES:
            path = provider + "/" + name
            if path in snapshot.files:
                documents.add(path)
    frozen = {p for p in FROZEN_ASSETS if p in snapshot.files}
    downloads = {p for p in required if p.endswith(".json")}
    return documents, frozen, downloads


def slug(value):
    return re.sub(r"[^\w\- ]", "", value.lower(), flags=re.UNICODE).replace(" ", "-")


class Headings(Treeprocessor):
    def run(self, root):
        used = set()
        for node in root.iter():
            if node.tag not in ("h1", "h2", "h3", "h4", "h5", "h6"):
                continue
            base = slug("".join(node.itertext()))
            identifier = base
            number = 0
            while identifier in used:
                number += 1
                identifier = f"{base}-{number}"
            node.set("id", identifier)
            used.add(identifier)


class HeadingExtension(Extension):
    def extendMarkdown(self, md):
        md.treeprocessors.register(Headings(md), "site_headings", 4)


class SafeDocument(HTMLParser):
    TAGS = set("p br hr h1 h2 h3 h4 h5 h6 a strong em del s blockquote pre code "
               "ul ol li table thead tbody tr th td details summary div span "
               "dl dt dd kbd sup sub input".split())
    VOID = {"br", "hr", "input"}
    DROP = {"script", "style", "iframe", "object", "embed", "svg", "form"}

    def __init__(self, rewrite):
        super().__init__(convert_charrefs=True)
        self.rewrite = rewrite
        self.output = []
        self.blocked = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.DROP:
            self.blocked += 1
        if self.blocked or tag not in self.TAGS:
            return
        clean = []
        for key, value in attrs:
            if key in {"id", "title", "colspan", "rowspan"} and value:
                clean.append((key, value))
            elif tag == "a" and key == "href":
                url = self.rewrite(value or "")
                if url is not None:
                    clean.append(("href", url))
            elif tag == "input" and key in {"type", "checked", "disabled"}:
                if key != "type" or value == "checkbox":
                    clean.append((key, value or key))
        if tag == "input":
            clean.append(("disabled", "disabled"))
        self.output.append("<" + tag + "".join(
            f' {k}="{html.escape(v, quote=True)}"' for k, v in clean) + ">")

    def handle_endtag(self, tag):
        if tag in self.DROP:
            self.blocked = max(0, self.blocked - 1)
            return
        if not self.blocked and tag in self.TAGS and tag not in self.VOID:
            self.output.append(f"</{tag}>")

    def handle_data(self, data):
        if not self.blocked:
            self.output.append(html.escape(data))


class DocumentIndex(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.headings = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag in ("h1", "h2", "h3"):
            self.current = [tag, attrs.get("id", ""), ""]

    def handle_data(self, data):
        if self.current is not None:
            self.current[2] += data

    def handle_endtag(self, tag):
        if self.current is not None and tag == self.current[0]:
            self.headings.append(self.current)
            self.current = None


class FrozenLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a" and dict(attrs).get("href"):
            self.hrefs.append(dict(attrs)["href"])


def escape(value):
    return html.escape(str(value), quote=True)


def redirected(path):
    return path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())


def shell(title, body, current, commit):
    prefix = posixpath.relpath(".", posixpath.dirname(current) or ".")
    prefix = "" if prefix == "." else prefix + "/"
    nav = (
        ("index.html", "Library"), ("free.html", "FREE credentials"),
        (document_url("ARCHITECT_PATH.md"), "Visual learning path"),
        (document_url("docs/PRICING.md"), "Pricing & evidence"),
        (document_url("README.md"), "About"),
    )
    links = "".join(f'<a href="{prefix}{url}"'
                    f'{" aria-current=page" if current == url else ""}>{label}</a>'
                    for url, label in nav)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'">
<title>{escape(title)} · certzDesk</title>
<link rel="stylesheet" href="{prefix}assets/site.css">
<script src="{prefix}assets/site.js" defer></script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><a class="brand" href="{prefix}index.html" aria-label="certzDesk home"><span class="brand-mark" aria-hidden="true">cD</span>certz<span>Desk</span></a>
<nav aria-label="Main navigation">{links}</nav>
<button class="theme-toggle" type="button" hidden aria-label="Switch color theme" aria-pressed="false"><span aria-hidden="true" class="sun">☀</span><span aria-hidden="true" class="moon">☾</span><span class="theme-label">Theme</span></button></header>
{body}
<footer><a href="{prefix}index.html">certzDesk</a> · Build skills, not just a collection.
<p>No tracking, accounts, remote assets or enrolment actions on this site.
Issuer links leave the site. Optional theme preference is stored only in this browser.</p>
<p>Committed snapshot <code>{commit[:12]}</code> · Evidence dates belong to the sources, not this build.</p></footer>
</body></html>"""


def card(entry, catalogue, rates, partial=False):
    original, converted = catalogue.fee_cells(entry, rates)
    price = entry.get("price") or {}
    category = entry["free_status"]
    badge = "EXCLUDED RESEARCH" if partial else (
        "FREE · assessment + issuance" if category == "always_free"
        else catalogue.GROUPS[category])
    folder = str(PurePosixPath(entry["roadmap"]).parent)
    links = " ".join(
        f'<a href="{escape(document_url(folder + "/" + name))}">{label}</a>'
        for name, label in zip(SOURCE_FILES, ("Overview", "Roadmap", "Sources")))
    fields = (
        ("Fee basis", price.get("basis") or "Not verified / deferred"),
        ("Mandatory extras & runtime", entry["additional_costs"]),
        ("Eligibility, fees & waiver conditions", entry["waiver_summary"]),
        ("Prerequisites", entry["prerequisites_summary"]),
        ("Renewal", entry["renewal_summary"]),
    )
    detail = "".join(f"<dt>{escape(k)}</dt><dd>{escape(v)}</dd>" for k, v in fields)
    source = price.get("source_url")
    price_evidence = (f' · <a href="{escape(source)}">Fee source</a>'
                      if source and urlsplit(source).scheme == "https" else "")
    reason = (f'<p class="notice">{escape(entry["deferral_reason"])}</p>' if partial else "")
    search = " ".join(str(entry.get(k, "")) for k in (
        "name", "provider", "architect_role", "credential_kind", "status", "id"))
    attrs = (f'data-card data-search="{escape(search.lower())}" '
             f'data-provider="{escape(entry["provider"])}" '
             f'data-kind="{escape(entry["credential_kind"])}" '
             f'data-cost="{escape(category)}"')
    return f"""<article class="credential-card {category}" {attrs}>
<div class="card-top"><span class="eyebrow">{escape(entry['provider'])}</span><span class="badge">{escape(badge)}</span></div>
<h3><a href="{escape(document_url(entry['roadmap']))}">{escape(entry['name'])}</a></h3>
<p class="meta">{escape(catalogue.KINDS[entry['credential_kind']])} · <strong>{escape(entry['status'])}</strong></p>
<p>{escape(entry['architect_role'])}</p>{reason}
<p class="fee">{escape(original)} <span>{escape(converted)}</span></p>
<p class="meta">Credential evidence: {escape(entry['verified_on'])} · Fee evidence: {escape(price.get('verified_on') or 'not verified / deferred')}{price_evidence}</p>
<details><summary>Costs, conditions & prerequisites</summary><dl>{detail}</dl><p><a href="{escape(entry['official_url'])}">Official issuer page ↗</a></p></details>
<nav class="card-links" aria-label="{escape(entry['name'])} reading">{links}</nav></article>"""


def library(entries, partial, catalogue, fx, commit, free_only=False):
    current = "free.html" if free_only else "index.html"
    selected = [e for e in entries if e["free_status"] == "always_free"] if free_only else entries
    counts = Counter(e["free_status"] for e in entries)
    def options(items):
        return "".join(f'<option value="{escape(key)}">{escape(label)}</option>'
                       for key, label in items)
    providers = options((p, p) for p in sorted({e["provider"] for e in selected}))
    kinds = options((k, v) for k, v in catalogue.KINDS.items()
                    if any(e["credential_kind"] == k for e in selected))
    costs = options((k, v) for k, v in catalogue.GROUPS.items()
                    if any(e["free_status"] == k for e in selected))
    title = "Genuinely free. Clearly explained." if free_only else "Your next skill deserves a clear path."
    intro = ("Standing-free assessment and issuance, not free trials, scholarship promises "
             "or free learning with a paid award. These programmes issue credentials; "
             "this is not a record of credentials earned by the author or reader.") if free_only else (
             "Explore source-backed cloud and AI architecture roadmaps. Compare what an award "
             "means, what it costs, and what you will actually learn — before you choose.")
    cards = "\n".join(card(e, catalogue, fx["units_per_eur"]) for e in
                      sorted(selected, key=lambda e: (
                          list(catalogue.GROUPS).index(e["free_status"]), e["provider"], e["name"])))
    partial_html = ""
    if partial and not free_only:
        partial_html = f"""<section class="partial-section" aria-labelledby="partial-title">
<span class="eyebrow">Separate reading shelf</span><h2 id="partial-title">Excluded research · outside reviewed catalogue ({len(partial)})</h2>
<p>Excluded from every reviewed and FREE count and from the filters above. Partial maps and unverified award candidates remain research, not cleared credential routes.</p>
<div class="card-grid">{''.join(card(e, catalogue, fx['units_per_eur'], True).replace('data-card ', 'data-partial ') for e in partial)}</div></section>"""
    body = f"""<main id="main"><section class="hero"><span class="eyebrow">A free-first learning library</span>
<h1>{title}</h1><p class="hero-copy">{intro}</p>
<div class="hero-actions"><a class="button" href="free.html">Explore {counts['always_free']} FREE credentials <span aria-hidden="true">↗</span></a>
<a class="text-link" href="{document_url('ARCHITECT_PATH.md')}">Find your learning sequence →</a></div>
<div class="stats"><div><strong>{len(entries)}</strong><span>reviewed entries</span></div><div><strong>{counts['always_free']}</strong><span>standing-free awards</span></div>
<div><strong>{len({e['roadmap'] for e in entries})}</strong><span>distinct reviewed guides</span></div></div></section>
<aside class="free-callout"><span class="free-orbit" aria-hidden="true">✦</span><div><h2>FREE means the award is free.</h2>
<p>No mandatory assessment or issuance fee under the dated standing programme. Not a promise of free cloud labs, subscriptions, total career costs or unchanged future prices.
Conditional routes (including selective programmes and fee-waiver opportunities), unknown prices and Azure-deferred pricing stay separate.</p></div><a href="free.html">Browse the free shelf →</a></aside>
<section class="library" aria-labelledby="library-title"><div class="section-heading"><div><span class="eyebrow">Choose with context</span>
<h2 id="library-title">{'FREE issued credentials' if free_only else 'Browse the library'}</h2></div><a href="{document_url('docs/PRICING.md')}">How we classify costs ↗</a></div>
<p class="evidence">INR estimates reuse the catalogue's Decimal rules and <a href="{escape(fx['source_url'])}">{escape(fx['observed_on'])} ECB snapshot</a>.
Original currency and fee basis remain visible. A subscription price is not the price of an entire programme. Retired/beta/unverified status is not booking advice.</p>
<form class="filters" hidden role="search" aria-label="Filter credentials"><label class="search-label">Search the library<input type="search" name="q" placeholder="Try cloud, AI, security…" autocomplete="off"></label>
<label>Provider<select name="provider"><option value="">All providers</option>{providers}</select></label>
<label>Credential type<select name="kind"><option value="">All types</option>{kinds}</select></label>
<label>Cost<select name="cost"><option value="">All listed costs</option>{costs}</select></label><button type="reset">Clear filters</button></form>
<p class="results" role="status" aria-live="polite" aria-atomic="true">{len(selected)} credentials shown</p>
<noscript><p class="notice">All entries below are readable without JavaScript. Browser Find can search this page; use the FREE navigation link for the dedicated free shelf.</p></noscript>
<p class="empty" hidden>No matches. Try a broader search or clear the filters.</p>
<div class="card-grid">{cards}</div></section>{partial_html}</main>"""
    return shell("FREE issued credentials" if free_only else "Cloud & AI learning library",
                 body, current, commit)


def build(root=ROOT, ref="HEAD"):
    root = Path(root).resolve()
    snapshot = Snapshot(root, ref)
    output = root / "_site"
    if redirected(output) or (output.exists() and not output.is_dir()):
        raise ValueError("_site must be a real directory")
    output.mkdir(exist_ok=True)
    stage = output / (".build-" + uuid.uuid4().hex)
    stage.mkdir()
    try:
        workspace = stage / "inputs"
        catalogue, entries, partial, fx, required = load_catalogue(snapshot, workspace)
        flow_model = snapshot.json(flows.DATA_PATH)
        documents, frozen, downloads = publication_paths(snapshot, required, entries, partial)
        snapshot.preload(documents | frozen | downloads | {"site/" + n for n in SITE_ASSETS})
        routes = {p: document_url(p) for p in documents}
        routes.update({p: "reference/" + p for p in downloads})
        routes.update({p: p for p in frozen})
        raw = {}
        indexes = {}
        roadmap_sections = {}
        roadmap_paths = {str(PurePosixPath(e["roadmap"]).with_name("ROADMAP.md"))
                         for e in entries + partial}
        for path in sorted(documents):
            source = snapshot.read(path).decode("utf-8-sig")
            if path in roadmap_paths:
                source = flows.strip_managed(source)
            raw[path] = markdown.markdown(
                source,
                extensions=["tables", "fenced_code", "sane_lists", HeadingExtension()],
            )
            index = DocumentIndex()
            index.feed(raw[path])
            if path in roadmap_paths:
                roadmap_sections[path] = flows.sections(index.headings)
                index.ids.update((flows.ANCHOR, "visual-roadmap-title"))
            indexes[path] = index
        omitted = set()
        def rewriter(source):
            def rewrite(url):
                parsed = urlsplit(url)
                if parsed.scheme:
                    return url if parsed.scheme in ("https", "http", "mailto") else None
                if parsed.netloc:
                    return None
                target = (posixpath.normpath(posixpath.join(
                    posixpath.dirname(source), unquote(parsed.path)))
                    if parsed.path else source)
                if target not in routes:
                    omitted.add((source, url))
                    return None
                fragment = unquote(parsed.fragment)
                if fragment and target in indexes and fragment not in indexes[target].ids:
                    normalized = slug(fragment.replace("-", " "))
                    if normalized in indexes[target].ids:
                        fragment = normalized
                    else:
                        omitted.add((source, url))
                        return None
                relative = posixpath.relpath(routes[target], posixpath.dirname(routes[source]))
                if target == source and not parsed.path:
                    relative = ""
                return urlunsplit(("", "", quote(relative, safe="/"), parsed.query,
                                   quote(fragment, safe="-_")))
            return rewrite
        generated = {}
        for path in sorted(documents):
            safe = SafeDocument(rewriter(path))
            safe.feed(raw[path])
            heads = indexes[path].headings
            title = heads[0][2] if heads else PurePosixPath(path).stem
            content = "".join(safe.output)
            if path in roadmap_sections:
                overview = str(PurePosixPath(path).with_name("README.md"))
                chart = flows.route_html(
                    roadmap_sections[path], rewriter(path)(overview.split("/")[-1]),
                    rewriter(path)(posixpath.relpath("ARCHITECT_PATH.md", posixpath.dirname(path))),
                )
                content = re.sub(r"(?=<h2\b)", lambda _: chart, content, count=1)
                heads = [heads[0], ("h2", flows.ANCHOR, "Visual roadmap"), *heads[1:]]
            elif path == "ARCHITECT_PATH.md":
                marker = '<h2 id="the-route-in-one-picture">The route in one picture</h2>'
                if marker not in content:
                    raise ValueError("Architect flow insertion heading is missing")
                def flow_link(target):
                    return rewriter(path)(posixpath.relpath(
                        target.split("#", 1)[0], posixpath.dirname(path))
                        + ("#" + target.split("#", 1)[1] if "#" in target else ""))
                content = content.replace(marker, marker + flows.global_html(flow_model, flow_link), 1)
            toc = "".join(f'<li class="toc-{tag}"><a href="#{escape(identifier)}">{escape(text)}</a></li>'
                          for tag, identifier, text in heads)
            parent = str(PurePosixPath(path).parent)
            sibling_nav = ""
            if PurePosixPath(path).name in SOURCE_FILES and parent != ".":
                sibling_nav = '<nav class="reading-tabs" aria-label="Guide pages">' + "".join(
                    f'<a href="{escape(posixpath.relpath(routes[parent + "/" + name], posixpath.dirname(routes[path])))}"'
                    f'{" aria-current=page" if name == PurePosixPath(path).name else ""}>{label}</a>'
                    for name, label in zip(SOURCE_FILES, ("Overview", "Roadmap", "Sources"))
                    if parent + "/" + name in routes) + "</nav>"
            reasons = sorted({e["deferral_reason"] for e in partial
                              if str(PurePosixPath(e["roadmap"]).parent) == parent})
            warning = ("<aside class=\"notice\"><strong>Excluded research · outside reviewed catalogue.</strong> "
                       + " ".join(escape(r) for r in reasons) + "</aside>") if reasons else ""
            body = f"""<main id="main" class="reader"><aside class="reader-sidebar"><a href="{posixpath.relpath('index.html', posixpath.dirname(routes[path]))}">← Back to library</a>
<nav aria-label="On this page"><h2>On this page</h2><ol>{toc}</ol></nav></aside>
<article class="document"><p class="eyebrow">Library reader · {escape(path)}</p>{sibling_nav}{warning}{content}
<p class="source-note">Source: <code>{escape(path)}</code> at <code>{snapshot.commit[:12]}</code>. Links without a destination point outside this publication's explicit scope or to an unavailable anchor.</p></article></main>"""
            generated[routes[path]] = shell(title, body, routes[path], snapshot.commit).encode()
        for free_only in (False, True):
            generated["free.html" if free_only else "index.html"] = library(
                entries, partial, catalogue, fx, snapshot.commit, free_only).encode()
        for name in SITE_ASSETS:
            generated["assets/" + name] = snapshot.read("site/" + name)
        for path in frozen | downloads:
            generated[routes[path]] = snapshot.read(path)
        # Preserve frozen HTML bytes while its original .md links still reach
        # readable pages. Static hosts redirect these directory aliases to index.
        for path in sorted(p for p in frozen if p.endswith(".html")):
            links = FrozenLinks()
            links.feed(snapshot.read(path).decode("utf-8-sig"))
            for href in links.hrefs:
                parsed = urlsplit(href)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = posixpath.normpath(posixpath.join(
                    posixpath.dirname(path), unquote(parsed.path)))
                if target not in documents:
                    if target not in frozen:
                        raise ValueError(f"Unpublished destination in frozen HTML: {path}: {href}")
                    continue
                alias = target + "/index.html"
                destination = posixpath.relpath(routes[target], posixpath.dirname(alias))
                destination = urlunsplit(("", "", quote(destination, safe="/"),
                                        parsed.query, parsed.fragment))
                generated[alias] = (
                    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
                    '<meta name="viewport" content="width=device-width, initial-scale=1">'
                    '<meta name="referrer" content="no-referrer">'
                    f'<meta http-equiv="refresh" content="0; url={escape(destination)}">'
                    '<title>Continue to the library reader · certzDesk</title></head>'
                    f'<body><p><a href="{escape(destination)}">Continue to the readable guide</a>'
                    '</p></body></html>'
                ).encode()
        generated[".nojekyll"] = b""
        generated[".gitignore"] = b"*\n"
        report = {
            "commit": snapshot.commit,
            "reviewed_entries": len(entries),
            "reviewed_guides": len({e["roadmap"] for e in entries}),
            "free_entries": sum(e["free_status"] == "always_free" for e in entries),
            "partial_entries": len(partial),
            "visual_roadmaps": len(roadmap_sections),
            "omitted_links": [{"source": p, "target": u} for p, u in sorted(omitted)],
            "input_paths": sorted(set(snapshot.cache)),
            "generated_paths": sorted(set(generated) | {".site-build.json"}),
        }
        generated[".site-build.json"] = (json.dumps(report, indent=2) + "\n").encode()
        previous = output / ".site-build.json"
        old_paths = json.loads(previous.read_text(encoding="utf-8"))["generated_paths"] if previous.exists() else []
        # Refuse redirected output paths before replacing any existing bytes.
        for name in set(generated) | set(old_paths):
            if name not in (".gitignore", ".nojekyll", ".site-build.json"):
                public_path(name)
            target = output / Path(name)
            if any(redirected(p) for p in (target, *target.parents) if p != output.parent):
                raise ValueError(f"Symlink in generated output path: {name}")
        for name, content in generated.items():
            target = output / Path(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        for name in set(old_paths) - set(generated):
            (output / Path(name)).unlink(missing_ok=True)
        print(f"Built {len(generated)} files from {snapshot.commit}: "
              f"{len(entries)} reviewed, {report['free_entries']} FREE, {len(partial)} excluded research entries")
        return report
    finally:
        shutil.rmtree(stage)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD", help="Committed Git ref (default: HEAD)")
    args = parser.parse_args()
    try:
        build(ref=args.ref)
    except (ValueError, KeyError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Site build failed: {exc}") from exc


if __name__ == "__main__":
    main()
