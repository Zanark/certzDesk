"""Offline identity, provenance and exact-silhouette regression tests."""

import copy
import importlib.util
from io import BytesIO
import json
from pathlib import Path
import unittest
from PIL import Image, ImageChops, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("prepare_badges", ROOT / "site" / "tools" / "prepare_badges.py")
badges = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(badges)


class BadgeRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.grouped, cls.excluded = badges.inventory()
        cls.registry = json.loads(badges.REGISTRY.read_text("utf-8"))

    def test_exact_id_coverage_and_explicit_fallbacks_preserve_issuer_dispositions(self):
        identifiers = {e["id"] for rows in self.grouped.values() for e in rows}
        self.assertEqual(set(self.registry["badges"]), identifiers)
        self.assertEqual(len(identifiers), 199)
        self.assertEqual(len(self.excluded), 6)
        badges.validate_registry(self.registry, self.grouped)
        for record in self.registry["badges"].values():
            self.assertNotEqual(record["kind"], "original-marker")
            if record["status"] != "verified":
                self.assertEqual(record["kind"], "study-fallback")
                self.assertTrue(record["asset"].endswith("-study.png"))
                self.assertIn("not issuer artwork", record["label"])
                self.assertTrue(record["issuer_artwork_label"])

    def test_shared_guides_do_not_infer_shared_art(self):
        for old_folder, new_folder in (("certz/Azure/AZ204", "certz/Azure/AI200"), ("certz/Azure/AI102", "certz/Azure/AI103")):
            old, new = self.grouped[old_folder], self.grouped[new_folder]
            self.assertEqual(len(old), 1)
            self.assertEqual(len(new), 1)
            self.assertNotEqual(old[0]["id"], new[0]["id"])
            for entry in old + new:
                self.assertIn(entry["id"], self.registry["badges"])
            self.assertNotIn(old_folder, self.registry["badges"])
            self.assertNotIn(new_folder, self.registry["badges"])

    def test_azure_product_icon_has_narrow_official_scope_and_restricted_logos_stay_blocked(self):
        record = self.registry["providers"]["Azure"]
        provenance = json.loads(badges.PROVENANCE.read_text("utf-8"))
        details = provenance["assets"][record["asset"]]
        self.assertEqual(details["source_sha256"], details["sha256"])
        self.assertEqual(badges.sha256((ROOT / record["asset"]).read_bytes()), details["source_sha256"])
        self.assertEqual(record["source_url"], "https://learn.microsoft.com/en-us/azure/architecture/icons/")
        self.assertTrue(details["archive_member"].endswith("/10018-icon-service-Azure-A.svg"))
        self.assertIn("training materials, or documentation", details["terms_quote"])
        self.assertIn("not a general", details["permission_basis"])
        ledger = json.loads((ROOT / "site/badges/credential-dispositions.json").read_text("utf-8"))
        remaining = ledger["company_logo_dispositions"]["remaining"]
        self.assertEqual(set(remaining), {"IBM SkillsBuild", "Oracle", "Cloud Security Alliance",
                                         "FinOps Foundation", "IAPP", "ISACA", "The Open Group"})
        self.assertTrue(set(remaining).isdisjoint(self.registry["providers"]))
        self.assertIn("excludes IBM logos", remaining["IBM SkillsBuild"]["permission_quote"])
        self.assertIn("written authorization", remaining["Oracle"]["permission_quote"])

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
                self.assertEqual(self.registry["badges"][identifier]["kind"], "study-fallback")
                self.assertTrue(record["fallback_display"]["issuer_disposition_unchanged"])

    def test_microsoft_named_art_and_remaining_shared_tiers_keep_exact_identity_scope(self):
        provenance = json.loads(badges.PROVENANCE.read_text("utf-8"))
        ids = {e["id"] for folder, rows in self.grouped.items() if folder.startswith("certz/Azure/") for e in rows}
        self.assertEqual(len(ids), 50)
        named = {
            "microsoft-azure-ai-fundamentals", "microsoft-azure-fundamentals",
            "microsoft-azure-data-fundamentals",
            "microsoft-security-compliance-and-identity-fundamentals",
        }
        applied = {entry["id"] for rows in self.grouped.values() for entry in rows
                   if entry["credential_kind"] == "applied_skills"}
        self.assertEqual(len(applied), 19)
        self.assertEqual(len({self.registry["badges"][i]["asset"] for i in applied}), 19)
        self.assertFalse(any(self.registry["badges"][i].get("reference_tier") == "applied-skills"
                             for i in ids))
        for identifier in ids:
            record = self.registry["badges"][identifier]
            self.assertTrue(record["credential_source_url"].startswith("https://learn.microsoft.com/"))
            details = provenance["assets"][record["asset"]]
            self.assertIn(identifier, details["credential_ids"])
            if identifier in applied:
                self.assertEqual(record["kind"], "study-fallback")
                self.assertEqual(record["status"], "unresolved")
                self.assertFalse(record.get("shared_reference", False))
                self.assertEqual(details["credential_ids"], [identifier])
                review = details["applied_skills_design_review"]
                self.assertTrue(review["unofficial"])
                self.assertFalse(review["certification_stars"])
                self.assertTrue(review["topic_label"] and review["distinctive_icon"])
                self.assertEqual(details["replaces"]["registry"]["kind"], "issuer-art")
                self.assertTrue(details["replaces"]["registry"]["shared_reference"])
                self.assertEqual(details["replaces"]["asset"],
                                 "site/badges/microsoft-applied-skills-learn.svg")
                original = (ROOT / details["replaces"]["asset"]).read_bytes()
                self.assertEqual(badges.sha256(original), details["replaces"]["provenance"]["sha256"])
            elif not record.get("shared_reference", False):
                self.assertIn(identifier, named)
                self.assertFalse(record.get("shared_reference", False))
                self.assertIn("images.credly.com/", record["image_url"])
                self.assertEqual(details["identity_evidence_url"],
                                 "https://www.credly.com/organizations/microsoft-certification/badges")
            else:
                self.assertTrue(record["shared_reference"])
                self.assertIn("not a unique named badge", record["label"])
                self.assertEqual(details["source_sha256"], details["sha256"])

    def test_study_fallbacks_preserve_historical_or_declared_original_geometry(self):
        provenance = json.loads(badges.PROVENANCE.read_text("utf-8"))
        for identifier, record in self.registry["badges"].items():
            if record["kind"] != "study-fallback":
                continue
            details = provenance["assets"][record["asset"]]
            asset = record["asset"]
            if "applied_skills_design_review" in details:
                # Its predecessor is a shared issuer reference, not historical study geometry.
                self.assertEqual(details["replaces"]["registry"]["kind"], "issuer-art")
                self.assertNotIn("alpha_cleanup", details)
                continue
            if details.get("original_design", {}).get("revision") in {"photoreal-png-v1", "provider-study-png-v2"}:
                self.assertTrue(asset.endswith("-study.png"))
                self.assertEqual(details["credential_ids"], [identifier])
                self.assertEqual(details["replaces"]["registry"]["kind"], "study-fallback")
                asset = details["replaces"]["asset"]
                details = details["replaces"]["provenance"]
            origin = details.get("derived_from")
            source_commit = origin["source_commit"] if origin else details["source_commit"]
            source_asset = origin["asset"] if origin else asset
            original = badges.subprocess.check_output(
                ["git", "-C", str(ROOT), "show", source_commit + ":" + source_asset])
            actual = (ROOT / asset).read_bytes()
            if origin:
                self.assertEqual(badges.sha256(original), origin["sha256"])
                def geometry(data):
                    return [(n.tag, n.attrib) for n in badges.validate_svg(data).iter()
                            if n.tag.rsplit("}", 1)[-1] not in {"title", "desc", "text"}]
                self.assertEqual(geometry(actual), geometry(original))
                self.assertIn("STUDY", actual.decode())
                self.assertIn("NOT ISSUED", actual.decode())
            else:
                self.assertEqual(actual, original)
            self.assertIn(identifier, details["credential_ids"])
        identifier = next(i for i, r in self.registry["badges"].items() if r["kind"] == "study-fallback")
        for changes in ({"status": "verified"}, {"issuer_artwork_label": ""}, {"kind": "issuer-art"}):
            altered = copy.deepcopy(self.registry)
            altered["badges"][identifier].update(changes)
            with self.assertRaises(ValueError):
                badges.validate_registry(altered, self.grouped)

    def test_generated_rasters_are_unique_transparent_and_not_misclassified_as_official(self):
        provenance = json.loads(badges.PROVENANCE.read_text("utf-8"))
        hashes = set()
        for identifier, record in self.registry["badges"].items():
            if record["kind"] != "study-fallback":
                continue
            with self.subTest(identifier=identifier):
                details = provenance["assets"][record["asset"]]
                revision = ("azure-study-png-v2" if identifier.startswith("microsoft-applied-skills-")
                            else "provider-study-png-v2" if "previous_raster" in details
                            else "photoreal-png-v1")
                self.assertEqual(details["original_design"]["revision"], revision)
                self.assertEqual(details["original_design"]["research"], identifier in self.excluded)
                self.assertNotIn(details["sha256"], hashes)
                hashes.add(details["sha256"])
                with Image.open(ROOT / record["asset"]) as image:
                    self.assertEqual(image.format, "PNG")
                    self.assertEqual(list(image.size), details["dimensions"])
                    self.assertGreaterEqual(min(image.size), 240)
                    alpha = image.convert("RGBA").getchannel("A")
                    self.assertEqual(alpha.getextrema(), (0, 255))
                    silhouette = alpha.point(lambda value: 255 if value else 0)
                    start = silhouette.tobytes().find(b"\xff")
                    ImageDraw.floodfill(silhouette, (start % image.width, start // image.width), 128)
                    self.assertEqual(silhouette.histogram()[255], 0, "Neighboring sheet fragment remains")
                    for point in ((0, 0), (image.width - 1, 0),
                                  (0, image.height - 1), (image.width - 1, image.height - 1)):
                        self.assertEqual(alpha.getpixel(point), 0)
                previous = details["replaces"]["registry"]
                if "applied_skills_design_review" in details:
                    self.assertEqual(record["status"], "unresolved")
                    self.assertEqual(previous["status"], "verified")
                    self.assertEqual(record["issuer_artwork_source_url"],
                                     previous["credential_source_url"])
                else:
                    self.assertEqual(record["status"], previous["status"])
                    self.assertEqual(record["issuer_artwork_source_url"],
                                     previous["issuer_artwork_source_url"])
                for change in (
                    {"atlas_sha256": "bad"}, {"grid": [0, 3]}, {"cell": [99, 0]},
                    {"crop_box": [-1, 0, 10, 10]}, {"tool": "svg-renderer"},
                ):
                    altered = copy.deepcopy(details)
                    altered["generation"].update(change)
                    with self.assertRaises(ValueError):
                        badges.validate_study_design(record["asset"], altered)
        self.assertEqual(len(hashes), 140)

    def test_profile_redraw_requires_the_prior_print_and_its_reviewed_sheet(self):
        asset = self.registry["badges"]["anthropic-claude-certified-architect-foundations"]["asset"]
        details = json.loads(badges.PROVENANCE.read_bytes())["assets"][asset]
        for key, value in (("identity_mark", {}), ("visual_review", ""), ("generation", {"tool": "other"}),
                           ("dimensions", [0, 540]), ("source_sha256", "bad")):
            altered = copy.deepcopy(details)
            altered["previous_raster"][key] = value
            with self.subTest(detail=key), self.assertRaises(ValueError):
                badges.validate_study_design(asset, altered)
        for key, value in (("sha256", details["sha256"]), ("source_commit", ""), ("dimensions", [9999, 9999])):
            altered = copy.deepcopy(details)
            altered["previous_raster"]["previous_raster"][key] = value
            with self.subTest(sheet=key), self.assertRaises(ValueError):
                badges.validate_study_design(asset, altered)

    def test_applied_shields_preserve_the_previous_rasters_and_shared_reference(self):
        assets = json.loads(badges.PROVENANCE.read_text("utf-8"))["assets"]
        snapshots = {}
        for asset, details in assets.items():
            if "applied_skills_design_review" not in details:
                continue
            with self.subTest(asset=asset):
                badges.validate_study_design(asset, details)
                prior = details["supersedes"]
                commit = prior["source_commit"]
                if commit not in snapshots:
                    snapshots[commit] = json.loads(badges.subprocess.check_output(
                        ["git", "-C", str(ROOT), "show", commit + ":site/badges/provenance.json"]))["assets"]
                old = snapshots[commit][asset]
                self.assertEqual(prior["sha256"], old["sha256"])
                self.assertEqual(prior["generation"], old["generation"])
                self.assertEqual(details["replaces"], old["replaces"])
                self.assertEqual(details["credential_ids"], old["credential_ids"])
                for key in ("unofficial", "certification_stars"):
                    altered = copy.deepcopy(details)
                    review = altered["applied_skills_design_review"]
                    review[key] = not review[key]
                    with self.assertRaises(ValueError):
                        badges.validate_study_design(asset, altered)

    def test_applied_shields_have_one_symmetric_die_and_distinct_inset_titles_and_emblems(self):
        # Compare ink to the unlettered die. No local authoring fonts are needed on CI.
        source = ROOT / "site" / "tools" / "render_azure_study.py"
        spec = importlib.util.spec_from_file_location("azure_study", source)
        art = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(art)
        blank = art.finish(*art.blank())
        alpha = blank.getchannel("A")
        self.assertIsNone(ImageChops.difference(alpha, ImageOps.mirror(alpha)).getbbox())
        base = blank.convert("RGB")
        top, bottom = art.PLATE_TOP, art.PLATE_TOP + art.PLATE_HEIGHT
        title_box = (0, top, blank.width, bottom)
        icon_box = (0, bottom, blank.width, blank.height)
        plate = art.inset(art.ribbon(top, art.PLATE_HEIGHT), 33).resize(blank.size, Image.Resampling.NEAREST)
        shield = art.inset(art.shield(), 34).resize(blank.size, Image.Resampling.NEAREST)
        assets = json.loads(badges.PROVENANCE.read_text("utf-8"))["assets"]
        renderer_hash = badges.sha256(source.read_text("utf-8").encode())
        headers, titles, icons = set(), set(), set()
        for topic, (title, symbol) in art.TOPICS.items():
            asset = f"site/badges/azure-applied-{topic}-study.png"
            with self.subTest(topic=topic), Image.open(ROOT / asset) as face:
                self.assertEqual(assets[asset]["source_sha256"], renderer_hash)
                review = assets[asset]["applied_skills_design_review"]
                self.assertEqual((review["topic_label"], review["distinctive_icon"]), (title, symbol))
                self.assertEqual(face.size, blank.size)
                self.assertIsNone(ImageChops.difference(face.getchannel("A"), alpha).getbbox())
                headers.add(badges.sha256(face.crop((0, 0, face.width, top)).tobytes()))
                ink = ImageChops.difference(face.convert("RGB"), base).convert("L")
                ink = ink.point(lambda v: 255 if v > 60 else 0)
                for zone, mask, seen in ((title_box, plate, titles), (icon_box, shield, icons)):
                    mark = ink.crop(zone)
                    self.assertIsNone(ImageChops.subtract(mark, mask.crop(zone)).getbbox())
                    self.assertIsNotNone(mark.getbbox())
                    digest = badges.sha256(mark.tobytes())
                    self.assertNotIn(digest, seen)
                    seen.add(digest)
                self.assertGreaterEqual(ink.crop(icon_box).getbbox()[1], 20)
        self.assertEqual(len(headers), 1)
        self.assertEqual(len(icons), 19)

    def test_unreviewed_google_listing_rasters_remain_separate_from_runtime(self):
        ledger = json.loads((ROOT / "site" / "badges" / "credential-dispositions.json").read_text("utf-8"))
        pending = ledger["unreviewed_google_listing_rasters"]
        self.assertEqual(len(pending), 9)
        for row in pending:
            record = self.registry["badges"][row["id"]]
            if row["decision"] == "superseded-by-exact-issuer-catalogue-review":
                self.assertEqual(record["kind"], "issuer-art")
                self.assertEqual(row["selected_asset"], record["asset"])
                self.assertEqual(row["review_evidence"], record["source_url"])
                self.assertFalse(record.get("shared_reference", False))
            else:
                self.assertEqual(row["decision"], "not-displayed-pending-visual-and-reuse-review")
                self.assertEqual(record["kind"], "study-fallback")
            self.assertNotEqual(row["image_url"], row["previous_image_url"])

    def test_reference_replacements_keep_lineage_and_alpha_only_cleanup_stays_independent(self):
        provenance = json.loads(badges.PROVENANCE.read_text("utf-8"))["assets"]
        checked = 0
        for identifier, record in self.registry["badges"].items():
            if record["kind"] != "study-fallback":
                continue
            with self.subTest(credential=identifier):
                details = provenance[record["asset"]]
                self.assertEqual(record["asset_revision"], details["sha256"][:12])
                if "applied_skills_design_review" in details:
                    continue
                style = details.get("style_review")
                if style:
                    self.assertNotIn("alpha_cleanup", details)
                    predecessor = details["supersedes"]["provenance"]
                    self.assertEqual(predecessor["kind"], "study-fallback")
                    self.assertNotEqual(details["sha256"], predecessor["sha256"])
                    crop = badges.validate_study_edit(record["asset"], details) if "previous_raster" in details else details
                    sheet = crop["generation"]
                    self.assertNotEqual(sheet["atlas_sha256"],
                                        predecessor["generation"]["atlas_sha256"])
                    self.assertEqual(predecessor["replaces"], details["replaces"])
                    self.assertTrue(style["unofficial"])
                    self.assertFalse(style["exact_issuer_artwork_claimed"])
                    for changes in ({"unofficial": False}, {"exact_issuer_artwork_claimed": True},
                                    {"reference_basis": "verified-official-badge"}):
                        altered = copy.deepcopy(details)
                        altered["style_review"].update(changes)
                        with self.assertRaises(ValueError):
                            badges.validate_study_design(record["asset"], altered)
                    checked += 1
                    continue
                cleanup = details["alpha_cleanup"]
                self.assertEqual(cleanup["revision"], "outer-metal-contour-v1")
                source = badges.subprocess.check_output([
                    "git", "-C", str(ROOT), "show",
                    cleanup["source_commit"] + ":" + cleanup["source_asset"]])
                self.assertEqual(badges.sha256(source), cleanup["source_sha256"])
                original = Image.open(BytesIO(source)).convert("RGBA")
                current = Image.open(ROOT / record["asset"]).convert("RGBA")
                self.assertEqual(current.size, original.size)
                self.assertIsNone(ImageChops.difference(
                    current.convert("RGB"), original.convert("RGB")).getbbox())
                old_alpha, new_alpha = original.getchannel("A"), current.getchannel("A")
                self.assertIsNone(ImageChops.subtract(new_alpha, old_alpha).getbbox())
                old_pixels = sum(old_alpha.histogram()[1:])
                new_pixels = sum(new_alpha.histogram()[1:])
                self.assertEqual(old_pixels-new_pixels, cleanup["removed_pixels"])
                self.assertEqual(new_pixels, cleanup["retained_pixels"])
                self.assertGreaterEqual(new_pixels / old_pixels, .85)
                if identifier.startswith(("aws-", "google-cloud-", "ibm-", "nvidia-")):
                    self.assertGreater(new_pixels / old_pixels, .99, "Outer metal bezel was lost")
                checked += 1
        self.assertEqual(checked, 121)

    def test_applied_skills_reference_does_not_clear_objective_source_conflicts(self):
        ledger = json.loads((ROOT / "site" / "badges" / "credential-dispositions.json").read_text("utf-8"))
        for suffix, guide, page in (
            ("migrate-sql-workloads-azure-sql-database", 6, 5),
            ("deploy-and-configure-azure-monitor", 5, 6),
            ("secure-azure-services-and-workloads-with-microsoft-defender-for-cloud-regulatory-compliance-controls", 6, 7),
        ):
            record = ledger["credentials"]["microsoft-applied-skills-" + suffix]
            self.assertEqual(record["objective_source_conflict"]["guide_task_groups"], guide)
            self.assertEqual(record["objective_source_conflict"]["assessment_page_tasks"], page)
            self.assertEqual(record["local_identity_status"], "exact-page-bound-shared-tier-reference")

    def test_acquisition_holds_never_select_the_review_only_candidate(self):
        ledger = json.loads((ROOT / "site" / "badges" / "credential-dispositions.json").read_text("utf-8"))
        held = 0
        for identifier, disposition in ledger["credentials"].items():
            record = self.registry["badges"][identifier]
            hold = disposition.get("acquisition_policy_hold")
            if hold:
                held += 1
                self.assertNotEqual(record["asset"], hold["proposed_asset"])
                self.assertTrue(hold["policy_url"].startswith("https://info.credly.com/"))
            candidate = disposition.get("candidate_artwork_review")
            if candidate:
                self.assertNotEqual(record["asset"], candidate["proposed_registry"]["asset"])
                self.assertIn(candidate["publication_status"], {
                    "held-acquisition-permission-unverified",
                    "not-selected-generic-programme-art-is-not-the-credential-badge",
                })
        self.assertGreater(held, 0)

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
            lambda r: r["badges"].update({"certz/Azure/AZ900": r["badges"][identifier]}),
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
        full = badges.sticker(image, crop=False)
        self.assertEqual(full.size, image.size)
        self.assertEqual(full.getpixel((0, 0))[3], 0)
        self.assertEqual(full.crop(full.getbbox()).tobytes(), result.tobytes())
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
