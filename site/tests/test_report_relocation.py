"""Link maintenance must resolve actual relocated sources and preserve external URLs."""

import importlib.util
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("repair_report_links",
                                            ROOT / "site" / "tools" / "repair_report_links.py")
repair = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(repair)


class ReportRelocationTests(unittest.TestCase):
    def test_links_reach_moved_sources_with_fragments_and_queries_intact(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            for path in ("certz/AWS/README.md", "site/docs/PRICING.md", "README.md"):
                target = root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("# Fixture\n", encoding="utf-8")
            for old, new in (("AWS/README.md", "certz/AWS/README.md"),
                             ("docs/PRICING.md", "site/docs/PRICING.md"),
                             ("README.md", "README.md"),
                             ("certz/AWS/README.md", "certz/AWS/README.md")):
                self.assertEqual(repair.relocated_url(repair.PREFIX + old + "?plain=1#notes", root),
                                 repair.PREFIX + new + "?plain=1#notes")

    def test_external_and_immutable_commit_links_are_not_rewritten(self):
        for uri in ("https://example.org/official",
                    "https://github.com/Zanark/certzDesk/blob/96e217b/AWS/README.md"):
            self.assertEqual(repair.relocated_url(uri), uri)

    def test_missing_and_unsafe_repository_destinations_fail_explicitly(self):
        with tempfile.TemporaryDirectory() as name:
            for path in ("AWS/missing.md", "../private.md", "%2e%2e/private.md",
                         "AWS//README.md", "AWS\\README.md"):
                with self.subTest(path=path), self.assertRaises(ValueError):
                    repair.relocated_url(repair.PREFIX + path, Path(name))
