"""Optional isolated local-browser checks; no runtime or CI browser dependency."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
from io import BytesIO
import json
from pathlib import Path
import shutil
import threading
import unittest
import uuid

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("badge_cases", ROOT / "tools" / "badge_cases.py")
cases = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cases)
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


@unittest.skipUnless(EDGE.is_file(), "Local Edge unavailable")
class BadgeBrowserTests(unittest.TestCase):
    def test_actual_alpha_alignment_and_genuine_logo_local_bytes(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture = ROOT / "tests" / (".badge-browser-" + uuid.uuid4().hex)
        fixture.mkdir()
        self.addCleanup(shutil.rmtree, fixture)
        registry = json.loads((ROOT / "data" / "badge-artwork.json").read_text("utf-8"))
        release = json.loads((ROOT / "data" / "catalogue-release.json").read_text("utf-8"))
        excluded = {entry["id"] for entry in release["deferred_credentials"]}
        entries = [entry for manifest in release["manifests"]
                   for entry in json.loads((ROOT / manifest).read_text("utf-8"))["credentials"]
                   if entry["id"] not in excluded]
        html = cases.render_collection(entries, registry)
        css = (ROOT / "site" / "collection.css").read_text("utf-8")
        (fixture / "index.html").write_text(
            '<!doctype html><meta charset="utf-8"><style>' + css +
            'html,body{background:transparent}.pin-recess{filter:none}'
            '.pin-silhouette{opacity:1}.case-shell{max-width:1050px}</style>' + html,
            encoding="utf-8")
        for section in ("badges", "providers"):
            for record in registry.get(section, {}).values():
                if not record.get("asset"):
                    continue
                target = fixture / "assets" / "badges" / Path(record["asset"]).name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / record["asset"], target)
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture)))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        with sync_playwright() as playwright:
            context = playwright.chromium.launch_persistent_context(
                str(fixture / "browser-profile"), executable_path=str(EDGE), headless=True,
                viewport={"width": 1200, "height": 1000}, device_scale_factor=1)
            page = context.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(f"http://127.0.0.1:{server.server_port}/index.html")
            page.locator(".case-shell").evaluate_all("(nodes)=>nodes.forEach(n=>n.open=true)")
            page.locator("img").evaluate_all(
                "(nodes)=>{nodes.forEach(n=>n.loading='eager');"
                "return Promise.race([Promise.all(nodes.map(n=>n.decode())),"
                "new Promise((_,reject)=>setTimeout(()=>reject(Error('Image decode timeout')),15000))])}")
            self.assertFalse(errors)
            shape_page = context.new_page()
            shape_page.goto(f"http://127.0.0.1:{server.server_port}/index.html")
            for identifier, record in registry["badges"].items():
                slot = page.locator(f'[data-pin-id="{identifier}"]')
                if not slot.count():
                    continue
                if record["status"] != "verified":
                    self.assertEqual(slot.locator(".pin-recess").count(), 0)
                    continue
                with self.subTest(identifier=identifier):
                    shape_page.set_content(
                        f'<base href="http://127.0.0.1:{server.server_port}/"><style>' + css +
                        'html,body{background:transparent}.pin-recess{filter:none;width:104px}'
                        '.pin-silhouette{opacity:1}</style><div class="pin-slot">' +
                        slot.locator(".pin-recess").evaluate("n=>n.outerHTML") + "</div>")
                    shape_slot = shape_page.locator(".pin-slot")
                    silhouette = shape_slot.locator(".pin-silhouette")
                    art = shape_slot.locator(".pin-art")
                    style = silhouette.evaluate(
                        "n=>({source:n.getAttribute('src'),fit:getComputedStyle(n).objectFit})")
                    self.assertIn(Path(record["asset"]).name, style["source"])
                    self.assertEqual(style["fit"], "contain")
                    silhouette.evaluate("n=>{n.loading='eager';return n.decode()}")
                    # Inspect mask and artwork on the same transparent backing.
                    mask = Image.open(BytesIO(silhouette.screenshot(omit_background=True))).getchannel("A")
                    silhouette.evaluate("n=>n.style.visibility='hidden'")
                    shape_slot.evaluate("n=>n.classList.add('pin-earned')")
                    art.evaluate("n=>{n.loading='eager';return n.decode()}")
                    actual = Image.open(BytesIO(art.screenshot(omit_background=True))).getchannel("A")
                    self.assertEqual(mask.size, actual.size)
                    self.assertEqual(mask.getbbox(), actual.getbbox())
                    difference = ImageChops.difference(mask, actual)
                    self.assertLessEqual(difference.getextrema()[1], 3)
            for name, record in registry["providers"].items():
                logo = page.locator(f'[data-case-provider="{name}"] .case-plaque-logo img')
                self.assertEqual(logo.count(), 1)
                self.assertIn(Path(record["asset"]).name, logo.get_attribute("src"))
                self.assertTrue(logo.evaluate("n=>n.complete&&n.naturalWidth>0"))
                self.assertEqual(logo.locator("..").get_attribute("href"), record["source_url"])
            aws = page.locator('[data-case-provider="AWS"]')
            if "AWS" not in registry["providers"]:
                self.assertEqual(aws.locator(".case-plaque").count(), 0)
            self.assertEqual(page.locator(".pin-monogram,.case-plaque-original").count(), 0)
            context.close()


if __name__ == "__main__":
    unittest.main()
