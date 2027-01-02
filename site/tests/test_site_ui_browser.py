"""Optional Edge checks on a generated snapshot with explicit local UI overrides."""

from functools import partial
from collections import Counter
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import importlib.util
from io import BytesIO
import json
import os
from pathlib import Path
import re
import shutil
import threading
import unittest
from unittest.mock import patch
import uuid
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[2]
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


class PreviewServer(ThreadingHTTPServer):
    request_queue_size = 64


def capture_provider_headers(page, output, width, theme):
    """Keep actual browser pixels; compose a labelled sheet without recolouring."""
    from PIL import Image, ImageDraw
    captures = []
    for logo in page.locator(".case-plaque-logo").all():
        header = logo.locator("..")
        provider = logo.evaluate("n=>n.closest('[data-case-provider]').dataset.caseProvider")
        name = f"header-{width}-{theme}-{re.sub('[^a-z0-9]+', '-', provider.lower()).strip('-')}.png"
        image = Image.open(BytesIO(header.screenshot(animations="disabled"))).convert("RGB")
        image.save(output / name)
        captures.append((provider, name, image))
    tile_width = max(image.width for _, _, image in captures) + 16
    tile_height = max(image.height for _, _, image in captures) + 38
    sheet = Image.new("RGB", (tile_width * 3, tile_height * ((len(captures) + 2) // 3) + 36),
                      "#142235" if theme == "dark" else "#eaf2ff")
    draw = ImageDraw.Draw(sheet)
    ink = "#f3f8ff" if theme == "dark" else "#14294d"
    draw.text((8, 10), f"Actual built collection headers | {width}px | {theme} | {len(captures)} marks", fill=ink)
    for index, (provider, _, image) in enumerate(captures):
        x, y = (index % 3) * tile_width + 8, (index // 3) * tile_height + 36
        draw.text((x, y + 4), provider, fill=ink)
        sheet.paste(image, (x, y + 24))
    sheet_name = f"provider-headers-{width}-{theme}.png"
    sheet.save(output / sheet_name)
    nvidia = page.locator('[data-case-provider="NVIDIA"] .case-plaque-logo')
    plaque = Image.open(BytesIO(nvidia.screenshot(animations="disabled"))).convert("RGB")
    plaque_name = f"nvidia-plaque-{width}-{theme}.png"
    plaque.save(output / plaque_name)
    access = plaque.load()
    pixels = [access[x, y] for y in range(plaque.height) for x in range(plaque.width)]
    surface = Counter(pixels).most_common(1)[0][0]
    linear = [value / 255 / 12.92 if value / 255 <= .04045 else
              ((value / 255 + .055) / 1.055) ** 2.4 for value in surface]
    contrast = (sum(value * weight for value, weight in zip(linear, (.2126, .7152, .0722))) + .05) / .05
    return {
        "width": width, "theme": page.locator("html").get_attribute("data-theme"),
        "contact_sheet": sheet_name, "headers": [name for _, name, _ in captures],
        "nvidia_plaque": plaque_name,
        "nvidia_black_pixels": sum(max(pixel) < 20 for pixel in pixels),
        "nvidia_white_pixels": sum(min(pixel) > 245 for pixel in pixels),
        "nvidia_dominant_surface_rgb": surface,
        "nvidia_surface_contrast_to_black": round(contrast, 2),
        "surfaces": page.locator(".case-plaque-logo").evaluate_all("""logos=>Object.fromEntries(logos.map(n=>[
          n.closest('[data-case-provider]').dataset.caseProvider,{
            background:getComputedStyle(n).backgroundColor,
            source:n.querySelector('img').getAttribute('src'),
            filter:getComputedStyle(n.querySelector('img')).filter
          }]))"""),
    }


def provider_content_bounds(page):
    """Measure painted alpha bounds, including whitespace inside each source."""
    return page.locator(".case-plaque-logo img").evaluate_all("""images=>images.map(img=>{
      const ratio=img.naturalWidth/img.naturalHeight, canvas=document.createElement('canvas');
      canvas.width=1024;canvas.height=Math.round(1024/ratio);
      const ctx=canvas.getContext('2d',{willReadFrequently:true});
      ctx.drawImage(img,0,0,canvas.width,canvas.height);
      const data=ctx.getImageData(0,0,canvas.width,canvas.height).data;
      let left=canvas.width,top=canvas.height,right=-1,bottom=-1;
      for(let y=0;y<canvas.height;y++)for(let x=0;x<canvas.width;x++){
        if(data[(y*canvas.width+x)*4+3]>16){
          left=Math.min(left,x);right=Math.max(right,x);top=Math.min(top,y);bottom=Math.max(bottom,y);
        }
      }
      const box=img.parentElement.getBoundingClientRect(),b=img.getBoundingClientRect();
      const fit=Math.min(b.width/img.naturalWidth,b.height/img.naturalHeight);
      const w=fit*img.naturalWidth,h=fit*img.naturalHeight;
      const actual={left:b.left+(b.width-w)/2+w*left/canvas.width,
        right:b.left+(b.width-w)/2+w*(right+1)/canvas.width,
        top:b.top+(b.height-h)/2+h*top/canvas.height,
        bottom:b.top+(b.height-h)/2+h*(bottom+1)/canvas.height};
      return {provider:img.closest('[data-case-provider]').dataset.caseProvider,
        sourceBox:[left/canvas.width,top/canvas.height,(right+1)/canvas.width,(bottom+1)/canvas.height],
        imageBox:{width:b.width,height:b.height},box:{width:box.width,height:box.height},
        errorX:(actual.left+actual.right-box.left-box.right)/2,
        errorY:(actual.top+actual.bottom-box.top-box.bottom)/2,
        inside:actual.left>=box.left&&actual.right<=box.right&&actual.top>=box.top&&actual.bottom<=box.bottom};
    })""")


def capture_readme_views(browser, base, output):
    output.mkdir(parents=True, exist_ok=True)
    evidence = []
    for width, label in ((390, "mobile"), (1440, "desktop")):
        for theme in ("light", "dark"):
            context = browser.new_context(viewport={"width": width, "height": 1100}, color_scheme=theme)
            page = context.new_page()
            query = "?provider=Azure&kind=professional_certification&q=" + (
                "AZ900" if label == "mobile" else "fundamentals")
            page.goto(base + "/index.html" + query)
            page.locator("[data-card]:visible img").evaluate_all(
                "images=>Promise.all(images.map(i=>{i.loading='eager';return i.decode()}))")
            if label == "desktop":
                region = page.locator(".library").evaluate("""n=>{
                  const first=n.querySelector('[data-card]:not([hidden])');
                  const top=n.querySelector('.section-heading').getBoundingClientRect().top+scrollY-20;
                  return {top,height:Math.ceil(first.getBoundingClientRect().bottom+scrollY-top+8)};
                }""")
                page.set_viewport_size({"width": width, "height": region["height"]})
                page.evaluate("y=>window.scrollTo(0,y)", region["top"])
            else:
                page.set_viewport_size({"width": width, "height": page.evaluate("document.documentElement.scrollHeight")})
                page.evaluate("window.scrollTo(0,0)")
            name = f"issuer-refresh-library-{label}-{theme}.png"
            page.screenshot(path=str(output / name), animations="disabled")
            evidence.append({"file": name, "page": "index.html" + query, "width": width,
                             "theme": page.locator("html").get_attribute("data-theme"),
                             "visible_cards": page.locator("[data-card]:visible").count()})
            page.goto(base + "/collection.html")
            page.set_viewport_size({"width": width, "height": 1100})
            page.locator(".case-plaque-logo img").evaluate_all(
                "images=>Promise.all(images.map(i=>{i.loading='eager';return i.decode()}))")
            page.locator(".collection-cases").scroll_into_view_if_needed()
            page.evaluate("window.scrollBy(0,-90)")
            name = f"issuer-refresh-cases-{label}-{theme}.png"
            page.screenshot(path=str(output / name), animations="disabled")
            evidence.append({"file": name, "page": "collection.html", "width": width,
                             "theme": page.locator("html").get_attribute("data-theme"),
                             "earned": page.locator(".pin-earned").count(), "scroll_y": page.evaluate("scrollY")})
            if label == "desktop" and theme == "dark":
                page.goto(base + "/index.html?provider=GitHub")
                page.locator("[data-card]:visible img").evaluate_all(
                    "images=>Promise.all(images.map(i=>{i.loading='eager';return i.decode()}))")
                region = page.locator(".library").evaluate("""n=>{
                  const first=n.querySelector('[data-card]:not([hidden])');
                  const top=n.querySelector('.section-heading').getBoundingClientRect().top+scrollY-20;
                  return {top,height:Math.ceil(first.getBoundingClientRect().bottom+scrollY-top+8)};
                }""")
                page.set_viewport_size({"width": width, "height": region["height"]})
                page.evaluate("y=>window.scrollTo(0,y)", region["top"])
                name = "issuer-refresh-github-desktop-dark.png"
                page.screenshot(path=str(output / name), animations="disabled")
                evidence.append({"file": name, "page": "index.html?provider=GitHub", "width": width,
                                 "theme": theme, "visible_cards": page.locator("[data-card]:visible").count()})
            context.close()
    return evidence


def build_ui_preview(testcase):
    spec = importlib.util.spec_from_file_location("credential_ui_site", ROOT / "site" / "tools" / "build_site.py")
    site = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(site)
    fixture = ROOT / (".u-" + uuid.uuid4().hex[:8])
    fixture.mkdir()
    testcase.addCleanup(shutil.rmtree, fixture)
    snapshot = site.Snapshot(ROOT, "HEAD")
    # Explicit preview: committed catalogue, current generator/UI/artwork inputs.
    registry = json.loads((ROOT / "site" / "data" / "badge-artwork.json").read_text("utf-8"))
    preview_paths = {"site/" + name for name in site.SITE_ASSETS}
    preview_paths.update(("site/data/badge-artwork.json", "site/badges/provenance.json",
                          site.course_badges.DATA_PATH, *site.fde.CATALOGUES.values(), "site/docs/AI_DEVELOPMENT.md"))
    preview_paths.update(path for path, _ in site.course_badges.INLINE_MARKS.values())
    preview_paths.update(record["asset"] for group in ("badges", "providers")
                         for record in registry[group].values() if record.get("asset"))
    for path in preview_paths:
        snapshot.files[path] = "explicit-working-preview"
        snapshot.cache[path] = (ROOT / path).read_bytes()
    with patch.object(site, "Snapshot", return_value=snapshot):
        report = site.build(fixture)
    return fixture, snapshot, report, preview_paths


def check_raised_badge(testcase, spin, compact=False):
    """Check resolved 3D geometry and contour-bound lighting, not just class names."""
    model = spin.evaluate("""n=>{
      const front=n.querySelector('.badge-front'), art=front.querySelector('img');
      const matrix=e=>{const m=new DOMMatrix(getComputedStyle(e).transform);return {z:m.m43,scale:m.m11}};
      const depth=selector=>new DOMMatrix(getComputedStyle(n.querySelector(selector)).transform).m43;
      return {
        front:matrix(front),
        edges:[...n.querySelectorAll('.badge-edge')].map(matrix),
        shoulders:[...n.querySelectorAll('.badge-bevel')].map(matrix),
        mask:getComputedStyle(front).maskImage,source:art.src,
        lightingMask:getComputedStyle(front,'::before').maskImage,
        lighting:getComputedStyle(front,'::before').backgroundImage,
        lightingZ:getComputedStyle(front,'::before').zIndex,
        needle:depth('.pin-needle'),
        facets:n.querySelectorAll('.pin-part i').length,
        inspection:n.hasAttribute('data-cabinet-spin'),
        previewFaces:[...n.querySelectorAll('.pin-preview, .pin-preview .pin-needle')].flatMap(part=>
          [null,'::before','::after'].map(face=>getComputedStyle(part,face).backfaceVisibility)),
        width:Math.min(n.offsetWidth,n.offsetHeight),
        stamp:n.querySelector('.badge-back-code').textContent
      };
    }""")
    if compact:
        testcase.assertEqual(model["mask"], "none")
        testcase.assertIn(model["source"], model["lightingMask"])
    else:
        testcase.assertIn(model["source"], model["mask"])
    testcase.assertIn("radial-gradient", model["lighting"])
    testcase.assertGreater(int(model["lightingZ"]), 0)
    testcase.assertEqual(len(model["edges"]), 3 if compact else 9)
    testcase.assertEqual(len(model["shoulders"]), 2 if compact else 3)
    previous = {"z": max(edge["z"] for edge in model["edges"]), "scale": 1}
    for surface in [*model["shoulders"], model["front"]]:
        testcase.assertGreater(surface["z"], previous["z"])
        testcase.assertLess(surface["scale"], previous["scale"])
        previous = surface
    testcase.assertGreater(model["needle"], model["width"] * .06)
    testcase.assertEqual(model["facets"] > 0, model["inspection"])
    testcase.assertEqual(model["previewFaces"], [] if model["inspection"] else ["hidden"] * 6)
    testcase.assertTrue(model["stamp"])
    return model


def check_library_refresh(testcase, browser, base, width, theme, output=None):
    """Exercise the same controls on an isolated local or public browser profile."""
    context = browser.new_context(viewport={"width": width, "height": 900}, color_scheme=theme)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    key = "certzdesk.collection.v2"
    expected = {"microsoft-azure-fundamentals", "microsoft-azure-ai-fundamentals"}
    evidence = {"width": width, "theme": theme}
    try:
        page.goto(urljoin(base, "index.html"))
        page.wait_for_function("()=>Boolean(window.CertzCollection)")
        page.wait_for_function("()=>document.querySelectorAll('.library-badge-spin').length<=16")
        evidence["initial_models"] = page.locator(".library-badge-spin").count()
        testcase.assertEqual(page.locator(".pin-part").count(), 0)
        testcase.assertGreater(page.locator("[data-card]").count(), 100)
        testcase.assertEqual(page.locator("[data-card]").last.evaluate("n=>getComputedStyle(n).backdropFilter"), "none")
        testcase.assertLessEqual(evidence["initial_models"], 16)
        testcase.assertEqual(set(page.locator("[data-award-toggle]:checked").evaluate_all(
            "ns=>ns.map(n=>n.dataset.awardToggle)")), expected)
        testcase.assertIsNone(page.evaluate("key=>localStorage.getItem(key)", key))
        hero = page.locator(".studio-hero").bounding_box()
        stats = page.locator(".studio-stats").bounding_box()
        testcase.assertAlmostEqual(stats["x"] + stats["width"], hero["x"] + hero["width"], delta=1)
        testcase.assertGreaterEqual(page.locator(".studio-stats strong").first.evaluate(
            "n=>parseFloat(getComputedStyle(n).fontSize)"), 32)
        testcase.assertFalse(page.locator("#credential-types").is_visible())
        summary = page.locator(".library-help>summary")
        summary.click()
        page.locator("#credential-types").wait_for(state="visible")
        page.locator(".library-help [data-tour-open]").click()
        testcase.assertTrue(page.locator(".guided-tour").evaluate("n=>n.open"))
        testcase.assertFalse(page.locator(".library-help").evaluate("n=>n.open"))
        testcase.assertEqual(page.locator(".library-help :popover-open").count(), 0)
        page.locator("[data-tour-close]").first.click()
        testcase.assertTrue(summary.evaluate("n=>document.activeElement===n"))

        page.locator('input[name="q"]').fill("Solutions Architect Associate")
        aws = page.locator('[data-card]:visible img[src*="aws-solutions-architect-associate-user-sheet"]')
        aws.evaluate("n=>n.decode()")
        testcase.assertEqual(aws.evaluate("n=>n.naturalWidth"), 64)
        testcase.assertEqual(aws.evaluate("n=>parseFloat(getComputedStyle(n).width)"),
                             94 if width <= 500 else 130)
        if output:
            page.evaluate("window.scrollTo(0,0)")
            page.screenshot(path=str(output / f"library-aws-{width}-{theme}.jpg"),
                            full_page=True, animations="disabled", quality=78)

        page.goto(urljoin(base, "index.html?provider=OpenAI"))
        card = page.locator("[data-card]:visible:has(.credential-fallback)").first
        button = card.locator("[data-spin-badge]")
        spin = button.locator(".library-badge-spin")
        button.scroll_into_view_if_needed()
        spin.wait_for()
        evidence["library_geometry"] = check_raised_badge(testcase, spin, compact=True)
        testcase.assertTrue(page.locator(".library-badge-spin").evaluate_all("""ns=>ns.every(n=>
          n.querySelectorAll('.badge-edge').length===3 &&
          n.querySelectorAll('.badge-bevel').length===2 &&
          n.querySelectorAll('.badge-fastener').length===1)"""))
        button.scroll_into_view_if_needed()
        page.wait_for_function("n=>!n.disabled", arg=button.element_handle())
        model = spin.element_handle()
        label = card.locator(".artwork-fallback-label")
        testcase.assertLessEqual(label.evaluate("n=>parseFloat(getComputedStyle(n).fontSize)"), 8)
        testcase.assertLessEqual(label.evaluate("n=>parseFloat(getComputedStyle(n).opacity)"), .5)
        gap = label.bounding_box()["y"] - (spin.bounding_box()["y"] + spin.bounding_box()["height"])
        testcase.assertGreaterEqual(gap, 10)
        before_url = page.url
        clock = spin.evaluate("n=>n.getAnimations()[0].currentTime")
        button.click()
        page.wait_for_function("n=>n.getAnimations()[0]?.playbackRate>3", arg=model)
        first = spin.evaluate("n=>n.getAnimations()[0].playbackRate")
        button.focus()
        page.keyboard.press("Space")
        page.keyboard.press("Enter")
        page.wait_for_function("([n,rate])=>n.getAnimations()[0]?.playbackRate>rate+3",
                               arg=[model, first])
        boosted = spin.evaluate("n=>n.getAnimations()[0].playbackRate")
        testcase.assertGreaterEqual(spin.evaluate("n=>n.getAnimations()[0].currentTime"), clock)
        page.wait_for_timeout(700)
        decayed = spin.evaluate("n=>({rate:n.getAnimations()[0].playbackRate,time:n.getAnimations()[0].currentTime})")
        testcase.assertGreater(decayed["rate"], 1)
        testcase.assertLess(decayed["rate"], boosted)
        testcase.assertGreater(decayed["time"] - clock, 1400)
        testcase.assertEqual(page.url, before_url)
        if width == 1280:
            page.wait_for_function("n=>n.getAnimations()[0]?.playbackRate===1", arg=model, timeout=15000)
        page.locator(".motion-toggle").click()
        testcase.assertTrue(button.is_disabled())
        testcase.assertEqual(model.evaluate("n=>n.getAnimations().length"), 0)
        button.evaluate("n=>n.click()")
        testcase.assertEqual(model.evaluate("n=>n.getAnimations().length"), 0)
        page.locator(".motion-toggle").click()
        page.emulate_media(reduced_motion="reduce")
        page.wait_for_function("n=>n.disabled", arg=button.element_handle())
        testcase.assertTrue(button.is_disabled())
        testcase.assertEqual(model.evaluate("n=>n.getAnimations().length"), 0)
        page.emulate_media(reduced_motion="no-preference")
        button.scroll_into_view_if_needed()
        page.wait_for_function("n=>n.getAnimations()[0]?.playbackRate===1", arg=model)
        if output:
            card.screenshot(path=str(output / f"library-study-{width}-{theme}.jpg"),
                            animations="disabled", quality=82)
        testcase.assertIsNone(page.evaluate("key=>localStorage.getItem(key)", key))
        evidence.update(first_rate=first, boosted_rate=boosted, decayed_rate=decayed["rate"],
                        caption_gap=gap)

        route = card.locator(".open-route").get_attribute("href")
        page.goto(urljoin(base, "index.html"))
        first_button = page.locator("[data-card] [data-spin-badge]").first
        first_spin = first_button.locator(".library-badge-spin")
        first_button.scroll_into_view_if_needed()
        page.wait_for_function("n=>!n.disabled", arg=first_button.element_handle())
        testcase.assertNotEqual(page.locator("[data-card]").first.evaluate(
            "n=>getComputedStyle(n).backdropFilter"), "none")
        first_button.click()
        previous_model = first_spin.element_handle()
        page.locator("footer").scroll_into_view_if_needed()
        page.wait_for_function("n=>!n.isConnected && !n.childNodes.length", arg=previous_model)
        testcase.assertEqual(previous_model.evaluate("n=>n.getAnimations().length"), 0)
        testcase.assertEqual(first_button.locator("img.credential-sticker").count(), 1)
        # Activate in the same turn that the viewport observer enables a newly visible button.
        passing = page.locator("[data-card] [data-spin-badge]").nth(20)
        passing.evaluate("""button=>{
          const observer=new MutationObserver(()=>{
            if (button.disabled) return;
            observer.disconnect();
            const still=button.querySelector('img.credential-sticker') && !button.querySelector('.library-badge-spin');
            button.click();
            button.dataset.activation=still && button.querySelector('.library-badge-spin') ? 'immediate' : 'failed';
          });
          observer.observe(button,{attributes:true,attributeFilter:['disabled']});
          button.scrollIntoView({block:'center'});
        }""")
        page.wait_for_function("button=>!!button.dataset.activation", arg=passing.element_handle())
        testcase.assertEqual(passing.get_attribute("data-activation"), "immediate")
        page.wait_for_function("n=>n.getAnimations()[0]?.playbackRate>1",
                               arg=passing.locator(".library-badge-spin").element_handle())
        first_button.scroll_into_view_if_needed()
        page.wait_for_function("n=>!n.disabled", arg=first_button.element_handle())
        testcase.assertEqual(first_spin.evaluate("n=>n.getAnimations()[0].playbackRate"), 1)
        page.locator('input[name="q"]').fill("no-credential-matches-this-query")
        page.wait_for_function("()=>!document.querySelector('.library-badge-spin')")
        testcase.assertEqual(page.locator("[data-card]:visible").count(), 0)
        page.locator('input[name="q"]').fill("")
        first_button.scroll_into_view_if_needed()
        page.wait_for_function("n=>!n.disabled", arg=first_button.element_handle())
        testcase.assertEqual(first_spin.evaluate("n=>n.getAnimations()[0].playbackRate"), 1)
        page.goto(urljoin(base, route))
        reader = page.locator("[data-reader-badge] [data-spin-badge]").first
        reader_spin = reader.locator(".reader-badge-spin")
        evidence["reader_geometry"] = check_raised_badge(testcase, reader_spin)
        reader.click()
        page.wait_for_function("()=>document.querySelector('.reader-badge-spin').getAnimations()[0].playbackRate>3")
        reader.focus()
        page.keyboard.press("Enter")
        page.wait_for_function("()=>document.querySelector('.reader-badge-spin').getAnimations()[0].playbackRate>5")
        testcase.assertIsNone(page.evaluate("key=>localStorage.getItem(key)", key))
        testcase.assertTrue(page.locator(".reader-badge-caption .artwork-fallback-label").is_visible())

        page.goto(urljoin(base, "collection.html"))
        testcase.assertEqual(set(page.locator("[data-pin-id].pin-earned").evaluate_all(
            "ns=>ns.map(n=>n.dataset.pinId)")), expected)
        surface = page.locator(".cabinet-badge-surface").first
        testcase.assertIn("radial-gradient", surface.evaluate(
            "n=>getComputedStyle(n,'::before').backgroundImage"))
        testcase.assertIn(surface.locator("img").evaluate("n=>n.src"), surface.evaluate(
            "n=>getComputedStyle(n,'::before').maskImage"))
        page.locator(".cabinet-pin").first.click()
        inspected = page.locator(".badge-inspection .badge-spin")
        inspected.wait_for(state="visible")
        evidence["inspection_geometry"] = check_raised_badge(testcase, inspected)
        page.locator("[data-cabinet-return]").click()
        testcase.assertEqual(page.locator(".pin-part").count(), 0)
        page.locator("[data-collection-backup]>summary").click()
        page.once("dialog", lambda dialog: dialog.accept())
        page.locator('[data-collection-action="clear"]').click()
        page.wait_for_function("key=>JSON.parse(localStorage.getItem(key))?.earned.length===0", arg=key)
        page.reload()
        testcase.assertEqual(page.locator("[data-pin-id].pin-earned").count(), 0)
        testcase.assertEqual(page.locator(".cabinet-pin").count(), 0)
        raw = '{"schema_version":2,"earned":["aws-solutions-architect-associate"]}'
        page.evaluate("([key,raw])=>localStorage.setItem(key,raw)", [key, raw])
        page.reload()
        testcase.assertEqual(page.locator("[data-pin-id].pin-earned").get_attribute("data-pin-id"),
                             "aws-solutions-architect-associate")
        testcase.assertEqual(page.evaluate("key=>localStorage.getItem(key)", key), raw)
        page.evaluate("key=>localStorage.setItem(key,'protected-invalid-record')", key)
        page.reload()
        testcase.assertEqual(page.locator("[data-pin-id].pin-earned").count(), 0)
        testcase.assertIn("corrupt", page.locator("[data-collection-warning]").inner_text())
        testcase.assertEqual(page.evaluate("key=>localStorage.getItem(key)", key), "protected-invalid-record")
        testcase.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        testcase.assertFalse(errors, errors)
        return evidence
    finally:
        context.close()


def check_single_view_cases(testcase, browser, base, width, theme, output=None):
    """Qualify single-tray identity coverage and geometry in every provider case."""
    context = browser.new_context(viewport={"width": width, "height": 900},
                                  color_scheme=theme, reduced_motion="reduce")
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    try:
        page.goto(urljoin(base, "collection.html"))
        page.wait_for_function("()=>Boolean(window.CertzCollection)")
        single = page.locator("[data-cabinet-single-view]")
        recorded = page.locator("[data-cabinet-earned]")
        provider = page.locator("[data-cabinet-provider]")
        testcase.assertTrue(single.is_checked())
        testcase.assertTrue(recorded.is_checked())
        testcase.assertEqual(page.locator(".cabinet-pin").count(), 2)
        raw = '{"schema_version":2,"earned":["microsoft-azure-fundamentals"]}'
        page.evaluate("raw=>localStorage.setItem('certzdesk.collection.v2',raw)", raw)
        page.reload()
        page.wait_for_function("()=>Boolean(window.CertzCollection)")
        testcase.assertTrue(single.is_checked())
        testcase.assertEqual(page.locator(".cabinet-pin").count(), 1)
        provider.select_option("GitHub")
        testcase.assertEqual(page.locator(".cabinet-pin").count(), 0)
        testcase.assertEqual(page.locator("[data-cabinet-page]").inner_text(), "0 badges")
        recorded.uncheck()
        provider.select_option("Azure")
        testcase.assertEqual(page.locator(".cabinet-pin").count(), 50)
        testcase.assertEqual(page.locator("[data-cabinet-page]").inner_text(), "50 badges")
        testcase.assertTrue(page.locator("[data-cabinet-next]").is_hidden())
        single.focus()
        single.press("Space")
        testcase.assertFalse(single.is_checked())
        testcase.assertEqual(page.locator(".cabinet-pin").count(), 10)
        testcase.assertEqual(page.locator("[data-cabinet-page]").inner_text(), "1 / 5")
        page.locator("[data-cabinet-next]").click()
        testcase.assertEqual(page.locator("[data-cabinet-page]").inner_text(), "2 / 5")
        single.check()
        testcase.assertEqual(page.locator(".cabinet-pin").count(), 50)
        single.uncheck()
        testcase.assertEqual(page.locator("[data-cabinet-page]").inner_text(), "1 / 5")
        single.check()
        providers = provider.locator("option").evaluate_all("ns=>ns.map(n=>n.value)")
        counts = {}
        for name in providers:
            provider.select_option(name)
            testcase.assertTrue(single.is_checked())
            expected = page.locator("[data-case-provider]").evaluate_all(
                "(ns,name)=>[...ns.find(n=>n.dataset.caseProvider===name)"
                ".querySelectorAll('[data-pin-id]')].map(n=>n.dataset.pinId)", name)
            actual = page.locator(".cabinet-pin").evaluate_all("ns=>ns.map(n=>n.dataset.cabinetPin)")
            testcase.assertCountEqual(actual, expected, (width, name))
            testcase.assertEqual(len(actual), len(set(actual)))
            testcase.assertTrue(page.locator("[data-cabinet-previous]").is_hidden())
            testcase.assertTrue(page.locator("[data-cabinet-next]").is_hidden())
            testcase.assertTrue(page.locator("[data-cabinet-pins]").evaluate("""n=>
                [...n.querySelectorAll('.cabinet-pin')].every(b=>
                    b.offsetLeft>=0&&b.offsetTop>=0
                    &&b.offsetLeft+b.offsetWidth<=n.clientWidth+1
                    &&b.offsetTop+b.offsetHeight<=n.clientHeight+1
                    &&b.querySelector('.cabinet-badge-surface').clientHeight>0)"""), (width, name))
            testcase.assertTrue(page.evaluate("()=>document.documentElement.scrollWidth<=innerWidth+1"),
                                (width, name))
            if output and name in ("Azure", "Google"):
                page.locator(".cabinet-badge-art").evaluate_all(
                    "ns=>Promise.all(ns.map(n=>n.decode()))")
                page.locator("[data-cabinet-stage]").screenshot(
                    path=str(output / f"single-view-{name.lower()}-{width}-{theme}.jpg"), quality=88)
            counts[name] = len(actual)
        testcase.assertEqual(sum(counts.values()), 193)
        provider.select_option("Hugging Face")
        for resized_width in (1280, 320):
            page.set_viewport_size({"width": resized_width, "height": 900})
            page.wait_for_function("""()=> {
                const n=document.querySelector('[data-cabinet-pins]');
                return [...n.querySelectorAll('.cabinet-pin')].every(b=>
                    b.offsetTop+b.offsetHeight<=n.clientHeight+1);
            }""")
        testcase.assertEqual(page.locator(".artwork-reference-label,.artwork-fallback-label").count(), 0)
        testcase.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
        testcase.assertFalse(errors, errors)
        return {"width": width, "theme": theme, "provider_counts": counts,
                "default_on": True, "pagination_opt_out": True, "records_unchanged": True}
    finally:
        context.close()


def check_merged_free_help(testcase, browser, base, width, theme, output=None):
    """Keep FREE information in one accessible library panel, not a banner."""
    evidence = {"width": width, "theme": theme, "modes": []}
    for javascript in (True, False):
        context = browser.new_context(viewport={"width": width, "height": 900},
                                      color_scheme=theme, java_script_enabled=javascript,
                                      reduced_motion="reduce")
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
        try:
            page.goto(urljoin(base, "free.html"))
            if javascript:
                page.wait_for_function("()=>Boolean(window.CertzCollection)")
            raw = '{"schema_version":2,"earned":[]}'
            page.evaluate("raw=>localStorage.setItem('certzdesk.collection.v2',raw)", raw)
            page.reload()
            if javascript:
                page.wait_for_function("()=>Boolean(window.CertzCollection)")
            testcase.assertEqual(page.locator(".free-callout,.free-mini").count(), 0)
            testcase.assertEqual(page.locator(".section-heading summary").count(), 1)
            free_count = page.locator("[data-card]").count()
            testcase.assertGreater(free_count, 0)
            testcase.assertEqual(page.locator(".studio-stats a[href='free.html'] strong").inner_text(),
                                 str(free_count))
            testcase.assertFalse(page.locator(".free-definition").is_visible())
            if output and javascript:
                page.screenshot(path=str(output / f"free-help-{width}-{theme}-closed.png"))
            summary = page.locator(".library-help>summary")
            summary.focus()
            summary.press("Enter")
            definition = page.locator(".library-help .free-definition")
            definition.wait_for(state="visible")
            for text in ("no mandatory assessment or issuance fee", "dated standing programme",
                         "Runtime, optional subscriptions and future prices are separate",
                         "self-reported, not issuer verification"):
                testcase.assertIn(text, definition.inner_text())
            testcase.assertTrue(page.locator("#credential-types").is_visible())
            testcase.assertIn("View recommended roadmap", page.locator(".library-help").inner_text())
            testcase.assertLessEqual(page.evaluate("()=>document.documentElement.scrollWidth"), width)
            if javascript:
                bounds = page.locator(".library-help .help-panel").bounding_box()
                testcase.assertGreaterEqual(bounds["x"], 8)
                testcase.assertLessEqual(bounds["x"] + bounds["width"], width - 8)
                testcase.assertLessEqual(bounds["y"] + bounds["height"], 892)
            if output and javascript:
                page.screenshot(path=str(output / f"free-help-{width}-{theme}-open.png"))
            summary.press("Enter")
            definition.wait_for(state="hidden")
            page.goto(urljoin(base, "index.html"))
            if javascript:
                page.wait_for_function("()=>Boolean(window.CertzCollection)")
            testcase.assertEqual(page.locator(".free-callout").count(), 0)
            summary = page.locator(".library-help>summary")
            summary.focus()
            summary.press("Enter")
            page.locator(".free-definition").wait_for(state="visible")
            if javascript:
                page.locator(".library-help [data-tour-open]").click()
                for number in range(12):
                    page.wait_for_function(
                        "()=>document.querySelector('#tour-position')?.textContent.startsWith('%02d')" %
                        (number + 1))
                    if number == 3:
                        testcase.assertTrue(page.url.split("?")[0].endswith("/free.html"))
                        testcase.assertTrue(page.locator(".library-help").evaluate(
                            "n=>n.classList.contains('tour-highlight')"))
                        testcase.assertFalse(page.locator(".free-definition").is_visible())
                    page.locator("[data-tour-next]").click()
                testcase.assertFalse(page.locator(".guided-tour").evaluate("n=>n.open"))
            testcase.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
            testcase.assertFalse(errors, errors)
            evidence["modes"].append({"javascript": javascript, "keyboard_help": True,
                                      "tour_steps": 12 if javascript else 0, "records_unchanged": True})
        finally:
            context.close()
    return evidence


def check_provider_metal_backs(testcase, browser, base, width, theme, output=None):
    """Compare actual case, reader and visibility-mounted compact reverse finishes."""
    context = browser.new_context(viewport={"width": width, "height": 1000},
                                  color_scheme=theme, reduced_motion="reduce")
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    sample = """n=>({provider:n.dataset.badgeProvider,
        background:getComputedStyle(n.querySelector('.badge-back')).backgroundImage,
        tint:getComputedStyle(n).getPropertyValue('--badge-back-tint').trim(),
        accent:getComputedStyle(n).getPropertyValue('--badge-back-accent').trim(),
        label:n.querySelector('.badge-back').getAttribute('aria-label'),
        source:n.querySelector('.badge-face-art').src,
        edgeCount:n.querySelectorAll('.badge-edge').length,
        bevelCount:n.querySelectorAll('.badge-bevel').length,
        fasteners:n.querySelectorAll(':scope > .badge-fastener').length,
        pin:getComputedStyle(n.querySelector('.badge-fastener')).transformStyle,
        raised:(new DOMMatrix(getComputedStyle(n.querySelector('.pin-needle')).transform)).m43 >
               .06*Math.min(n.offsetWidth,n.offsetHeight),
        masked:getComputedStyle(n.querySelector('.badge-back')).maskImage!=='none',
        motion:getComputedStyle(n).animationPlayState,
        shimmer:getComputedStyle(n.querySelector('.badge-back'),'::after').animationName})"""
    raw = '{"schema_version":2,"earned":["microsoft-azure-fundamentals"]}'
    try:
        page.goto(urljoin(base, "collection.html"))
        page.wait_for_function("()=>Boolean(window.CertzCollection)")
        page.evaluate("raw=>localStorage.setItem('certzdesk.collection.v2',raw)", raw)
        page.reload()
        page.wait_for_function("()=>Boolean(window.CertzCollection)")
        page.locator("[data-cabinet-earned]").uncheck()
        provider = page.locator("[data-cabinet-provider]")
        names = provider.locator("option").evaluate_all("ns=>ns.map(n=>n.value)")
        finishes, captures = {}, []
        for name in names:
            provider.select_option(name)
            lid = page.locator("[data-cabinet-lid]")
            if lid.is_visible() and page.locator("[data-cabinet-showroom]").evaluate(
                    "n=>n.classList.contains('cabinet-closed')"):
                lid.click()
            pin = page.locator(".cabinet-pin").first
            source = pin.locator("img").evaluate("n=>n.src")
            pin.click()
            spin = page.locator("[data-cabinet-spin]")
            page.locator(".badge-face-art").evaluate("n=>n.decode()")
            finish = spin.evaluate(sample)
            testcase.assertEqual(finish["provider"], name)
            testcase.assertEqual(finish["source"], source)
            testcase.assertIn("repeating-linear-gradient", finish["background"])
            testcase.assertIn("conic-gradient", finish["background"])
            testcase.assertIn(name, finish["label"])
            testcase.assertIn("not issuer artwork", finish["label"])
            testcase.assertEqual((finish["edgeCount"], finish["bevelCount"], finish["fasteners"]), (9, 3, 1))
            testcase.assertEqual(finish["pin"], "preserve-3d")
            testcase.assertTrue(finish["raised"])
            testcase.assertTrue(finish["masked"])
            testcase.assertEqual((finish["motion"], finish["shimmer"]), ("paused", "none"))
            rotation = page.locator("[data-cabinet-rotation]")
            rotation.focus()
            rotation.press("End")
            if output and (width >= 1000 or name in ("Azure", "Google", "NVIDIA", "Anthropic")):
                captures.append((name, page.locator("[data-cabinet-lift]").screenshot(animations="disabled")))
            finishes[name] = finish
            page.locator("[data-cabinet-return]").click()
        testcase.assertEqual(len({(v["tint"], v["accent"]) for v in finishes.values()}), len(names))
        page.goto(base)
        page.wait_for_function("()=>Boolean(window.CertzCollection)")
        routes = []
        for name in names:
            card = page.locator(f'[data-card][data-provider={json.dumps(name)}]').first
            card.scroll_into_view_if_needed()
            page.wait_for_function("n=>Boolean(n.querySelector('.library-badge-spin'))", arg=card.element_handle())
            compact = card.locator(".library-badge-spin").evaluate(sample)
            testcase.assertEqual(compact["provider"], name)
            testcase.assertEqual(compact["background"], finishes[name]["background"])
            testcase.assertEqual((compact["edgeCount"], compact["bevelCount"], compact["fasteners"]), (3, 2, 1))
            testcase.assertEqual(compact["pin"], finishes[name]["pin"])
            testcase.assertTrue(compact["raised"])
            routes.append((name, card.locator(".explore-credential").get_attribute("href")))
        testcase.assertLess(page.locator(".library-badge-spin").count(), page.locator("[data-card]").count())
        for name, route in routes:
            page.goto(urljoin(base, route))
            page.wait_for_selector(".reader-badge-spin")
            for figure in page.locator("[data-reader-badge]").all():
                reader_provider = figure.get_attribute("data-provider")
                finish = figure.locator(".reader-badge-spin").evaluate(sample)
                testcase.assertEqual(finish["provider"], reader_provider)
                testcase.assertEqual(finish["background"], finishes[reader_provider]["background"])
                testcase.assertEqual((finish["edgeCount"], finish["bevelCount"], finish["fasteners"]), (9, 3, 1))
                testcase.assertEqual(finish["pin"], finishes[reader_provider]["pin"])
                testcase.assertTrue(finish["raised"])
            testcase.assertIn(name, page.locator("[data-reader-badge]").evaluate_all(
                "ns=>ns.map(n=>n.dataset.provider)"))
        testcase.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
        testcase.assertFalse(errors, errors)
        sheet_name = None
        if captures:
            from PIL import Image, ImageDraw
            images = [(name, Image.open(BytesIO(pixels)).convert("RGB")) for name, pixels in captures]
            tile_width = max(image.width for _, image in images) + 16
            tile_height = max(image.height for _, image in images) + 34
            sheet = Image.new("RGB", (tile_width * 4, tile_height * ((len(images) + 3) // 4)), "#142235")
            draw = ImageDraw.Draw(sheet)
            for index, (name, image) in enumerate(images):
                x, y = index % 4 * tile_width + 8, index // 4 * tile_height
                draw.text((x, y + 6), name, fill="#edf6ff")
                sheet.paste(image, (x, y + 26))
            sheet_name = f"provider-metal-reverses-{width}-{theme}.png"
            sheet.save(output / sheet_name)
        return {"width": width, "theme": theme, "providers": finishes,
                "reader_routes": routes, "records_unchanged": True, "contact_sheet": sheet_name}
    finally:
        context.close()


def check_nvidia_case(testcase, browser, base, width, theme, motion, output=None):
    """Exercise the removable GPU shroud against a local or actual public build."""
    context = browser.new_context(viewport={"width": width, "height": 900},
                                  color_scheme=theme, reduced_motion=motion,
                                  has_touch=width <= 600, is_mobile=width <= 600)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
    try:
        page.goto(urljoin(base, "collection.html"))
        page.wait_for_function("()=>Boolean(window.CertzCollection)")
        key = "certzdesk.collection.v2"
        original = page.evaluate("key=>localStorage.getItem(key)", key)
        provider = page.locator("[data-cabinet-provider]")
        provider.select_option("NVIDIA")
        page.locator("[data-cabinet-earned]").uncheck()
        showroom = page.locator("[data-cabinet-showroom]")
        cover = page.locator("[data-cabinet-gpu-cover]")
        lid = cover.locator("..")
        button = page.locator("[data-cabinet-lid]")
        pins = page.locator("[data-cabinet-pins]")
        stage = page.locator("[data-cabinet-stage]")
        model = page.locator("[data-cabinet-case]")
        testcase.assertEqual(showroom.get_attribute("data-cabinet-opening"), "slide-left")
        testcase.assertEqual(button.inner_text(), "Slide cover left")
        testcase.assertTrue(pins.evaluate("n=>n.inert"))
        testcase.assertGreater(pins.locator(".cabinet-pin").count(), 0)
        testcase.assertTrue(cover.is_visible())
        testcase.assertIn("4050", cover.inner_text())
        testcase.assertEqual(cover.locator(".gpu-fan").count(), 2)
        if motion == "reduce":
            testcase.assertEqual(lid.evaluate("n=>getComputedStyle(n).transitionDuration"), "0s")
        if output:
            showroom.screenshot(path=str(output / f"rtx-{width}-{theme}-closed.jpg"),
                                animations="disabled", quality=86)

        def wait_lid(opened):
            page.wait_for_function("""([n,opened])=>{
              const m=new DOMMatrix(getComputedStyle(n).transform);
              const target=opened ? -parseFloat(getComputedStyle(n).width)*(innerWidth<=600?1.8:1.12):0;
              return Math.abs(m.m41-target)<.5 && Math.abs(m.m42)<.01;
            }""", arg=[lid.element_handle(), opened])

        button.focus()
        button.press("Enter")
        wait_lid(True)
        testcase.assertEqual(button.inner_text(), "Replace cover")
        testcase.assertFalse(pins.evaluate("n=>n.inert"))
        bounds = {"cover": cover.bounding_box(), "case": model.bounding_box(),
                  "stage": stage.bounding_box()}
        testcase.assertLess(bounds["cover"]["x"] + bounds["cover"]["width"], bounds["case"]["x"])
        if width <= 600:
            testcase.assertLess(bounds["cover"]["x"] + bounds["cover"]["width"], bounds["stage"]["x"])
        else:
            testcase.assertGreaterEqual(bounds["cover"]["x"], bounds["stage"]["x"])
        testcase.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        for pin in pins.locator(".cabinet-pin").all():
            box = pin.bounding_box()
            testcase.assertGreaterEqual(box["x"], bounds["stage"]["x"])
            testcase.assertLessEqual(box["x"] + box["width"],
                                     bounds["stage"]["x"] + bounds["stage"]["width"])
        if output:
            showroom.screenshot(path=str(output / f"rtx-{width}-{theme}-open.jpg"),
                                animations="disabled", quality=86)
        pins.locator(".cabinet-pin").first.click()
        testcase.assertTrue(page.locator("[data-cabinet-inspection]").is_visible())
        page.locator("[data-cabinet-return]").click()
        button.click()
        wait_lid(False)

        rotation = model.evaluate("n=>getComputedStyle(n).transform")
        box = cover.bounding_box()
        x, y = box["x"] + box["width"] * .65, box["y"] + box["height"] * .5
        end = x - box["width"] * .45
        if width <= 600:
            client = context.new_cdp_session(page)
            client.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
            client.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": end, "y": y}]})
        else:
            page.mouse.move(x, y)
            page.mouse.down()
            page.mouse.move(end, y, steps=6)
        testcase.assertLess(lid.evaluate("n=>new DOMMatrix(getComputedStyle(n).transform).m41"), -10)
        testcase.assertEqual(model.evaluate("n=>getComputedStyle(n).transform"), rotation)
        if width <= 600:
            client.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})
        else:
            page.mouse.up()
        wait_lid(True)
        testcase.assertFalse(pins.evaluate("n=>n.inert"))
        testcase.assertEqual(page.evaluate("key=>localStorage.getItem(key)", key), original)

        if width <= 600:
            button.click()
            wait_lid(False)
            box = cover.bounding_box()
            x, y = box["x"] + box["width"] * .6, box["y"] + box["height"] * .5
            client.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
            client.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x - 40, "y": y}]})
            client.send("Input.dispatchTouchEvent", {"type": "touchCancel", "touchPoints": []})
            wait_lid(False)
            testcase.assertTrue(pins.evaluate("n=>n.inert"))
            testcase.assertFalse(showroom.evaluate("n=>n.classList.contains('cabinet-cover-dragging')"))

        provider.select_option("Azure")
        testcase.assertTrue(cover.is_hidden())
        testcase.assertTrue(button.is_hidden())
        testcase.assertFalse(pins.evaluate("n=>n.inert"))
        testcase.assertEqual(showroom.get_attribute("data-cabinet-opening"), "fixed")
        testcase.assertEqual(page.evaluate("key=>localStorage.getItem(key)", key), original)
        testcase.assertFalse(errors, errors)
        return {"width": width, "theme": theme, "motion": motion, "open_bounds": bounds,
                "pointer_or_touch_slide": True, "touch_cancel": width <= 600,
                "record_bytes_unchanged": True, "other_provider_restored": True}
    finally:
        context.close()


@unittest.skipUnless(EDGE.is_file(), "Optional Edge required")
class NvidiaCaseBrowserTests(unittest.TestCase):
    def test_rtx_cover_detaches_left_with_keyboard_pointer_touch_and_unchanged_records(self):
        from playwright.sync_api import sync_playwright
        fixture, _, _, _ = build_ui_preview(self)
        server = PreviewServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        output = Path(os.environ["RTX_SCREENSHOTS"]) if os.environ.get("RTX_SCREENSHOTS") else None
        if output:
            output.mkdir(parents=True, exist_ok=True)
        checks = []
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            try:
                for width, theme, motion in ((1280, "dark", "no-preference"), (800, "light", "no-preference"),
                                              (390, "dark", "reduce"), (320, "light", "no-preference")):
                    with self.subTest(width=width, theme=theme, motion=motion):
                        checks.append(check_nvidia_case(
                            self, browser, f"http://127.0.0.1:{server.server_port}/",
                            width, theme, motion, output))
            finally:
                browser.close()
        if output:
            (output / "checks.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")


@unittest.skipUnless(EDGE.is_file(), "Optional Edge required")
class LibraryRefreshBrowserTests(unittest.TestCase):
    def test_quiet_layout_cumulative_spin_and_preserved_starting_records(self):
        from playwright.sync_api import sync_playwright
        fixture, _, _, _ = build_ui_preview(self)
        server = PreviewServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        output = Path(os.environ["LIBRARY_SCREENSHOTS"]) if os.environ.get("LIBRARY_SCREENSHOTS") else None
        if output:
            output.mkdir(parents=True, exist_ok=True)
        checks = []
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            try:
                for width, theme in ((320, "light"), (800, "dark"), (1280, "dark")):
                    with self.subTest(width=width, theme=theme):
                        checks.append(check_library_refresh(
                            self, browser, f"http://127.0.0.1:{server.server_port}/",
                            width, theme, output))
            finally:
                browser.close()
        if output:
            (output / "checks.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")


@unittest.skipUnless(EDGE.is_file(), "Optional Edge required")
class SiteIdentityBrowserTests(unittest.TestCase):
    def test_badge_identity_all_page_depths_themes_and_protected_records(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, snapshot, _, _ = build_ui_preview(self)
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        base = f"http://127.0.0.1:{server.server_port}/"
        capture = os.environ.get("BRAND_SCREENSHOTS")
        if capture:
            Path(capture).mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width in (320, 390, 1440):
                for theme in ("light", "dark"):
                    with self.subTest(width=width, theme=theme):
                        context = browser.new_context(
                            viewport={"width": width, "height": 900}, color_scheme=theme,
                            reduced_motion="reduce")
                        page = context.new_page()
                        errors, external = [], []
                        page.on("pageerror", lambda error: errors.append(str(error)))
                        page.on("request", lambda request: external.append(request.url)
                                if not request.url.startswith(base) else None)
                        page.goto(base)
                        reader = page.locator("a.explore-credential").first.get_attribute("href")
                        self.assertTrue(reader.startswith("read/"))
                        if capture and width in (390, 1440):
                            page.screenshot(path=str(Path(capture) / f"brand-{width}-{theme}.png"),
                                            animations="disabled")
                        page.evaluate(
                            "localStorage.setItem('certzdesk.collection.v2','protected-brand-review')")
                        for route in ("index.html", "free.html", "collection.html", reader):
                            page.goto(urljoin(base, route))
                            if route in ("index.html", "free.html"):
                                self.assertEqual(page.locator(".desk-route-preview").count(), 0)
                                self.assertTrue(page.get_by_role("link", name="New here? Start from zero").is_visible())
                                hero = page.locator(".studio-hero")
                                self.assertEqual(hero.locator(":scope > div").count(), 2)
                                hero_bounds = hero.bounding_box()
                                stats = hero.locator(".studio-stats").bounding_box()
                                self.assertAlmostEqual(stats["x"] + stats["width"],
                                                       hero_bounds["x"] + hero_bounds["width"], delta=1)
                            brand = page.get_by_role("link", name="certzDesk home", exact=True)
                            self.assertTrue(brand.is_visible())
                            self.assertEqual(brand.text_content(), "certzDesk")
                            bounds = brand.bounding_box()
                            self.assertGreaterEqual(bounds["height"], 44)
                            self.assertGreaterEqual(bounds["x"], 0)
                            self.assertLessEqual(bounds["x"] + bounds["width"], width)
                            image = brand.locator("img")
                            self.assertTrue(image.get_attribute("src").endswith("?v=" + snapshot.commit[:12]))
                            image.evaluate("(image) => image.decode()")
                            self.assertTrue(image.evaluate(
                                "(image) => image.complete && image.naturalWidth > 0"
                                " && image.naturalWidth === image.naturalHeight"))
                            self.assertEqual(
                                context.request.get(urljoin(page.url, image.get_attribute("src"))).body(),
                                (ROOT / "site" / "brand.svg").read_bytes())
                            favicon = urljoin(page.url, page.locator('link[rel="icon"]').get_attribute("href"))
                            self.assertTrue(favicon.endswith("?v=" + snapshot.commit[:12]))
                            self.assertEqual(context.request.get(favicon).body(),
                                             (ROOT / "site" / "favicon.svg").read_bytes())
                            self.assertTrue(page.evaluate(
                                "document.documentElement.scrollWidth <= innerWidth"))
                            self.assertEqual(page.evaluate(
                                "localStorage.getItem('certzdesk.collection.v2')"), "protected-brand-review")
                            brand.focus()
                            with page.expect_navigation():
                                page.keyboard.press("Enter")
                            self.assertEqual(page.url, base + "index.html")
                        self.assertFalse(errors)
                        self.assertFalse(external)
                        context.close()
            context = browser.new_context(java_script_enabled=False, viewport={"width": 320, "height": 900})
            page = context.new_page()
            page.goto(base + "collection.html")
            brand = page.get_by_role("link", name="certzDesk home", exact=True)
            brand.locator("img").evaluate("(image) => image.decode()")
            brand.click()
            self.assertEqual(page.url, base + "index.html")
            context.close()
            browser.close()


@unittest.skipUnless(EDGE.is_file(), "Optional Edge required")
class CredentialExplorationBrowserTests(unittest.TestCase):
    def test_claude_professional_family_is_distinct_paid_and_readable(self):
        from playwright.sync_api import sync_playwright
        fixture, snapshot, _, _ = build_ui_preview(self)
        entries = [e for e in snapshot.json("certz/Anthropic/catalogue.json")["credentials"]
                   if e["credential_kind"] == "professional_certification"]
        self.assertEqual({e["exam"] for e in entries},
                         {"CCAO-F", "CCAR-F", "CCAR-P", "CCDV-F", "CCDV-P"})
        self.assertEqual(len({e["roadmap"] for e in entries}), 5)
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        base = f"http://127.0.0.1:{server.server_port}/"
        capture = Path(os.environ["CLAUDE_COVERAGE_SCREENSHOTS"]) if os.environ.get(
            "CLAUDE_COVERAGE_SCREENSHOTS") else None
        if capture:
            capture.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width, theme in ((320, "light"), (1280, "dark")):
                context = browser.new_context(viewport={"width": width, "height": 900},
                                              color_scheme=theme)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(base)
                raw = json.dumps({"schema_version": 2, "earned": ["microsoft-azure-fundamentals"]})
                page.evaluate("raw=>localStorage.setItem('certzdesk.collection.v2',raw)", raw)
                page.select_option('select[name="kind"]', "professional_certification")
                page.locator(".filter-disclosure>summary").click()
                page.select_option('select[name="provider"]', "Anthropic")
                cards = page.locator("[data-card]:visible")
                self.assertEqual(cards.count(), 5)
                self.assertEqual(page.locator('[data-card]:visible:not([data-cost="paid"])').count(), 0)
                overviews = cards.locator(".explore-credential").evaluate_all("ns=>ns.map(n=>n.getAttribute('href'))")
                self.assertEqual(len(set(overviews)), 5)
                if capture:
                    page.screenshot(path=str(capture / f"paid-family-{width}.png"))
                for entry in entries:
                    route = "read/" + entry["roadmap"].removeprefix("certz/").removesuffix(".md") + ".html"
                    self.assertIn(route, overviews)
                    for filename in ("README", "ROADMAP", "SOURCES"):
                        page.goto(base + route.replace("README.html", filename + ".html"))
                        self.assertEqual(page.locator("[data-reader-badge]").get_attribute("data-credential-id"),
                                         entry["id"])
                        page.locator(".reader-badge-stage img").evaluate("n=>n.decode()")
                        if filename == "README":
                            self.assertTrue(page.locator(".reader-badge-spin").evaluate("""spin => {
                                const fitting = spin.querySelector('.badge-fastener');
                                const size = Math.min(fitting.clientWidth, fitting.clientHeight);
                                const hinge = getComputedStyle(fitting, '::before');
                                const top = parseFloat(hinge.top) - parseFloat(hinge.height)/2;
                                const plate = fitting.clientHeight/2 + (357/540 - .5)*size;
                                return top >= plate;
                            }"""), f"{entry['exam']}: mount belongs on the plate, not a profile node")
                        self.assertTrue(page.locator(".reader-badge-caption .artwork-fallback-label").is_visible())
                        self.assertIn("partner", page.locator(".document").inner_text().lower())
                        self.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
                        self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
                        if capture and filename == "README":
                            spin = page.locator(".reader-badge-spin")
                            spin.evaluate("n=>{const a=n.getAnimations()[0];a.pause();a.currentTime=0}")
                            page.screenshot(path=str(capture / f"{entry['exam']}-{width}.png"))
                            if width == 1280:
                                page.locator(".reader-badge-stage").screenshot(
                                    path=str(capture / f"{entry['exam']}-study-art.png"))
                            spin.evaluate("n=>n.getAnimations()[0].play()")
                page.goto(base + "free.html")
                self.assertEqual(page.locator('[data-card][data-provider="Anthropic"][data-kind="professional_certification"]').count(), 0)
                page.goto(base + "collection.html")
                self.assertEqual(page.locator('[data-case-provider="Anthropic"] [data-pin-id]').count(), 10)
                self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
                self.assertFalse(errors)
                context.close()
            browser.close()

    def test_exact_types_links_history_nojs_and_protected_storage(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, snapshot, report, preview_paths = build_ui_preview(self)
        self.assertEqual(report["reviewed_entries"], 193)
        output = ROOT / os.environ["UI_LOGO_SCREENSHOTS"] if os.environ.get("UI_LOGO_SCREENSHOTS") else None
        evidence = {"preview": "Actual built fixture: committed catalogue with current generator, UI and artwork overrides",
                    "catalogue_commit": snapshot.commit,
                    "generator_sha256": {path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
                                         for path in ("site/tools/build_site.py", "site/tools/site_experience.py")},
                    "input_sha256": {path: hashlib.sha256(snapshot.cache[path]).hexdigest()
                                     for path in sorted(preview_paths)},
                    "brand_required_white_exceptions": {
                        "Google": "Provenance requires full colour, white background and one G-width clear space."},
                    "checks": []}
        if output:
            output.mkdir(parents=True, exist_ok=True)
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}"
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width, theme in ((320, "light"), (320, "dark"), (1280, "light"), (1280, "dark")):
                with self.subTest(width=width, theme=theme):
                    context = browser.new_context(viewport={"width": width, "height": 900}, color_scheme=theme)
                    page = context.new_page()
                    errors = []
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
                    page.goto(url)
                    # Preserve a protected malformed collection while filtering/navigating.
                    page.evaluate("localStorage.setItem('certzdesk.collection.v2','protected-invalid-record')")
                    page.reload()
                    self.assertEqual(page.locator("[data-card]:visible").count(), 193)
                    self.assertTrue(page.locator('select[name="kind"]').is_visible())
                    self.assertFalse(page.locator(".filter-disclosure").evaluate("n=>n.open"))
                    self.assertEqual(page.locator(".credential-kind:visible").count(), 193)
                    uniform = page.locator(".filters").evaluate("""form=>{
                      const fields=['input[name=q]','select[name=kind]','.filter-disclosure>summary','button[type=reset]']
                        .map(s=>{const b=form.querySelector(s).getBoundingClientRect();return {width:b.width,height:b.height,bottom:b.bottom}});
                      const cards=[...document.querySelectorAll('[data-card]')];
                      return {fields,paddings:[...new Set(cards.map(n=>getComputedStyle(n).padding))],
                        types:[...new Set(cards.map(n=>getComputedStyle(n.querySelector('.credential-kind')).fontSize))],
                        actions:cards.every(n=>n.querySelector('.credential-actions').children[0].matches('.explore-credential')
                          &&n.querySelector('.credential-actions').children[1].matches('.open-route'))};
                    }""")
                    self.assertEqual(len(uniform["paddings"]), 1)
                    self.assertEqual(len(uniform["types"]), 1)
                    self.assertTrue(uniform["actions"])
                    for field in uniform["fields"]:
                        self.assertAlmostEqual(field["height"], 48, delta=1)
                    if width > 500:
                        bottoms = [field["bottom"] for field in uniform["fields"]]
                        self.assertLessEqual(max(bottoms) - min(bottoms), 1)
                    else:
                        self.assertAlmostEqual(uniform["fields"][0]["width"], uniform["fields"][1]["width"], delta=1)
                        self.assertAlmostEqual(uniform["fields"][2]["bottom"], uniform["fields"][3]["bottom"], delta=1)
                    counts = page.locator("[data-card]").evaluate_all("""cards=>cards.reduce((out,c)=>{
                      out[c.dataset.kind]=(out[c.dataset.kind]||0)+1; return out;
                    },{})""")
                    for kind, count in counts.items():
                        page.select_option('select[name="kind"]', kind)
                        self.assertEqual(page.locator("[data-card]:visible").count(), count)
                        self.assertEqual(page.locator(f'[data-card][data-kind="{kind}"]:visible').count(), count)
                        self.assertIn("kind=" + kind, page.url)
                    page.select_option('select[name="kind"]', "applied_skills")
                    page.locator(".filter-disclosure>summary").click()
                    page.select_option('select[name="provider"]', "Azure")
                    skills_count = page.locator("[data-card]:visible").count()
                    self.assertGreater(skills_count, 0)
                    self.assertEqual(page.locator('[data-card]:visible:not([data-kind="applied_skills"])').count(), 0)
                    card = page.locator("[data-card]:visible").first
                    overview = card.locator(".explore-credential").get_attribute("href")
                    roadmap = card.locator(".open-route").get_attribute("href")
                    self.assertTrue(overview.endswith("/README.html"))
                    self.assertTrue(roadmap.endswith("/ROADMAP.html#visual-roadmap"))
                    self.assertEqual(card.locator(".sticker-stage").evaluate("n=>n.tagName"), "BUTTON")
                    self.assertEqual(card.locator(".sticker-stage").get_attribute("type"), "button")
                    card.locator(".explore-credential").focus()
                    page.keyboard.press("Enter")
                    page.wait_for_url(url + "/" + overview)
                    self.assertIn("Applied Skills", page.locator(".credential-context").inner_text())
                    page.locator(".reading-tabs a", has_text="View recommended roadmap").click()
                    self.assertIn("/ROADMAP.html", page.url)
                    self.assertTrue(page.locator("#visual-roadmap").is_visible())
                    page.go_back()
                    page.go_back()
                    self.assertEqual(page.locator("[data-card]:visible").count(), skills_count)
                    self.assertEqual(page.input_value('select[name="kind"]'), "applied_skills")
                    page.reload()
                    self.assertEqual(page.locator("[data-card]:visible").count(), skills_count)
                    page.locator('button[type="reset"]').click()
                    page.wait_for_function("()=>document.querySelectorAll('[data-card]:not([hidden])').length===193")
                    self.assertNotIn("kind=", page.url)
                    self.assertNotIn("provider=", page.url)
                    before = page.locator("html").get_attribute("data-theme")
                    page.locator(".theme-toggle").click()
                    self.assertNotEqual(page.locator("html").get_attribute("data-theme"), before)
                    self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), "protected-invalid-record")
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    page.goto(url + "/free.html")
                    self.assertEqual(page.locator("[data-card]:visible").count(), report["free_certifications"])
                    self.assertEqual(page.locator('[data-card]:not([data-kind="professional_certification"])').count(), 0)
                    self.assertEqual(page.locator('[data-card]:not([data-cost="always_free"])').count(), 0)
                    page.goto(url + "/collection.html")
                    self.assertEqual(page.locator(".case-plaque-logo img").count(), 19)
                    page.locator(".case-plaque-logo img").evaluate_all(
                        "images=>Promise.all(images.map(i=>{i.loading='eager';return i.decode()}))")
                    centering = provider_content_bounds(page)
                    self.assertFalse([item for item in centering if abs(item["errorX"]) > 1
                                      or abs(item["errorY"]) > 1 or not item["inside"]], centering)
                    expected_size = (66, 56) if width < 500 else (88, 68)
                    for item in centering:
                        self.assertEqual((item["box"]["width"], item["box"]["height"]), expected_size)
                    if output:
                        if page.locator("html").get_attribute("data-theme") != theme:
                            page.locator(".theme-toggle").click()
                        page.locator(".case-plaque-logo img").evaluate_all(
                            "images=>Promise.all(images.map(i=>{i.loading='eager';return i.decode()}))")
                        capture = capture_provider_headers(page, output, width, theme)
                        capture["content_centering"] = centering
                        self.assertEqual(capture["theme"], theme)
                        self.assertEqual(len(capture["headers"]), 19)
                        self.assertGreater(capture["nvidia_black_pixels"], 10)
                        self.assertEqual(capture["nvidia_white_pixels"], 0)
                        self.assertGreater(capture["nvidia_surface_contrast_to_black"], 7)
                        evidence["checks"].append(capture)
                    for reduced_transparency in (False, True):
                        if reduced_transparency:
                            context.new_cdp_session(page).send("Emulation.setEmulatedMedia", {
                                "features": [{"name": "prefers-reduced-transparency", "value": "reduce"}]})
                        backdrop = page.locator(".collection-tools").evaluate("n=>getComputedStyle(n).backdropFilter")
                        self.assertEqual(backdrop == "none", reduced_transparency)
                        self.assertEqual(page.locator(".site-header").evaluate(
                            "n=>getComputedStyle(n).backdropFilter") == "none", reduced_transparency)
                        surfaces = page.locator(".case-plaque-logo").evaluate_all("""logos=>Object.fromEntries(logos.map(logo=>{
                          const s=getComputedStyle(logo),img=getComputedStyle(logo.querySelector('img'));
                          return [logo.closest('[data-case-provider]').dataset.caseProvider,{
                            background:s.backgroundColor,image:s.backgroundImage,shadow:s.boxShadow,
                            padding:parseFloat(s.paddingLeft),filter:img.filter,fit:img.objectFit
                          }];
                        }))""")
                        self.assertEqual(surfaces["NVIDIA"]["background"], "rgb(187, 217, 121)")
                        self.assertEqual(surfaces["NVIDIA"]["image"], "none")
                        self.assertEqual(surfaces["NVIDIA"]["shadow"], "none")
                        self.assertEqual(surfaces["Google"]["background"], "rgb(255, 255, 255)")
                        self.assertGreaterEqual(surfaces["Google"]["padding"], 12)
                        self.assertEqual(surfaces["Redis"]["background"], "rgba(0, 0, 0, 0)")
                        self.assertTrue(all(s["filter"] == "none" and s["fit"] == "contain"
                                            for s in surfaces.values()))
                    self.assertFalse(errors, errors)
                    context.close()
            context = browser.new_context(java_script_enabled=False, viewport={"width": 320, "height": 900})
            page = context.new_page()
            page.goto(url)
            self.assertEqual(page.locator("[data-card]:visible").count(), 193)
            self.assertEqual(page.locator(".credential-kind:visible").count(), 193)
            self.assertFalse(page.locator("#credential-types").is_visible())
            page.locator(".library-help>summary").click()
            self.assertTrue(page.locator("#credential-types").is_visible())
            card = page.locator("[data-card]").first
            overview = card.locator(".explore-credential").get_attribute("href")
            roadmap = card.locator(".open-route").get_attribute("href")
            self.assertEqual(card.locator(".sticker-stage").get_attribute("href"), overview)
            card.locator(".explore-credential").click()
            self.assertTrue(page.url.endswith(overview))
            self.assertTrue(page.locator(".credential-context").is_visible())
            page.go_back()
            page.locator("[data-card] .open-route").first.click()
            self.assertTrue(page.url.endswith(roadmap))
            self.assertTrue(page.locator("#visual-roadmap").is_visible())
            context.close()
            if os.environ.get("UI_README_SCREENSHOTS"):
                captures = capture_readme_views(browser, url, ROOT / os.environ["UI_README_SCREENSHOTS"])
                if output:
                    for capture in captures:
                        capture["sha256"] = hashlib.sha256(
                            (ROOT / os.environ["UI_README_SCREENSHOTS"] / capture["file"]).read_bytes()).hexdigest()
                    evidence["readme_screenshots"] = captures
            browser.close()
        if output:
            (output / "provider-logo-evidence.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")


@unittest.skipUnless(EDGE.is_file(), "Optional Edge required")
class SiteUIBrowserTests(unittest.TestCase):
    def test_continuous_connectors_and_disclosure_collisions(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, _snapshot, _report, _paths = build_ui_preview(self)
        server = PreviewServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = f"http://127.0.0.1:{server.server_port}"
        evidence = {"preview": "Actual built fixture: committed catalogue with current generator, UI and artwork overrides",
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
                    # Check the first promoted frame before the native toggle event positions it.
                    initial = page.locator(".context-help").first.locator(":scope > [popover]").evaluate("""panel=>{
                      const help=panel.closest('details');help.open=true;panel.showPopover();
                      const b=panel.getBoundingClientRect();
                      panel.hidePopover();help.open=false;
                      return {x:b.x,y:b.y,right:b.right,bottom:b.bottom};
                    }""")
                    self.assertGreaterEqual(initial["x"], 11)
                    self.assertLessEqual(initial["right"], width - 11)
                    self.assertGreaterEqual(initial["y"], 11)
                    self.assertLessEqual(initial["bottom"], 889)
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
                    # The expanded help can cover h1; the measured gutter stays outside.
                    page.mouse.click(4, 4)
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
                panel = page.locator(".context-help").first.locator(":scope > .help-panel")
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
                self.assertTrue(page.locator(".context-help").first.locator(":scope > .help-panel").is_visible())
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
                    page.locator(".library-help>summary").click()
                    page.locator(".library-help [data-tour-open]").click()
                    for number in range(12):
                        page.wait_for_function("()=>document.querySelector('#tour-position')?.textContent.startsWith('%02d')" %
                                               (number + 1))
                        # The counter updates before the queued positioning frame is painted.
                        page.evaluate("()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)))")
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


@unittest.skipUnless(EDGE.is_file(), "Optional Edge required")
class PhysicalCabinetBrowserTests(unittest.TestCase):
    def test_reader_badges_stay_visible_turn_and_preserve_provenance_and_records(self):
        from playwright.sync_api import sync_playwright
        fixture, snapshot, _, _ = build_ui_preview(self)
        release = snapshot.json("site/data/catalogue-release.json")
        deferred = {e["id"] for e in release.get("deferred_credentials", [])}
        entries = [e for path in release["manifests"] for e in snapshot.json(path)["credentials"]
                   if e["id"] not in deferred]
        artwork = snapshot.json("site/data/badge-artwork.json")["badges"]
        samples = [next(e for e in entries if e["roadmap"].endswith("/Anthropic/Claude101/README.md")),
                   next(e for e in entries if e["roadmap"].endswith("/Azure/AZ900/README.md")),
                   next(e for e in entries if artwork[e["id"]]["kind"] != "study-fallback"
                        and not artwork[e["id"]].get("shared_reference"))]
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        base = f"http://127.0.0.1:{server.server_port}/"
        output = Path(os.environ["READER_BADGE_SCREENSHOTS"]) if os.environ.get("READER_BADGE_SCREENSHOTS") else None
        if output:
            output.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width, height, theme in ((1440, 1000, "dark"), (1280, 1000, "light"),
                                         (390, 844, "dark"), (320, 640, "light"), (1280, 480, "dark")):
                context = browser.new_context(viewport={"width": width, "height": height}, color_scheme=theme)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
                page.goto(base)
                raw = json.dumps({"schema_version": 2, "earned": [samples[1]["id"]]})
                page.evaluate("raw=>localStorage.setItem('certzdesk.collection.v2',raw)", raw)
                for entry in samples:
                    route = "read/" + entry["roadmap"].removeprefix("certz/").removesuffix(".md") + ".html"
                    page.goto(base + route)
                    expected = {e["id"] for e in entries if e["roadmap"] == entry["roadmap"]}
                    self.assertEqual(set(page.locator("[data-reader-badge]").evaluate_all(
                        "ns=>ns.map(n=>n.dataset.credentialId)")), expected)
                    stage = page.locator(".reader-badge-stage").first
                    spin = stage.locator(".reader-badge-spin")
                    image = stage.locator("img")
                    image.evaluate("n=>n.decode()")
                    self.assertIn(image.evaluate("n=>n.src"), spin.evaluate(
                        "n=>getComputedStyle(n).getPropertyValue('--badge-mask')"))
                    self.assertEqual(spin.locator(".badge-edge").count(), 9)
                    self.assertIn("not issuer artwork", spin.locator(".badge-back").get_attribute("aria-label"))
                    animation = spin.evaluate("n=>getComputedStyle(n).animationName")
                    self.assertEqual(animation, "reader-badge-turn")
                    before = spin.evaluate("n=>n.getAnimations()[0].currentTime")
                    page.wait_for_function(
                        "before=>document.querySelector('.reader-badge-spin').getAnimations()[0].currentTime>before",
                        arg=before)
                    self.assertGreater(spin.evaluate("n=>n.getAnimations()[0].currentTime"), before)
                    page.locator(".reader-contents>summary").click()
                    page.locator(".source-note").evaluate("n=>n.scrollIntoView({block:'end'})")
                    bounds = stage.bounding_box()
                    self.assertGreaterEqual(bounds["y"], 0, (width, bounds))
                    self.assertLessEqual(bounds["y"] + bounds["height"], height, (width, height, bounds))
                    self.assertLess(bounds["x"], width / 2)
                    if width > 800:
                        self.assertLess(bounds["x"] + bounds["width"],
                                        page.locator(".document").bounding_box()["x"])
                    else:
                        self.assertLessEqual(page.locator(".source-note").bounding_box()["y"] +
                                             page.locator(".source-note").bounding_box()["height"],
                                             page.locator(".reader-badges").bounding_box()["y"])
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
                    self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
                    if entry == samples[0]:
                        self.assertTrue(page.locator(".reader-badge-caption .artwork-fallback-label").is_visible())
                        if output:
                            spin.evaluate("n=>{const a=n.getAnimations()[0];a.pause();a.currentTime=0}")
                            page.screenshot(path=str(output / f"reader-{width}-{theme}-front.png"))
                            spin.evaluate("n=>n.getAnimations()[0].currentTime=18000")
                            stage.screenshot(path=str(output / f"reader-{width}-{theme}-back.png"))
                            spin.evaluate("n=>n.getAnimations()[0].play()")
                    page.get_by_role("button", name="Pause decorative motion", exact=True).click()
                    self.assertEqual(spin.evaluate("n=>getComputedStyle(n).animationName"), "none")
                    page.reload()
                    self.assertEqual(page.locator(".reader-badge-spin").first.evaluate(
                        "n=>getComputedStyle(n).animationName"), "none")
                    page.get_by_role("button", name="Enable decorative motion", exact=True).click()
                    page.emulate_media(reduced_motion="reduce")
                    self.assertEqual(page.locator(".reader-badge-spin").first.evaluate(
                        "n=>getComputedStyle(n).animationName"), "none")
                    page.emulate_media(reduced_motion="no-preference")
                page.goto(base + "read/Anthropic/Claude101/ROADMAP.html")
                page.locator(".source-note").evaluate("n=>n.scrollIntoView({block:'end'})")
                roadmap_badge = page.locator(".reader-badge-stage").first.bounding_box()
                self.assertGreaterEqual(roadmap_badge["y"], 0, (width, height, roadmap_badge))
                self.assertLessEqual(roadmap_badge["y"] + roadmap_badge["height"], height)
                self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
                page.goto(base + "read/docs/PRICING.html")
                self.assertEqual(page.locator("[data-reader-badge]").count(), 0)
                self.assertEqual(errors, [])
                context.close()
            context = browser.new_context(java_script_enabled=False)
            page = context.new_page()
            page.goto(base + "read/Anthropic/Claude101/README.html")
            self.assertTrue(page.locator(".reader-badge-stage img").is_visible())
            self.assertTrue(page.locator(".reader-badge-stage .artwork-fallback-label").is_visible())
            self.assertEqual(page.locator(".reader-badge-spin").count(), 0)
            context.close()
            browser.close()

    def test_physical_case_materials_camera_lid_and_safe_preview(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, _, report, _ = build_ui_preview(self)
        self.assertEqual(report["reviewed_entries"], 193)
        server = ThreadingHTTPServer(("127.0.0.1", 0),
                                     partial(QuietHandler, directory=str(fixture / "site" / "_site")),
                                     bind_and_activate=False)
        server.request_queue_size = 64
        server.server_bind()
        server.server_activate()
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        output = ROOT / os.environ["CABINET_SCREENSHOTS"] if os.environ.get("CABINET_SCREENSHOTS") else None
        if output:
            output.mkdir(parents=True, exist_ok=True)
        evidence = []
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width, theme in ((1280, "dark"), (390, "light"), (320, "dark")):
                evidence.append(check_single_view_cases(
                    self, browser, f"http://127.0.0.1:{server.server_port}/", width, theme, output))
                context = browser.new_context(viewport={"width": width, "height": 1000}, color_scheme=theme,
                                              reduced_motion="reduce")
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.on("console", lambda message: errors.append(message.text) if message.type == "error" else None)
                page.on("requestfailed", lambda request: errors.append(f"{request.url}: {request.failure}"))
                page.goto(f"http://127.0.0.1:{server.server_port}/collection.html")
                showroom = page.locator("[data-cabinet-showroom]")
                showroom.wait_for(state="visible")
                help_panel = page.locator("[data-collection-help]")
                self.assertIsNone(help_panel.get_attribute("open"))
                self.assertTrue(help_panel.locator(".collection-help-content").is_hidden())
                self.assertLessEqual(page.locator("main h1").bounding_box()["width"], 1)
                self.assertEqual(page.locator(".case-design").count(), 0)
                self.assertTrue(page.locator("[data-cabinet-material]").is_hidden())
                self.assertTrue(page.get_by_role("button", name="Reset view", exact=True).is_visible())
                self.assertIsNone(page.locator(".cabinet-view-controls").get_attribute("open"))
                self.assertIn("blur(", help_panel.locator("summary").evaluate(
                    "n=>getComputedStyle(n).backdropFilter"))
                help_button = help_panel.locator("summary")
                self.assertEqual(help_button.get_attribute("aria-label"), "Collection help")
                help_button.focus()
                help_button.press("Enter")
                self.assertTrue(help_panel.locator(".collection-help-content").is_visible())
                help_bounds = help_panel.locator(".collection-help-content").bounding_box()
                self.assertGreaterEqual(help_bounds["x"], 0)
                self.assertLessEqual(help_bounds["x"] + help_bounds["width"], width)
                help_button.press("Enter")
                self.assertTrue(help_panel.locator(".collection-help-content").is_hidden())
                self.assertEqual(page.locator("[data-cabinet-provider]").input_value(), "Azure")
                self.assertTrue(page.locator("[data-cabinet-earned]").is_checked())
                self.assertEqual(page.locator(".cabinet-pin").count(), 2)
                self.assertEqual(set(page.locator("[data-pin-id].pin-earned").evaluate_all(
                    "ns=>ns.map(n=>n.dataset.pinId)")),
                    {"microsoft-azure-fundamentals", "microsoft-azure-ai-fundamentals"})
                self.assertIsNone(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"))
                self.assertTrue(page.locator("[data-cabinet-lid]").is_hidden())
                if output:
                    showroom.screenshot(path=str(output / f"provider-cases-{width}-{theme}-recorded.png"))
                page.locator("[data-cabinet-earned]").uncheck()
                self.assertTrue(page.locator("[data-cabinet-single-view]").is_checked())
                self.assertEqual(page.locator(".cabinet-pin").count(), 50)
                self.assertTrue(page.locator("[data-cabinet-next]").is_hidden())
                page.locator("[data-cabinet-single-view]").uncheck()
                self.assertEqual(page.locator(".cabinet-pin").count(), 10)
                self.assertIn("not earned", page.locator("[data-cabinet-preview-note]").inner_text())
                if os.environ.get("QUIET_SCREENSHOTS"):
                    quiet_output = Path(os.environ["QUIET_SCREENSHOTS"])
                    quiet_output.mkdir(parents=True, exist_ok=True)
                    page.screenshot(path=str(quiet_output / f"quiet-collection-{width}.png"))
                page.locator("[data-cabinet-next]").click()
                self.assertEqual(page.locator(".cabinet-pin").count(), 10)
                self.assertEqual(page.locator("[data-cabinet-page]").inner_text(), "2 / 5")
                page.locator(".cabinet-pin").first.click()
                roadmap_link = page.get_by_role("link", name="View recommended roadmap", exact=True)
                self.assertTrue(roadmap_link.is_visible())
                provenance = page.locator("[data-cabinet-inspector] details")
                self.assertTrue(provenance.locator("p").is_hidden())
                provenance.locator("summary").click()
                self.assertTrue(provenance.locator("p").is_visible())
                provenance.locator("summary").click()
                roadmap = roadmap_link.get_attribute("href")
                self.assertEqual(page.request.get(f"http://127.0.0.1:{server.server_port}/{roadmap}").status, 200)
                page.locator("[data-cabinet-provider]").select_option("GitHub")
                self.assertEqual(page.locator(".cabinet-pin").count(), 5)
                page.locator(".cabinet-badge-art").evaluate_all("ns=>Promise.all(ns.map(n=>n.decode()))")
                physical = page.locator("[data-cabinet-case]").evaluate("""n=>({
                    transform:getComputedStyle(n).transform,
                    preserve:getComputedStyle(n).transformStyle,
                    walls:[...n.querySelectorAll('.cabinet-wall')].map(w=>getComputedStyle(w).transform),
                    velvet:getComputedStyle(n).getPropertyValue('--cabinet-velvet').trim(),
                    lid:getComputedStyle(n.querySelector('.cabinet-glass-lid')).transform
                })""")
                self.assertTrue(physical["transform"].startswith("matrix3d("))
                self.assertEqual(physical["preserve"], "preserve-3d")
                self.assertEqual(len(physical["walls"]), 4)
                self.assertTrue(all(value.startswith("matrix3d(") for value in physical["walls"]))
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
                frame = page.locator("[data-cabinet-stage]").bounding_box()
                for selector in (".cabinet-glass-lid", ".cabinet-wall-front"):
                    bounds = page.locator(selector).first.bounding_box()
                    self.assertGreaterEqual(bounds["x"], frame["x"] - 1, (width, selector, bounds))
                    self.assertGreaterEqual(bounds["y"], frame["y"] - 1, (width, selector, bounds))
                    self.assertLessEqual(bounds["x"] + bounds["width"], frame["x"] + frame["width"] + 1,
                                         (width, selector, bounds))
                    self.assertLessEqual(bounds["y"] + bounds["height"], frame["y"] + frame["height"] + 1,
                                         (width, selector, bounds))
                if output:
                    showroom.screenshot(path=str(output / f"provider-cases-{width}-{theme}-closed.png"))
                page.locator("[data-cabinet-lid]").click()
                self.assertEqual(page.locator("[data-cabinet-lid]").get_attribute("aria-pressed"), "false")
                self.assertNotEqual(physical["lid"], page.locator(".cabinet-glass-lid").first.evaluate(
                    "n=>getComputedStyle(n).transform"))
                self.assertTrue(page.locator(".cabinet-badge-art").first.is_visible())
                if output:
                    showroom.screenshot(path=str(output / f"provider-cases-{width}-{theme}-open.png"))
                page.locator(".cabinet-view-controls > summary").click()
                page.locator("[data-cabinet-turn]").focus()
                page.locator("[data-cabinet-turn]").press("End")
                self.assertNotEqual(physical["transform"], page.locator("[data-cabinet-case]").evaluate(
                    "n=>getComputedStyle(n).transform"))
                page.locator("[data-cabinet-reset]").click()
                self.assertEqual(page.locator("[data-cabinet-turn]").input_value(), "-12")
                page.locator("[data-cabinet-stage]").scroll_into_view_if_needed()
                stage = page.locator("[data-cabinet-stage]").bounding_box()
                drag_y = stage["y"] + stage["height"] * .7
                before_drag = page.locator("[data-cabinet-case]").evaluate("n=>getComputedStyle(n).transform")
                page.mouse.move(stage["x"] + 4, drag_y)
                page.mouse.down()
                page.mouse.move(stage["x"] + 48, drag_y, steps=4)
                page.mouse.up()
                self.assertNotEqual(page.locator("[data-cabinet-case]").evaluate(
                    "n=>getComputedStyle(n).transform"), before_drag)
                page.locator("[data-cabinet-reset]").click()
                page.locator(".cabinet-view-controls > summary").click()
                page.locator("[data-cabinet-earned]").check()
                self.assertEqual(page.locator(".cabinet-pin").count(), 0)
                self.assertIn("No recorded badges", page.locator(".cabinet-empty").inner_text())
                page.locator("[data-cabinet-earned]").uncheck()
                page.locator("[data-cabinet-provider]").select_option("Azure")
                self.assertEqual(page.locator(".cabinet-pin").count(), 10)
                first = page.locator(".cabinet-pin").first.get_attribute("data-cabinet-pin")
                page.locator("[data-cabinet-next]").click()
                self.assertNotEqual(first, page.locator(".cabinet-pin").first.get_attribute("data-cabinet-pin"))
                self.assertEqual(page.locator("[data-cabinet-page]").inner_text(), "2 / 5")
                page.locator(".cabinet-pin").first.click()
                self.assertEqual(errors, [])
                self.assertTrue(page.locator("[data-cabinet-inspector] .pin-title").is_visible(),
                                page.locator("[data-cabinet-inspector]").evaluate("n=>n.outerHTML"))
                self.assertTrue(page.get_by_role("link", name="View recommended roadmap", exact=True).is_visible())
                roadmap = page.get_by_role("link", name="View recommended roadmap", exact=True).get_attribute("href")
                self.assertEqual(page.request.get(f"http://127.0.0.1:{server.server_port}/{roadmap}").status, 200)
                colors, forms, shapes, openings = [], [], [], set()
                for provider in page.locator("[data-cabinet-provider] option").evaluate_all("ns=>ns.map(n=>n.value)"):
                    page.locator("[data-cabinet-provider]").select_option(provider)
                    form = showroom.get_attribute("data-cabinet-form")
                    forms.append(form)
                    shapes.append(page.locator("[data-cabinet-case]").evaluate("""n=>[
                        getComputedStyle(n.parentElement).aspectRatio,
                        getComputedStyle(n).getPropertyValue('--cabinet-depth'),
                        getComputedStyle(n).getPropertyValue('--cabinet-radius'),
                        getComputedStyle(n).getPropertyValue('--cabinet-contour'),
                        [...n.querySelectorAll('.cabinet-architecture i')].filter(e=>getComputedStyle(e).display!=='none')
                            .map(e=>e.className).join(',')
                    ].join('|')"""))
                    colors.append(page.locator("[data-cabinet-case]").evaluate(
                        "n=>getComputedStyle(n).getPropertyValue('--cabinet-velvet').trim()"))
                    stage_bounds = page.locator("[data-cabinet-stage]").bounding_box()
                    bounds = page.locator("[data-cabinet-case]").bounding_box()
                    pivot = page.locator(".cabinet-orbit").bounding_box()
                    self.assertAlmostEqual(pivot["x"] + pivot["width"] / 2,
                                           stage_bounds["x"] + stage_bounds["width"] / 2, delta=1)
                    self.assertAlmostEqual(pivot["y"] + pivot["height"] / 2,
                                           stage_bounds["y"] + stage_bounds["height"] / 2, delta=1)
                    with self.subTest(width=width, provider=provider, state="closed"):
                        self.assertGreaterEqual(bounds["x"], stage_bounds["x"] - 1, bounds)
                        self.assertGreaterEqual(bounds["y"], stage_bounds["y"] - 1, bounds)
                        self.assertLessEqual(bounds["x"] + bounds["width"],
                                             stage_bounds["x"] + stage_bounds["width"] + 1, bounds)
                        self.assertLessEqual(bounds["y"] + bounds["height"],
                                             stage_bounds["y"] + stage_bounds["height"] + 1, bounds)
                    if output and width == 1280:
                        page.locator(".cabinet-badge-art").evaluate_all("ns=>Promise.all(ns.map(n=>n.decode()))")
                        showroom.screenshot(path=str(output / f"provider-{form}.png"))
                    mark = page.locator("[data-cabinet-glass-mark]")
                    self.assertLess(float(mark.evaluate("n=>getComputedStyle(n).opacity")), .1)
                    for pane in page.locator(".cabinet-glass-pane").all():
                        self.assertEqual(pane.evaluate(
                            "n=>getComputedStyle(n).backdropFilter"), "none")
                        self.assertEqual(pane.evaluate(
                            "n=>getComputedStyle(n).filter"), "none")
                    logo = page.locator(f'[data-case-provider="{provider}"] .case-plaque-logo img')
                    if logo.count():
                        self.assertEqual(mark.locator("img").get_attribute("src"), logo.get_attribute("src"))
                    opening = showroom.get_attribute("data-cabinet-opening")
                    openings.add(opening)
                    # The detachable shroud has separate phone/desktop framing checks.
                    if opening not in ("fixed", "slide-left"):
                        closed_transform = page.locator(".cabinet-glass-lid").first.evaluate(
                            "n=>getComputedStyle(n).transform")
                        page.locator("[data-cabinet-lid]").click()
                        self.assertNotEqual(closed_transform, page.locator(".cabinet-glass-lid").first.evaluate(
                            "n=>getComputedStyle(n).transform"))
                        open_frame = page.locator("[data-cabinet-stage]").bounding_box()
                        pivot = page.locator(".cabinet-orbit").bounding_box()
                        self.assertAlmostEqual(pivot["x"] + pivot["width"] / 2,
                                               open_frame["x"] + open_frame["width"] / 2, delta=1)
                        self.assertAlmostEqual(pivot["y"] + pivot["height"] / 2,
                                               open_frame["y"] + open_frame["height"] / 2, delta=1)
                        for leaf in page.locator(".cabinet-glass-lid:visible,.cabinet-wall-front:visible").all():
                            glass = leaf.bounding_box()
                            with self.subTest(width=width, provider=provider, state="open"):
                                self.assertGreaterEqual(glass["x"], open_frame["x"] - 1, glass)
                                self.assertGreaterEqual(glass["y"], open_frame["y"] - 1, glass)
                                self.assertLessEqual(glass["x"] + glass["width"],
                                                     open_frame["x"] + open_frame["width"] + 1, glass)
                                self.assertLessEqual(glass["y"] + glass["height"],
                                                     open_frame["y"] + open_frame["height"] + 1, glass)
                        if output and width == 1280:
                            showroom.screenshot(path=str(output / f"opened-{form}.png"))
                        page.locator("[data-cabinet-lid]").click()
                self.assertEqual(len(colors), 26)
                self.assertEqual(len(set(colors)), 26)
                self.assertEqual(len(set(forms)), 26)
                self.assertEqual(len(set(shapes)), 26)
                self.assertGreaterEqual(len(openings), 7)
                self.assertIsNone(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"))
                self.assertEqual(errors, [])
                page.locator("[data-cabinet-provider]").select_option("GitHub")
                recorded = page.locator(".cabinet-pin").first.get_attribute("data-cabinet-pin")
                raw = json.dumps({"schema_version": 2, "earned": [recorded]})
                page.evaluate("raw=>localStorage.setItem('certzdesk.collection.v2',raw)", raw)
                page.reload()
                page.locator("[data-cabinet-showroom]").wait_for(state="visible")
                self.assertEqual(page.locator("[data-cabinet-provider]").input_value(), "GitHub")
                self.assertTrue(page.locator("[data-cabinet-earned]").is_checked())
                self.assertEqual(page.locator(".cabinet-pin").count(), 1)
                self.assertEqual(page.locator(".cabinet-pin-record").inner_text(), "Recorded")
                self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
                page.evaluate("CertzCollection.setDemo('Azure')")
                page.locator("[data-cabinet-provider]").select_option("Azure")
                self.assertEqual(page.locator(".cabinet-pin").count(), 0)
                self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
                evidence.append({"width": width, "theme": theme, "materials": physical,
                                 "unique_velvets": len(set(colors)), "unchanged_achievements": True})
                context.close()
            context = browser.new_context(java_script_enabled=False)
            page = context.new_page()
            page.goto(f"http://127.0.0.1:{server.server_port}/collection.html")
            self.assertFalse(page.locator("[data-cabinet-showroom]").is_visible())
            self.assertEqual(page.locator("[data-pin-id]").count(), 193)
            browser.close()
        if output:
            (output / "cabinet-evidence.json").write_text(json.dumps(evidence, indent=2), encoding="utf-8")


    def test_free_case_orbit_full_turns_touch_pan_zoom_and_centering(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, _, _, _ = build_ui_preview(self)
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width in (1280, 390, 320):
                context = browser.new_context(viewport={"width": width, "height": 1000},
                                              reduced_motion="reduce", has_touch=True)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}/collection.html")
                page.locator("[data-cabinet-earned]").uncheck()
                page.locator("[data-cabinet-provider]").select_option("OpenAI")
                stage, model = page.locator("[data-cabinet-stage]"), page.locator("[data-cabinet-case]")
                matrix = lambda: model.evaluate("n=>Array.from(new DOMMatrixReadOnly(getComputedStyle(n).transform).toFloat64Array())")
                stage.focus()
                initial = matrix()
                for key, component in (("ArrowRight", 10), ("ArrowDown", 10), ("Shift+ArrowRight", 0)):
                    stage.press("Home")
                    samples = []
                    for _ in range(24):
                        stage.press(key)
                        samples.append(matrix()[component])
                    self.assertLess(min(samples), -.8, (width, key))
                    for actual, expected in zip(matrix(), initial):
                        self.assertAlmostEqual(actual, expected, places=4)
                stage.press("Home")
                stage.scroll_into_view_if_needed()
                bounds = stage.bounding_box()
                body = model.bounding_box()
                self.assertLess(abs(body["x"] + body["width"] / 2 - bounds["x"] - bounds["width"] / 2),
                                bounds["width"] * .05)
                self.assertLess(abs(body["y"] + body["height"] / 2 - bounds["y"] - bounds["height"] / 2),
                                bounds["height"] * .05)
                if os.environ.get("FREE_CAMERA_SCREENSHOTS"):
                    destination = Path(os.environ["FREE_CAMERA_SCREENSHOTS"])
                    destination.mkdir(parents=True, exist_ok=True)
                    page.locator("[data-cabinet-showroom]").screenshot(path=str(destination / f"free-camera-{width}.png"))
                x, y = bounds["x"] + bounds["width"] * .16, bounds["y"] + bounds["height"] * .82
                page.mouse.move(x, y)
                page.mouse.down()
                page.mouse.move(x + 75, y - 100, steps=12)
                page.mouse.up()
                self.assertNotEqual(matrix(), initial)
                stage.press("Home")
                for right_button in (False, True):
                    page.mouse.move(x, y)
                    if not right_button:
                        page.keyboard.down("Shift")
                    page.mouse.down(button="right" if right_button else "left")
                    page.mouse.move(x + 25, y - 20, steps=6)
                    page.mouse.up(button="right" if right_button else "left")
                    if not right_button:
                        page.keyboard.up("Shift")
                    self.assertGreater(page.locator(".cabinet-orbit").evaluate(
                        "n=>new DOMMatrixReadOnly(getComputedStyle(n).transform).m41"), 20)
                    stage.press("Home")
                page.mouse.wheel(0, -180)
                page.wait_for_function("document.querySelector('[data-cabinet-zoom]').value > 100")
                stage.press("Home")
                stage.press("+")
                self.assertEqual(page.locator("[data-cabinet-zoom]").input_value(), "110")
                stage.press("Home")
                cdp = context.new_cdp_session(page)
                def touch(kind, points):
                    cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [
                        {"id": index, "x": px, "y": py} for index, (px, py) in enumerate(points)]})
                touch("touchStart", [(x, y)])
                touch("touchMove", [(x, y - 85)])
                touch("touchEnd", [])
                self.assertNotEqual(matrix(), initial)
                stage.press("Home")
                touch("touchStart", [(x, y), (x + 65, y)])
                touch("touchMove", [(x + 5, y - 15), (x + 100, y - 15)])
                touch("touchEnd", [])
                self.assertGreater(float(page.locator("[data-cabinet-zoom]").input_value()), 100)
                pan = page.locator(".cabinet-orbit").evaluate(
                    "n=>({x:new DOMMatrixReadOnly(getComputedStyle(n).transform).m41,y:new DOMMatrixReadOnly(getComputedStyle(n).transform).m42})")
                self.assertGreater(pan["x"], 10)
                self.assertLess(pan["y"], -10)
                reset = page.get_by_role("button", name="Reset view", exact=True)
                self.assertIsNone(page.locator(".cabinet-view-controls").get_attribute("open"))
                reset.focus()
                reset.press("Enter")
                self.assertEqual(matrix(), initial)
                self.assertEqual(page.locator("[data-cabinet-zoom]").input_value(), "100")
                self.assertEqual(page.locator(".cabinet-orbit").evaluate(
                    "n=>{const m=new DOMMatrixReadOnly(getComputedStyle(n).transform);return [m.m41,m.m42]}"),
                    [0, 0])
                self.assertEqual(page.locator("[data-cabinet-provider]").input_value(), "OpenAI")
                self.assertFalse(page.locator("[data-cabinet-earned]").is_checked())
                self.assertIsNone(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"))
                self.assertEqual(errors, [])
                context.close()
            browser.close()

    def test_metallic_shimmer_pixels_masks_pause_and_reduced_motion(self):
        from PIL import Image, ImageChops, ImageDraw
        from playwright.sync_api import sync_playwright
        fixture, _, _, _ = build_ui_preview(self)
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        output = Path(os.environ["SHIMMER_SCREENSHOTS"]) if os.environ.get("SHIMMER_SCREENSHOTS") else None
        if output:
            output.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width, theme in ((1280, "light"), (390, "dark"), (320, "light")):
                context = browser.new_context(viewport={"width": width, "height": 1000}, color_scheme=theme)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}/collection.html")
                self.assertEqual(page.locator(".cabinet-badge-surface").count(), 2)
                page.locator("[data-cabinet-earned]").uncheck()
                pin = page.locator(".cabinet-pin").first
                surface = pin.locator(".cabinet-badge-surface")
                art = pin.locator("img").get_attribute("src")
                reflection = lambda node: node.evaluate("""n=>({
                    name:getComputedStyle(n,'::after').animationName,
                    state:getComputedStyle(n,'::after').animationPlayState,
                    delay:getComputedStyle(n,'::after').animationDelay,
                    mask:getComputedStyle(n,'::after').maskImage,
                    pointer:getComputedStyle(n,'::after').pointerEvents
                })""")
                style = reflection(surface)
                self.assertEqual(style["name"], "badge-shimmer")
                self.assertEqual(style["state"], "running")
                self.assertEqual(style["pointer"], "none")
                self.assertIn(art, style["mask"])
                self.assertNotEqual(style["delay"], reflection(page.locator(".cabinet-badge-surface").nth(1))["delay"])
                pin_frames = []
                surface.evaluate("n=>n.getAnimations({subtree:true}).forEach(a=>a.pause())")
                for time in (0, 8500):
                    surface.evaluate("""(n,time)=>n.getAnimations({subtree:true}).find(
                        a=>a.animationName==='badge-shimmer').currentTime=time""", time)
                    page.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                    pin_frames.append(Image.open(BytesIO(pin.screenshot())).convert("RGB"))
                self.assertGreater(sum(ImageChops.difference(*pin_frames).convert("L").histogram()[1:]), 20)
                if output:
                    page.locator("[data-cabinet-showroom]").screenshot(
                        path=str(output / f"shimmer-case-{width}-{theme}.png"))
                pin.click()
                viewer = page.locator("[data-cabinet-inspection]")
                self.assertTrue(viewer.is_visible())
                self.assertEqual(reflection(surface)["state"], "paused")
                page.locator("[data-cabinet-lift]").evaluate("n=>Promise.all(n.getAnimations().map(a=>a.finished))")
                page.locator(".badge-face-art").evaluate("n=>n.decode()")
                page.locator("[data-cabinet-front]").click()
                front, back = page.locator(".badge-front"), page.locator(".badge-back")
                for face in (front, back):
                    self.assertEqual(reflection(face)["name"], "badge-shimmer")
                    self.assertIn(art, face.evaluate("n=>getComputedStyle(n).maskImage"))
                viewer.evaluate("n=>n.getAnimations({subtree:true}).forEach(a=>a.pause())")
                frames = []
                for time in (0, 8500):
                    front.evaluate("""(n,time)=>n.getAnimations({subtree:true}).find(
                        a=>a.animationName==='badge-shimmer').currentTime=time""", time)
                    page.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                    frames.append(Image.open(BytesIO(front.screenshot())).convert("RGB"))
                self.assertGreater(sum(ImageChops.difference(*frames).convert("L").histogram()[1:]), 500)
                if output:
                    sheet = Image.new("RGB", (frames[0].width * 2, frames[0].height + 32), "#142235")
                    draw = ImageDraw.Draw(sheet)
                    for index, frame in enumerate(frames):
                        x = index * frame.width
                        sheet.paste(frame, (x, 32))
                        draw.text((x + 8, 8), "Rest" if not index else "Passing reflection", fill="white")
                    sheet.save(output / f"shimmer-{width}-{theme}.png")
                    viewer.screenshot(path=str(output / f"shimmer-inspection-{width}-{theme}.png"))
                page.get_by_role("button", name="Pause decorative motion", exact=True).click()
                self.assertEqual(reflection(front)["name"], "none")
                page.reload()
                page.locator("[data-cabinet-earned]").uncheck()
                self.assertEqual(reflection(page.locator(".cabinet-badge-surface").first)["name"], "none")
                page.locator(".cabinet-pin").first.click()
                page.get_by_role("button", name="Enable decorative motion", exact=True).click()
                self.assertEqual(reflection(page.locator(".badge-front"))["name"], "badge-shimmer")
                page.locator("[data-cabinet-auto]").click()
                self.assertEqual(reflection(page.locator(".badge-front"))["state"], "paused")
                page.locator("[data-cabinet-auto]").click()
                self.assertEqual(reflection(page.locator(".badge-front"))["state"], "running")
                page.emulate_media(reduced_motion="reduce")
                self.assertEqual(reflection(page.locator(".badge-front"))["name"], "none")
                page.locator("[data-cabinet-auto]").click()
                self.assertEqual(reflection(page.locator(".badge-front"))["name"], "none")
                page.emulate_media(reduced_motion="no-preference")
                self.assertEqual(reflection(page.locator(".badge-front"))["name"], "badge-shimmer")
                self.assertEqual(page.locator(".badge-face-art").get_attribute("src"), art)
                self.assertIsNone(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"))
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
                self.assertEqual(errors, [])
                context.close()
            browser.close()

    def test_free_banner_information_merges_into_library_help(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, _, _, _ = build_ui_preview(self)
        server = PreviewServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            try:
                for width, theme in ((320, "dark"), (1280, "light")):
                    check_merged_free_help(
                        self, browser, f"http://127.0.0.1:{server.server_port}/", width, theme)
            finally:
                browser.close()

    def test_provider_tinted_reverses_across_case_library_and_readers(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, _, _, _ = build_ui_preview(self)
        server = PreviewServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            try:
                for width, theme in ((390, "light"), (1280, "dark")):
                    check_provider_metal_backs(
                        self, browser, f"http://127.0.0.1:{server.server_port}/", width, theme)
            finally:
                browser.close()

    def test_lifted_badge_front_back_motion_drag_and_unchanged_records(self):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Optional local Playwright unavailable")
        fixture, _, _, _ = build_ui_preview(self)
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), partial(QuietHandler, directory=str(fixture / "site" / "_site")))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        output = ROOT / os.environ["BADGE_SCREENSHOTS"] if os.environ.get("BADGE_SCREENSHOTS") else None
        if output:
            output.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=str(EDGE), headless=True)
            for width, motion in ((1280, "no-preference"), (390, "reduce"), (320, "reduce")):
                context = browser.new_context(viewport={"width": width, "height": 1000}, reduced_motion=motion)
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}/collection.html")
                page.locator("[data-cabinet-earned]").uncheck()
                pin = page.locator(".cabinet-pin").first
                identity = pin.get_attribute("data-cabinet-pin")
                source = pin.locator("img").get_attribute("src")
                pin.click()
                viewer, spin = page.locator("[data-cabinet-inspection]"), page.locator("[data-cabinet-spin]")
                self.assertTrue(viewer.is_visible())
                page.locator("[data-cabinet-lift]").evaluate("n=>Promise.all(n.getAnimations().map(a=>a.finished))")
                page.locator(".badge-face-art").evaluate("n=>n.decode()")
                self.assertEqual(page.locator(".badge-face-art").get_attribute("src"), source)
                self.assertEqual(page.locator(".badge-edge").count(), 9)
                self.assertIn("reverse is illustrative", viewer.inner_text())
                self.assertEqual(page.locator("[data-cabinet-return]").evaluate("n=>n===document.activeElement"), True)
                style = spin.evaluate("""n=>({preserve:getComputedStyle(n).transformStyle,
                    mask:getComputedStyle(n.querySelector('.badge-back')).maskImage,
                    faces:[...n.querySelectorAll('.badge-face')].map(e=>getComputedStyle(e).backfaceVisibility),
                    duration:getComputedStyle(n).animationDuration,
                    state:getComputedStyle(n).animationPlayState})""")
                self.assertEqual(style["preserve"], "preserve-3d")
                self.assertIn(source, style["mask"])
                self.assertEqual(style["faces"], ["hidden", "hidden"])
                self.assertEqual(style["duration"], "28s")
                self.assertEqual(style["state"], "paused" if motion == "reduce" else "running")
                if motion == "no-preference":
                    spin.evaluate("n=>{n.getAnimations()[0].currentTime=14000}")
                    page.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                    self.assertLess(spin.evaluate("n=>new DOMMatrixReadOnly(getComputedStyle(n).transform).m33"), 0)
                if motion == "reduce":
                    page.locator("[data-cabinet-auto]").click()
                    self.assertEqual(spin.evaluate("n=>getComputedStyle(n).animationPlayState"), "running")
                page.locator("[data-cabinet-auto]").click()
                self.assertEqual(spin.evaluate("n=>getComputedStyle(n).animationPlayState"), "paused")
                page.locator("[data-cabinet-back]").click()
                self.assertEqual(page.locator("[data-cabinet-rotation]").input_value(), "180")
                self.assertLess(spin.evaluate("n=>new DOMMatrixReadOnly(getComputedStyle(n).transform).m33"), 0)
                if output:
                    viewer.screenshot(path=str(output / f"badge-{width}-back.png"))
                page.locator("[data-cabinet-side]").click()
                profile = spin.evaluate("""n=>{
                    const extent=part=>{
                        const walls=[...n.querySelectorAll(part+' i')].map(e=>e.getBoundingClientRect());
                        return {top:Math.min(...walls.map(r=>r.top)), bottom:Math.max(...walls.map(r=>r.bottom))};
                    };
                    const matrix=part=>new DOMMatrix(getComputedStyle(n.querySelector(part)).transform);
                    const back=n.querySelector('.badge-back').getBoundingClientRect().top;
                    const rod=extent('.pin-needle').bottom;
                    const support=(post,head)=>post.bottom>=back && post.top<=head.bottom && head.top<=rod;
                    return {gap:back-rod, size:Math.min(n.offsetWidth,n.offsetHeight),
                        jointOffset:matrix('.pin-needle').m43-matrix('.pin-barrel').m43,
                        hookPitch:matrix('.pin-catch').m23,
                        left:support(extent('.pin-hinge'),extent('.pin-barrel')),
                        right:support(extent('.pin-socket'),extent('.pin-catch'))};
                }""")
                self.assertGreater(profile["gap"], profile["size"] * .025)
                self.assertTrue(profile["left"] and profile["right"], profile)
                self.assertAlmostEqual(profile["jointOffset"], 0, delta=.1)
                self.assertLess(profile["hookPitch"], -.3)
                if output:
                    viewer.screenshot(path=str(output / f"badge-{width}-side.png"))
                page.locator("[data-cabinet-front]").click()
                self.assertGreater(spin.evaluate("n=>new DOMMatrixReadOnly(getComputedStyle(n).transform).m33"), 0)
                if output:
                    viewer.screenshot(path=str(output / f"badge-{width}-front.png"))
                presentation = page.locator("[data-cabinet-presentation]").bounding_box()
                x, y = presentation["x"] + presentation["width"] / 2, presentation["y"] + presentation["height"] / 2
                page.mouse.move(x, y)
                page.mouse.down()
                page.mouse.move(x + 55, y, steps=4)
                page.mouse.up()
                self.assertGreater(float(page.locator("[data-cabinet-rotation]").input_value()), 20)
                self.assertEqual(page.locator("[data-cabinet-turn]").input_value(), "-12")
                page.locator("[data-cabinet-rotation]").focus()
                page.locator("[data-cabinet-rotation]").press("Home")
                self.assertEqual(page.locator("[data-cabinet-rotation]").input_value(), "-180")
                self.assertTrue(page.get_by_role("link", name="View recommended roadmap", exact=True).is_visible())
                self.assertIsNone(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"))
                page.keyboard.press("Escape")
                self.assertTrue(viewer.is_hidden())
                self.assertEqual(page.evaluate("document.activeElement.dataset.cabinetPin"), identity)
                pin.click()
                page.locator("[data-cabinet-single-view]").uncheck()
                page.locator("[data-cabinet-next]").click()
                self.assertTrue(viewer.is_hidden())
                page.locator(".cabinet-pin").first.click()
                page.locator("[data-cabinet-provider]").select_option("GitHub")
                self.assertTrue(viewer.is_hidden())
                recorded = page.locator(".cabinet-pin").first.get_attribute("data-cabinet-pin")
                raw = json.dumps({"schema_version": 2, "earned": [recorded]})
                page.evaluate("raw=>localStorage.setItem('certzdesk.collection.v2',raw)", raw)
                page.reload()
                page.locator(".cabinet-pin").click()
                page.locator("[data-cabinet-back]").click()
                self.assertEqual(page.evaluate("localStorage.getItem('certzdesk.collection.v2')"), raw)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"))
                self.assertEqual(errors, [])
                context.close()
            browser.close()


if __name__ == "__main__":
    unittest.main()
