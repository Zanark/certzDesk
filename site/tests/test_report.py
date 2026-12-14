import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SPEC = importlib.util.spec_from_file_location(
    "build_2027_report", Path(__file__).resolve().parents[2] / "site" / "tools" / "build_2027_report.py"
)
REPORT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPORT)


class ReportLinkTests(unittest.TestCase):
    def setUp(self):
        self.source = REPORT.ROOT / "certz" / "2027" / "REPORT.md"
        self.output = REPORT.ROOT / "certz" / "2027" / "editions" / "test-edition"

    def test_embedded_evidence_links_stay_inside_combined_reader(self):
        body = '<a href="EVIDENCE.md#market-sources">Evidence</a>'
        self.assertEqual(
            REPORT.rewrite_links(body, self.source, self.output),
            '<a href="#market-sources">Evidence</a>',
        )

    def test_repository_links_survive_nested_edition_directory(self):
        body = '<a href="../AWS/README.md#overview">AWS</a>'
        self.assertEqual(
            REPORT.rewrite_links(body, self.source, self.output),
            '<a href="../../../AWS/README.md#overview">AWS</a>',
        )

    def test_external_links_are_preserved_and_local_escapes_fail(self):
        external = '<a href="https://example.com/a?x=1&amp;y=2">Source</a>'
        self.assertEqual(REPORT.rewrite_links(external, self.source, self.output), external)
        with self.assertRaisesRegex(ValueError, "escapes repository"):
            REPORT.rewrite_links('<a href="../../../outside.md">No</a>', self.source, self.output)

    def test_frozen_editions_and_out_of_scope_outputs_are_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            frozen = root / "certz" / "2027" / "editions" / "frozen"
            frozen.mkdir(parents=True)
            receipt = frozen / "review.json"
            receipt.write_text('{"scope":"fictional test"}', encoding="utf-8")
            with patch.object(REPORT, "ROOT", root):
                with self.assertRaisesRegex(ValueError, "Frozen edition"):
                    REPORT.build(frozen, Path(__file__))
                with self.assertRaisesRegex(ValueError, "named directory"):
                    REPORT.build(root / "other", Path(__file__))
            self.assertEqual(receipt.read_text(encoding="utf-8"), '{"scope":"fictional test"}')

    def test_browser_duplicate_bookmark_is_reconciled_without_guessing_destination(self):
        self.assertEqual(
            REPORT.canonical_outline([[2, "DecisionDecision", 7]], ["Decision"]),
            [[2, "Decision", 7]],
        )
        with self.assertRaisesRegex(ValueError, "Unrecognized native"):
            REPORT.canonical_outline([[2, "Different heading", 7]], ["Decision"])
        with self.assertRaisesRegex(ValueError, "does not match"):
            REPORT.canonical_outline([], ["Decision"])

    def test_input_mutation_cannot_bind_newer_source_to_older_output(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            for name in REPORT.SOURCES:
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(b"Original reviewed manuscript\r\n")
            with patch.object(REPORT, "ROOT", root):
                snapshot = REPORT.snapshot_inputs()
                REPORT.verify_snapshot(snapshot)
                (root / REPORT.SOURCES[0]).write_bytes(b"Concurrent edit\n")
                with self.assertRaisesRegex(RuntimeError, "Source changed during rendering"):
                    REPORT.verify_snapshot(snapshot)
                self.assertEqual(snapshot[REPORT.SOURCES[0]], b"Original reviewed manuscript\r\n")


if __name__ == "__main__":
    unittest.main()
