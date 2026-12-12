"""Focused, offline pin-case rendering and publication-boundary tests."""

import importlib.util
from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("badge_cases", ROOT / "tools" / "badge_cases.py")
cases = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cases)


def entry(path="Azure/AZ900", **extra):
    return dict(dict(id=path.replace("/", "-").lower(),
                     name="Azure <Fundamentals>", provider="Microsoft",
                     roadmap=path + "/README.md", status="active"), **extra)


class Elements(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class CollectionTests(unittest.TestCase):
    def test_dedupes_only_exact_ids_excludes_partial_and_groups_google(self):
        entries = [
            entry(),
            dict(entry(), name="Retired predecessor", status="retired"),
            entry("GoogleCloud/Architect"), entry("GoogleCareer/IT"),
            entry("2027/Microsoft"),
            entry("Research/No", deferral_reason="Incomplete"), entry("Research/Other", partial=True),
        ]
        html = cases.render_collection(entries, {})
        tags = Elements(html).tags
        slots = [attrs for _, attrs in tags if "data-pin-directory" in attrs]
        providers = [attrs["data-case-provider"] for _, attrs in tags if "data-case-provider" in attrs]
        self.assertEqual(len(slots), 4)
        self.assertEqual(providers, ["Azure", "Google", "Microsoft"])
        self.assertNotIn("Retired predecessor", html)
        self.assertIn("Azure &lt;Fundamentals&gt;", html)
        self.assertIn('href="read/Azure/AZ900/README.html"', html)
        self.assertFalse(any("checked" in attrs for tag, attrs in tags if tag == "input"))
        self.assertIn('data-collection-help', html)
        self.assertIn('data-collection-backup', html)

    def test_only_bounded_local_art_and_safe_source_links(self):
        registry = {"schema_version": 1, "badges": {
            "Azure/AZ900": {"asset": "site/badges/az900.svg", "kind": "issuer-art",
                            "label": "Programme art", "source_url": "https://example.org/programme"}}}
        html = cases.render_collection([entry()], registry)
        self.assertIn('src="assets/badges/az900.svg"', html)
        self.assertIn('class="pin-art-link" href="https://example.org/programme"', html)
        self.assertIn("not proof of earning", html)
        self.assertIn('class="pin-provenance">Programme art. Issuer artwork', html)
        registry["badges"]["Azure/AZ900"]["asset"] = "site/badges/../../secret.svg"
        html = cases.render_collection([entry()], registry)
        self.assertNotIn("<img", html)
        self.assertIn("Original collection marker", html)
        self.assertNotIn("https://", html)
        registry["badges"]["Azure/AZ900"]["asset"] = "site/badges/az900.svg"
        registry["badges"]["Azure/AZ900"]["source_url"] = "https://[broken"
        self.assertNotIn('href="https://[broken', cases.render_collection([entry()], registry))
        registry["schema_version"] = 2
        self.assertNotIn("<img", cases.render_collection([entry()], registry))

    def test_rejects_bad_paths_and_never_renders_remote_assets(self):
        rows = [entry("../secret"), entry("Azure/../secret"), entry("Azure\\bad"),
                entry("Azure/OK")]
        html = cases.render_collection(rows, {})
        slots = [a for _, a in Elements(html).tags if "data-pin-directory" in a]
        self.assertEqual([a["data-pin-directory"] for a in slots], ["Azure/OK"])
        self.assertEqual(cases.provider_key(entry("GoogleSkillshop/Ads")), "Google")
        self.assertEqual(cases.provider_key(entry("2027/AI")), "Microsoft")

    def test_all_known_providers_have_individual_designs(self):
        styles = [profile[2] for profile in cases.PROFILES.values()]
        self.assertEqual(len(styles), len(set(styles)))
        css = (ROOT / "site" / "collection.css").read_text(encoding="utf-8")
        for style in styles:
            self.assertIn(".case-" + style + " ", css)
        self.assertIn("prefers-reduced-motion", css)
        self.assertIn("prefers-reduced-transparency", css)

    def test_shared_guide_successors_have_separate_slots_controls_and_short_codes(self):
        rows = [entry("Azure/AZ204", id="az204-retired", exam="AZ-204", status="retired"),
                entry("Azure/AZ204", id="ai200-successor", exam="AI-200"),
                entry("Azure/AI102", id="ai102-retired", exam="AI-102", status="retired"),
                entry("Azure/AI102", id="ai103-successor", exam="AI-103")]
        html = cases.render_collection(rows, {})
        tags = Elements(html).tags
        slots = [attrs for _, attrs in tags if "data-pin-id" in attrs]
        self.assertEqual(len(slots), 4)
        self.assertEqual({attrs["data-pin-id"] for attrs in slots}, {row["id"] for row in rows})
        self.assertEqual(len({attrs["data-pin-directory"] for attrs in slots}), 2)
        controls = [attrs["data-award-toggle"] for _, attrs in tags if "data-award-toggle" in attrs]
        self.assertEqual(set(controls), {row["id"] for row in rows})
        for code in ("AZ-204", "AI-200", "AI-102", "AI-103"):
            self.assertIn(f'class="pin-code">{code}</span>', html)
        self.assertEqual(html.count('class="pin-inspector"'), 4)

    def test_optional_permitted_provider_identity_and_typographic_fallback(self):
        registry = {"schema_version": 1, "badges": {}, "providers": {
            "Azure": {"asset": "site/badges/azure-logo.svg", "kind": "provider-identity",
                      "source_url": "https://example.org/identity", "label": "Azure provider identity"}}}
        html = cases.render_collection([entry()], registry)
        tags = Elements(html).tags
        links = [attrs for tag, attrs in tags if tag == "a" and "case-plaque-logo" in attrs.get("class", "")]
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0]["href"], "https://example.org/identity")
        self.assertIn('src="assets/badges/azure-logo.svg"', html)
        self.assertIn("not proof of an achievement", html)
        self.assertIn("<p>Azure provider identity. Provider identity artwork", html)
        registry["providers"]["Azure"]["source_url"] = "javascript:alert(1)"
        html = cases.render_collection([entry()], registry)
        self.assertNotIn("case-plaque-logo", html)
        self.assertIn("Original typographic provider-name plaque", html)
        self.assertIn('class="case-plaque case-plaque-original"', html)


if __name__ == "__main__":
    unittest.main()
