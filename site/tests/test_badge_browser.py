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

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("badge_cases", ROOT / "site" / "tools" / "badge_cases.py")
cases = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cases)
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def qualify_full_app(testcase, output):
    """Exercise the actual built app/CSP, not an inline-styled gallery."""
    if not EDGE.is_file():
        return
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(output)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    profile = output.parent / "full-app-profile"
    try:
        with sync_playwright() as playwright:
            context = playwright.chromium.launch_persistent_context(
                str(profile), executable_path=str(EDGE), headless=True,
                viewport={"width": 1280, "height": 1000}, device_scale_factor=1)
            try:
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.on("console", lambda message: errors.append(message.text)
                        if message.type == "error" else None)
                base = f"http://127.0.0.1:{server.server_port}"
                page.goto(base + "/index.html")
                page.wait_for_function("window.CertzCollection&&window.CertzCollectionCatalogue")
                cards = page.locator("[data-card]")
                registry = json.loads((output.parent / "data" / "badge-artwork.json").read_text("utf-8"))
                release = json.loads((output.parent / "data" / "catalogue-release.json").read_text("utf-8"))
                excluded = {entry["id"] for entry in release["deferred_credentials"]}
                live = {identifier: record for identifier, record in registry["badges"].items()
                        if identifier not in excluded}
                expected_fallbacks = sum(r["kind"] == "study-fallback" for r in live.values())
                expected_shared = sum(bool(r.get("shared_reference")) for r in live.values())
                azure_entries = {
                    entry["id"]: entry for manifest in release["manifests"]
                    for entry in json.loads((output.parents[1] / manifest).read_text("utf-8"))["credentials"]
                    if entry["roadmap"].startswith("certz/Azure/") and entry["id"] not in excluded}
                expected_azure = len(azure_entries)
                testcase.assertEqual(len(registry["badges"]), 199)
                testcase.assertEqual(len(excluded), 6)
                testcase.assertEqual(len(live), 193)
                testcase.assertEqual(set(page.evaluate("window.CertzCollectionCatalogue")), set(live))
                testcase.assertEqual(cards.count(), len(live))
                testcase.assertEqual(cards.evaluate_all("ns=>ns.filter(n=>!n.hidden).length"), len(live))
                testcase.assertEqual(cards.locator(".artwork-fallback-label").count(), expected_fallbacks)
                testcase.assertEqual(cards.locator(".artwork-reference-label").count(), expected_shared)
                page.locator(".credential-sticker").evaluate_all(
                    "ns=>{ns.forEach(n=>n.loading='eager');return Promise.all(ns.map(n=>n.decode()))}")
                testcase.assertEqual(page.locator(".credential-art-unavailable").count(), 0)
                page.goto(base + "/collection.html")
                page.wait_for_function("window.CertzCollection&&window.CertzCollectionCatalogue")
                testcase.assertEqual(page.locator(".pin-slot").count(), len(live))
                testcase.assertEqual(page.locator(".case-shell").count(), 26)
                testcase.assertEqual(page.locator(".case-plaque-logo img").count(), 19)
                azure_logo = page.locator('[data-case-provider="Azure"] .case-plaque-logo img')
                testcase.assertEqual(azure_logo.count(), 1)
                testcase.assertTrue(azure_logo.get_attribute("src").endswith("/provider-azure-architecture.svg"))
                testcase.assertTrue(azure_logo.evaluate("""i=>{
                    const p=i.parentElement,a=p.getBoundingClientRect(),b=i.getBoundingClientRect();
                    const c=getComputedStyle(p),s=getComputedStyle(i);
                    return c.transform==='none'&&c.clipPath==='none'&&s.objectFit==='contain'
                        &&b.top>=a.top+parseFloat(c.paddingTop)-1
                        &&b.bottom<=a.bottom-parseFloat(c.paddingBottom)+1;
                }"""))
                testcase.assertEqual(page.locator(".artwork-fallback-label").count(), 0)
                testcase.assertEqual(page.locator(".pin-provenance").filter(
                    has_text="not issuer artwork or an issued award").count(), expected_fallbacks)
                testcase.assertEqual(page.locator(".artwork-reference-label").count(), 0)
                testcase.assertEqual(page.locator(".pin-provenance").filter(
                    has_text="Official Microsoft Learn shared").count(), expected_shared)
                page.locator(".case-shell").evaluate_all("ns=>ns.forEach(n=>n.open=true)")
                page.locator("img").evaluate_all(
                    "ns=>{ns.forEach(n=>n.loading='eager');return Promise.all(ns.map(n=>n.decode()))}")
                azure_pins = page.locator('[data-pin-directory^="Azure/"]')
                identities = azure_pins.evaluate_all("""ns=>ns.map(n=>({
                    id:n.dataset.pinId,caption:n.querySelector('.pin-code').textContent,
                    named:n.querySelector('.pin-code').classList.contains('pin-code-name'),
                    disclosure:n.querySelector('.artwork-reference-label')?.textContent||null
                }))""")
                testcase.assertEqual({r["id"] for r in identities}, set(azure_entries))
                testcase.assertEqual(len(identities), 50)
                names = []
                for row in identities:
                    entry = azure_entries[row["id"]]
                    if entry["credential_kind"] == "applied_skills":
                        testcase.assertEqual(row["caption"], entry["name"].removeprefix("Microsoft Applied Skills:").lstrip())
                        testcase.assertTrue(row["named"])
                        testcase.assertIsNone(row["disclosure"])
                        names.append(row["caption"])
                    else:
                        label = str(entry.get("exam") or cases.directory(entry).split("/")[-1])
                        if len(label) > 24:
                            label = cases.directory(entry).split("/")[-1]
                        testcase.assertEqual(row["caption"], label)
                        testcase.assertFalse(row["named"])
                testcase.assertEqual(len(set(names)), 19)
                for width in (320, 390, 1280):
                    page.set_viewport_size({"width": width, "height": 1000})
                    testcase.assertTrue(page.evaluate(
                        "document.documentElement.scrollWidth<=window.innerWidth+1"), width)
                    rows = azure_pins.evaluate_all("""ns=>ns.map(n=>{
                        const earned=n.classList.contains('pin-earned');
                        n.classList.add('pin-earned');
                        const a=n.querySelector('.pin-art').getBoundingClientRect();
                        const s=n.querySelector('.pin-silhouette').getBoundingClientRect();
                        const c=n.querySelector('.pin-code'),r=c.getBoundingClientRect(),p=n.getBoundingClientRect();
                        const result={id:n.dataset.pinId,aligned:a.x===s.x&&a.y===s.y
                            &&a.width===s.width&&a.height===s.height,
                            fits:r.left>=p.left-1&&r.right<=p.right+1
                                &&c.scrollWidth<=c.clientWidth+1&&c.scrollHeight<=c.clientHeight+1};
                        if(!earned)n.classList.remove('pin-earned');
                        return result;
                    })""")
                    testcase.assertEqual(len(rows), 50)
                    for row in rows:
                        testcase.assertTrue(row["aligned"] and row["fits"], (width, row))
                geometry = page.locator(".pin-slot").evaluate_all("""ns=>ns.map(n=>{
                    const a=n.querySelector('.pin-art'),s=n.querySelector('.pin-silhouette');
                    const fit=x=>{const c=getComputedStyle(x),r=x.getBoundingClientRect();
                        return [r.width,r.height,r.x,r.y,c.objectFit,c.objectPosition]};
                    n.classList.add('pin-earned');
                    return {id:n.dataset.pinId,same:a.getAttribute('src')===s.getAttribute('src'),
                        a:fit(a),s:fit(s),loaded:a.complete&&a.naturalWidth>0};
                })""")
                for row in geometry:
                    testcase.assertTrue(row["same"] and row["loaded"], row)
                    testcase.assertEqual(row["a"], row["s"], row)
                page.locator(".pin-slot").evaluate_all("ns=>ns.forEach(n=>n.classList.remove('pin-earned'))")
                before = page.evaluate("JSON.stringify(localStorage)")
                page.evaluate("window.CertzCollection.setDemo('azure')")
                testcase.assertEqual(page.locator('[data-pin-directory^="Azure/"].pin-earned').count(), expected_azure)
                testcase.assertTrue(page.locator('[data-award-toggle]:enabled').count() == 0)
                testcase.assertIn("Tutorial demo", page.locator("[data-collection-total]").inner_text())
                testcase.assertEqual(page.evaluate("JSON.stringify(localStorage)"), before)
                review = ROOT / "site" / "badges" / ".review"
                review.mkdir(exist_ok=True)
                page.locator('[data-case-provider="Azure"]').screenshot(
                    path=str(review / "final-official-tier-azure-case.png"))
                page.evaluate("window.CertzCollection.setDemo(null)")
                testcase.assertEqual(set(page.locator(".pin-earned").evaluate_all(
                    "ns=>ns.map(n=>n.dataset.pinId)")),
                    {"microsoft-azure-fundamentals", "microsoft-azure-ai-fundamentals"})
                testcase.assertEqual(page.evaluate("JSON.stringify(localStorage)"), before)
                aws = page.locator('[data-case-provider="AWS"]')
                aws.locator(".pin-slot").evaluate_all("ns=>ns.forEach(n=>n.classList.add('pin-earned'))")
                aws.screenshot(path=str(review / "final-supplied-and-study-aws-case.png"))
                aws.locator(".pin-slot").evaluate_all("ns=>ns.forEach(n=>n.classList.remove('pin-earned'))")
                testcase.assertFalse(errors)
                print(f"Actual built Edge app:{len(live)} visible cards/{len(live)} aligned pins/{expected_fallbacks} labelled fallbacks/"
                      f"{expected_shared} official shared references/19 logos; CSP/decode/demo-storage checks passed")
            finally:
                context.close()
    finally:
        server.shutdown()
        server.server_close()
        if profile.exists():
            shutil.rmtree(profile)


@unittest.skipUnless(EDGE.is_file(), "Local Edge unavailable")
class BadgeBrowserTests(unittest.TestCase):
    def test_actual_alpha_alignment_and_genuine_logo_local_bytes(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture = ROOT / "site" / "tests" / (".badge-browser-" + uuid.uuid4().hex)
        fixture.mkdir()
        self.addCleanup(shutil.rmtree, fixture)
        registry = json.loads((ROOT / "site" / "data" / "badge-artwork.json").read_text("utf-8"))
        release = json.loads((ROOT / "site" / "data" / "catalogue-release.json").read_text("utf-8"))
        excluded = {entry["id"] for entry in release["deferred_credentials"]}
        entries = [entry for manifest in release["manifests"]
                   for entry in json.loads((ROOT / manifest).read_text("utf-8"))["credentials"]
                   if entry["id"] not in excluded]
        self.assertEqual(len(registry["badges"]), 199)
        self.assertEqual(len(excluded), 6)
        self.assertEqual(len(entries), 193)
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
            self.assertEqual(page.locator(".pin-art").count(), 193)
            self.assertEqual(page.locator(".pin-silhouette").count(), 193)
            live_records = [registry["badges"][entry["id"]] for entry in entries]
            self.assertEqual(page.locator(".artwork-fallback-label").count(), 0)
            self.assertEqual(page.locator(".pin-provenance").filter(
                has_text="not issuer artwork or an issued award").count(),
                sum(record["kind"] == "study-fallback" for record in live_records))
            self.assertEqual(page.locator(".artwork-reference-label").count(), 0)
            self.assertEqual(page.locator(".pin-provenance").filter(
                has_text="Official Microsoft Learn shared").count(),
                sum(bool(record.get("shared_reference")) for record in live_records))
            shape_page = context.new_page()
            shape_page.goto(f"http://127.0.0.1:{server.server_port}/index.html")
            checked = set()
            for identifier, record in registry["badges"].items():
                slot = page.locator(f'[data-pin-id="{identifier}"]')
                if not slot.count():
                    continue
                if not record.get("asset"):
                    self.assertEqual(slot.locator(".pin-recess").count(), 0)
                    continue
                with self.subTest(identifier=identifier):
                    checked.add(identifier)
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
            self.assertEqual(checked, {entry["id"] for entry in entries})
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
