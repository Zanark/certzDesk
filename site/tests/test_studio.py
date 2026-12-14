"""Focused presentation/state entry contracts, independent of issuer availability."""

import importlib.util
from pathlib import Path
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("site_experience", ROOT / "site" / "tools" / "site_experience.py")
experience = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(experience)


class StudioTests(unittest.TestCase):
    def test_only_top_level_sections_are_disclosed_and_all_teaching_survives(self):
        source = ('<h1>Guide</h1><p>Keep this warning.</p>\n'
                  '<h2 id="start">Start</h2><p>First explanation.</p>'
                  '<details><summary>Existing disclosure</summary>'
                  '<h2 id="nested">Nested source heading</h2><p>Still here.</p></details>'
                  '<h2 id="next">Next</h2><p>Final explanation.</p>')
        headings = [("h1", "guide", "Guide"), ("h2", "start", "Start"),
                    ("h2", "nested", "Nested source heading"), ("h2", "next", "Next")]
        rendered = experience.lessons(source, headings)
        self.assertEqual(rendered.count('class="lesson"'), 2)
        self.assertEqual(rendered.count('id="nested"'), 1)
        self.assertIn("<p>Keep this warning.</p>", rendered)
        self.assertIn("<p>First explanation.</p>", rendered)
        self.assertIn("<p>Final explanation.</p>", rendered)
        self.assertIn('href="#next"', rendered)
        self.assertIn('href="#flow-recall"', rendered)

    def test_global_map_stays_visible_and_other_documents_have_valid_return(self):
        source = '<h1>Path</h1><h2 id="map">Map</h2><p>Visible map.</p><h2 id="notes">Notes</h2><p>Complete notes.</p>'
        headings = [("h1", "path", "Path"), ("h2", "map", "Map"), ("h2", "notes", "Notes")]
        rendered = experience.lessons(source, headings, {"map"}, final_target="main", final_label="Back to top")
        self.assertEqual(rendered.count('class="lesson"'), 1)
        self.assertIn('<h2 id="map">Map</h2><p>Visible map.</p>', rendered)
        self.assertIn('href="#main"', rendered)
        self.assertNotIn("#flow-recall", rendered)

    def test_disclosure_titles_are_escaped_and_unindexed_sections_fail(self):
        source = '<h2 id="start">A &amp; B</h2><p>Text.</p>'
        result = experience.lessons(source, [("h2", "start", "<unsafe> & title")])
        self.assertIn("&lt;unsafe&gt; &amp; title", result)
        with self.assertRaisesRegex(ValueError, "indexed heading"):
            experience.lessons(source, [("h2", "other", "Other")])

    def test_badge_record_is_required_and_path_cannot_escape_asset_namespace(self):
        entry = {"id": "az900", "roadmap": "certz/Azure/AZ900/README.md"}
        with self.assertRaisesRegex(ValueError, "Missing credential"):
            experience.badge(entry, {"badges": {}})
        record = {"kind": "issuer-art", "status": "verified", "label": "Not an issued award",
                  "asset": "site/badges/../private.svg"}
        with self.assertRaisesRegex(ValueError, "Unsafe badge"):
            experience.badge(entry, {"badges": {"az900": record}})
        record["asset"] = "site/badges/example.svg"
        rendered = experience.badge(entry, {"badges": {"az900": record}}, "../../../")
        self.assertIn('src="../../../assets/badges/example.svg"', rendered)
        self.assertIn("Official issuer artwork", rendered)
        record["kind"] = "original-marker"
        with self.assertRaisesRegex(ValueError, "Unsupported verified"):
            experience.badge(entry, {"badges": {"az900": record}})

    def test_unresolved_has_no_image_and_shared_guide_uses_exact_ids(self):
        entry = {"id": "new", "roadmap": "certz/Azure/AZ204/README.md"}
        records = {"badges": {"old": {"status": "verified", "kind": "issuer-art",
                    "asset": "site/badges/old.svg", "label": "Old badge"},
                    "new": {"status": "unresolved", "asset": None, "label": "Artwork unresolved"}}}
        rendered = experience.badge(entry, records)
        self.assertNotIn("<img", rendered)
        self.assertIn('title="Artwork unresolved"', rendered)
        self.assertIn(">Artwork unavailable</span>", rendered)
        self.assertNotIn(">Artwork unresolved</span>", rendered)
        self.assertIn("old.svg", experience.badge({**entry, "id": "old"}, records))
        records["badges"]["new"].update(kind="study-fallback", asset="site/badges/original-marker.svg")
        rendered = experience.badge(entry, records)
        self.assertIn("original-marker.svg", rendered)
        self.assertIn("STUDY fallback · not issuer art", rendered)
        self.assertNotIn("Official issuer artwork", rendered)
        records["badges"]["new"]["status"] = "verified"
        with self.assertRaisesRegex(ValueError, "cannot be verified"):
            experience.badge(entry, records)

    def test_shared_guide_achievements_keep_distinct_catalogue_identities(self):
        old = {"id": "azure-az204", "name": "Developer Associate", "roadmap": "certz/Azure/AZ204/README.md"}
        new = {**old, "id": "azure-ai200", "name": "AI Cloud Developer Associate"}
        self.assertIn('data-award-toggle="azure-az204"', experience.award_control(old))
        self.assertIn('data-award-toggle="azure-ai200"', experience.award_control(new))
        self.assertNotEqual(experience.award_control(old), experience.award_control(new))

    def test_teaching_diagrams_render_relationships_and_keep_source_disclosed(self):
        source = ('<pre><code class="language-mermaid">flowchart TD\n'
                  " A[Reader&#x27;s browser] --&gt;|request| B[Application]\n"
                  ' B --&gt;|reply| A\n</code></pre>')
        result = experience.concept_diagrams(source)
        self.assertIn('class="concept-map"', result)
        self.assertIn("Reader&#x27;s browser to Application: request", result)
        self.assertIn("Application to Reader&#x27;s browser: reply", result)
        self.assertIn('<details class="diagram-source">', result)
        self.assertEqual(result.count('class="concept-edge"'), 2)
        self.assertIn(source, result)
        with self.assertRaisesRegex(ValueError, "missing nodes"):
            experience.concept_diagrams(
                '<pre><code class="language-mermaid">flowchart TD\n A --&gt; B</code></pre>')
        with self.assertRaisesRegex(ValueError, "flowchart TD"):
            experience.concept_diagrams(
                '<pre><code class="language-mermaid">sequenceDiagram\n A-&gt;B: hello</code></pre>')

    def test_javascript_search_tour_and_collection_contracts(self):
        for filename in ("test_studio.js", "test_collection.js"):
            result = subprocess.run(["node", str(ROOT / "site" / "tests" / filename)],
                                    capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
