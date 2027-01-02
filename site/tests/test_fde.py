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
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("fde", ROOT / "site" / "tools" / "fde_resources.py")
fde = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fde)
spec = importlib.util.spec_from_file_location("course_badges", ROOT / "site" / "tools" / "course_badges.py")
badges = importlib.util.module_from_spec(spec)
spec.loader.exec_module(badges)


class QuietSiteHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


class PreviewServer(http.server.ThreadingHTTPServer):
    request_queue_size = 64

    def handle_error(self, request, client_address):
        import sys
        if not isinstance(sys.exception(), (ConnectionAbortedError, ConnectionResetError, BrokenPipeError)):
            super().handle_error(request, client_address)


class FdeTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / fde.DATA_PATH).read_text())
        self.mba = json.loads((ROOT / fde.MBA_PATH).read_text(encoding="utf-8"))
        self.ai = json.loads((ROOT / fde.AI_PATH).read_text(encoding="utf-8"))
        self.artwork = json.loads((ROOT / badges.DATA_PATH).read_text(encoding="utf-8"))

    def all_courses(self):
        tracks = fde.prepare_catalogues({"fde": self.model, "mba": self.mba, "ai": self.ai})
        return [item for _, rows in tracks.values() for item in rows]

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
        designs = badges.prepare(self.artwork, self.all_courses(), "test")
        html = fde.card(resource, designs[resource["id"]])
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("Free learning", html)
        self.assertIn("Paid certificate / exam", html)
        self.assertIn('data-fde-card', html)
        self.assertNotIn('data-card ', html)
        self.assertNotIn('data-award-toggle', html)
        self.assertIn('assets/course-badges/' + resource["id"] + ".svg", html)

    def test_artwork_covers_every_resource_and_respects_mark_scope(self):
        resources = self.all_courses()
        art = badges.prepare(self.artwork, resources, "test")
        outputs = badges.assets(resources, art)
        images = [content for path, content in outputs.items() if path.endswith(".svg")]
        self.assertEqual(len(images), len(resources))
        self.assertEqual(len({badge.path for badge in art.values()}), len(resources))
        self.assertEqual({b.provider.key for b in art.values()},
                         {row[0] for row in self.artwork["providers"].values()})
        marks = {name: (ROOT / path).read_text("utf-8").strip()
                 for (name, _), (path, _) in badges.INLINE_MARKS.items()}
        for item in resources:
            data = outputs[badges.ASSET_DIR + item["id"] + ".svg"]
            svg = ET.fromstring(data)
            self.assertEqual(svg.attrib["viewBox"], "0 0 160 160")
            self.assertNotIn(b"fcc-glyph", data)
            self.assertNotIn(b"<script", data)
            if item["provider"] in marks:
                self.assertIn(marks[item["provider"]], data.decode())
            else:
                self.assertIsNone(svg.find("{http://www.w3.org/2000/svg}g/{http://www.w3.org/2000/svg}svg"))
            labels = ["".join(node.itertext()) for node in svg if node.tag.endswith("}text")]
            self.assertIn(item["title"], svg.find("{http://www.w3.org/2000/svg}title").text)
            self.assertNotIn(b"<image", data)
            for link in svg.iter():
                if "href" in link.attrib:
                    self.assertTrue(link.attrib["href"].startswith("#"), item["id"])
            if item["provider"] == "freeCodeCamp":
                self.assertEqual(labels, [art[item["id"]].label])
                self.assertRegex(labels[0], r"^[A-Z]{2,6}$")
            else:
                self.assertIn("STUDY", labels)
            if item["provider"] == "OpenAI":
                self.assertIn("OpenAI Academy", labels)
                self.assertNotIn("AI Foundations", labels)
                if item["id"] == "fde-openai-academy-builders":
                    self.assertIn("Builder Community", labels)
            else:
                self.assertIn(art[item["id"]].label, [label.upper() for label in labels], item["id"])
            if item["provider"] not in {"AWS", "Hugging Face", "freeCodeCamp", "Anthropic",
                                        "Google", "Google Cloud"}:
                self.assertIn(art[item["id"]].provider.imprint, labels, item["id"])
        self.assertIn("fcc-glyph.svg", badges.provider_identity("freeCodeCamp", art["fde-fcc-python"].provider))
        iitm = art["fde-iitm-programming-diploma"].provider
        self.assertIn("IIT MADRAS", outputs[badges.ASSET_DIR + "fde-iitm-programming-diploma.svg"].decode())
        self.assertIn("brass lamp", badges.provider_identity("IIT Madras", iitm))
        for kind in ("missing", "duplicate", "injection"):
            altered = copy.deepcopy(self.artwork)
            first, second = list(altered["badges"])[:2]
            if kind == "missing":
                del altered["badges"][first]
            elif kind == "duplicate":
                altered["badges"][first][1] = altered["badges"][second][1]
            else:
                altered["badges"][first][1] = 'M0 0" onload="bad()'
            with self.subTest(kind=kind), self.assertRaises(ValueError):
                badges.prepare(altered, resources, "test")
        altered = copy.deepcopy(self.artwork)
        del altered["identities"]["IIT Madras"]
        with self.assertRaisesRegex(ValueError, "artwork reference"):
            badges.prepare(altered, resources, "test")
        with self.assertRaisesRegex(ValueError, "Unreviewed course mark"):
            badges.prepare(self.artwork, resources, "test", read=lambda _: b"<svg/>")

    def test_anthropic_course_cards_use_the_profile_print_not_the_credential_images(self):
        resources = self.all_courses()
        art = badges.prepare(self.artwork, resources, "test")
        courses = {item["id"]: item for item in resources
                   if urlsplit(item["source_url"]).hostname == "academy.claude.com"}
        self.assertEqual(set(courses), {"fde-anthropic-claude-platform-101", "fde-anthropic-build-mcp-server",
                                       "fde-anthropic-tool-use", "fde-anthropic-introduction-evals"})
        mark = (ROOT / "site" / "course-brand" / "anthropic-profiles.svg").read_text("utf-8").strip()
        for key, item in courses.items():
            with self.subTest(course=key):
                drawing = badges.svg(item, art[key]).decode()
                self.assertIn(mark, drawing)
                self.assertIn(art[key].url, fde.card(item, art[key]))
                self.assertNotIn("assets/badges/", drawing)

    def test_mba_requires_free_assessed_or_completion_award(self):
        resources = fde.validate(self.mba, "mba")
        self.assertEqual({item["category"] for item in resources}, set(fde.MBA_CATEGORIES))
        self.assertEqual(len(self.mba["route"]), len(fde.MBA_CATEGORIES))
        for field, value in (("learning_cost", "limited-free"), ("credential_cost", "paid"),
                             ("award", "participation"), ("type", "certification"), ("requirements", "")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                model = copy.deepcopy(self.mba)
                model["resources"][0][field] = value
                fde.validate(model, "mba")

    def test_ai_route_and_course_awards_have_independent_evidence(self):
        rows = fde.validate(self.ai, "ai")
        by_id = {row["id"]: row for row in rows}
        self.assertEqual(set(fde.AI_CATEGORIES), {stage["category"] for stage in self.ai["route"]})
        for stage in self.ai["route"]:
            self.assertTrue(all(by_id[key]["category"] == stage["category"] for key in stage["resources"]))
        award = next(row for row in rows if row["credential_cost"] == "free")
        for change in ({"tools": ""}, {"learning_cost": "limited-free"}, {"type": "platform"},
                       {"requirements": ""}, {"award": "vendor-certificate"}, {"credential_cost": "paid"},
                       {"price_label": "Always free"}):
            model = copy.deepcopy(self.ai)
            next(r for r in model["resources"] if r["id"] == award["id"]).update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                fde.validate(model, "ai")
        self.ai["route"][0]["resources"] = []
        with self.assertRaisesRegex(ValueError, "needs a course"):
            fde.validate(self.ai, "ai")

    def test_another_track_cannot_relist_a_course(self):
        prior = self.model["resources"][0]
        for change in ({"source_url": prior["source_url"].rstrip("/") + "/#overview"},
                       {"title": prior["title"].upper(), "provider": prior["provider"]}):
            model = copy.deepcopy(self.ai)
            model["resources"][0].update(change)
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "Duplicate study resource"):
                fde.prepare_catalogues({"fde": self.model, "ai": model})

    def test_iit_kharagpur_is_searchable_paid_course_not_a_professional_award(self):
        resources = self.all_courses()
        art = badges.prepare(self.artwork, resources, "test")
        identifier = "fde-iit-kharagpur-forward-deployed-ai"
        item = next(resource for resource in resources if resource["id"] == identifier)
        html = fde.card(item, art[identifier])
        self.assertIn('data-learning="paid"', html)
        self.assertIn('data-credential="paid"', html)
        self.assertIn("iit kgp fde", html)
        self.assertIn("Programme fee: INR 175,820 including GST", html)
        self.assertNotIn("data-award-toggle", html)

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
    def check_profile_and_flag_silhouettes(self, page):
        # Check the rendered alpha, including the space between the flag and
        # its plate. A logo drawn inside the old solid tile must fail.
        for provider, count, solid, clear in (
            ("anthropic", 4, [[73, 11], [112, 23], [38, 69], [124, 66], [80, 138]],
             [[41, 20], [92, 12], [28, 84], [128, 85]]),
            ("microsoft", 9, [[60, 10], [111, 39], [49, 54], [98, 71], [80, 131]],
             [[115, 10], [25, 20], [133, 75], [37, 91], [80, 93]]),
        ):
            pins = page.locator(f'[data-fde-card][data-study-metal="{provider}"] img')
            self.assertEqual(pins.count(), count)
            self.assertEqual(pins.evaluate_all("""async (pins, [solid,clear]) => {
                const ctx = new OffscreenCanvas(160,160).getContext('2d', {willReadFrequently:true});
                const errors = [];
                for (const pin of pins) {
                    pin.loading = 'eager';
                    await pin.decode();
                    ctx.clearRect(0,0,160,160);
                    ctx.drawImage(pin,0,0,160,160);
                    const alpha = ([x,y]) => ctx.getImageData(x,y,1,1).data[3];
                    if (solid.some(p => alpha(p) !== 255) || clear.some(p => alpha(p) !== 0))
                        errors.push(pin.src);
                }
                return errors;
            }""", [solid, clear]), [])

    def check_fcc_silhouettes(self, page):
        # Compare the light enamel with the unmodified 712 x 484 mark, not the bounding box
        # of the rim and nameplate. The mark fits at 1:5, starting at (8.8, 8.5).
        scores = page.locator('[data-fde-card][data-study-metal="fcc"] img').evaluate_all("""async pins => {
            const glyph = new Image();
            glyph.src = 'assets/course-badges/fcc-glyph.svg';
            await glyph.decode();
            const w = glyph.naturalWidth, h = glyph.naturalHeight;
            const ctx = new OffscreenCanvas(w, h).getContext('2d', {willReadFrequently:true});
            ctx.drawImage(glyph, 0, 0);
            const reference = ctx.getImageData(0, 0, w, h).data, scores = [];
            for (const pin of pins) {
                pin.loading = 'eager';
                await pin.decode();
                ctx.clearRect(0, 0, w, h);
                ctx.drawImage(pin, -44, -42.5, 800, 800);
                const face = ctx.getImageData(0, 0, w, h).data;
                let intersection = 0, union = 0;
                for (let i = 0; i < face.length; i += 4) {
                    const white = face[i+3] >= 128 && Math.min(face[i], face[i+1], face[i+2]) >= 150;
                    const expected = reference[i+3] >= 128;
                    if (expected && white) intersection++;
                    if (expected || white) union++;
                }
                scores.push(intersection / union);
            }
            return scores;
        }""")
        self.assertEqual(len(scores), 6)
        self.assertGreater(min(scores), .85, scores)

    def test_actual_edge_filters_mobile_themes_and_no_javascript(self):
        from playwright.sync_api import sync_playwright
        directory = Path(os.environ["FDE_SITE_ROOT"])
        model = json.loads((directory / "fde-resources.json").read_text())
        count = len(model["resources"])
        server = PreviewServer(
            ("127.0.0.1", 0),
            functools.partial(QuietSiteHandler, directory=str(directory)),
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

    def test_browse_and_inspect_study_badges_without_touching_achievements(self):
        from playwright.sync_api import sync_playwright
        directory = Path(os.environ["FDE_SITE_ROOT"])
        report = json.loads((directory / ".site-build.json").read_text(encoding="utf-8"))
        ai = json.loads((directory / "ai-development-resources.json").read_text(encoding="utf-8"))
        handler = functools.partial(QuietSiteHandler, directory=str(directory))
        server = PreviewServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        base = f"http://127.0.0.1:{server.server_port}/"
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="msedge", headless=True)
            for width, theme in [(320, "dark"), (1280, "light")]:
                with self.subTest(width=width, theme=theme):
                    context = browser.new_context(viewport={"width": width, "height": 900}, color_scheme=theme,
                                                  reduced_motion="reduce")
                    page = context.new_page()
                    errors = []
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
                    page.goto(base)
                    nav = page.get_by_role("navigation", name="Main navigation")
                    self.assertEqual(nav.get_by_role("link").all_text_contents()[:4],
                                     ["Home", "Certifications", "Free Certifications", "Courses"])
                    self.assertEqual(report["home_badges"], page.locator(
                        "[data-card]:visible, [data-course-library-card]:visible").count())
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    page.locator('[name="kind"]').select_option("course_resource")
                    self.assertEqual(0, page.locator("[data-card]:visible").count())
                    self.assertEqual(report["course_resources"], page.locator("[data-course-library-card]:visible").count())
                    self.assertEqual(0, page.locator("[data-course-library-card] [data-award-toggle]").count())
                    nav.get_by_role("link", name="Certifications", exact=True).click()
                    self.assertEqual(report["professional_certifications"], page.locator("[data-card]").count())
                    self.assertEqual(0, page.locator('[data-card]:not([data-kind="professional_certification"])').count())
                    nav.get_by_role("link", name="Free Certifications", exact=True).click()
                    self.assertEqual(report["free_certifications"], page.locator("[data-card]").count())
                    self.assertEqual(0, page.locator('[data-card]:not([data-cost="always_free"][data-kind="professional_certification"])').count())
                    raw = '{"schema_version":2,"earned":["microsoft-azure-fundamentals"]}'
                    page.evaluate("raw => localStorage.setItem('certzdesk.collection.v2', raw)", raw)
                    nav.get_by_role("link", name="Courses", exact=True).click()
                    self.assertEqual(0, page.locator("[data-award-toggle]").count())
                    self.assertEqual(0, page.locator(".studio-hero img").count())
                    self.assertEqual(report["course_resources"], page.locator("[data-fde-card]:visible").count())
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    if width == 1280:
                        self.assertEqual(page.locator("[data-fde-card]").evaluate_all("""cards => {
                          const rows = new Map(), errors = [];
                          for (const card of cards) {
                            const box = card.getBoundingClientRect();
                            const positions = ['.course-sticker','.fde-costs','> p','summary'].map(selector =>
                              Math.round(card.querySelector(':scope ' + selector).getBoundingClientRect().top));
                            positions.push(Math.round(box.bottom));
                            const top = Math.round(box.top);
                            if (rows.has(top) && !positions.every((pos,i) => Math.abs(pos-rows.get(top)[i]) <= 1))
                              errors.push(card.id);
                            rows.set(top, positions);
                          }
                          return errors;
                        }"""), [])
                        first = page.locator("[data-fde-card]").first
                        next_row = page.locator("[data-fde-card]").nth(3)
                        before = next_row.bounding_box()["height"]
                        first.locator("summary").click()
                        self.assertTrue(first.locator("dl").is_visible())
                        self.assertAlmostEqual(before, next_row.bounding_box()["height"], delta=1)
                        first.locator("summary").click()
                    page.get_by_role("link", name="Browse business courses").click()
                    page.wait_for_url(base + "courses.html?track=mba#fde-catalogue")
                    page.locator("#fde-filters").wait_for(state="visible")
                    self.assertEqual("mba", page.locator('[name="track"]').input_value())
                    self.assertEqual(report["mba_resources"], page.locator("[data-track=mba]:visible").count())
                    self.assertEqual(0, page.locator("[data-track=fde]:visible").count())
                    page.locator('[name="category"]').select_option("finance")
                    page.locator('[name="track"]').select_option("ai")
                    self.assertEqual("", page.locator('[name="category"]').input_value())
                    self.assertTrue(page.locator('[name="category"] option[value="finance"]').evaluate("o => o.hidden"))
                    page.locator('a[href="#ai-route"]').click()
                    page.locator('#ai-route a[href="?track=ai#fde-catalogue"]').click()
                    page.wait_for_url(base + "courses.html?track=ai#fde-catalogue")
                    page.locator("#fde-filters").wait_for(state="visible")
                    self.assertEqual("ai", page.locator('[name="track"]').input_value())
                    self.assertEqual(len(ai["resources"]), page.locator("[data-fde-card]:visible").count())
                    page.locator('[name="credential"]').select_option("free")
                    expected = {r["id"] for r in ai["resources"] if r["credential_cost"] == "free"}
                    self.assertEqual(expected, set(page.locator("[data-fde-card]:visible").evaluate_all(
                        "cards => cards.map(c => c.id)")))
                    self.assertIn("live cohort only", page.locator("#ai-datatalks-dev-tools .fde-costs").inner_text())
                    page.locator('#ai-route a[href="#ai-qdrant-beginner"]').click()
                    course = page.locator("#ai-qdrant-beginner")
                    self.assertTrue(course.is_visible())
                    self.assertEqual("ai", page.locator('[name="track"]').input_value())
                    course.locator(".course-sticker").click()
                    page.wait_for_url(base + "course-cases.html#course-case-qdrant")
                    self.assertEqual("Qdrant Academy", page.locator("[data-cabinet-provider]").input_value())
                    for name, identifier in (("Forage", "fde-forage-simulations"),
                                             ("Anthropic", "fde-anthropic-build-mcp-server"),
                                             ("Microsoft", "fde-microsoft-generative-ai-for-beginners")):
                        page.locator("[data-cabinet-provider]").select_option(name)
                        page.locator(f'[data-cabinet-pin="{identifier}"]').click()
                        page.locator("[data-cabinet-back]").click()
                        self.assertTrue(page.locator("[data-cabinet-spin]").evaluate("""async spin => {
                            const image = spin.querySelector('.badge-face-art');
                            await image.decode();
                            const ctx = new OffscreenCanvas(160, 160).getContext('2d');
                            ctx.drawImage(image, 0, 0, 160, 160);
                            const fitting = spin.querySelector('.badge-fastener');
                            const scale = 160 / Math.min(fitting.clientWidth, fitting.clientHeight);
                            const stamp = spin.querySelector('.badge-back-code');
                            const stampTop = parseFloat(getComputedStyle(stamp).top) - stamp.offsetHeight/2;
                            return ['::before','::after'].every(side => {
                                const style = getComputedStyle(fitting, side);
                                // The reverse mirrors the source. The foot can straddle a hole.
                                const x = 80 - (parseFloat(style.left) - fitting.clientWidth/2) * scale;
                                const y = 80 + (parseFloat(style.top) - fitting.clientHeight/2) * scale;
                                const w = parseFloat(style.width) * scale / 2;
                                const h = parseFloat(style.height) * scale / 2;
                                const left = Math.floor(x-w), top = Math.floor(y-h);
                                const foot = ctx.getImageData(left, top, Math.ceil(x+w)-left, Math.ceil(y+h)-top);
                                return y+h < 80+(stampTop-fitting.clientHeight/2)*scale &&
                                    foot.data.every((v,i) => i%4 !== 3 || v === 255);
                            });
                        }"""), f"{name}: both clasp feet must fit on solid metal above the stamp")
                        page.locator("[data-cabinet-return]").click()
                    self.assertEqual(raw, page.evaluate("localStorage.getItem('certzdesk.collection.v2')"))
                    page.goto(base + "courses.html?track=mba#ai-qdrant-beginner")
                    self.assertTrue(course.is_visible())
                    self.assertEqual("ai", page.locator('[name="track"]').input_value())
                    page.locator('[name="track"]').select_option("fde")
                    page.locator('#fde-filters [name="q"]').fill("iit kgp fde")
                    self.assertEqual(1, page.locator("[data-fde-card]:visible").count())
                    self.assertTrue(page.locator("#fde-iit-kharagpur-forward-deployed-ai").is_visible())
                    page.locator('#fde-filters [name="q"]').fill("")
                    fcc = page.locator("#fde-fcc-web-design")
                    fcc.scroll_into_view_if_needed()
                    page.wait_for_function("img => img.complete && img.naturalWidth > 0",
                                           arg=fcc.locator("img").element_handle(), timeout=12000)
                    fcc.locator(".course-sticker").click()
                    page.wait_for_url(base + "course-cases.html#course-case-fcc")
                    self.assertEqual(0, page.locator("[data-award-toggle], [data-pin-id], [data-cabinet-earned]").count())
                    self.assertEqual(report["course_provider_cases"], page.locator("[data-case-provider]").count())
                    self.assertEqual(report["course_resources"], page.locator("[data-course-pin]").count())
                    self.assertEqual("freeCodeCamp", page.locator("[data-cabinet-provider]").input_value())
                    self.assertEqual(0, page.locator(".pin-part").count())
                    self.assertTrue(page.locator("[data-cabinet-single-view]").is_checked())
                    self.assertEqual(6, page.locator(".cabinet-pin").count())
                    self.assertEqual(6, page.locator("#course-case-fcc .pin-art:visible").count())
                    self.assertFalse(page.locator("[data-cabinet-next]").is_visible())
                    page.locator("#course-case-fcc [data-study-showroom]").click()
                    page.locator('[data-cabinet-pin="fde-fcc-web-design"]').click()
                    page.locator("[data-cabinet-back]").click()
                    self.assertEqual("fcc", page.locator("[data-cabinet-spin]").get_attribute("data-study-metal"))
                    self.assertEqual(1, page.locator("[data-cabinet-spin] > .badge-fastener").count())
                    self.assertEqual("WEB", page.locator("[data-cabinet-spin] .badge-back-code").inner_text())
                    self.assertTrue(page.locator("[data-cabinet-spin]").evaluate("""async spin => {
                        const image = spin.querySelector('.badge-face-art');
                        await image.decode();
                        const ctx = new OffscreenCanvas(160, 160).getContext('2d');
                        ctx.drawImage(image, 0, 0, 160, 160);
                        const scale = 160 / Math.min(spin.clientWidth, spin.clientHeight);
                        const y = n => 80 + (parseFloat(getComputedStyle(n).top) - spin.clientHeight/2) * scale;
                        const mount = y(spin.querySelector('.pin-hinge'));
                        const stamp = y(spin.querySelector('.badge-back-code'));
                        const solid = (x, y) => ctx.getImageData(x, y, 1, 1).data[3] === 255;
                        return stamp > mount && [48, 80, 108].every(x => solid(x, mount) && solid(x, stamp));
                    }"""), "The pin and its engraving need solid metal, not open flame cutouts")
                    self.assertIn("not an award", page.locator(".cabinet-inspector-state").inner_text())
                    page.locator("[data-cabinet-side]").click()
                    side = page.locator("[data-cabinet-spin]")
                    self.assertTrue(side.evaluate("""n=>{
                        const back=n.querySelector('.badge-back').getBoundingClientRect();
                        const shaft=[...n.querySelectorAll('.pin-needle i')];
                        return shaft.length>0 && shaft.every(s=>s.getBoundingClientRect().bottom<back.top);
                    }"""))
                    self.assertEqual(raw, page.evaluate("localStorage.getItem('certzdesk.collection.v2')"))
                    page.locator("[data-cabinet-return]").click()
                    self.assertEqual(0, page.locator(".pin-part").count())
                    page.locator("[data-cabinet-inspector]").get_by_role("link", name="Course details").click()
                    page.wait_for_url(base + "courses.html#fde-fcc-web-design")
                    self.assertTrue(fcc.is_visible())
                    self.assertFalse(errors, errors)
                    context.close()
            page = browser.new_page(viewport={"width": 1280, "height": 900})
            page.goto(base + "courses.html")
            self.check_fcc_silhouettes(page)
            self.check_profile_and_flag_silhouettes(page)
            linked = page.locator("#fde-fcc-web-design .course-sticker")
            linked.scroll_into_view_if_needed()
            self.assertEqual(0, page.locator(".library-badge-spin").count())
            linked.hover()
            linked.locator(".badge-fastener").wait_for(state="attached")
            self.assertEqual(1, page.locator(".library-badge-spin").count())
            self.assertEqual(0, page.locator(".pin-part").count())
            page.wait_for_function("""el => {
                const turn = new DOMMatrix(getComputedStyle(el).transform);
                return turn.m11 < -.99 && turn.m33 < -.9 && turn.m23 > .25;
            }""",
                                   arg=linked.locator(".library-badge-spin").element_handle())
            page.emulate_media(reduced_motion="reduce")
            page.wait_for_function("() => document.documentElement.classList.contains('motion-paused')")
            linked.locator(".library-badge-spin").wait_for(state="detached")
            self.assertTrue(linked.locator(":scope > img").is_visible())
            page.mouse.move(0, 0)
            page.emulate_media(reduced_motion="no-preference")
            page.wait_for_function("() => document.documentElement.classList.contains('motion-on')")
            page.keyboard.press("Tab")
            linked.focus()
            linked.locator(".badge-fastener").wait_for(state="attached")
            page.locator("#fde-filters [name=q]").fill("not-a-real-name-404")
            page.wait_for_function("() => !document.querySelector('.library-badge-spin')")
            providers = page.locator("[data-fde-card]").evaluate_all(
                "cards=>Object.fromEntries(cards.map(c=>[c.id, c.dataset.studyMetal]))")
            self.assertEqual(len(providers), report["course_resources"])
            for identifier, provider in sorted(providers.items()):
                padding = 5 if provider in {"aws", "google", "google-cloud"} else 3
                page.goto(base + "assets/course-badges/" + identifier + ".svg")
                self.assertTrue(page.evaluate("""([provider,pad]) => {
                    const campfire = provider === 'fcc';
                    const text = document.querySelectorAll('svg text');
                    const rim = document.querySelector(campfire ? '#enamel-face path' : '#face path');
                    if (!rim || !text.length || (campfire && text.length !== 1)) return false;
                    if (provider === 'microsoft') {
                        const flag = document.querySelector('#flag')?.getBBox();
                        if (!flag || flag.y + flag.height >= rim.getBBox().y || text.length !== 3 ||
                            [...text].some(label => label.getCTM().b !== 0)) return false;
                    }
                    const inverse = rim.getCTM().inverse();
                    const contained = ({x,y,width,height}, matrix) =>
                        width > 0 && height > 0 &&
                        [[x-pad,y-pad], [x+width+pad,y-pad], [x-pad,y+height+pad], [x+width+pad,y+height+pad]]
                        .every(([a,b]) => rim.isPointInFill(new DOMPoint(a,b).matrixTransform(matrix)));
                    return [...text].every(label => {
                        const transform = inverse.multiply(label.getCTM());
                        if (!label.querySelector('textPath')) return contained(label.getBBox(), transform);
                        // Test each curved letter in its own frame, not the unpainted
                        // corners of an axis-aligned box enclosing a rotated glyph.
                        const ctx = new OffscreenCanvas(1,1).getContext('2d');
                        const style = getComputedStyle(label);
                        ctx.font = `${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
                        return label.getNumberOfChars() === label.textContent.length &&
                            [...label.textContent].every((letter,i) => {
                                if (letter === ' ') return true;
                                const {x,y} = label.getStartPositionOfChar(i);
                                const m = ctx.measureText(letter);
                                return contained({x:-m.actualBoundingBoxLeft, y:-m.actualBoundingBoxAscent,
                                    width:m.actualBoundingBoxLeft+m.actualBoundingBoxRight,
                                    height:m.actualBoundingBoxAscent+m.actualBoundingBoxDescent},
                                    transform.translate(x,y).rotate(label.getRotationOfChar(i)));
                            });
                    });
                }""", [provider, padding]), identifier)
            page.close()
            context = browser.new_context(java_script_enabled=False, viewport={"width": 320, "height": 900})
            page = context.new_page()
            page.goto(base + "courses.html#ai-route")
            self.assertEqual(len(ai["resources"]), page.locator("[data-track=ai]:visible").count())
            page.locator('#ai-route a[href="#ai-github-test-debug"]').click()
            page.locator("#ai-github-test-debug summary").click()
            self.assertTrue(page.locator("#ai-github-test-debug dl").is_visible())
            self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 320)
            page.goto(base + "course-cases.html#course-case-fcc")
            panel = page.locator('#course-case-fcc')
            self.assertTrue(panel.is_visible())
            self.assertEqual(6, panel.locator("[data-course-pin]:visible").count())
            self.assertEqual(6, panel.locator(".pin-art:visible").count())
            self.assertFalse(page.locator("[data-cabinet-showroom]").is_visible())
            self.assertFalse(page.locator("[data-study-showroom]").first.is_visible())
            self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 320)
            context.close()
            browser.close()
