"""Focused offline tests for artwork coverage, provenance and sticker geometry."""

import copy
import importlib.util
from io import BytesIO
import json
from pathlib import Path
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "prepare_badges", ROOT / "tools" / "prepare_badges.py"
)
badges = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(badges)


class BadgeRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.grouped, cls.excluded = badges.inventory()
        cls.registry = json.loads(
            (ROOT / "data" / "badge-artwork.json").read_text("utf-8")
        )

    def test_exact_admitted_and_excluded_directory_coverage(self):
        admitted = {
            directory for directory, entries in self.grouped.items()
            if any(e["id"] not in self.excluded for e in entries)
        }
        excluded = set(self.grouped) - admitted
        self.assertEqual(len(admitted), 152)
        self.assertEqual(len(excluded), 6)
        self.assertEqual(sum(e["id"] not in self.excluded
                             for entries in self.grouped.values()
                             for e in entries), 154)
        self.assertEqual(set(self.registry["badges"]), admitted | excluded)
        families = {directory.split("/")[0] for directory in self.grouped}
        disk_directories = {
            path.parent.relative_to(ROOT).as_posix()
            for family in families
            for path in (ROOT / family).glob("*/ROADMAP.md")
            if (path.parent / "README.md").is_file()
            and (path.parent / "SOURCES.md").is_file()
        }
        self.assertEqual(set(self.registry["badges"]), disk_directories)
        for directory in excluded:
            entry = self.registry["badges"][directory]
            self.assertEqual(entry["kind"], "original-marker")
            self.assertIn("Excluded research", entry["label"])

    def test_offline_assets_and_exact_flat_renderer_interface(self):
        with patch.object(badges, "urlopen", side_effect=AssertionError("network")):
            badges.validate_registry(self.registry, self.grouped)
        expected, markers = badges.expected_registry(self.grouped, self.excluded)
        self.assertEqual(self.registry, expected)
        for name, content in markers.items():
            self.assertEqual((badges.ART / name).read_bytes(), content)
            tree = ET.fromstring(content)
            visible_text = " ".join(tree.itertext())
            self.assertIn("NOT AN ISSUED AWARD", visible_text)
            self.assertIn("not issuer artwork", visible_text)
        self.assertEqual(
            set(badges.CNCF_ART) | set(json.loads(
                badges.PROVENANCE.read_text("utf-8"))["approved_badges"]),
            {key for key, e in self.registry["badges"].items()
             if e["kind"] == "issuer-art"}
        )

    def test_shared_successor_directory_has_one_honest_marker(self):
        for directory in ("Azure/AZ204", "Azure/AI102"):
            self.assertEqual(len(self.grouped[directory]), 2)
            entry = self.registry["badges"][directory]
            self.assertEqual(entry["kind"], "original-marker")
            self.assertIn("Shared historical/current", entry["label"])
            for record in self.grouped[directory]:
                self.assertIn(record["name"], entry["label"])

    def test_enamel_faces_are_short_and_preserve_both_successor_codes(self):
        ns = {"s": "http://www.w3.org/2000/svg"}
        for directory, entry in self.registry["badges"].items():
            if entry["kind"] != "original-marker":
                continue
            with self.subTest(directory=directory):
                tree = ET.fromstring((ROOT / entry["asset"]).read_bytes())
                text = tree.findall(".//s:text", ns)
                self.assertEqual(tree.get("viewBox"), "0 0 256 256")
                self.assertIn(text[0].text, {"STUDY", "RESEARCH"})
                self.assertEqual(text[-1].text, "NOT ISSUED")
                self.assertLessEqual(len(text), 4)
                self.assertFalse(tree.findall("s:rect", ns))
                for face in text[1:-1]:
                    self.assertLessEqual(len(face.text), 7)
                    self.assertLessEqual(float(face.get("textLength")), 178)
                    self.assertGreaterEqual(float(face.get("font-size")), 40)
                exams = list(dict.fromkeys(str(record["exam"])
                             for record in self.grouped[directory] if record.get("exam")))
                if exams:
                    self.assertEqual([face.text for face in text[1:-1]], exams)
        for directory, codes in {
            "Azure/AZ204": ["AZ-204", "AI-200"],
            "Azure/AI102": ["AI-102", "AI-103"],
        }.items():
            tree = ET.fromstring((ROOT / self.registry["badges"][directory]["asset"]).read_bytes())
            self.assertEqual([t.text for t in tree.findall(".//s:text", ns)][1:-1], codes)

    def test_original_refresh_preserves_nonoriginal_provenance_and_refuses_changed_art(self):
        expected, generated = badges.expected_registry(self.grouped, self.excluded)
        before = json.loads(badges.PROVENANCE.read_text("utf-8"))
        with patch.object(Path, "write_text") as write:
            badges.refresh_original_provenance(expected, self.grouped,
                                               self.excluded, generated)
            after = json.loads(write.call_args.args[0])
        for asset, details in before["assets"].items():
            if details["kind"] != "original-marker":
                self.assertEqual(after["assets"][asset], details)
        self.assertEqual(before["approved_badges"], after["approved_badges"])
        self.assertEqual(before["approved_providers"], after["approved_providers"])
        with patch.object(badges, "sha256", return_value="0" * 64), \
                patch.object(Path, "write_text") as write:
            with self.assertRaisesRegex(ValueError, "Verified/supplied art changed"):
                badges.refresh_original_provenance(expected, self.grouped,
                                                   self.excluded, generated)
            write.assert_not_called()

    def test_missing_aliases_and_oversized_exam_codes_fail_without_truncation(self):
        record = copy.deepcopy(self.grouped["Azure/AZ104"])
        record[0]["exam"] = "EXAM-CODE-TOO-LONG"
        with self.assertRaisesRegex(ValueError, "short reviewed labels"):
            badges.marker_design("Azure/AZ104", record)
        with patch.dict(badges.MARKER_LABELS["AWS"], clear=True):
            with self.assertRaisesRegex(ValueError, "No reviewed short study label"):
                badges.marker_design("AWS/AIPractitioner", self.grouped["AWS/AIPractitioner"])

    def test_provenance_hashes_and_research_cover_every_provider(self):
        provenance = json.loads((badges.ART / "provenance.json").read_text("utf-8"))
        registered = {
            entry["asset"] for section in ("badges", "providers")
            for entry in self.registry.get(section, {}).values()
        }
        self.assertEqual(set(provenance["assets"]), registered)
        self.assertEqual(registered, {
            path.relative_to(ROOT).as_posix() for path in badges.ART.iterdir()
            if path.suffix in {".svg", ".png", ".webp"}
        })
        for asset, details in provenance["assets"].items():
            self.assertEqual(badges.sha256((ROOT / asset).read_bytes()), details["sha256"])
            self.assertTrue(details["permission_basis"])
            if asset.endswith("-issuer.svg"):
                self.assertIn(badges.CNCF_REVISION, details["download_url"])
                self.assertEqual(details["transformation"], "None; original SVG bytes")
        directories = {key.split("/")[0] for key in self.grouped}
        self.assertEqual(set(provenance["provider_research"]), directories)
        for research in provenance["provider_research"].values():
            self.assertTrue(research["sources"])
            self.assertTrue(research["finding"])

    def test_provider_identity_is_separate_and_has_reviewed_scope(self):
        cases = {
            "Azure" if directory.startswith("Azure/") else
            "Google" if directory.startswith("Google") else entries[0]["provider"]
            for directory, entries in self.grouped.items()
            if any(entry["id"] not in self.excluded for entry in entries)
        }
        review = json.loads((badges.ART / "rights-review.json").read_text("utf-8"))
        self.assertEqual(set(review["providers"]), cases)
        providers = self.registry["providers"]
        self.assertEqual(set(providers), {
            key for key, decision in review["providers"].items()
            if decision["logo"] == "approved"
        })
        badge_assets = {entry["asset"] for entry in self.registry["badges"].values()}
        for key, entry in providers.items():
            self.assertEqual(entry["kind"], "provider-identity")
            self.assertNotIn(entry["asset"], badge_assets)
            self.assertEqual(entry["asset"], review["providers"][key]["asset"])
        for decision in review["providers"].values():
            self.assertTrue(decision["sources"])
            self.assertTrue(decision["finding"])
        legacy = copy.deepcopy(self.registry)
        del legacy["providers"]
        badges.validate_registry(legacy, self.grouped)

    def test_rejects_misclassified_unknown_and_unsafe_provider_identity(self):
        key = next(iter(self.registry["providers"]))
        for mutate in (
            lambda r: r["providers"][key].update(kind="issuer-art"),
            lambda r: r["providers"].update({"Unknown": r["providers"][key]}),
            lambda r: r["providers"][key].update(
                asset=next(iter(r["badges"].values()))["asset"]),
            lambda r: r["providers"][key].update(source_url="http://example.com"),
            lambda r: r["providers"][key].update(
                source_url="https://example.com/?token=private"),
            lambda r: r["providers"][key].update(asset="site/badges/nested/logo.svg"),
        ):
            registry = copy.deepcopy(self.registry)
            mutate(registry)
            with self.assertRaises(ValueError):
                badges.validate_registry(registry, self.grouped)

    def test_palette_transparency_is_checked_without_rewriting_source(self):
        image = Image.new("P", (4, 4))
        image.putpalette([255, 255, 255, 0, 0, 0] + [0] * 762)
        image.putpixel((1, 1), 1)
        stream = BytesIO()
        image.save(stream, format="PNG", transparency=0)
        original = stream.getvalue()
        badges.validate_raster(original)
        self.assertEqual(stream.getvalue(), original)
        opaque = BytesIO()
        Image.new("RGB", (4, 4), "white").save(opaque, format="PNG")
        with self.assertRaises(ValueError):
            badges.validate_raster(opaque.getvalue())

    def test_rejects_missing_extra_and_unsafe_registry_paths(self):
        key = next(iter(self.registry["badges"]))
        for mutate in (
            lambda r: r["badges"].pop(key),
            lambda r: r["badges"].update({"NotReleased/Unknown": r["badges"][key]}),
            lambda r: r["badges"][key].update(asset="site/badges/../escape.svg"),
            lambda r: r["badges"][key].update(asset="https://example.com/image.svg"),
            lambda r: r["badges"][key].update(source_url="https://user:secret@example.com"),
        ):
            registry = copy.deepcopy(self.registry)
            mutate(registry)
            with self.assertRaises(ValueError):
                badges.validate_registry(registry, self.grouped)

    def test_rejects_active_or_external_svg(self):
        for body in (
            '<script>alert(1)</script>',
            '<image href="https://example.com/image.png"/>',
            '<use href="https://example.com/vector.svg#mark"/>',
            '<path onclick="alert(1)"/>',
            '<style>@import "https://example.com/style.css";</style>',
            '<path fill="url(https://example.com/paint)"/>',
        ):
            with self.assertRaises(ValueError):
                badges.validate_svg(
                    ('<svg xmlns="http://www.w3.org/2000/svg">' + body + "</svg>").encode()
                )
        badges.validate_svg(
            b'<svg xmlns="http://www.w3.org/2000/svg"><defs>'
            b'<linearGradient id="a"/></defs><path fill="url(#a)"/></svg>'
        )


class StickerTests(unittest.TestCase):
    def test_removes_edge_connected_white_but_keeps_enclosed_white(self):
        image = Image.new("RGB", (100, 80), (248, 248, 248))
        draw = ImageDraw.Draw(image)
        draw.rectangle((30, 10, 70, 70), fill="#102442")
        draw.rectangle((35, 15, 65, 65), fill="white")
        draw.rectangle((43, 26, 56, 38), fill="#2479ae")
        output = badges.sticker(image)
        self.assertEqual(output.size, (53, 73))
        self.assertEqual(output.getpixel((0, 0))[3], 0)
        self.assertEqual(output.getpixel((2, 20)), (255, 255, 255, 255))
        self.assertEqual(output.getpixel((6, 6)), (16, 36, 66, 255))
        self.assertEqual(output.getpixel((16, 16)), (255, 255, 255, 255))
        self.assertEqual(output.getpixel((21, 26)), (36, 121, 174, 255))

    def test_transparent_input_and_empty_foreground(self):
        image = Image.new("RGBA", (30, 30))
        ImageDraw.Draw(image).ellipse((10, 10, 20, 20), fill="#123456")
        result = badges.sticker(image)
        self.assertEqual(result.size, (23, 23))
        self.assertEqual(result.getpixel((11, 11)), (18, 52, 86, 255))
        with self.assertRaises(ValueError):
            badges.sticker(Image.new("RGB", (10, 10), "white"))

    def test_supplied_sticker_is_tight_transparent_and_retains_internal_whites(self):
        with Image.open(badges.ART / "azure-az900-sticker.png") as image:
            self.assertEqual(image.mode, "RGBA")
            self.assertLess(image.width, 260)
            self.assertLessEqual(image.height, 245)
            self.assertEqual(image.getpixel((0, 0))[3], 0)
            self.assertEqual(image.getpixel((image.width - 1, image.height - 1))[3], 0)
            self.assertEqual(image.getbbox(),
                             (2, 2, image.width - 2, image.height - 2))
            # The supplied badge has a closed white face and a white banner.
            whites = sum(count for count, pixel in image.getcolors(image.width * image.height)
                         if pixel == (255, 255, 255, 255))
            self.assertGreater(whites, 10_000)


if __name__ == "__main__":
    unittest.main()
