"""Migration regressions: source containment, public routes and identity continuity."""

import importlib.util
from html.parser import HTMLParser
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import subprocess
import unittest
from urllib.parse import unquote, urlsplit

import markdown
from PIL import Image, ImageChops, ImageOps


ROOT = Path(__file__).resolve().parents[2]
BASELINE = "96e217be2e8a34e7b8c23ec32f95ea271c95f488"
SPEC = importlib.util.spec_from_file_location("layout_site", ROOT / "site" / "tools" / "build_site.py")
site = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(site)


def original(path):
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{BASELINE}:{path}"])


class RepositoryLayoutTests(unittest.TestCase):
    def test_earlier_course_dies_do_not_require_later_identity_assets(self):
        before = site.Snapshot(ROOT, "833b9efacf010d1d75ebec9c146b77535bcbc247")
        courses = [item for path in site.fde.CATALOGUES.values() for item in before.json(path)["resources"]]
        badges = site.course_badges
        art = badges.prepare(before.json(badges.DATA_PATH), courses, before.commit[:12], read=before.read)
        for item in courses:
            if item["provider"] in {"Anthropic", "OpenAI", "Snowflake", "Databricks"}:
                with self.subTest(course=item["id"]):
                    self.assertFalse(art[item["id"]].provider.mark)
                    self.assertIn(b"STUDY", badges.svg(item, art[item["id"]]))

    def test_provider_edits_preserve_originals_and_limit_insets_to_existing_prints(self):
        original = site.Snapshot(ROOT, "2c88fc570d73a28111ebaf7a3fa606f44e0055cf")
        before_exams = site.Snapshot(ROOT, "234bfb7a089df8a6251097f84fc1ea339f320ebd")
        before_cut = site.Snapshot(ROOT, "7fcef1c943c267315855eb3cd6d1654d34778278")
        records = original.json("site/data/badge-artwork.json")["badges"]
        source = original.json("site/badges/provenance.json")["assets"]
        exam_source = before_exams.json("site/badges/provenance.json")["assets"]
        exam_prints = before_cut.json("site/badges/provenance.json")["assets"]
        current = json.loads(site.artwork.PROVENANCE.read_text("utf-8"))["assets"]
        protected = {"HashiCorp", "The Open Group", "ISC2", "NVIDIA", "Red Hat"}
        edits = {path: entry for path, entry in current.items()
                 if entry.get("original_design", {}).get("revision") == "provider-study-png-v2"}
        exam_paths = {path for path in edits if path.startswith("site/badges/anthropic-")}
        before_exams.preload(exam_paths)
        before_cut.preload(exam_paths)
        original.preload(edits.keys() - exam_paths)
        marks = {}
        for provider, (path, digest) in site.artwork.STUDY_MARKS.items():
            data = (ROOT / path).read_bytes()
            self.assertEqual(site.artwork.sha256(data), digest)
            image = Image.open(BytesIO(data)).convert("RGBA")
            marks[provider] = image.crop(image.getbbox())
        for path, entry in source.items():
            profile = entry.get("original_design", {}).get("provider_profile")
            if profile in protected or entry["kind"] in {"issuer-art", "user-supplied", "provider-identity"}:
                self.assertEqual(current[path], entry, path)
        for path, entry in edits.items():
            with self.subTest(asset=path):
                previous = before_cut if path in exam_paths else original
                prior = exam_prints[path] if path in exam_paths else source[path]
                receipt = entry["previous_raster"]
                self.assertEqual(receipt["source_commit"], previous.commit)
                self.assertEqual(prior["kind"], "study-fallback")
                self.assertEqual(prior["credential_ids"], entry["credential_ids"])
                self.assertEqual(records[entry["credential_ids"][0]]["asset"], path)
                for key in ("generation", "dimensions", "sha256", "source_sha256", "visual_review"):
                    self.assertEqual(receipt[key], prior[key])
                for key in ("admission", "supersedes", "replaces"):
                    self.assertEqual(entry[key], prior[key])
                self.assertEqual(entry["style_review"]["reference_basis"], prior["style_review"]["reference_basis"])
                self.assertEqual(site.artwork.sha256(previous.read(path)), prior["sha256"])
                tool = ROOT / entry["generation"]["tool"]
                self.assertEqual(site.artwork.sha256(tool.read_text("utf-8").encode()), entry["source_sha256"])
                after = Image.open(ROOT / path).convert("RGBA")
                profile = entry["original_design"]["provider_profile"]
                if profile == "Anthropic":
                    self.assertEqual(receipt["identity_mark"], prior["identity_mark"])
                    self.assertEqual(receipt["previous_raster"], prior["previous_raster"])
                    sheet = receipt["previous_raster"]
                    self.assertEqual(sheet["source_commit"], before_exams.commit)
                    for key in ("generation", "dimensions", "sha256", "source_sha256", "visual_review"):
                        self.assertEqual(sheet[key], exam_source[path][key])
                    self.assertEqual(site.artwork.sha256(before_exams.read(path)), sheet["sha256"])
                    self.assertEqual(site.artwork.sha256(before_cut.read(receipt["generation"]["tool"])),
                                     receipt["source_sha256"])
                    outline = entry["profile_outline"]
                    self.assertEqual(outline["tool"], "site/tools/course_pins/anthropic.py")
                    self.assertEqual(site.artwork.sha256((ROOT / outline["tool"]).read_text("utf-8").encode()),
                                     outline["sha256"])
                    # Discard only the plain clay field and its resampling noise, not
                    # the black profiles, wordmark or fine cream spokes crossing them.
                    supplied = marks[profile].resize((352, 352), Image.Resampling.LANCZOS, box=(57, 14, 457, 414))
                    printed = after.crop((39, 8, 391, 360))
                    clay = Image.new("RGB", supplied.size, "#cc785c")
                    r, g, b = ImageChops.difference(supplied.convert("RGB"), clay).split()
                    ink = ImageChops.lighter(r, ImageChops.lighter(g, b)).point(lambda n: 255 if n > 8 else 0)
                    self.assertEqual(Image.composite(printed, supplied, ink).tobytes(), supplied.tobytes())
                    alpha = after.getchannel("A")
                    for point in ((65, 32), (278, 47), (385, 261), (382, 286), (28, 290)):
                        self.assertEqual(alpha.getpixel(point), 0, point)
                elif profile in marks:
                    # A word or icon over the smile or hands would damage the opaque reference pixels.
                    mark = marks[profile]
                    left, top, right, _ = after.getbbox()
                    if profile == "AWS":
                        mark = ImageOps.contain(mark, (right - left, right - left), Image.Resampling.BICUBIC)
                    x = (after.width - mark.width) // 2
                    painted = after.crop((x, top, x + mark.width, top + mark.height))
                    solid = mark.getchannel("A").point(lambda a: 255 if a == 255 else 0)
                    delta = ImageChops.difference(mark.convert("RGB"), painted.convert("RGB"))
                    self.assertIsNone(ImageChops.multiply(delta.convert("L"), solid).getbbox())
                if entry["generation"]["operation"] == "inset":
                    before = Image.open(BytesIO(previous.read(path))).convert("RGBA")
                    self.assertEqual(before.size, after.size)
                    self.assertIsNone(ImageChops.difference(before.getchannel("A"), after.getchannel("A")).getbbox())
                    diff = ImageChops.difference(before.convert("RGB"), after.convert("RGB"))
                    self.assertIsNotNone(diff.getbbox())
                    red, green, blue = diff.split()
                    changed = ImageChops.lighter(red, ImageChops.lighter(green, blue))
                    self.assertLess(sum(changed.histogram()[1:]), after.width * after.height // 4)
                    self.assertIsNone(diff.crop((0, 0, after.width, 80)).getbbox())

    def test_anthropic_credential_edits_cover_only_exams_not_academy_badges(self):
        before = site.Snapshot(ROOT, "234bfb7a089df8a6251097f84fc1ea339f320ebd")
        old = before.json("site/data/badge-artwork.json")["badges"]
        prior_assets = before.json("site/badges/provenance.json")["assets"]
        current = json.loads(site.artwork.REGISTRY.read_text("utf-8"))["badges"]
        assets = json.loads(site.artwork.PROVENANCE.read_text("utf-8"))["assets"]
        exams = set()
        for entry in before.json("certz/Anthropic/catalogue.json")["credentials"]:
            identifier = entry["id"]
            asset = old[identifier]["asset"]
            with self.subTest(credential=identifier):
                self.assertEqual(current[identifier]["asset"], asset)
                if urlsplit(entry["official_url"]).hostname == "academy.claude.com":
                    self.assertEqual(current[identifier], old[identifier])
                    self.assertEqual((ROOT / asset).read_bytes(), before.read(asset))
                    self.assertEqual(assets[asset], prior_assets[asset])
                else:
                    self.assertEqual(entry["credential_kind"], "professional_certification")
                    self.assertIn("identity_mark", assets[asset])
                    self.assertEqual(current[identifier]["kind"], "study-fallback")
                    exams.add(asset)
        self.assertEqual(len(exams), 5)
        self.assertEqual(exams, {path for path, entry in assets.items() if "profile_outline" in entry})

    def test_google_cybersecurity_centers_type_on_the_blue_disc_not_the_ear(self):
        image = Image.open(ROOT / "site/badges/google-career-cybersecurity-study.png").convert("RGB")
        # Scan the uninterrupted blue row just above the lettering, stopping before the outer trim.
        row = ImageChops.subtract(image.getchannel("B"), image.getchannel("R")).crop(
            (0, 130, image.width, 131)).tobytes()
        middle = image.width // 2
        start = next(x for x in range(middle, -1, -1) if row[x] < 80) + 1
        end = next(x for x in range(middle, image.width) if row[x] < 80)
        ink = image.getchannel("R").crop((start + 4, 138, end - 1, 179)).point(
            lambda value: 255 if value > 180 else 0)
        left, _, right, _ = ink.getbbox()
        self.assertAlmostEqual(4 + left, 1 + ink.width - right, delta=2)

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
