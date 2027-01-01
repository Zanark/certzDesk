"""Offline publication-scope tests; fixture commits never affect the real repo."""

import copy
from html.parser import HTMLParser
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import time
from types import SimpleNamespace
import unittest
from urllib.parse import unquote, urlsplit
import uuid


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("build_site", ROOT / "site" / "tools" / "build_site.py")
site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(site)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.ids = set()
        self.remote_assets = []
        self.cards = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "href" in attrs:
            self.hrefs.append(attrs["href"])
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag in {"img", "script", "iframe", "link"}:
            url = attrs.get("src", attrs.get("href", ""))
            if urlsplit(url).scheme or url.startswith("//"):
                self.remote_assets.append(url)
        if "data-card" in attrs:
            self.cards.append(attrs)


def command(root, *args):
    return subprocess.check_output(
        ["git", "-C", str(root), *args], stderr=subprocess.STDOUT
    ).decode().strip()


def remove_fixture(path):
    def writable_then_remove(function, target, _error):
        os.chmod(target, stat.S_IWRITE)
        for attempt in range(20):
            try:
                function(target)
                return
            except PermissionError as error:
                if getattr(error, "winerror", None) != 32 or attempt == 19:
                    raise
                time.sleep(0.05)
    shutil.rmtree(path, onexc=writable_then_remove)


class WebsiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = ROOT / "site" / "tests" / (".site-fixture-" + uuid.uuid4().hex[:8])
        cls.fixture.mkdir()
        cls.addClassCleanup(remove_fixture, cls.fixture)
        command(cls.fixture, "init", "-q")
        command(cls.fixture, "config", "user.name", "Offline site fixture")
        command(cls.fixture, "config", "user.email", "fixture@example.invalid")
        command(cls.fixture, "config", "commit.gpgsign", "false")
        cls.write(".gitignore", "_site/\nprivate/\n")
        for path in ("site/tools/build_catalog.py", "site/data/fx-reference.json"):
            # Reuse the contract from HEAD, never concurrent working-tree edits.
            cls.write(path, site.git(ROOT, "show", "HEAD:" + path))
        for name in site.SITE_ASSETS:
            cls.write("site/" + name, (ROOT / "site" / name).read_bytes())
        cls.entries = []
        for identifier, category, price, status in (
            ("free", "always_free", "0", "active"),
            ("subscription", "paid", "20.005", "active"),
            ("waiver", "conditional", "0", "beta"),
            ("unknown", "unverified", None, "unverified"),
            ("azure", "azure_deferred", None, "retiring"),
            ("retired", "paid", "99", "retired"),
            ("partial-one", "always_free", "0", "active"),
            ("partial-two", "paid", "25", "active"),
            ("partial-three", "unverified", None, "unverified"),
        ):
            entry = {
                "id": identifier, "name": identifier.title() + " Award",
                "provider": "Example University" if identifier == "free" else "Example Cloud",
                "credential_kind": "digital_badge" if identifier == "free" else "professional_certification",
                "free_status": category, "status": status,
                "official_url": "https://example.org/award",
                "verified_on": "2026-12-12",
                "architect_role": "Design a cloud AI system",
                "roadmap": f"certz/Example/{identifier}/README.md",
                "additional_costs": "Mandatory prerequisite USD 50; cloud runtime is extra.",
                "waiver_summary": "Eligibility is not guaranteed." if category == "conditional" else "Standing programme evidence.",
                "renewal_summary": "Renewal conditions must be checked.",
                "prerequisites_summary": "Prerequisite credential required.",
                "price": {"amount": price, "currency": "USD",
                          "basis": "per month subscription" if identifier == "subscription" else "per assessment",
                          "verified_on": "2026-12-11",
                          "source_url": "https://example.org/price"},
            }
            cls.entries.append(entry)
            if identifier == "azure":
                entry["price"]["amount"] = None
                entry["budget_estimate"] = {
                    "minimum": 5000, "maximum": 8000, "currency": "INR",
                    "basis": "One exam attempt; India planning only.",
                    "estimated_on": "2026-12-16",
                    "rationale": "Family-based assumption, not an official quote.",
                    "source_urls": ["https://example.org/budget-evidence"],
                    "starting_total": {"minimum": 10000, "maximum": 16000,
                                       "basis": "Target plus one prerequisite only if not held."},
                }
            for name in site.SOURCE_FILES:
                cls.write(f"certz/Example/{identifier}/{name}",
                          f"# {identifier.title()} {name}\n\n## Start here\n\n"
                          "A real explanation, not a file listing.\n\n"
                          "[Roadmap](ROADMAP.md#start-here) · [Sources](SOURCES.md) · "
                          "[Home](../../../README.md)\n\n"
                          "| Concept | Meaning |\n| --- | --- |\n| Cloud | A service |\n\n"
                          "```python\nprint('<safe>')\n```\n")
        cls.write("certz/Example/catalogue.json", json.dumps({"credentials": cls.entries}))
        cls.write("site/badges/fixture.svg",
                  '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64">'
                  '<circle cx="32" cy="32" r="28" fill="#1465ca"/></svg>')
        cls.artworks = {"schema_version": 2, "badges": {
            e["id"]: {
                "asset": "site/badges/fixture.svg", "kind": "issuer-art", "status": "verified",
                "source_url": "https://example.org/", "label": "Synthetic test fixture only",
            } for e in cls.entries}}
        cls.write("site/data/badge-artwork.json", json.dumps(cls.artworks))
        cls.write("site/badges/provenance.json", json.dumps({"assets": {
            "site/badges/fixture.svg": {
                "credential_ids": [e["id"] for e in cls.entries],
                "permission_basis": "Synthetic test fixture, not actual credential artwork",
                "sha256": site.hashlib.sha256((cls.fixture / "site/badges/fixture.svg").read_bytes()).hexdigest(),
            }}}))
        cls.release = {"manifests": ["certz/Example/catalogue.json"],
                       "deferred_credentials": [
                           {"id": e["id"], "reason": (
                               "Unverified award candidate; issuance evidence not cleared."
                               if e["id"] == "partial-three"
                               else "Partial teaching map; review not cleared.")}
                           for e in cls.entries if e["id"].startswith("partial-")]}
        cls.write("site/data/catalogue-release.json", json.dumps(cls.release))
        for path in site.PUBLIC_DOCS:
            cls.write(path, "# Public reference\n\n## Read next\n\nPublic navigation.\n")
        cls.write("certz/ARCHITECT_PATH.md", "# Architect path\n\n"
                  "## The route in one picture\n\nRead the flow.\n\n## Read next\n\nBegin here.\n")
        cls.flow_model = {
            "title": "A small architect route", "intro": "Choose one branch; revise after a break.",
            "stages": [{
                "id": "start-from-zero", "title": "Start with a free foundation",
                "description": "First understand the example; no paid exam is compulsory.",
                "links": [{"label": "Free overview", "target": "certz/Example/free/README.md#start-here"}],
                "choices": [{
                    "title": "One optional cloud", "description": "Not every cloud is required.",
                    "links": [{"label": "Read the route", "target": "certz/Example/free/ROADMAP.md#visual-roadmap"}],
                }],
            }],
        }
        cls.write(site.flows.DATA_PATH, json.dumps(cls.flow_model))
        cls.write(site.fde.DATA_PATH, json.dumps({
            "schema_version": 1, "reviewed_on": "2026-12-12",
            "scope": "Synthetic FDE fixture, not an actual provider.",
            "resources": [{
                "id": "fde-fixture", "title": "Fixture course", "provider": "Example",
                "category": "foundations", "type": "course",
                "learning_cost": "free", "credential_cost": "paid",
                "access": "global-online", "level": "beginner",
                "description": "Synthetic course", "fde_use": "Test delivery",
                "practice": "Build a test", "prerequisites": "None",
                "source_url": "https://example.org/course",
                "cost_url": "https://example.org/fees",
                "notes": "Free study, paid credential.",
                "verified_date": "2026-12-12",
            }],
        }))
        cls.write(site.fde.MBA_PATH, json.dumps({
            "schema_version": 1, "reviewed_on": "2026-12-12",
            "scope": "Synthetic MBA-style studies, not degree credit.",
            "resources": [{
                "id": "mba-fixture", "title": "Fixture finance", "provider": "Example",
                "category": "finance", "type": "course",
                "learning_cost": "free", "credential_cost": "free", "access": "global-online", "level": "intermediate",
                "description": "Synthetic finance course", "tech_use": "Validate investment planning",
                "award": "completion-certificate", "requirements": "Complete the final assessment.", "study_time": "1 h",
                "practice": "Build a synthetic spreadsheet.", "prerequisites": "None",
                "source_url": "https://example.org/finance", "cost_url": "https://example.org/free",
                "notes": "Free study and certificate, no degree credit.", "verified_date": "2026-12-12",
            }],
            "route": [
                {"title": "Compare costs", "category": "finance", "task": "Write a budget.",
                 "recall": "Name one cost.", "resources": ["mba-fixture"]},
            ],
        }))
        cls.write(site.fde.AI_PATH, json.dumps({
            "schema_version": 1, "reviewed_on": "2026-12-12",
            "scope": "Synthetic development course.",
            "resources": [{
                "id": "ai-fixture", "title": "Fixture testing", "provider": "Example",
                "category": "review-testing", "type": "course",
                "learning_cost": "free", "credential_cost": "unknown", "tools": "Compute may cost extra",
                "access": "global-online", "level": "beginner", "study_time": "1 h",
                "description": "Synthetic testing course", "tech_use": "Review a generated change.",
                "practice": "Test a boundary.", "prerequisites": "Basic Python",
                "source_url": "https://example.org/testing", "cost_url": "https://example.org/free",
                "notes": "Course only.", "verified_date": "2026-12-12",
            }],
            "route": [{"title": "Test a change", "category": "review-testing", "task": "Try an empty file.",
                       "recall": "What failed?", "resources": ["ai-fixture"]}],
        }))
        cls.write(site.course_badges.DATA_PATH, json.dumps({
            "schema_version": 1,
            "providers": {"Example": ["example", "shield", "folio", "#c5e0ff", "#435c89", "#212a44", "Example folio"]},
            "identities": {"Example": ["https://example.org/", "EXAMPLE", "M7 17h34v20h-34z", "Fixture motif."]},
            "badges": {"fde-fixture": ["FIXTURE", "M6 13h36v23H6z M12 30l7-9 7 5 10-9"],
                       "ai-fixture": ["TEST", "M9 20l9 9 19-16"],
                       "mba-fixture": ["FINANCE", "M5 10h34v20h-34z M13 16h21"]},
        }))
        cls.write("README.md", """# Library

## Read next

[Free overview](certz/Example/free/README.md)
[Learning sequence](certz/ARCHITECT_PATH.md#read-next)
[Detailed catalogue](certz/catalogue/README.md#read-next)
[Frozen HTML](certz/2027/editions/2026-12-12/report.html)
[Frozen PDF](certz/2027/editions/2026-12-12/report.pdf)
[Private](.agent-context/STATE.md)
[Out of scope](unreleased/README.md)
[Bad anchor](certz/Example/free/README.md#nonexistent)
[Unsafe](javascript:alert)

![No remote image](https://example.org/tracker.png)
<script>PRIVATE_SCRIPT_SENTINEL</script>
<iframe src="https://example.org/embed">blocked embed</iframe>
<a href="https://example.org/official" onclick="evil()">Official</a>
""")
        cls.write("certz/Example/README.md", "# Example provider\n\n[Free](free/README.md)\n")
        cls.write("certz/catalogue/README.md",
                  "# Catalogue\n\n## Read next\n\n[Free overview](../Example/free/README.md)\n")
        cls.frozen = (b'<!doctype html><html lang="en"><title>Frozen</title>'
                      b'<p>Untouched edition.</p><a href="../../../Example/free/README.md">'
                      b'Original source link</a><a href="../../../README.md">'
                      b'Original root link</a></html>')
        cls.write(site.FROZEN_ASSETS[0], cls.frozen)
        cls.write(site.FROZEN_ASSETS[1], b"%PDF-1.7\nfrozen fixture bytes\n")
        cls.write(".agent-context/STATE.md", "PRIVATE_CONTEXT_SENTINEL")
        cls.write("unreleased/README.md", "UNRELEASED_DRAFT_SENTINEL")
        cls.write("unreleased/catalogue.json", '{"credentials": []}')
        command(cls.fixture, "add", ".")
        command(cls.fixture, "commit", "-qm", "Offline fixture snapshot")
        cls.commit = command(cls.fixture, "rev-parse", "HEAD")
        cls.write("private/ignored.md", "IGNORED_PRIVATE_SENTINEL")
        cls.write("certz/Example/free/README.md", "DIRTY_DRAFT_SENTINEL")
        cls.write("certz/Example/draft/README.md", "UNTRACKED_DRAFT_SENTINEL")
        cls.report = site.build(cls.fixture, "HEAD")

    @classmethod
    def write(cls, path, value):
        target = cls.fixture / Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(value if isinstance(value, bytes) else value.encode())

    def text(self, path="index.html"):
        return (self.fixture / "site" / "_site" / Path(path)).read_text(encoding="utf-8")

    def test_counts_release_deferrals_and_free_are_separate(self):
        self.assertEqual(self.report["reviewed_entries"], 6)
        self.assertEqual(self.report["free_entries"], 1)
        self.assertEqual(self.report["partial_entries"], 3)
        main, certifications, free = Links(), Links(), Links()
        main.feed(self.text())
        certifications.feed(self.text("certifications.html"))
        free.feed(self.text("free.html"))
        self.assertEqual(len(main.cards), 6)
        self.assertIn("data-course-library-card", self.text())
        courses = self.text("courses.html")
        self.assertIn('id="mba-fixture"', courses)
        self.assertIn('data-track="mba"', courses)
        self.assertIn("Free course completion certificate", courses)
        self.assertLess(courses.index('id="fde-catalogue"'), courses.index('id="mba-route"'))
        self.assertLess(courses.index('id="mba-route"'), courses.index('class="course-track"'))
        self.assertLess(courses.index('class="course-track"'), courses.index('class="course-scope"'))
        self.assertLess(self.text("fde.html").index('id="fde-route"'), self.text("fde.html").index('class="course-scope"'))
        self.assertNotIn('id="mba-fixture"', self.text("fde.html"))
        self.assertIn('data-track="ai"', courses)
        self.assertIn('href="#ai-fixture"', courses)
        self.assertIn("Compute may cost extra", courses)
        self.assertIn('data-course-pin="ai-fixture"', self.text("course-cases.html"))
        self.assertIn('href="courses.html#ai-fixture"', self.text())
        self.assertEqual(json.loads(self.text("ai-development-resources.json"))["resources"][0]["id"], "ai-fixture")
        for name in ("fde.html", "certifications.html", "free.html", "assets/collection-data.js"):
            self.assertNotIn("ai-fixture", self.text(name))
        self.assertEqual(len(certifications.cards), 5)
        self.assertTrue(all(card["data-kind"] == "professional_certification" for card in certifications.cards))
        self.assertFalse(free.cards)  # The fixture's only standing-free entry is a digital badge.
        self.assertIn("No standing-free professional certifications are listed.", self.text("free.html"))
        self.assertIn('href="index.html?cost=always_free#badge-library"', self.text("free.html"))
        self.assertIn("Excluded research · outside reviewed catalogue (3)", self.text())
        self.assertIn("Excluded research · outside reviewed catalogue.", self.text("read/Example/partial-one/README.html"))
        candidate_reason = "Unverified award candidate; issuance evidence not cleared."
        self.assertIn(candidate_reason, self.text())
        self.assertIn(candidate_reason, self.text("read/Example/partial-three/README.html"))
        self.assertNotIn("partial-one", self.text("free.html"))
        for path in ("index.html", "free.html"):
            page = self.text(path)
            self.assertNotIn('class="free-callout', page)
            self.assertNotIn("genuinely FREE credentials", page)
            self.assertNotIn('aria-label="What does FREE include?"', page)
            self.assertEqual(page.count('class="free-definition"'), 1)
            self.assertIn("FREE means no mandatory assessment or issuance fee", page)
            self.assertIn("Runtime, optional subscriptions and future prices are separate.", page)
            self.assertIn("A collection tick is self-reported, not issuer verification.", page)

    def test_credential_types_are_visible_and_exploration_has_distinct_destinations(self):
        main = self.text()
        for path in ("index.html", "free.html"):
            page = self.text(path)
            self.assertNotIn('class="desk-route-preview"', page)
            self.assertNotIn("THE BIG PICTURE", page)
            self.assertIn('href="read/ARCHITECT_PATH.html#the-route-in-one-picture"', page)
        self.assertIn("Not every credential is a professional certification.", main)
        self.assertLess(main.index('name="kind"'), main.index('class="filter-disclosure"'))
        self.assertEqual(main.count('name="kind"'), 1)
        self.assertIn("Professional certifications: 5. Other credential types: 1.", main)
        for kind, label in site.experience.KIND_LABELS.items():
            with self.subTest(kind=kind):
                entry = {**self.entries[0], "credential_kind": kind}
                rendered = site.experience.card(
                    entry, SimpleNamespace(fee_cells=lambda *_args: ("USD 0", "INR 0")), {},
                    site.Snapshot(self.fixture, self.commit).json("site/data/badge-artwork.json"),
                    site.cases.provider_key)
                self.assertIn(f'data-kind="{kind}"', rendered)
                self.assertIn(f'<span class="credential-kind">{label}</span>', rendered)
                self.assertIn('href="read/Example/free/README.html">Explore credential', rendered)
                self.assertIn('href="read/Example/free/ROADMAP.html#visual-roadmap">View recommended roadmap', rendered)
                self.assertIn('class="sticker-stage" href="read/Example/free/README.html"', rendered)
        reader = self.text("read/Example/azure/README.html")
        self.assertIn("Credential type: Professional certification", reader)
        self.assertIn('href="ROADMAP.html#visual-roadmap">View recommended roadmap', reader)
        self.assertIn("not an issuer requirement", reader)

    def test_reader_badges_follow_reviewed_credentials_not_generic_documents(self):
        for entry in self.entries:
            for name in site.SOURCE_FILES:
                page = self.text("read/Example/" + entry["id"] + "/" + name.replace(".md", ".html"))
                with self.subTest(credential=entry["id"], document=name):
                    if entry["id"].startswith("partial-"):
                        self.assertNotIn("data-reader-badge", page)
                    else:
                        self.assertIn(f'data-credential-id="{entry["id"]}"', page)
                        self.assertIn('src="../../../assets/badges/fixture.svg"', page)
                        self.assertIn("Display model, not an achievement", page)
                        self.assertIn(f'data-award-toggle="{entry["id"]}"', page)
        for path in ("read/README.html", "read/ARCHITECT_PATH.html", "read/docs/PRICING.html"):
            self.assertNotIn("data-reader-badge", self.text(path))

    def test_reader_badges_keep_distinct_bindings_when_a_guide_is_shared(self):
        first = self.entries[0]
        second = {**first, "id": "separate-award", "name": "Separate credential"}
        artwork = copy.deepcopy(self.artworks)
        artwork["badges"][second["id"]] = artwork["badges"][first["id"]]
        rendered = site.experience.reader_badges([first, second], artwork, "../../../", site.cases.provider_key)
        for entry in (first, second):
            self.assertIn(f'data-credential-id="{entry["id"]}"', rendered)
            self.assertIn(f'data-provider="{site.cases.provider_key(entry)}"', rendered)
            self.assertIn(f'aria-label="Metal study model: {entry["name"]}"', rendered)
        self.assertEqual(rendered.count("data-reader-badge "), 2)

    def test_reader_badges_reuse_case_brand_grouping(self):
        first = self.entries[0]
        for lane, issuer, expected in (
                ("Azure", "Microsoft Applied Skills", "Azure"),
                ("Google-Career", "Google Career Certificates", "Google"),
                ("AWS", "AWS", "AWS")):
            with self.subTest(lane=lane):
                entry = {**first, "provider": issuer, "roadmap": f"{lane}/sample/README.md"}
                rendered = site.experience.reader_badges(
                    [entry], self.artworks, "../../../", site.cases.provider_key)
                self.assertIn(f'data-provider="{expected}"', rendered)

    def test_committed_ref_excludes_dirty_ignored_private_and_unreleased(self):
        self.assertEqual(self.report["commit"], self.commit)
        combined = b"\n".join(p.read_bytes() for p in (self.fixture / "site" / "_site").rglob("*") if p.is_file())
        for marker in (b"DIRTY_DRAFT_SENTINEL", b"UNTRACKED_DRAFT_SENTINEL",
                       b"PRIVATE_CONTEXT_SENTINEL", b"IGNORED_PRIVATE_SENTINEL",
                       b"UNRELEASED_DRAFT_SENTINEL"):
            self.assertNotIn(marker, combined)
        self.assertNotIn(".agent-context/STATE.md", self.report["input_paths"])

    def test_supplied_art_links_identify_the_credential_not_image_provenance(self):
        snapshot = site.Snapshot(self.fixture, "HEAD")
        catalogue, _, _, fx, _ = site.load_catalogue(snapshot, self.fixture / "source-link-inputs")
        row = self.entries[0]
        artwork = copy.deepcopy(self.artworks)
        artwork["badges"][row["id"]]["kind"] = "user-supplied"
        rendered = site.experience.card(row, catalogue, fx["units_per_eur"], artwork, site.cases.provider_key)
        self.assertIn(">Credential information ↗</a>", rendered)
        self.assertNotIn(">Artwork source ↗</a>", rendered)
        artwork["badges"][row["id"]]["kind"] = "issuer-art"
        rendered = site.experience.card(row, catalogue, fx["units_per_eur"], artwork, site.cases.provider_key)
        self.assertIn(">Artwork source ↗</a>", rendered)
        self.assertFalse((self.fixture / "site" / "_site" / "read" / "unreleased").exists())

    def test_docs_are_readable_with_toc_tabs_and_rewritten_links(self):
        rendered = self.text("read/Example/free/README.html")
        self.assertIn("A real explanation, not a file listing.", rendered)
        self.assertIn('aria-label="On this page"', rendered)
        self.assertIn('id="start-here"', rendered)
        self.assertIn('href="ROADMAP.html#start-here"', rendered)
        self.assertIn('aria-label="Guide pages"', rendered)
        self.assertIn("<table>", rendered)
        self.assertIn("&lt;safe&gt;", rendered)
        self.assertIn('href="catalogue/README.html#read-next"', self.text("read/README.html"))
        self.assertIn('href="../Example/free/README.html"',
                      self.text("read/catalogue/README.html"))

    def test_all_generated_local_links_and_anchors_resolve(self):
        output = self.fixture / "site" / "_site"
        indexes = {}
        for path in output.rglob("*.html"):
            index = Links()
            index.feed(path.read_text(encoding="utf-8"))
            self.assertFalse(index.remote_assets, path)
            indexes[path.resolve()] = index
        for path, index in indexes.items():
            for href in index.hrefs:
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
                if target.is_dir():
                    target = target / "index.html"
                self.assertTrue(target.is_file(), (path, href))
                if url.fragment and target in indexes:
                    self.assertIn(unquote(url.fragment), indexes[target].ids, (path, href))

    def test_sanitization_and_no_remote_asset_or_network_code(self):
        rendered = self.text("read/README.html")
        self.assertNotIn("PRIVATE_SCRIPT_SENTINEL", rendered)
        self.assertNotIn("<iframe", rendered)
        self.assertNotIn("onclick=", rendered)
        self.assertNotIn("javascript:", rendered)
        self.assertNotIn("tracker.png", rendered)
        self.assertIn('href="https://example.org/official"', rendered)
        self.assertNotIn('href="../.agent-context', rendered)
        script = self.text("assets/site.js")
        for network_api in ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket"):
            self.assertNotIn(network_api, script)
        self.assertNotIn("@import", self.text("assets/site.css"))
        self.assertNotIn("url(http", self.text("assets/site.css"))

    def test_omitted_links_are_reported_not_copied(self):
        targets = {link["target"] for link in self.report["omitted_links"]}
        self.assertIn(".agent-context/STATE.md", targets)
        self.assertIn("unreleased/README.md", targets)
        self.assertIn("certz/Example/free/README.md#nonexistent", targets)

    def test_fees_reuse_decimal_and_preserve_basis_status_and_extras(self):
        rendered = self.text()
        self.assertIn("USD 20.00", rendered)  # Decimal format, no float conversion.
        self.assertIn("~INR 1,849", rendered)
        for phrase in ("per month subscription", "Mandatory prerequisite USD 50",
                       "Eligibility is not guaranteed.", "Public fee unverified",
                       "~INR 5,000-8,000", "~INR 10,000-16,000",
                       "Not an official price", "retiring", "retired", "2026-12-11"):
            self.assertIn(phrase, rendered)
        self.assertNotIn("Deferred pricing", rendered)
        self.assertNotIn("Unknown Award", self.text("free.html"))
        self.assertNotIn("Waiver Award", self.text("free.html"))

    def test_frozen_editions_are_byte_exact(self):
        for path in site.FROZEN_ASSETS:
            self.assertEqual((self.fixture / "site" / "_site" / site.published_source_path(path)).read_bytes(),
                             (self.fixture / Path(path)).read_bytes())
        alias = self.text("Example/free/README.md/index.html")
        self.assertIn("Continue to the readable guide", alias)
        self.assertIn("read/Example/free/README.html", alias)
        self.assertIn("read/README.html", self.text("README.md/index.html"))

    def test_no_javascript_remains_useful_and_controls_are_labeled(self):
        rendered = self.text()
        self.assertIn("Free Award", rendered)
        self.assertIn("Costs, conditions & prerequisites", rendered)
        self.assertIn('<form class="filters" hidden', rendered)
        self.assertIn('href="free.html"', rendered)
        self.assertIn('class="sun"', rendered)
        self.assertIn('class="moon"', rendered)
        self.assertIn('aria-live="polite"', rendered)
        self.assertIn("prefers-reduced-motion", self.text("assets/site.css"))

    def test_native_flow_links_order_revisions_and_research_warning(self):
        rendered = self.text("read/Example/free/ROADMAP.html")
        self.assertIn('id="visual-roadmap"', rendered)
        self.assertIn('aria-label="Roadmap section reading order"', rendered)
        self.assertIn('href="#start-here"', rendered)
        self.assertIn("Not yet · loop back", rendered)
        self.assertIn("not exam prerequisites", rendered)
        self.assertIn("ARCHITECT_PATH.html", rendered)
        self.assertNotIn("<svg", rendered)
        self.assertEqual(self.report["visual_roadmaps"], 9)
        partial = self.text("read/Example/partial-three/ROADMAP.html")
        self.assertLess(partial.index("Excluded research"), partial.index('id="visual-roadmap"'))
        architect = self.text("read/ARCHITECT_PATH.html")
        self.assertIn('class="flow-choices"', architect)
        self.assertIn('id="flow-start-from-zero"', architect)
        self.assertIn("ROADMAP.html#visual-roadmap", architect)

    def test_managed_mermaid_is_idempotent_preserves_intro_and_has_text_route(self):
        source = "# Example\n\n**Learning only: booking is unavailable.**\n\n## Recall first\n\nMemory.\n\n## Retry\n\nPractice.\n"
        heads = [("h1", "example", "Example"), ("h2", "recall-first", "Recall first"),
                 ("h3", "one-detail", "One detail"), ("h2", "retry", "Retry")]
        updated = site.flows.update_source(source, heads)
        self.assertEqual(updated, site.flows.update_source(updated, heads))
        self.assertLess(updated.index("booking is unavailable"), updated.index(site.flows.START))
        self.assertIn("accTitle:", updated)
        self.assertIn("accDescr:", updated)
        self.assertIn('click R01 "#recall-first"', updated)
        self.assertIn("[Retry](#retry)", updated)
        self.assertIn('RECALL -->|"Not yet"| REPAIR', updated)
        self.assertNotIn('RECALL -->|"Not yet"| R01', updated)
        self.assertIn("[Open this credential's overview](README.md)", updated)
        excluded = site.flows.update_source(source, heads, ["Partial teaching map; not cleared."])
        self.assertLess(excluded.index("Excluded research"), excluded.index("```mermaid"))
        self.assertEqual(site.flows.strip_managed(updated), source)
        rendered = site.flows.route_html(site.flows.sections(heads), "README.html", "../ARCHITECT_PATH.html")
        self.assertLess(rendered.index("Recall first"), rendered.index(">Retry</a>"))
        self.assertIn('href="#one-detail"', rendered)
        self.assertEqual(len(site.flows.groups([{}] * 19)), 19)
        for invalid in (site.flows.START, site.flows.END + site.flows.START):
            with self.assertRaises(ValueError):
                site.flows.strip_managed(invalid)
        with self.assertRaises(ValueError):
            site.flows.sections([("h2", "visual-roadmap", "Reserved")])

    def test_distinct_skill_sections_do_not_collapse_into_shared_boxes(self):
        sections = [{"id": f"skill-{i}", "title": f"Skill {i}", "topics": []}
                    for i in range(1, 20)]
        rendered = site.flows.route_html(sections, "README.html", "../ARCHITECT_PATH.html")
        self.assertEqual(rendered.count('class="flow-node"'), 19)
        source = site.flows.markdown_block(sections)
        for i in range(1, 20):
            self.assertIn(f'R{i:02d}["Skill {i}"]', source)
            self.assertIn(f'click R{i:02d} "#skill-{i}"', source)

    def test_flow_data_fails_closed_and_escapes_labels(self):
        broken = copy.deepcopy(self.flow_model)
        broken["stages"][0]["links"][0]["target"] = ".agent-context/STATE.md"
        with self.assertRaises(ValueError):
            site.flows.global_html(broken, lambda _: None)
        for target in ("https://example.org/", "//example.org/path", "../README.md", "README.md?key=value"):
            broken["stages"][0]["links"][0]["target"] = target
            with self.assertRaises(ValueError):
                site.flows.global_html(broken, lambda _: "allowed.html")
        broken = copy.deepcopy(self.flow_model)
        broken["stages"][0]["title"] = '<script>alert("no")</script>'
        rendered = site.flows.global_html(broken, lambda _: "allowed.html")
        self.assertNotIn("<script>", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        broken["stages"].append(broken["stages"][0])
        with self.assertRaises(ValueError):
            site.flows.global_html(broken, lambda _: "allowed.html")

    def test_actual_filter_predicate_combines_search_provider_kind_and_cost(self):
        node = shutil.which("node")
        if not node:
            if os.environ.get("CI"):
                self.fail("Node.js is required for actual filter tests in CI")
            self.skipTest("Node.js unavailable; actual filter predicate not executed")
        script = r"""
const assert = require('node:assert/strict');
const {matches} = require(process.argv[1]);
const c = {search:'free cloud ai award',provider:'Example',kind:'digital_badge',cost:'always_free'};
assert(matches(c, {}));
assert(matches(c, {q:'  CLOUD   ai ',provider:'Example',kind:'digital_badge',cost:'always_free'}));
for (const f of [{q:'cloud missing'}, {provider:'Other'}, {kind:'course_certificate'}, {cost:'conditional'}]) {
  assert.equal(matches(c,f), false);
}
assert(matches(c,{q:'cloud ai'}));
assert.equal(matches({...c,cost:'conditional'},{cost:'always_free'}),false);
assert.equal(matches({...c,cost:'unverified'},{cost:'always_free'}),false);
"""
        subprocess.run([node, "-e", script, str(ROOT / "site" / "site.js")], check=True)

    def test_unsafe_public_paths_and_missing_commits_fail_closed(self):
        for path in ("../private.md", "/absolute.md", ".agent-context/STATE.md",
                     "certz/Example/../private.md", "Example\\free\\README.md", "C:/file.md"):
            with self.assertRaises(ValueError, msg=path):
                site.public_path(path)
        with self.assertRaises(subprocess.CalledProcessError):
            site.Snapshot(self.fixture, "not-a-committed-ref")

    def test_catalogue_rejects_stale_deferrals_and_invalid_money(self):
        snapshot = site.Snapshot(self.fixture, self.commit)
        broken = copy.deepcopy(self.release)
        broken["deferred_credentials"].append({"id": "missing", "reason": "Not real"})
        snapshot.cache["site/data/catalogue-release.json"] = json.dumps(broken).encode()
        work = self.fixture / "validation-fixture"
        try:
            with self.assertRaisesRegex(ValueError, "Unknown deferred credential"):
                site.load_catalogue(snapshot, work)
        finally:
            shutil.rmtree(work)
        snapshot = site.Snapshot(self.fixture, self.commit)
        invalid = copy.deepcopy(self.entries)
        invalid[0]["price"]["amount"] = "-1"
        snapshot.cache["certz/Example/catalogue.json"] = json.dumps({"credentials": invalid}).encode()
        try:
            with self.assertRaises(ValueError):
                site.load_catalogue(snapshot, work)
        finally:
            shutil.rmtree(work)

    def test_rebuild_cleans_only_previously_managed_paths(self):
        output = self.fixture / "site" / "_site"
        unrelated = output / "keep-user-file.txt"
        unrelated.write_text("untouched", encoding="utf-8")
        site.build(self.fixture, self.commit)
        self.assertEqual(unrelated.read_text(encoding="utf-8"), "untouched")
        self.assertFalse(list(output.glob(".build-*")))

    def test_committed_catalogue_rehearsal_matches_validator_and_links(self):
        # Keep full credential paths below MAX_PATH even in a nested QA checkout.
        fixture = ROOT / (".q-" + uuid.uuid4().hex[:8])
        fixture.mkdir()
        self.addCleanup(remove_fixture, fixture)
        snapshot = site.Snapshot(ROOT, "HEAD")
        # Freeze only the newly admitted Azure slice, not unrelated dirty root work.
        for source in (ROOT / "certz" / "Azure").rglob("*"):
            if source.is_file() and source.suffix in {".md", ".json"}:
                path = source.relative_to(ROOT).as_posix()
                snapshot.files[path] = "working-azure-slice"
                snapshot.cache[path] = source.read_bytes()
        workspace = fixture / "inputs"
        catalogue, entries, partial, fx, required = site.load_catalogue(snapshot, workspace)
        documents, frozen, downloads = site.publication_paths(snapshot, required, entries, partial)
        for path in documents | frozen | downloads | {"site/tools/build_catalog.py"}:
            target = fixture / Path(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(snapshot.read(path))
        shutil.rmtree(workspace)
        for name in site.SITE_ASSETS:
            target = fixture / "site" / name
            target.parent.mkdir(exist_ok=True)
            target.write_bytes((ROOT / "site" / name).read_bytes())
        artwork = json.loads((ROOT / "site" / "data" / "badge-artwork.json").read_text(encoding="utf-8"))
        art_paths = {record["asset"] for record in artwork["badges"].values() if record.get("asset")}
        art_paths.update(record["asset"] for record in artwork.get("providers", {}).values())
        for path in art_paths | {"site/data/badge-artwork.json", "site/badges/provenance.json",
                                 "site/badges/README.md"}:
            target = fixture / Path(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / Path(path)).read_bytes())
        flow_data = fixture / Path(site.flows.DATA_PATH)
        flow_data.parent.mkdir(exist_ok=True)
        flow_data.write_bytes((ROOT / Path(site.flows.DATA_PATH)).read_bytes())
        for path in (*site.fde.CATALOGUES.values(), site.course_badges.DATA_PATH,
                     *site.course_badges.BRAND_ASSETS, *(p for p, _ in site.course_badges.INLINE_MARKS.values()),
                     "site/docs/AI_DEVELOPMENT.md"):
            target = fixture / Path(path)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / Path(path)).read_bytes())
        command(fixture, "init", "-q")
        command(fixture, "config", "user.name", "Offline corpus fixture")
        command(fixture, "config", "user.email", "fixture@example.invalid")
        command(fixture, "config", "commit.gpgsign", "false")
        command(fixture, "add", ".")
        command(fixture, "commit", "-qm", "Isolated committed public-corpus rehearsal")
        report = site.build(fixture, "HEAD")
        self.assertEqual(report["reviewed_entries"], len(entries))
        self.assertEqual(report["free_entries"], sum(e["free_status"] == "always_free" for e in entries))
        self.assertEqual(report["free_certifications"], 6)
        self.assertEqual(report["professional_certifications"], 116)
        self.assertEqual(report["course_resources"], sum(report[f"{key}_resources"] for key in site.fde.CATALOGUES))
        self.assertEqual(report["home_badges"], len(entries) + report["course_resources"])
        self.assertEqual(report["partial_entries"], len(partial))
        self.assertTrue(all(not p.startswith(".agent-context/") for p in report["input_paths"]))
        output = fixture / "site" / "_site"
        self.assertNotIn("load-more", (output / "index.html").read_text(encoding="utf-8"))
        html = (output / "index.html").read_text(encoding="utf-8")
        self.assertIn(f'src="assets/brand.svg?v={report["commit"][:12]}"', html)
        self.assertIn(f'href="assets/favicon.svg?v={report["commit"][:12]}"', html)
        self.assertLess(html.index(f'href="assets/collection.css?v={report["commit"][:12]}"'),
                        html.index('href="assets/typography.css"'))
        for path, prefix in (("index.html", ""), ("free.html", ""), ("collection.html", ""),
                             ("read/README.html", "../")):
            page = (output / path).read_text(encoding="utf-8")
            for name, attribute in (("studio.css", "href"), ("collection.css", "href"),
                                    ("collection.js", "src")):
                self.assertIn(f'{attribute}="{prefix}assets/{name}?v={report["commit"][:12]}"', page)
        self.assertEqual((output / "assets" / "brand.svg").read_bytes(),
                         site.git(fixture, "show", report["commit"] + ":site/brand.svg"))
        indexes = {}
        for path in output.rglob("*.html"):
            index = Links()
            index.feed(path.read_text(encoding="utf-8"))
            self.assertFalse(index.remote_assets, path)
            indexes[path.resolve()] = index
        for path, index in indexes.items():
            for href in index.hrefs:
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
                if target.is_dir():
                    target = target / "index.html"
                self.assertTrue(target.is_file(), (path, href))
                if url.fragment and target in indexes:
                    self.assertIn(unquote(url.fragment), indexes[target].ids, (path, href))
        for path in frozen:
            self.assertEqual((output / site.published_source_path(path)).read_bytes(), snapshot.read(path))
        browser_spec = importlib.util.spec_from_file_location(
            "badge_full_app_browser", ROOT / "site" / "tests" / "test_badge_browser.py")
        browser = importlib.util.module_from_spec(browser_spec)
        browser_spec.loader.exec_module(browser)
        browser.qualify_full_app(self, output)


if __name__ == "__main__":
    unittest.main()
