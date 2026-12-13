"""Offline identity, provenance and exact-silhouette regression tests."""

import copy
import importlib.util
from io import BytesIO
import json
from pathlib import Path
import unittest
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("prepare_badges", ROOT / "tools" / "prepare_badges.py")
badges = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(badges)


class BadgeRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.grouped, cls.excluded = badges.inventory()
        cls.registry = json.loads(badges.REGISTRY.read_text("utf-8"))

    def test_exact_id_coverage_and_no_invented_replacements(self):
        identifiers = {e["id"] for rows in self.grouped.values() for e in rows}
        self.assertEqual(set(self.registry["badges"]), identifiers)
        self.assertEqual(len(identifiers), 160)
        badges.validate_registry(self.registry, self.grouped)
        for record in self.registry["badges"].values():
            self.assertNotEqual(record["kind"], "original-marker")
            if record["status"] != "verified":
                self.assertIsNone(record["asset"])

    def test_shared_guides_do_not_infer_shared_art(self):
        for folder in ("Azure/AZ204", "Azure/AI102"):
            rows = self.grouped[folder]
            self.assertEqual(len(rows), 2)
            for entry in rows:
                self.assertIn(entry["id"], self.registry["badges"])
            self.assertNotIn(folder, self.registry["badges"])

    def test_discovery_does_not_grant_runtime_reuse_or_title_equivalence(self):
        ledger = json.loads((ROOT / "site" / "badges" / "credential-dispositions.json").read_text("utf-8"))
        self.assertEqual(set(ledger["credentials"]), set(self.registry["badges"]))
        for identifier, record in ledger["credentials"].items():
            self.assertEqual(record["excluded"], identifier in self.excluded)
            endpoint = record.get("image_source_endpoint")
            if not endpoint and record.get("identity_status") != "issuer-bound-title-mismatch":
                continue
            with self.subTest(identifier=identifier):
                if endpoint:
                    self.assertIn("/credential-net/groups/", endpoint)
                self.assertNotIn("signed-data", json.dumps(record))
                self.assertTrue(record["visual_review"])
                self.assertEqual(self.registry["badges"][identifier]["status"], "unresolved")
                self.assertIsNone(self.registry["badges"][identifier]["asset"])

    def test_exact_scope_and_bytes_are_enforced(self):
        identifier = next(k for k, r in self.registry["badges"].items() if r["status"] == "verified")
        asset = self.registry["badges"][identifier]["asset"]
        provenance = json.loads(badges.PROVENANCE.read_text("utf-8"))
        for key, value in (("credential_ids", []), ("sha256", "0" * 64), ("permission_basis", "")):
            with self.subTest(key=key):
                altered = copy.deepcopy(provenance)
                altered["assets"][asset][key] = value
                with self.assertRaises(ValueError):
                    badges.validate_registry(self.registry, self.grouped, provenance=altered)

    def test_supplied_aws_provider_keeps_original_bytes_and_public_identity_link(self):
        record = self.registry["providers"]["AWS"]
        provenance = json.loads(badges.PROVENANCE.read_text("utf-8"))
        details = provenance["assets"][record["asset"]]
        self.assertEqual(record["kind"], "user-supplied")
        self.assertEqual(badges.sha256((ROOT / record["asset"]).read_bytes()), details["source_sha256"])
        self.assertEqual(details["sha256"], details["source_sha256"])
        badges.validate_registry(self.registry, self.grouped)
        altered = copy.deepcopy(self.registry)
        altered["providers"]["AWS"]["source_url"] = "file:///private/reference.png"
        with self.assertRaises(ValueError):
            badges.validate_registry(altered, self.grouped)

    def test_rejects_directory_identity_unsafe_assets_and_substitutes(self):
        identifier = next(k for k, r in self.registry["badges"].items() if r["status"] == "verified")
        for mutate in (
            lambda r: r["badges"].pop(identifier),
            lambda r: r["badges"].update({"Azure/AZ900": r["badges"][identifier]}),
            lambda r: r["badges"][identifier].update(asset="site/badges/../secret.svg"),
            lambda r: r["badges"][identifier].update(kind="original-marker"),
            lambda r: r["badges"][identifier].update(status="unresolved"),
            lambda r: r["providers"].update({"Unknown": next(iter(r["providers"].values()))}),
        ):
            altered = copy.deepcopy(self.registry)
            mutate(altered)
            with self.assertRaises(ValueError):
                badges.validate_registry(altered, self.grouped)

    def test_rejects_active_or_remote_svg(self):
        for body in (
            '<script>alert(1)</script>', '<image href="https://example.org/a.png"/>',
            '<use href="https://example.org/a.svg#x"/>', '<path onclick="bad()"/>',
            '<style>@import "https://example.org/a.css";</style>',
            '<path fill="url(https://example.org/a)"/>',
        ):
            with self.assertRaises(ValueError):
                badges.validate_svg(('<svg xmlns="http://www.w3.org/2000/svg">' + body + '</svg>').encode())
        badges.validate_svg(b'<svg xmlns="http://www.w3.org/2000/svg"><defs>'
                            b'<linearGradient id="a"/></defs><path fill="url(#a)"/></svg>')

    def test_palette_transparency_is_preserved_and_opaque_art_rejected(self):
        image = Image.new("P", (4, 4))
        image.putpalette([255, 255, 255, 0, 0, 0] + [0] * 762)
        image.putpixel((1, 1), 1)
        stream = BytesIO()
        image.save(stream, format="PNG", transparency=0)
        original = stream.getvalue()
        badges.validate_raster(original)
        self.assertEqual(stream.getvalue(), original)
        stream = BytesIO()
        Image.new("RGB", (4, 4), "white").save(stream, format="PNG")
        with self.assertRaises(ValueError):
            badges.validate_raster(stream.getvalue())


class StickerTests(unittest.TestCase):
    def test_edge_connected_white_only_no_added_outline(self):
        image = Image.new("RGB", (100, 80), (248, 248, 248))
        draw = ImageDraw.Draw(image)
        draw.rectangle((30, 10, 70, 70), fill="#102442")
        draw.rectangle((35, 15, 65, 65), fill="white")
        draw.rectangle((43, 26, 56, 38), fill="#2479ae")
        result = badges.sticker(image)
        self.assertEqual(result.size, (41, 61))
        self.assertEqual(result.getpixel((0, 0)), (16, 36, 66, 255))
        self.assertEqual(result.getpixel((10, 10)), (255, 255, 255, 255))
        self.assertEqual(result.getpixel((15, 20)), (36, 121, 174, 255))
        with self.assertRaises(ValueError):
            badges.sticker(image, cutline=4)

    def test_transparent_input_preserves_original_alpha_contour_and_colours(self):
        image = Image.new("RGBA", (30, 30))
        ImageDraw.Draw(image).polygon([(15, 2), (25, 12), (15, 25), (5, 12)], fill="#123456")
        expected = image.crop(image.getbbox())
        result = badges.sticker(image)
        self.assertEqual(result.tobytes(), expected.tobytes())
        with self.assertRaises(ValueError):
            badges.sticker(Image.new("RGB", (10, 10), "white"))


if __name__ == "__main__":
    unittest.main()
