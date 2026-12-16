"""Migration regressions: source containment, public routes and identity continuity."""

import importlib.util
from html.parser import HTMLParser
import json
from pathlib import Path, PurePosixPath
import subprocess
import unittest
from urllib.parse import unquote, urlsplit

import markdown


ROOT = Path(__file__).resolve().parents[2]
BASELINE = "96e217be2e8a34e7b8c23ec32f95ea271c95f488"
SPEC = importlib.util.spec_from_file_location("layout_site", ROOT / "site" / "tools" / "build_site.py")
site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(site)


def original(path):
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{BASELINE}:{path}"])


class RepositoryLayoutTests(unittest.TestCase):
    def test_all_relative_markdown_links_and_readme_images_reach_existing_sources(self):
        class Links(HTMLParser):
            def __init__(self):
                super().__init__()
                self.urls = []

            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                key = "href" if tag == "a" else "src" if tag == "img" else None
                if key and key in attrs:
                    self.urls.append(attrs[key])

        paths = {ROOT / "README.md", ROOT / "site" / "README.md",
                 ROOT / "site" / "badges" / "README.md"}
        paths.update((ROOT / "certz").rglob("*.md"))
        paths.update((ROOT / "site" / "docs").rglob("*.md"))
        for path in sorted(paths):
            parser = Links()
            parser.feed(markdown.markdown(path.read_text("utf-8-sig"),
                        extensions=["tables", "fenced_code", "sane_lists"]))
            for url in parser.urls:
                parsed = urlsplit(url)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = (path.parent / unquote(parsed.path)).resolve()
                self.assertTrue(target.is_relative_to(ROOT), (path, url))
                self.assertTrue(target.exists(), (path, url))

    def test_all_released_sources_are_inside_certz_with_unchanged_ids_and_provider_groups(self):
        release = json.loads((ROOT / "site" / "data" / "catalogue-release.json").read_text("utf-8"))
        rows = []
        for manifest in release["manifests"]:
            self.assertTrue(manifest.startswith("certz/"), manifest)
            for entry in json.loads((ROOT / manifest).read_text("utf-8"))["credentials"]:
                path = PurePosixPath(entry["roadmap"])
                self.assertEqual(path.parts[0], "certz")
                for name in site.SOURCE_FILES:
                    self.assertTrue((ROOT / path.with_name(name)).is_file(), (entry["id"], name))
                legacy = dict(entry, roadmap=entry["roadmap"].removeprefix("certz/"))
                self.assertEqual(site.cases.provider_key(entry), site.cases.provider_key(legacy))
                self.assertEqual(site.cases.directory(entry), site.cases.directory(legacy))
                self.assertEqual(site.experience.reader(entry["roadmap"]),
                                 site.document_url(entry["roadmap"]))
                rows.append(entry)
        previous = json.loads(original("data/badge-artwork.json"))["badges"]
        additions = {"anthropic-claude-certified-" + suffix for suffix in (
            "associate-foundations", "architect-foundations", "architect-professional",
            "developer-foundations", "developer-professional")}
        self.assertEqual({e["id"] for e in rows}, set(previous) | additions)
        registry = json.loads((ROOT / "site" / "data" / "badge-artwork.json").read_text("utf-8"))
        self.assertEqual(set(registry["badges"]), set(previous) | additions)
        provenance = json.loads((ROOT / "site" / "badges" / "provenance.json").read_text("utf-8"))
        for identifier, record in previous.items():
            current = registry["badges"][identifier]
            if record.get("reference_tier") == "applied-skills":
                self.assertEqual(current["kind"], "study-fallback")
                self.assertEqual(current["status"], "unresolved")
                self.assertTrue(current["asset"].endswith("-study.png"))
                details = provenance["assets"][current["asset"]]
                self.assertEqual(details["replaces"]["registry"], record)
            elif record["kind"] == "study-fallback":
                self.assertEqual(current["kind"], record["kind"])
                self.assertEqual(current["status"], record["status"])
                self.assertTrue(current["asset"].endswith("-study.png"))
                details = provenance["assets"][current["asset"]]
                self.assertEqual(details["replaces"]["registry"], record)
            else:
                self.assertEqual(current, record)

    def test_source_moves_do_not_change_public_reader_download_or_frozen_routes(self):
        for source, public in (
            ("certz/Azure/AZ900/ROADMAP.md", "Azure/AZ900/ROADMAP.md"),
            ("certz/ARCHITECT_PATH.md", "ARCHITECT_PATH.md"),
            ("certz/2027/editions/2026-12-12/report.html", "2027/editions/2026-12-12/report.html"),
            ("site/docs/PRICING.md", "docs/PRICING.md"),
            ("site/data/catalogue-release.json", "data/catalogue-release.json"),
            ("site/badges/README.md", "site/badges/README.md"),
            ("README.md", "README.md"),
        ):
            with self.subTest(source=source):
                self.assertEqual(site.published_source_path(source), public)
                if source.endswith(".md"):
                    self.assertEqual(site.document_url(source),
                                     "read/" + str(PurePosixPath(public).with_suffix(".html")))
        entry = {"id": "microsoft-azure-fundamentals", "name": "Azure Fundamentals",
                 "roadmap": "certz/Azure/AZ900/README.md", "provider": "Microsoft", "status": "active"}
        rendered = site.cases.render_collection([entry], {})
        self.assertIn('href="read/Azure/AZ900/README.html"', rendered)
        self.assertIn('data-pin-directory="Azure/AZ900"', rendered)
        self.assertIn('data-pin-id="microsoft-azure-fundamentals"', rendered)

    def test_frozen_editions_and_their_historical_receipts_are_unchanged(self):
        for name in ("report.html", "report.pdf", "manifest.json", "review.json"):
            old_path = f"2027/editions/2026-12-12/{name}"
            # Publication reads Git blobs, not Windows checkout line endings.
            committed = subprocess.check_output(
                ["git", "-C", str(ROOT), "show", f"HEAD:certz/{old_path}"])
            self.assertEqual(committed, original(old_path), name)


if __name__ == "__main__":
    unittest.main()
