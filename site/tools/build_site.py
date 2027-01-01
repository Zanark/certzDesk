"""Build the public site from allowlisted blobs in a committed Git snapshot."""

import argparse
import hashlib
from collections import Counter
import html
from html.parser import HTMLParser
import importlib.util
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import subprocess
from urllib.parse import quote, unquote, urlsplit, urlunsplit
import uuid
import xml.etree.ElementTree as ET

import markdown
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor


ROOT = Path(__file__).resolve().parents[2]
FLOW_SPEC = importlib.util.spec_from_file_location("roadmap_flow", ROOT / "site" / "tools" / "roadmap_flow.py")
flows = importlib.util.module_from_spec(FLOW_SPEC)
FLOW_SPEC.loader.exec_module(flows)
EXPERIENCE_SPEC = importlib.util.spec_from_file_location("site_experience", ROOT / "site" / "tools" / "site_experience.py")
experience = importlib.util.module_from_spec(EXPERIENCE_SPEC)
EXPERIENCE_SPEC.loader.exec_module(experience)
CASE_SPEC = importlib.util.spec_from_file_location("badge_cases", ROOT / "site" / "tools" / "badge_cases.py")
cases = importlib.util.module_from_spec(CASE_SPEC)
CASE_SPEC.loader.exec_module(cases)
ARTWORK_SPEC = importlib.util.spec_from_file_location("badge_artwork", ROOT / "site" / "tools" / "prepare_badges.py")
artwork = importlib.util.module_from_spec(ARTWORK_SPEC)
ARTWORK_SPEC.loader.exec_module(artwork)
FDE_SPEC = importlib.util.spec_from_file_location("fde_resources", ROOT / "site" / "tools" / "fde_resources.py")
fde = importlib.util.module_from_spec(FDE_SPEC)
FDE_SPEC.loader.exec_module(fde)
COURSE_SPEC = importlib.util.spec_from_file_location("course_badges", ROOT / "site" / "tools" / "course_badges.py")
course_badges = importlib.util.module_from_spec(COURSE_SPEC)
COURSE_SPEC.loader.exec_module(course_badges)
PUBLIC_DOCS = (
    "README.md", "certz/catalogue/README.md", "certz/ARCHITECT_PATH.md", "certz/Azure/00_START_HERE.md",
    "certz/Azure/REVISION_SYSTEM.md", "certz/FreeLearning/GAPS.md",
    "site/docs/README.md", "site/docs/PRICING.md", "site/docs/COVERAGE.md",
    "site/docs/RESEARCH_GAPS.md", "site/docs/REVIEW.md", "site/docs/CATALOGUE_MAINTENANCE.md",
    "site/docs/JOURNAL.md", "certz/2027/README.md", "certz/2027/REPORT.md",
    "certz/2027/EVIDENCE.md", "certz/2027/PRODUCTION.md",
    "certz/Google/README.md", "certz/Google/ROADMAP.md", "certz/Google/SOURCES.md",
    "site/badges/README.md", "site/docs/FDE_RESEARCH.md", "site/docs/MBA_RESEARCH.md",
)
FROZEN_ASSETS = (
    "certz/2027/editions/2026-12-12/report.html",
    "certz/2027/editions/2026-12-12/report.pdf",
)
MAINTAINED_REFERENCES = ("certz/2027/report.pdf",)
SITE_ASSETS = ("site.css", "studio.css", "collection.css", "typography.css", "brand.svg", "badge-fastener.svg",
               "site.js", "collection.js", "tour.js", "favicon.svg", "fde.css", "fde.js")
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
    source = snapshot.read("site/tools/build_catalog.py")
    validator_path = workspace / "site" / "tools" / "build_catalog.py"
    validator_path.parent.mkdir(parents=True)
    validator_path.write_bytes(source)
    spec = importlib.util.spec_from_file_location("site_catalogue", validator_path)
    catalogue = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(catalogue)
    release = snapshot.json("site/data/catalogue-release.json")
    required = {"site/data/catalogue-release.json", "site/data/fx-reference.json"}
    manifests = release["manifests"]
    all_entries = []
    for path in manifests:
        public_path(path)
        parts = PurePosixPath(path).parts
        if len(parts) != 3 or parts[0] != "certz" or parts[-1] != "catalogue.json":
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
    fx = snapshot.json("site/data/fx-reference.json")
    entries = catalogue.load_entries(workspace, fx["units_per_eur"])
    deferred = {e["id"]: e["reason"] for e in release.get("deferred_credentials", [])}
    partial = [dict(e, deferral_reason=deferred[e["id"]])
               for e in all_entries if e["id"] in deferred]
    return catalogue, entries, partial, fx, required


published_source_path = experience.published_source_path


def document_url(path):
    return experience.reader(path)


def publication_paths(snapshot, required, entries, partial):
    documents = {p for p in required if p.endswith(".md")}
    documents.update(p for p in PUBLIC_DOCS if p in snapshot.files)
    providers = {str(PurePosixPath(p).parent) for p in required if p.endswith("catalogue.json")}
    providers.update("/".join(PurePosixPath(e["roadmap"]).parts[:2]) for e in entries + partial)
    for provider in providers:
        for name in SOURCE_FILES:
            path = provider + "/" + name
            if path in snapshot.files:
                documents.add(path)
    frozen = {p for p in FROZEN_ASSETS + MAINTAINED_REFERENCES if p in snapshot.files}
    downloads = {p for p in required if p.endswith(".json")}
    if "certz/Azure/INVENTORY.md" in snapshot.files:
        documents.add("certz/Azure/INVENTORY.md")
    if "certz/Azure/official-inventory.json" in snapshot.files:
        downloads.add("certz/Azure/official-inventory.json")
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
            elif tag == "code" and key == "class" and value == "language-mermaid":
                clean.append(("class", value))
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


def shell(title, body, current, commit, tour_example="read/Azure/AZ900/ROADMAP.html"):
    prefix = posixpath.relpath(".", posixpath.dirname(current) or ".")
    prefix = "" if prefix == "." else prefix + "/"
    nav = (
        ("index.html", "Home"), ("certifications.html", "Certifications"),
        ("free.html", "Free Certifications"), ("courses.html", "Courses"),
        (document_url("certz/ARCHITECT_PATH.md"), "Roadmaps"),
        ("collection.html", "Badge cases"),
    )
    active = {"fde.html": "courses.html", "course-cases.html": "collection.html"}.get(current, current)
    current_link = "location" if current == "course-cases.html" else "page"
    links = "".join(f'<a href="{prefix}{url}"'
                    f'{" aria-current=" + current_link if active == url else ""}>{label}</a>'
                    for url, label in nav)
    course_assets = ""
    if current in {"index.html", "courses.html", "fde.html", "course-cases.html"}:
        course_assets += (f'<link rel="stylesheet" href="{prefix}assets/fde.css?v={commit[:12]}">'
                          f'<link rel="stylesheet" href="{prefix}{course_badges.STYLESHEET}?v={commit[:12]}">')
    if current in {"courses.html", "fde.html"}:
        course_assets += f'<script src="{prefix}assets/fde.js?v={commit[:12]}" defer></script>'
    alias = '<link rel="canonical" href="courses.html">' if current == "fde.html" else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'">
<title>{escape(title)} · certzDesk</title>
<link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg?v={commit[:12]}">
<link rel="stylesheet" href="{prefix}assets/site.css">
<link rel="stylesheet" href="{prefix}assets/studio.css?v={commit[:12]}">
<link rel="stylesheet" href="{prefix}assets/collection.css?v={commit[:12]}">
<link rel="stylesheet" href="{prefix}assets/typography.css">
{alias}{course_assets}
<script src="{prefix}assets/site.js?v={commit[:12]}" defer></script>
<script src="{prefix}assets/collection-data.js" defer></script>
<script src="{prefix}assets/collection.js?v={commit[:12]}" defer></script>
<script src="{prefix}assets/tour.js?v={commit[:12]}" defer></script></head>
<body data-root="{prefix}" data-tour-example="{escape(tour_example)}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><a class="brand" href="{prefix}index.html" aria-label="certzDesk home" title="certzDesk - learn, earn, collect"><img class="brand-mark" src="{prefix}assets/brand.svg?v={commit[:12]}" alt="" width="42" height="42">certz<span>Desk</span></a>
<nav aria-label="Main navigation">{links}</nav>
<button class="tour-open icon-control" type="button" data-tour-open hidden aria-label="Start guided tutorial" title="Guided tutorial">?</button>
<button class="motion-toggle icon-control" type="button" hidden aria-pressed="false" aria-label="Pause decorative motion" title="Pause motion"><span aria-hidden="true">Ⅱ</span></button>
<button class="theme-toggle" type="button" hidden aria-label="Switch color theme" aria-pressed="false"><span aria-hidden="true" class="sun">☀</span><span aria-hidden="true" class="moon">☾</span><span class="theme-label">Theme</span></button></header>
<p id="preference-status" class="preference-status" role="status" hidden></p>
{body}
<dialog class="guided-tour" aria-modal="false" aria-labelledby="tour-title" aria-describedby="tour-copy">
<div class="tour-spotlight" aria-hidden="true"></div><section class="tour-panel">
<div class="tour-top"><span class="eyebrow" id="tour-position">A quick look around</span><button type="button" data-tour-close aria-label="Exit tutorial">×</button></div>
<h2 id="tour-title">Your credential desk</h2><p id="tour-copy"></p>
<p class="tour-demo-note" hidden>Tutorial demo · no achievements are being saved.</p>
<button type="button" class="tour-try" data-tour-try hidden>Try the highlighted control</button>
<div class="tour-actions"><button type="button" data-tour-back>Back</button><button type="button" data-tour-next>Next →</button></div>
<button type="button" class="tour-skip" data-tour-close>Exit and explore</button></section></dialog>
<footer><a href="{prefix}index.html">certzDesk</a><nav aria-label="More information"><a href="{prefix}{document_url('site/docs/PRICING.md')}">Pricing & evidence</a><a href="{prefix}{document_url('site/badges/README.md')}">Badge artwork</a><a href="{prefix}{document_url('README.md')}">About</a><button type="button" data-tour-open hidden>Guided tutorial</button></nav>
<details><summary>Privacy, artwork & local records</summary><p>No tracking, accounts, remote assets or enrolment actions.
Issuer links leave this site. Preferences and self-reported achievements stay in this browser.
Keep an exported collection backup; clearing browser data removes local records.
Badge art identifies a route, not a credential issued by this site. Original study markers are labelled in each card's details.</p></details>
<p>Committed snapshot <code>{commit[:12]}</code> · Evidence dates belong to the sources, not this build.</p></footer>
</body></html>"""


def load_artwork(snapshot, entries):
    registry = snapshot.json("site/data/badge-artwork.json")
    if registry.get("schema_version") != 2 or not isinstance(registry.get("badges"), dict):
        raise ValueError("Invalid badge artwork registry")
    required = {e["id"] for e in entries}
    missing = required - registry["badges"].keys()
    if missing:
        raise ValueError(f"Missing badge artwork: {', '.join(sorted(missing))}")
    extra = registry["badges"].keys() - required
    if extra:
        raise ValueError(f"Unreleased badge records: {', '.join(sorted(extra))}")
    providers = registry.get("providers", {})
    valid_providers = {cases.provider_key(e) for e in entries}
    if not isinstance(providers, dict) or set(providers) - valid_providers:
        raise ValueError("Provider artwork must belong to a released provider")
    assets = set()
    selected = {}
    provenance = snapshot.json("site/badges/provenance.json")
    records = [(folder, registry["badges"][folder], False) for folder in sorted(required)]
    records += [(name, record, True) for name, record in sorted(providers.items())]
    for folder, record, provider in records:
        fallback = not provider and isinstance(record, dict) and record.get("kind") == "study-fallback"
        if fallback and (record.get("status") not in {"unresolved", "no-badge"}
                         or not isinstance(record.get("issuer_artwork_label"), str)
                         or not record["issuer_artwork_label"].strip()):
            raise ValueError(f"Fallback must retain unresolved issuer artwork: {folder}")
        if not provider and not fallback and isinstance(record, dict) and record.get("status") in {"unresolved", "no-badge"}:
            if (record.get("asset") is not None or record.get("kind") != "unavailable"
                    or not isinstance(record.get("label"), str) or not record["label"].strip()):
                raise ValueError(f"Unavailable artwork cannot include a substitute: {folder}")
            selected[folder] = record
            continue
        if (not isinstance(record, dict)
                or record.get("kind") not in ({"provider-identity", "user-supplied"} if provider else
                                              {"issuer-art", "user-supplied", "study-fallback"})
                or (not provider and not fallback and record.get("status") != "verified")
                or not isinstance(record.get("label"), str) or not record["label"].strip()):
            raise ValueError(f"Invalid badge artwork record: {folder}")
        source = record.get("source_url")
        if (provider or record["kind"] in {"issuer-art", "study-fallback"}) and not cases._source_link(source):
            raise ValueError(f"Issuer artwork requires an HTTPS source: {folder}")
        asset = public_path(record["asset"])
        if not re.fullmatch(r"site/badges/[a-z0-9-]+\.(?:svg|png|webp)", asset):
            raise ValueError(f"Unsafe badge artwork asset: {asset}")
        details = provenance.get("assets", {}).get(asset, {})
        if fallback:
            artwork.validate_study_design(asset, details)
        if (not details.get("permission_basis")
                or folder not in details.get("provider_names" if provider else "credential_ids", [])):
            raise ValueError(f"Missing exact-identity reuse scope: {folder}")
        assets.add(asset)
        if not provider:
            selected[folder] = record
    snapshot.preload(assets)
    for asset in assets:
        data = snapshot.read(asset)
        if (len(data) > 2 * 1024 * 1024
                or hashlib.sha256(data).hexdigest() != provenance["assets"][asset].get("sha256")):
            raise ValueError(f"Artwork differs from provenance: {asset}")
        suffix = PurePosixPath(asset).suffix.lower()
        if suffix == ".svg":
            if b"<!DOCTYPE" in data.upper() or b"<!ENTITY" in data.upper():
                raise ValueError(f"SVG declarations are not allowed: {asset}")
            try:
                root = ET.fromstring(data)
            except ET.ParseError as error:
                raise ValueError(f"Invalid SVG: {asset}") from error
            if root.tag.rsplit("}", 1)[-1] != "svg":
                raise ValueError(f"Expected SVG root: {asset}")
            for element in root.iter():
                tag = element.tag.rsplit("}", 1)[-1].lower()
                if tag in {"script", "foreignobject", "iframe", "object", "embed", "a", "set"} or tag.startswith("animate"):
                    raise ValueError(f"Active SVG element in {asset}: {tag}")
                for key, value in element.attrib.items():
                    name = key.rsplit("}", 1)[-1].lower()
                    if name.startswith("on") or (name in {"href", "src"} and not value.startswith("#")):
                        raise ValueError(f"Active or remote SVG attribute: {asset}")
                    if (name == "style" and ("\\" in value or "@" in value)) or re.search(
                            r"url\s*\(\s*['\"]?\s*(?!#)[^'\"\s)]", value, re.I):
                        raise ValueError(f"Nonlocal SVG paint/reference: {asset}")
                if tag == "style" and ("\\" in (element.text or "") or "@" in (element.text or "")
                        or re.search(r"url\s*\(\s*['\"]?\s*(?!#)[^'\"\s)]", element.text or "", re.I)):
                    raise ValueError(f"Nonlocal SVG stylesheet: {asset}")
        elif not ((suffix == ".png" and data.startswith(b"\x89PNG\r\n\x1a\n"))
                  or (suffix == ".webp" and data[:4] == b"RIFF" and data[8:12] == b"WEBP")
                  or (suffix in {".jpg", ".jpeg"} and data.startswith(b"\xff\xd8\xff"))):
            raise ValueError(f"Badge image does not match its format: {asset}")
        else:
            from PIL import Image
            with Image.open(BytesIO(data)) as image:
                image.verify()
            with Image.open(BytesIO(data)) as image:
                if image.width * image.height > 16_000_000:
                    raise ValueError(f"Oversized badge dimensions: {asset}")
                badge_asset = any(record.get("asset") == asset for record in selected.values())
                alpha = image.convert("RGBA").getchannel("A")
                if badge_asset and (alpha.getextrema()[0] != 0 or alpha.getbbox() is None):
                    raise ValueError(f"Badge has no usable transparent silhouette: {asset}")
    return {"schema_version": 2, "badges": selected, "providers": providers}, assets


def build(root=ROOT, ref="HEAD"):
    root = Path(root).resolve()
    snapshot = Snapshot(root, ref)
    output = root / "site" / "_site"
    if (redirected(output.parent) or redirected(output)
            or (output.exists() and not output.is_dir())):
        raise ValueError("site/_site must be a real directory with an unredirected parent")
    output.mkdir(parents=True, exist_ok=True)
    stage = output / (".build-" + uuid.uuid4().hex)
    stage.mkdir()
    try:
        workspace = stage / "inputs"
        catalogue, entries, partial, fx, required = load_catalogue(snapshot, workspace)
        artworks, artwork_assets = load_artwork(snapshot, entries + partial)
        required.update(("site/data/badge-artwork.json", "site/badges/provenance.json"))
        flow_model = snapshot.json(flows.DATA_PATH)
        fde_model = snapshot.json(fde.DATA_PATH)
        fde_entries = fde.validate(fde_model)
        mba_model = snapshot.json(fde.MBA_PATH)
        mba_entries = fde.validate(mba_model, "mba")
        study_entries = fde_entries + mba_entries
        if {item["id"] for item in study_entries} & {e["id"] for e in entries + partial}:
            raise ValueError("Course study badge IDs must not be credential IDs")
        study_art = course_badges.prepare(snapshot.json(course_badges.DATA_PATH), study_entries, snapshot.commit[:12])
        certifications, free_certifications = experience.certification_shelves(entries)
        documents, frozen, downloads = publication_paths(snapshot, required, entries, partial)
        snapshot.preload(documents | frozen | downloads | {"site/" + n for n in SITE_ASSETS})
        routes = {p: document_url(p) for p in documents}
        routes.update({p: "reference/" + published_source_path(p) for p in downloads})
        routes.update({p: published_source_path(p) for p in frozen})
        legacy_sources = {published_source_path(p): p for p in documents | frozen}
        if len(legacy_sources) != len(documents | frozen) or len(set(routes.values())) != len(routes):
            raise ValueError("Source layout produces colliding public routes")
        tour_roadmaps = sorted(str(PurePosixPath(e["roadmap"]).with_name("ROADMAP.md"))
                               for e in entries)
        tour_path = ("certz/Azure/AZ900/ROADMAP.md"
                     if "certz/Azure/AZ900/ROADMAP.md" in tour_roadmaps else tour_roadmaps[0])
        tour_example = routes[tour_path]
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
            content = experience.concept_diagrams(
                "".join(safe.output), native_overview=path == "certz/ARCHITECT_PATH.md")
            if path in roadmap_sections:
                overview = str(PurePosixPath(path).with_name("README.md"))
                chart = flows.route_html(
                    roadmap_sections[path], rewriter(path)(overview.split("/")[-1]),
                    rewriter(path)(posixpath.relpath("certz/ARCHITECT_PATH.md", posixpath.dirname(path))),
                )
                content = experience.lessons(content, heads)
                if '<div class="lesson-controls">' not in content:
                    raise ValueError(f"No top-level roadmap sections: {path}")
                content = re.sub(r'(?=<div class="lesson-controls">)', lambda _: chart, content, count=1)
                heads = [heads[0], ("h2", flows.ANCHOR, "Visual roadmap"), *heads[1:]]
            elif path == "certz/ARCHITECT_PATH.md":
                marker = '<h2 id="the-route-in-one-picture">The route in one picture</h2>'
                if marker not in content:
                    raise ValueError("Architect flow insertion heading is missing")
                def flow_link(target):
                    return rewriter(path)(posixpath.relpath(
                        target.split("#", 1)[0], posixpath.dirname(path))
                        + ("#" + target.split("#", 1)[1] if "#" in target else ""))
                content = content.replace(marker, marker + flows.global_html(flow_model, flow_link), 1)
                content = experience.lessons(content, heads, always_visible={"the-route-in-one-picture"})
            else:
                content = experience.lessons(content, heads, final_target="main", final_label="Back to top")
            toc = "".join(f'<li class="toc-{tag}"><a href="#{escape(identifier)}">{escape(text)}</a></li>'
                          for tag, identifier, text in heads)
            parent = str(PurePosixPath(path).parent)
            page_entries = [e for e in entries + partial if experience.folder(e) == parent]
            sibling_nav = ""
            if PurePosixPath(path).name in SOURCE_FILES and parent != ".":
                sibling_nav = '<nav class="reading-tabs" aria-label="Guide pages">' + "".join(
                    f'<a href="{escape(posixpath.relpath(routes[parent + "/" + name], posixpath.dirname(routes[path])))}'
                    f'{"#visual-roadmap" if page_entries and name == "ROADMAP.md" else ""}"'
                    f'{" aria-current=page" if name == PurePosixPath(path).name else ""}>{label}</a>'
                    for name, label in zip(SOURCE_FILES, (
                        ("Explore credential", "View recommended roadmap", "Sources")
                        if page_entries else ("Overview", "Roadmap", "Sources")))
                    if parent + "/" + name in routes) + "</nav>"
            reasons = sorted({e["deferral_reason"] for e in partial
                              if str(PurePosixPath(e["roadmap"]).parent) == parent})
            warning = ("<aside class=\"notice\"><strong>Excluded research · outside reviewed catalogue.</strong> "
                       + " ".join(escape(r) for r in reasons) + "</aside>") if reasons else ""
            credential_context = ""
            if page_entries:
                kinds = " · ".join(dict.fromkeys(
                    experience.KIND_LABELS[e["credential_kind"]] for e in page_entries))
                credential_context = (
                    f'<aside class="credential-context"><strong>Credential type: {escape(kinds)}</strong>'
                    '<p>Explore credential for the overview and issuer requirements. '
                    'View recommended roadmap for this site\'s suggested learning order; '
                    'it is not an issuer requirement or a guarantee of readiness.</p></aside>')
            page_entries = [e for e in entries if experience.folder(e) == parent]
            reader_badges = experience.reader_badges(
                page_entries, artworks,
                posixpath.relpath(".", posixpath.dirname(routes[path])) + "/", cases.provider_key)
            reader_award = ('<div class="reader-award">' + "".join(
                            f'<div><span class="reader-award-name">{escape(e["name"])}'
                            f' · {escape(e["status"])}</span>{experience.award_control(e)}</div>'
                            for e in page_entries) +
                            '<a href="' + posixpath.relpath('collection.html', posixpath.dirname(routes[path]))
                            + '">Open badge case ↗</a></div>') if page_entries else ""
            body = f"""<main id="main" class="reader{" reader-has-badge" if reader_badges else ""}"><aside class="reader-sidebar"><a href="{posixpath.relpath('index.html', posixpath.dirname(routes[path]))}">← Back to library</a>
{reader_badges}<details class="reader-contents"><summary>On this page <span aria-hidden="true">+</span></summary><nav aria-label="On this page"><ol>{toc}</ol></nav></details>{reader_award}</aside>
<article class="document"><p class="eyebrow">Library reader · {escape(path)}</p>{sibling_nav}{credential_context}{warning}{content}
<p class="source-note">Source: <code>{escape(path)}</code> at <code>{snapshot.commit[:12]}</code>. Links without a destination point outside this publication's explicit scope or to an unavailable anchor.</p></article></main>"""
            generated[routes[path]] = shell(title, body, routes[path], snapshot.commit, tour_example).encode()
        course_cards = [(item, fde.library_card(item, study_art[item["id"]])) for item in study_entries]
        for path, title, shelf in (
            ("index.html", "Learning desk", "home"),
            ("certifications.html", "Certifications", "certifications"),
            ("free.html", "Free Certifications", "free"),
        ):
            body = experience.library(entries, partial, catalogue, fx, artworks, cases.provider_key,
                                      shelf, course_cards if shelf == "home" else ())
            generated[path] = shell(title, body, path, snapshot.commit, tour_example).encode()
        generated["collection.html"] = shell(
            "Your badge cases", cases.render_collection(entries, artworks),
            "collection.html", snapshot.commit, tour_example).encode()
        generated["course-cases.html"] = shell(
            "Course badge cases", cases.render_course_collection(
                study_entries, study_art, course_badges.FORMS, course_badges.provider_identity),
            "course-cases.html", snapshot.commit, tour_example).encode()
        generated["courses.html"] = shell("Courses", fde.render(
            fde_model, fde_entries, study_art, mba_model, mba_entries),
            "courses.html", snapshot.commit, tour_example).encode()
        generated["fde.html"] = shell("Courses", fde.render(fde_model, fde_entries, study_art),
                                      "fde.html", snapshot.commit, tour_example).encode()
        generated.update(course_badges.assets(study_entries, study_art))
        if any(item["provider"] == "freeCodeCamp" for item in fde_entries):
            for path, target in course_badges.BRAND_ASSETS.items():
                generated[target] = snapshot.read(path)
        generated["fde-resources.json"] = snapshot.read(fde.DATA_PATH)
        generated["mba-resources.json"] = snapshot.read(fde.MBA_PATH)
        generated["assets/collection-data.js"] = (
            '"use strict";window.CertzCollectionCatalogue = Object.freeze('
            + json.dumps(sorted(e["id"] for e in entries)) + ');\n'
            + 'window.CertzCollectionStartingEarned = Object.freeze('
            + json.dumps(["microsoft-azure-fundamentals", "microsoft-azure-ai-fundamentals"])
            + ');\n').encode()
        for asset in artwork_assets:
            generated["assets/badges/" + str(PurePosixPath(asset).relative_to("site/badges"))] = snapshot.read(asset)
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
                legacy_target = posixpath.normpath(posixpath.join(
                    posixpath.dirname(published_source_path(path)), unquote(parsed.path)))
                target = legacy_sources.get(legacy_target)
                if target not in documents:
                    if target not in frozen:
                        raise ValueError(f"Unpublished destination in frozen HTML: {path}: {href}")
                    continue
                alias = legacy_target + "/index.html"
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
            "professional_certifications": len(certifications),
            "free_certifications": len(free_certifications),
            "home_badges": len(entries) + len(study_entries),
            "course_provider_cases": len({item["provider"] for item in study_entries}),
            "course_resources": len(study_entries),
            "mba_resources": len(mba_entries),
            "fde_resources": len(fde_entries),
            "fde_free_learning": sum(e["learning_cost"] == "free" for e in fde_entries),
            "partial_entries": len(partial),
            "visual_roadmaps": len(roadmap_sections),
            "badge_artwork": dict(sorted(Counter(
                record["kind"] for record in artworks["badges"].values()).items())),
            "badge_cases": len({cases.provider_key(e) for e in entries}),
            "provider_logos": len(artworks["providers"]),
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
