"""Focused, offline pin-case rendering and publication-boundary tests."""

import importlib.util
from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("badge_cases", ROOT / "site" / "tools" / "badge_cases.py")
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
    def test_shared_reference_has_no_showcase_caption_but_keeps_provenance(self):
        record = {"kind": "issuer-art", "status": "verified",
                  "asset": "site/badges/shared.svg",
                  "label": "Official Microsoft Learn shared foundation reference; not a unique named badge.",
                  "source_url": "https://learn.microsoft.com/shared.svg",
                  "shared_reference": True, "reference_tier": "foundation",
                  "reference_label": "Shared foundation tier reference"}
        rendered = cases.render_collection([entry(exam="AZ-900")],
                                           {"schema_version": 2, "badges": {"azure-az900": record}})
        self.assertNotIn("artwork-reference-label", rendered)
        self.assertNotIn("Shared foundation tier reference", rendered)
        self.assertIn('class="pin-code">AZ-900</span>', rendered)
        self.assertIn('class="pin-provenance">' + record["label"], rendered)
        self.assertIn('href="https://learn.microsoft.com/shared.svg"', rendered)

    def test_applied_skills_captions_keep_distinctive_names_not_duplicate_award_types(self):
        row = entry("Azure/Applied-a-very-long-official-learning-route",
                    credential_kind="applied_skills", name="Microsoft Applied Skills: Exact learning route",
                    exam="APL-000")
        other = entry("Azure/Applied-second-route", credential_kind="applied_skills",
                      name="Microsoft Applied Skills: Another <distinct> route")
        rendered = cases.render_collection([row, other, entry(exam="AZ-900")], {})
        self.assertIn('class="pin-code pin-code-name">Exact learning route</span>', rendered)
        self.assertIn('class="pin-code pin-code-name">Another &lt;distinct&gt; route</span>', rendered)
        self.assertNotIn('class="pin-code">Applied Skills</span>', rendered)
        self.assertNotIn("APL-000", rendered)
        self.assertIn('class="pin-code">AZ-900</span>', rendered)
        self.assertIn("Microsoft Applied Skills: Exact learning route", rendered)
        self.assertIn('data-pin-directory="Azure/Applied-a-very-long-official-learning-route"', rendered)
        self.assertIn('aria-label="Inspect Exact learning route — Microsoft Applied Skills: Exact learning route"', rendered)

    def test_explicit_study_fallback_has_matching_recess_without_issuer_claim(self):
        registry = {"schema_version": 2, "badges": {"azure-az900": {
            "kind": "study-fallback", "status": "unresolved",
            "asset": "site/badges/azure-az900-marker.svg", "label": "User-requested original study fallback",
            "issuer_artwork_label": "Issuer permission unresolved <safe>",
            "source_url": "https://github.com/Zanark/certzDesk/blob/843fc62/site/badges/azure-az900-marker.svg"}}}
        rendered = cases.render_collection([entry()], registry)
        self.assertEqual(rendered.count('src="assets/badges/azure-az900-marker.svg"'), 2)
        self.assertNotIn("artwork-fallback-label", rendered)
        self.assertNotIn("STUDY fallback · not issuer art", rendered)
        self.assertIn('class="pin-provenance">User-requested original study fallback. '
                      'User-requested original study fallback, not issuer artwork or an issued award.', rendered)
        self.assertIn("Issuer permission unresolved &lt;safe&gt;", rendered)
        self.assertNotIn("Official issuer", rendered)
        self.assertNotIn('class="pin-art-link"', rendered)
        registry["badges"]["azure-az900"]["status"] = "verified"
        self.assertNotIn("pin-recess", cases.render_collection([entry()], registry))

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
        self.assertFalse(any("checked" in attrs for tag, attrs in tags if "data-award-toggle" in attrs))
        self.assertTrue(any("checked" in attrs for _, attrs in tags if "data-cabinet-earned" in attrs))
        single_view = next(attrs for tag, attrs in tags if "data-cabinet-single-view" in attrs)
        self.assertEqual(single_view["type"], "checkbox")
        self.assertIn("checked", single_view)
        self.assertIn('data-collection-help', html)
        self.assertIn('data-collection-backup', html)

    def test_only_bounded_local_art_and_safe_source_links(self):
        registry = {"schema_version": 2, "badges": {
            "azure-az900": {"asset": "site/badges/az900.svg", "kind": "issuer-art", "status": "verified",
                            "label": "Programme art", "source_url": "https://example.org/programme"}}}
        html = cases.render_collection([entry()], registry)
        self.assertIn('src="assets/badges/az900.svg"', html)
        self.assertIn('class="pin-art-link" href="https://example.org/programme"', html)
        self.assertIn("not proof of earning", html)
        self.assertIn('class="pin-provenance">Programme art. Issuer artwork', html)
        registry["badges"]["azure-az900"]["kind"] = "user-supplied"
        supplied = cases.render_collection([entry()], registry)
        self.assertIn(">Credential information</a>", supplied)
        self.assertNotIn(">Artwork source</a>", supplied)
        registry["badges"]["azure-az900"]["kind"] = "issuer-art"
        registry["badges"]["azure-az900"]["asset"] = "site/badges/../../secret.svg"
        html = cases.render_collection([entry()], registry)
        self.assertNotIn("<img", html)
        self.assertIn("Artwork unavailable", html)
        self.assertNotIn("https://", html)
        registry["badges"]["azure-az900"]["asset"] = "site/badges/az900.svg"
        registry["badges"]["azure-az900"]["source_url"] = "https://[broken"
        self.assertNotIn('href="https://[broken', cases.render_collection([entry()], registry))
        registry["schema_version"] = 1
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

    def test_provider_case_geometry_and_azure_fixed_glass_capacity(self):
        rendered = cases.render_collection([entry()], {})
        tags = Elements(rendered).tags
        azure = next(attrs for _, attrs in tags if attrs.get("data-case-provider") == "Azure")
        self.assertEqual(azure["data-case-form"], "placard")
        self.assertEqual(int(azure["data-case-columns"]) * int(azure["data-case-rows"]), 10)
        forms = [layout[0] for layout in cases.CASE_LAYOUTS.values()]
        self.assertEqual(len(forms), len(set(forms)))
        self.assertEqual(set(cases.CASE_LAYOUTS), {profile[2] for profile in cases.PROFILES.values()})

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

    def test_optional_permitted_provider_identity_has_no_invented_fallback(self):
        registry = {"schema_version": 2, "badges": {}, "providers": {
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
        self.assertIn("Company logo not cleared for display", html)
        self.assertNotIn('class="case-plaque case-plaque-original"', html)

    def test_shared_guides_use_exact_id_art_and_unresolved_has_no_recess(self):
        rows = [entry("Azure/AZ204", id="old"), entry("Azure/AZ204", id="new"),
                entry("Azure/AI102", id="unknown")]
        registry = {"schema_version": 2, "badges": {
            key: {"asset": f"site/badges/{key}.png", "kind": "issuer-art",
                  "status": "verified", "label": key, "source_url": "https://example.org/"}
            for key in ("old", "new")}}
        registry["badges"]["unknown"] = {"status": "unresolved", "kind": "unavailable",
                                           "asset": None, "label": "Unresolved exact artwork"}
        rendered = cases.render_collection(rows, registry)
        self.assertEqual(rendered.count('class="pin-recess"'), 2)
        for key in ("old", "new"):
            self.assertIn(f'src="assets/badges/{key}.png"', rendered)
        self.assertNotIn("style=", rendered)
        self.assertIn("Unresolved exact artwork", rendered)
        self.assertNotIn("pin-monogram", rendered)
        self.assertNotIn("◇", rendered)


if __name__ == "__main__":
    unittest.main()
