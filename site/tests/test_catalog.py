import importlib.util
import json
import tempfile
import unittest
from unittest.mock import patch
from decimal import Decimal
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "build_catalog", Path(__file__).resolve().parents[2] / "site" / "tools" / "build_catalog.py"
)
CATALOG = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CATALOG)


class CurrencyTests(unittest.TestCase):
    def setUp(self):
        self.rates = {"EUR": "1", "INR": "100.0040", "USD": "1.0820"}

    def test_rounds_only_final_cross_rate(self):
        self.assertEqual(CATALOG.inr_estimate("100", "USD", self.rates), Decimal("9243"))
        self.assertEqual(CATALOG.inr_estimate("1000", "USD", self.rates), Decimal("92425"))
        self.assertEqual(CATALOG.inr_estimate("100", "INR", self.rates), Decimal("100"))

    def test_free_is_zero_without_currency_inflation(self):
        self.assertEqual(CATALOG.inr_estimate("0", "USD", self.rates), Decimal("0"))

    def test_unknown_currency_is_not_silently_estimated(self):
        with self.assertRaisesRegex(ValueError, "No sourced exchange rate"):
            CATALOG.inr_estimate("10", "JPY", self.rates)

    def test_invalid_fees_fail_explicitly(self):
        for value in (True, "-1", "NaN", "Infinity", "contact sales"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                CATALOG.amount(value)

    def test_missing_official_fee_never_renders_as_free(self):
        original, converted = CATALOG.fee_cells(
            {"free_status": "unverified", "price": {"amount": None}}, self.rates
        )
        self.assertEqual((original, converted), ("Public fee unverified", "Not estimated"))

    def budget_entry(self):
        entry = self.example_entry()
        entry["free_status"] = "azure_deferred"
        entry["price"]["amount"] = None
        entry["budget_estimate"] = {
            "minimum": 5000, "maximum": 8000, "currency": "INR",
            "basis": "One first exam attempt; India planning only.",
            "rationale": "Explicit family-based planning reserve, not an official quote.",
            "estimated_on": "2026-12-16",
            "source_urls": ["https://example.com/budget-evidence"],
            "starting_total": {
                "minimum": 10000, "maximum": 16000,
                "basis": "Target plus one required credential, only if not held.",
            },
        }
        return entry

    def test_budget_ranges_render_without_becoming_verified_or_free_fees(self):
        entry = self.budget_entry()
        CATALOG.validate_budget_estimate(entry, self.rates)
        self.assertEqual(CATALOG.fee_cells(entry, self.rates),
                         ("Budget estimate", "~INR 5,000-8,000"))
        rendered = CATALOG.render([entry], {
            "observed_on": "2026-12-11", "units_per_eur": self.rates})
        for phrase in ("~INR 5,000-8,000", "~INR 10,000-16,000",
                       "not an official price", "only if not held"):
            self.assertIn(phrase, rendered)
        self.assertNotIn("**FREE**", rendered)
        self.assertIsNone(entry["price"]["amount"])

    def test_invalid_budget_bounds_and_missing_evidence_fail_explicitly(self):
        import copy
        for patch in (
            {"minimum": True}, {"minimum": -1}, {"maximum": "NaN"},
            {"minimum": 9000}, {"maximum": None}, {"source_urls": []},
            {"estimated_on": ""}, {"currency": "JPY"},
            {"starting_total": {"minimum": 1, "maximum": 2, "basis": "Invalid total"}},
        ):
            entry = copy.deepcopy(self.budget_entry())
            entry["budget_estimate"].update(patch)
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                CATALOG.validate_budget_estimate(entry, self.rates)

    def test_every_formerly_deferred_price_has_an_explicit_planning_range(self):
        release = json.loads((CATALOG.ROOT / "site/data/catalogue-release.json").read_text())
        entries = [
            entry for manifest in release["manifests"]
            for entry in json.loads((CATALOG.ROOT / manifest).read_text(encoding="utf-8-sig"))["credentials"]
            if entry["free_status"] == "azure_deferred"
        ]
        self.assertEqual(len(entries), 50)
        for entry in entries:
            with self.subTest(credential=entry["id"]):
                CATALOG.validate_budget_estimate(entry, self.rates)
                self.assertIn("budget_estimate", entry)
                self.assertIsNone(entry["price"]["amount"])
                self.assertNotIn("Deferred", CATALOG.fee_cells(entry, self.rates)[0])
                guide = (CATALOG.ROOT / entry["roadmap"]).read_text(encoding="utf-8-sig")
                self.assertEqual(guide.count("## Approximate planning budget"), 1)

    def example_entry(self):
        return {
            "id": "fictional-example",
            "name": "Fictional example",
            "provider": "Example",
            "credential_kind": "professional_certification",
            "status": "active",
            "architect_role": "Synthetic cost-display test",
            "roadmap": "certz/Example/README.md",
            "official_url": "https://example.com/credential",
            "verified_on": "2026-12-12",
            "free_status": "paid",
            "price": {
                "amount": 100,
                "currency": "USD",
                "basis": "one exam attempt",
                "verified_on": "2026-12-12",
                "source_url": "https://example.com/pricing",
            },
            "additional_costs": "No initial extras",
            "waiver_summary": "No public waiver verified",
            "renewal_summary": "Mandatory USD 125 annual maintenance",
            "prerequisites_summary": "A paid prerequisite exam is required",
        }

    def test_validated_entry_keeps_maintenance_and_prerequisite_costs_visible(self):
        entry = self.example_entry()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "certz" / "Example").mkdir(parents=True)
            for name in ("README.md", "ROADMAP.md", "SOURCES.md"):
                (root / "certz" / "Example" / name).write_text("Synthetic fixture", encoding="utf-8")
            CATALOG.validate_entry(entry, root, self.rates)
            rendered = CATALOG.render(
                [entry], {"observed_on": "2026-12-11", "units_per_eur": self.rates}
            )
        self.assertIn("Mandatory USD 125 annual maintenance", rendered)
        self.assertIn("A paid prerequisite exam is required", rendered)
        self.assertIn("INR for listed fee", rendered)

    def test_knowledge_certificate_is_not_presented_as_professional_certification(self):
        entry = self.example_entry()
        entry["credential_kind"] = "knowledge_certificate"
        rendered = CATALOG.render(
            [entry], {"observed_on": "2026-12-11", "units_per_eur": self.rates}
        )
        self.assertIn("Exam-based knowledge certificate", rendered)
        self.assertNotIn("Professional certification", rendered)

    def test_generation_updates_only_the_separate_catalogue_with_relative_links(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "site" / "data").mkdir(parents=True)
            (root / "site" / "data" / "fx-reference.json").write_text(
                json.dumps({"observed_on": "2026-12-11", "units_per_eur": self.rates}),
                encoding="utf-8",
            )
            front = root / "README.md"
            front.write_text("![Visual title](site/docs/images/readme-banner.png)\n", encoding="utf-8")
            catalogue = root / "certz" / "catalogue" / "README.md"
            catalogue.parent.mkdir(parents=True)
            catalogue.write_text(
                "# Details\n\n" + CATALOG.START + "\nstale\n" + CATALOG.END + "\n\nKeep this caveat.\n",
                encoding="utf-8",
            )
            with patch.object(CATALOG, "ROOT", root), \
                    patch.object(CATALOG, "load_entries", return_value=[self.example_entry()]), \
                    patch("sys.argv", ["build_catalog.py"]):
                CATALOG.main()
            generated = catalogue.read_text(encoding="utf-8")
            self.assertIn("[Fictional example](../Example/README.md)", generated)
            self.assertIn("Keep this caveat.", generated)
            self.assertEqual(front.read_text(encoding="utf-8"),
                             "![Visual title](site/docs/images/readme-banner.png)\n")
            with patch.object(CATALOG, "ROOT", root), \
                    patch.object(CATALOG, "load_entries", return_value=[self.example_entry()]), \
                    patch("sys.argv", ["build_catalog.py", "--check"]):
                CATALOG.main()
            self.assertEqual(catalogue.read_text(encoding="utf-8"), generated)

    def test_unreleased_inflight_manifest_is_not_read(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "site" / "data").mkdir(parents=True)
            (root / "site" / "data" / "catalogue-release.json").write_text(
                json.dumps({"manifests": ["certz/Example/catalogue.json"]}), encoding="utf-8"
            )
            (root / "certz" / "Example").mkdir(parents=True)
            for name in ("README.md", "ROADMAP.md", "SOURCES.md"):
                (root / "certz" / "Example" / name).write_text("Synthetic fixture", encoding="utf-8")
            (root / "certz" / "Example" / "catalogue.json").write_text(
                json.dumps({"credentials": [self.example_entry()]}), encoding="utf-8"
            )
            (root / "certz" / "Unfinished").mkdir()
            (root / "certz" / "Unfinished" / "catalogue.json").write_text(
                "{unfinished", encoding="utf-8"
            )
            entries = CATALOG.load_entries(root, self.rates)
        self.assertEqual([entry["id"] for entry in entries], ["fictional-example"])

    def write_release_fixture(self, root, entries, deferrals):
        (root / "site" / "data").mkdir(parents=True)
        (root / "site" / "data" / "catalogue-release.json").write_text(
            json.dumps({
                "manifests": ["certz/Example/catalogue.json"],
                "deferred_credentials": deferrals,
            }), encoding="utf-8"
        )
        (root / "certz" / "Example").mkdir(parents=True)
        for name in ("README.md", "ROADMAP.md", "SOURCES.md"):
            (root / "certz" / "Example" / name).write_text("Synthetic fixture", encoding="utf-8")
        (root / "certz" / "Example" / "catalogue.json").write_text(
            json.dumps({"credentials": entries}), encoding="utf-8"
        )

    def test_explicit_deferral_excludes_only_the_blocked_route_from_rendering(self):
        entries = [self.example_entry(), dict(self.example_entry(), id="blocked")]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_release_fixture(
                root, entries, [{"id": "blocked", "reason": "Objective evidence unavailable"}]
            )
            loaded = CATALOG.load_entries(root, self.rates)
            rendered = CATALOG.render(
                loaded, {"observed_on": "2026-12-11", "units_per_eur": self.rates}
            )
        self.assertEqual([entry["id"] for entry in loaded], ["fictional-example"])
        self.assertIn("**1 credential entries**", rendered)
        self.assertEqual(entries[1]["status"], "active")

    def test_deferred_entries_still_receive_schema_validation(self):
        broken = dict(self.example_entry(), id="blocked", credential_kind="unsupported")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_release_fixture(
                root, [self.example_entry(), broken],
                [{"id": "blocked", "reason": "Objective evidence unavailable"}]
            )
            with self.assertRaisesRegex(ValueError, "unknown credential kind"):
                CATALOG.load_entries(root, self.rates)

    def test_stale_duplicate_or_malformed_deferrals_fail_explicitly(self):
        cases = [
            ([{"id": "missing", "reason": "Stale reference"}], "Unknown deferred"),
            ([{"id": "fictional-example", "reason": "First"},
              {"id": "fictional-example", "reason": "Again"}], "Duplicate deferred"),
            ([{"id": "fictional-example", "reason": " "}], "nonempty ID and reason"),
            ([{"id": [], "reason": "Malformed identity"}], "nonempty ID and reason"),
            ({"fictional-example": "Wrong shape"}, "must be a list"),
        ]
        for deferrals, message in cases:
            with self.subTest(deferrals=deferrals), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.write_release_fixture(root, [self.example_entry()], deferrals)
                with self.assertRaisesRegex(ValueError, message):
                    CATALOG.load_entries(root, self.rates)


if __name__ == "__main__":
    unittest.main()
