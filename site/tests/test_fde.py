"""FDE resource admission, safe rendering and combined progressive filters."""
import copy
from datetime import date, timedelta
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import functools
import http.server
import threading
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("fde", ROOT / "site" / "tools" / "fde_resources.py")
fde = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fde)


class FdeTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / fde.DATA_PATH).read_text())

    def test_real_catalogue_and_route(self):
        records = fde.validate(self.model)
        self.assertEqual(len(records), len({r["id"] for r in records}))
        self.assertEqual(set(fde.CATEGORIES), {r["category"] for r in records})
        self.assertEqual(8, len(self.model["route"]))
        self.assertEqual("free", records[0]["learning_cost"])

    def test_invalid_resource_evidence(self):
        for field, value in [
            ("source_url", "javascript:alert(1)"), ("cost_url", "http://example.org"),
            ("source_url", "https://user:password@example.org"), ("notes", ""),
            ("learning_cost", "free-trial"), ("verified_date", "2999-01-01"),
        ]:
            with self.subTest(field=field, value=value):
                model = copy.deepcopy(self.model)
                model["resources"][0][field] = value
                with self.assertRaises(ValueError):
                    fde.validate(model)

    def test_duplicate_and_missing_route_target(self):
        self.model["resources"].append(copy.deepcopy(self.model["resources"][0]))
        with self.assertRaises(ValueError):
            fde.validate(self.model)
        self.model["resources"].pop()
        self.model["route"][0]["resources"].append("fde-not-admitted")
        with self.assertRaises(ValueError):
            fde.validate(self.model)

    def test_future_cutoff_and_certification_cost(self):
        self.model["reviewed_on"] = (date.today() + timedelta(days=1)).isoformat()
        with self.assertRaises(ValueError):
            fde.validate(self.model)
        self.model["reviewed_on"] = date.today().isoformat()
        self.model["resources"][0].update(type="certification", credential_cost="none")
        with self.assertRaises(ValueError):
            fde.validate(self.model)

    def test_escape_and_independent_costs(self):
        resource = copy.deepcopy(self.model["resources"][0])
        resource.update(title='<script>bad</script>', learning_cost="free", credential_cost="paid")
        html = fde.card(resource)
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("Free learning", html)
        self.assertIn("Paid certificate / exam", html)
        self.assertIn('data-fde-card', html)
        self.assertNotIn('data-card ', html)

    def test_node_combined_filters(self):
        module = json.dumps(str(ROOT / "site" / "fde.js"))
        program = """
const {matches} = require(MODULE);
const assert = require("node:assert/strict");
const r = {search:"python india aws api", provider:"AWS", category:"cloud",
 learning:"free", credential:"paid", type:"certification", access:"global-online", level:"intermediate"};
assert(matches(r, {}));
assert(matches(r, {q:"  INDIA  python ", learning:"free", credential:"paid", provider:"AWS"}));
assert(!matches(r, {credential:"free"}));
assert(!matches(r, {q:"python postgres"}));
assert(!matches(r, {category:"ai"}));
assert(matches(r, {q:"", provider:"", category:""}));
""".replace("MODULE", module)
        subprocess.run(["node", "-e", program], check=True, cwd=ROOT)


@unittest.skipUnless(os.environ.get("FDE_SITE_ROOT"), "Set FDE_SITE_ROOT for an exact generated site")
class FdeBrowserTests(unittest.TestCase):
    def test_actual_edge_filters_mobile_themes_and_no_javascript(self):
        from playwright.sync_api import sync_playwright
        directory = Path(os.environ["FDE_SITE_ROOT"])
        model = json.loads((directory / "fde-resources.json").read_text())
        count = len(model["resources"])
        server = http.server.ThreadingHTTPServer(
            ("127.0.0.1", 0),
            functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(directory)),
        )
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}"
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="msedge", headless=True)
            for width, theme in [(320, "dark"), (390, "light"), (1280, "dark")]:
                with self.subTest(width=width, theme=theme):
                    context = browser.new_context(viewport={"width": width, "height": 900}, color_scheme=theme)
                    errors = []
                    page = context.new_page()
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    page.goto(url + "/fde.html")
                    page.wait_for_selector("#fde-filters", state="visible")
                    self.assertEqual(count, page.locator("[data-fde-card]:visible").count())
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width + 1)
                    before = page.evaluate("JSON.stringify(localStorage)")
                    page.locator('[name="learning"]').select_option("free")
                    page.locator('[name="credential"]').select_option("paid")
                    expected = sum(r["learning_cost"] == "free" and r["credential_cost"] == "paid" for r in model["resources"])
                    self.assertEqual(expected, page.locator("[data-fde-card]:visible").count())
                    page.locator('[name="q"]').fill("unfindable-course-zz")
                    self.assertTrue(page.locator("#fde-empty").is_visible())
                    page.locator('#fde-filters button[type="reset"]').click()
                    page.wait_for_function("() => !document.querySelector('[name=q]').value && [...document.querySelectorAll('[data-fde-card]')].every(c => !c.hidden)")
                    self.assertEqual(count, page.locator("[data-fde-card]:visible").count())
                    self.assertEqual(before, page.evaluate("JSON.stringify(localStorage)"))
                    self.assertFalse(errors, errors)
                    page.locator('[name="category"]').select_option("cloud")
                    page.locator('a[href="#fde-cs50-python"]').first.click()
                    self.assertTrue(page.locator("#fde-cs50-python").is_visible())
                    self.assertEqual(count, page.locator("[data-fde-card]:visible").count())
                    if os.environ.get("FDE_SCREENSHOT_DIR"):
                        page.goto(url + "/fde.html")
                        page.screenshot(path=str(Path(os.environ["FDE_SCREENSHOT_DIR"]) / f"fde-{width}-{theme}.png"))
                    context.close()
            context = browser.new_context(java_script_enabled=False, viewport={"width": 320, "height": 900})
            page = context.new_page()
            page.goto(url + "/fde.html")
            self.assertEqual(count, page.locator("[data-fde-card]:visible").count())
            self.assertFalse(page.locator("#fde-filters").is_visible())
            self.assertEqual(count, page.locator('[data-fde-card] a[rel="noreferrer"]').count() // 2)
            page.locator("[data-fde-card] summary").first.click()
            self.assertTrue(page.locator("[data-fde-card] details").first.evaluate("(el) => el.open"))
            context.close()
            browser.close()
