"""Optional Edge checks on a generated snapshot with explicit local UI overrides."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import shutil
import threading
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


@unittest.skipUnless(EDGE.is_file() and (ROOT / "_site" / "index.html").is_file(),
                     "Optional Edge and generated snapshot required")
class SiteUIBrowserTests(unittest.TestCase):
    def test_continuous_connectors_and_disclosure_collisions(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture = ROOT / "tests" / (".site-ui-" + uuid.uuid4().hex)
        shutil.copytree(ROOT / "_site", fixture)
        self.addCleanup(shutil.rmtree, fixture)
        for name in ("site.css", "studio.css", "site.js", "typography.css", "brand.svg", "favicon.svg"):
            shutil.copyfile(ROOT / "site" / name, fixture / "assets" / name)
        # This is an explicitly overridden preview, not the final frozen build.
        for path in fixture.rglob("*.html"):
            text = path.read_text("utf-8")
            if 'class="site-header"' not in text:
                continue
            text = re.sub(r'(<link rel="stylesheet" href="([^"]*)assets/collection.css">)',
                          r'\1<link rel="stylesheet" href="\2assets/typography.css">', text)
            prefix = re.search(r'<link rel="icon"[^>]*href="([^"]*)assets/favicon.svg"', text).group(1)
            text = text.replace('<span class="brand-mark" aria-hidden="true">cD</span>',
                                f'<img class="brand-mark" src="{prefix}assets/brand.svg" alt="" width="38" height="38">')
            path.write_text(text, encoding="utf-8")
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture)))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}"
        evidence = {"preview": "Generated _site snapshot with local CSS/JS and header/asset overrides; not final integration",
                    "checks": [], "screenshots": []}
        output = ROOT / os.environ["UI_SCREENSHOTS"] if os.environ.get("UI_SCREENSHOTS") else None
        if output:
            output.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            try:
                for width, theme in ((320, "light"), (320, "dark"), (390, "light"),
                                     (390, "dark"), (1280, "light"), (1280, "dark")):
                    context = browser.new_context(viewport={"width": width, "height": 900},
                                                  color_scheme=theme, has_touch=width < 500)
                    errors, external = [], []
                    page = context.new_page()
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
                    page.on("request", lambda request: external.append(request.url)
                            if not request.url.startswith(url) else None)
                    page.goto(url)
                    client = context.new_cdp_session(page)
                    client.send("DOM.enable")
                    client.send("CSS.enable")
                    document = client.send("DOM.getDocument")
                    title_node = client.send("DOM.querySelector", {"nodeId": document["root"]["nodeId"], "selector": "h1"})
                    fonts = client.send("CSS.getPlatformFontsForNode", {"nodeId": title_node["nodeId"]})["fonts"]
                    client.detach()
                    count = page.locator("[data-card]").count()
                    self.assertEqual(count, page.locator("[data-card]:visible").count())
                    for index in (0, 1):
                        help_item = page.locator(".context-help").nth(index)
                        summary = help_item.locator("summary")
                        if width < 500:
                            summary.tap()
                        else:
                            summary.focus()
                            page.keyboard.press("Enter")
                        page.wait_for_function("()=>document.querySelectorAll('.context-help')[%d].open" % index)
                        panel = help_item.locator(":scope > [popover]")
                        panel.wait_for(state="visible")
                        bounds = panel.bounding_box()
                        self.assertGreaterEqual(bounds["x"], 11)
                        self.assertLessEqual(bounds["x"] + bounds["width"], width - 11)
                        self.assertGreaterEqual(bounds["y"], 11)
                        self.assertLessEqual(bounds["y"] + bounds["height"], 889)
                        self.assertTrue(panel.evaluate("""n => {
                          const b=n.getBoundingClientRect();
                          return n.contains(document.elementFromPoint(b.x+b.width/2,b.y+b.height/2));
                        }"""))
                        if output and index == 0:
                            name = f"help-{width}-{theme}.png"
                            page.screenshot(path=str(output / name))
                            evidence["screenshots"].append(name)
                        summary.focus()
                        if index == 1:
                            page.keyboard.press("Tab")
                            self.assertTrue(panel.evaluate("n=>n.contains(document.activeElement)"))
                            page.keyboard.press("Escape")
                            self.assertTrue(summary.evaluate("n=>n===document.activeElement"))
                            summary.click()
                            panel.wait_for(state="visible")
                        page.keyboard.press("Escape")
                        self.assertFalse(help_item.evaluate("n=>n.open"))
                        self.assertTrue(summary.evaluate("n=>n===document.activeElement"))
                    # Reposition an open panel while the viewport and scroll change.
                    page.locator(".context-help summary").first.click()
                    page.wait_for_selector("[popover]:popover-open")
                    page.set_viewport_size({"width": width, "height": 480})
                    page.evaluate("window.scrollBy(0,150)")
                    page.wait_for_timeout(100)
                    bounds = page.locator("[popover]:popover-open").bounding_box()
                    self.assertGreaterEqual(bounds["y"], 11)
                    self.assertLessEqual(bounds["y"] + bounds["height"], 469)
                    page.locator("h1").click()
                    page.wait_for_function("()=>document.querySelectorAll('[popover]:popover-open').length===0")
                    self.assertEqual(page.locator("[popover]:popover-open").count(), 0)
                    page.set_viewport_size({"width": width, "height": 900})
                    page.evaluate("window.scrollTo(0,0)")
                    if output:
                        name = f"home-{width}-{theme}.png"
                        page.screenshot(path=str(output / name))
                        evidence["screenshots"].append(name)
                    page.goto(url + "/read/Azure/AZ900/ROADMAP.html")
                    # Temporary 16-stage stress case; parent owns actual heading ungrouping.
                    page.locator(".flow-sequence").first.evaluate("""n=>{
                      while(n.children.length<16)n.append(n.children[n.children.length-1].cloneNode(true));
                    }""")
                    page.locator(".flow-topics").evaluate_all("nodes=>nodes.forEach(n=>n.open=true)")
                    geometry = page.locator(".roadmap-flow").first.evaluate("""flow=>{
                      const nodes=[flow.querySelector('.flow-start'),...flow.querySelectorAll('.flow-node'),
                        flow.querySelector('.flow-decision')].filter(Boolean);
                      return nodes.slice(1).map((node,i)=>{
                        const prior=nodes[i].getBoundingClientRect(), b=node.getBoundingClientRect();
                        const line=getComputedStyle(node,'::before'), head=getComputedStyle(node,'::after');
                        return {gap:b.top-prior.bottom,centerError:Math.abs((prior.left+prior.width/2)-(b.left+b.width/2)),
                          lineTop:b.top+parseFloat(getComputedStyle(node).borderTopWidth)+parseFloat(line.top),
                          priorBottom:prior.bottom,lineHeight:parseFloat(line.height),
                          dashed:line.borderLeftStyle==='dashed',headTransform:head.transform};
                      });
                    }""")
                    self.assertEqual(len(geometry), 17)
                    for connector in geometry:
                        self.assertLess(connector["centerError"], 1)
                        self.assertAlmostEqual(connector["lineTop"], connector["priorBottom"], delta=1)
                        self.assertGreaterEqual(connector["lineHeight"], connector["gap"])
                        self.assertFalse(connector["dashed"])
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    page.locator(".flow-node").nth(2).scroll_into_view_if_needed()
                    page.wait_for_timeout(150)
                    transforms = []
                    for _ in range(3):
                        transforms.append(page.locator(".flow-node").nth(2).evaluate(
                            "n=>({node:getComputedStyle(n).transform,head:getComputedStyle(n,'::after').transform})"))
                        page.wait_for_timeout(130)
                    self.assertEqual(transforms[0], transforms[1])
                    self.assertEqual(transforms[1], transforms[2])
                    if output:
                        name = f"flow-{width}-{theme}.png"
                        page.screenshot(path=str(output / name))
                        evidence["screenshots"].append(name)
                    page.emulate_media(reduced_motion="reduce")
                    self.assertEqual(page.locator(".flow-node").nth(2).evaluate(
                        "n=>getComputedStyle(n,'::after').animationName"), "none")
                    page.emulate_media(reduced_motion="no-preference")
                    page.locator(".motion-toggle").click()
                    self.assertEqual(page.locator(".flow-node").nth(2).evaluate(
                        "n=>getComputedStyle(n,'::after').animationName"), "none")
                    self.assertFalse(errors, errors)
                    self.assertFalse(external, external)
                    evidence["checks"].append({"width": width, "theme": theme, "visibleCards": count,
                                               "connectedEdges": len(geometry), "errors": errors,
                                               "externalRequests": external, "headingFonts": fonts})
                    context.close()
                context = browser.new_context(java_script_enabled=False, viewport={"width": 320, "height": 900})
                page = context.new_page()
                page.goto(url)
                page.locator(".context-help summary").first.click()
                panel = page.locator(".context-help").first.locator(":scope > p")
                self.assertTrue(panel.is_visible())
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 320)
                self.assertEqual(page.locator("[data-card]").count(), page.locator("[data-card]:visible").count())
                evidence["checks"].append({"width": 320, "javascript": False, "help": "in-flow", "allCards": True})
                context.close()
                context = browser.new_context(viewport={"width": 320, "height": 900})
                context.add_init_script("HTMLElement.prototype.showPopover=undefined")
                page = context.new_page()
                page.goto(url)
                page.locator(".context-help summary").first.click()
                self.assertTrue(page.locator(".context-help").first.locator(":scope > p").is_visible())
                self.assertEqual(page.locator(".help-enhanced").count(), 0)
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 320)
                evidence["checks"].append({"width": 320, "popoverSupport": False, "help": "in-flow"})
                context.close()
                for width in (320, 390):
                    context = browser.new_context(viewport={"width": width, "height": 900}, has_touch=True)
                    page = context.new_page()
                    tour_errors = []
                    page.on("pageerror", lambda error: tour_errors.append(str(error)))
                    page.on("console", lambda message: tour_errors.append(message.text)
                            if message.type == "error" else None)
                    page.goto(url)
                    baseline = page.evaluate("JSON.stringify({...localStorage})")
                    page.locator("[data-tour-open]").first.click()
                    for number in range(12):
                        page.wait_for_function("()=>document.querySelector('#tour-position')?.textContent.startsWith('%02d')" %
                                               (number + 1))
                        panel = page.locator(".tour-panel")
                        bounds = panel.bounding_box()
                        self.assertGreaterEqual(bounds["x"], 11)
                        self.assertGreaterEqual(bounds["y"], 11)
                        self.assertLessEqual(bounds["x"] + bounds["width"], width - 11)
                        self.assertLessEqual(bounds["y"] + bounds["height"], 889)
                        page.locator("[data-tour-next]").click()
                    self.assertFalse(page.locator(".guided-tour").evaluate("n=>n.open"))
                    self.assertEqual(page.evaluate("JSON.stringify({...localStorage})"), baseline)
                    self.assertFalse(tour_errors, tour_errors)
                    evidence["checks"].append({"width": width, "tutorialSteps": 12,
                                               "savedStateUnchanged": True, "errors": tour_errors})
                    context.close()
            finally:
                browser.close()
        if output:
            (output / "checks.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
