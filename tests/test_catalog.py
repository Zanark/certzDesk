import importlib.util
import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "build_catalog", Path(__file__).resolve().parents[1] / "tools" / "build_catalog.py"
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

    def example_entry(self):
        return {
            "id": "fictional-example",
            "name": "Fictional example",
            "provider": "Example",
            "credential_kind": "professional_certification",
            "status": "active",
            "architect_role": "Synthetic cost-display test",
            "roadmap": "Example/README.md",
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
            (root / "Example").mkdir()
            for name in ("README.md", "ROADMAP.md", "SOURCES.md"):
                (root / "Example" / name).write_text("Synthetic fixture", encoding="utf-8")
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

    def test_unreleased_inflight_manifest_is_not_read(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            (root / "data" / "catalogue-release.json").write_text(
                json.dumps({"manifests": ["Example/catalogue.json"]}), encoding="utf-8"
            )
            (root / "Example").mkdir()
            for name in ("README.md", "ROADMAP.md", "SOURCES.md"):
                (root / "Example" / name).write_text("Synthetic fixture", encoding="utf-8")
            (root / "Example" / "catalogue.json").write_text(
                json.dumps({"credentials": [self.example_entry()]}), encoding="utf-8"
            )
            (root / "Unfinished").mkdir()
            (root / "Unfinished" / "catalogue.json").write_text(
                "{unfinished", encoding="utf-8"
            )
            entries = CATALOG.load_entries(root, self.rates)
        self.assertEqual([entry["id"] for entry in entries], ["fictional-example"])


if __name__ == "__main__":
    unittest.main()
