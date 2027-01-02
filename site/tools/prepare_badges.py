"""Validate offline, exact-ID artwork and explicitly requested original study fallbacks.

The registry is keyed by stable catalogue ID, not shared guide directory. Maintenance
is local only; public discovery URLs are not redistribution permission.
"""

import argparse
from collections import defaultdict, deque
import hashlib
from io import BytesIO
from html import unescape
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "site" / "badges"
REGISTRY = ROOT / "site" / "data" / "badge-artwork.json"
PROVENANCE = ART / "provenance.json"
MAX_ASSET_BYTES = 2 * 1024 * 1024
KINDS = {"issuer-art", "user-supplied", "study-fallback", "unavailable"}
STATUSES = {"verified", "unresolved", "no-badge"}
STUDY_EDITS = {
    "Anthropic": ("anthropic", "redraw"),
    "Hugging Face": ("huggingface", "redraw"),
    "Neo4j": ("neo4j", "redraw"),
    "Redis": ("redis", "redraw"),
    "Oracle": ("oracle", "redraw"),
    "AWS": ("aws", "redraw"),
    "Google": ("google", "inset"),
}
STUDY_MARKS = {
    "Anthropic": ("site/course-brand/anthropic-profiles.png", "635bc6b1d76d33762b63e13efc8f363b7739bcbe44bde0ae79800b04d9b0426b"),
    "Hugging Face": ("site/course-brand/hf-logo-512.png", "2cca63044fcf5633790dbc70a56fbfa1e6ace45877502db8a289fb107c7911df"),
    "AWS": ("site/badges/provider-aws-user-reference.png", "06e881d700d2780ec1d8bbf4774c384bae7e58a5fe42675a6c6b4622c80192c0"),
}


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root=ROOT):
    release = json.loads((root / "site" / "data" / "catalogue-release.json").read_text("utf-8"))
    excluded = {e["id"] for e in release["deferred_credentials"]}
    grouped = defaultdict(list)
    seen = set()
    for manifest in release["manifests"]:
        for entry in json.loads((root / manifest).read_text("utf-8"))["credentials"]:
            relative = PurePosixPath(entry["roadmap"])
            if (relative.is_absolute() or ".." in relative.parts
                    or "\\" in str(relative) or relative.name != "README.md"):
                raise ValueError(f"Unsafe credential roadmap: {relative}")
            if entry["id"] in seen:
                raise ValueError(f"Duplicate credential ID: {entry['id']}")
            seen.add(entry["id"])
            grouped[str(relative.parent)].append(entry)
    if not excluded <= seen:
        raise ValueError("Deferred credential missing from release")
    return dict(sorted(grouped.items())), excluded


def public_source(source):
    try:
        parsed = urlsplit(source)
        return (parsed.scheme == "https" and bool(parsed.hostname)
                and parsed.port in (None, 443) and not parsed.username
                and not parsed.password and not parsed.query
                and not any(ord(c) < 33 for c in source))
    except (ValueError, TypeError):
        return False


def validate_svg(data):
    if len(data) > MAX_ASSET_BYTES or b"<!doctype" in data.lower() or b"<!entity" in data.lower():
        raise ValueError("Oversized SVG or forbidden declaration")
    tree = ET.fromstring(data)
    if tree.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Not an SVG document")
    for node in tree.iter():
        tag = node.tag.rsplit("}", 1)[-1].lower()
        if tag in {"script", "foreignobject", "image", "iframe", "object", "embed",
                   "audio", "video", "a", "set"} or tag.startswith("animate"):
            raise ValueError("SVG contains active or embedded content")
        for key, value in node.attrib.items():
            local = key.rsplit("}", 1)[-1].lower()
            if local.startswith("on") or (local in {"href", "src"} and not value.startswith("#")):
                raise ValueError("SVG event handler or external reference")
    content = data.decode("utf-8")
    if "\\" in content or re.search(r"@import|@font-face|(?:https?:)?//(?!www\.w3\.org)", content, re.I):
        raise ValueError("SVG remote content")
    for reference in re.findall(r"url\s*\((.*?)\)", content, re.I):
        if not reference.strip(" '\"").startswith("#"):
            raise ValueError("SVG external paint reference")
    return tree


def validate_raster(data, require_alpha=True):
    from PIL import Image
    with Image.open(BytesIO(data)) as image:
        image.verify()
    with Image.open(BytesIO(data)) as image:
        if image.width * image.height > 16_000_000:
            raise ValueError("Oversized artwork dimensions")
        alpha = image.convert("RGBA").getchannel("A")
        if require_alpha and (alpha.getextrema()[0] != 0 or alpha.getbbox() is None):
            raise ValueError("Badge requires a nonempty transparent silhouette")


def sticker(image, threshold=240, cutline=0, padding=0, crop=True):
    """Remove edge-connected near-white only; retain enclosed white and exact contour.

    No dilation, backing, redrawing or generated cutline is permitted.
    """
    from PIL import Image
    if cutline or padding:
        raise ValueError("Added outlines or padding would change the original silhouette")
    image = image.convert("RGBA")
    width, height = image.size
    if not width or not height or width * height > 16_000_000:
        raise ValueError("Invalid or oversized sticker input")
    pixels = image.load()
    seen = bytearray(width * height)
    queue = deque()

    def enqueue(x, y):
        index = y * width + x
        if seen[index]:
            return
        seen[index] = 1
        r, g, b, a = pixels[x, y]
        if a <= 8 or (min(r, g, b) >= threshold and max(r, g, b) - min(r, g, b) <= 16):
            queue.append((x, y))

    for x in range(width):
        enqueue(x, 0)
        enqueue(x, height - 1)
    for y in range(height):
        enqueue(0, y)
        enqueue(width - 1, y)
    while queue:
        x, y = queue.popleft()
        r, g, b, _ = pixels[x, y]
        pixels[x, y] = (r, g, b, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < width and 0 <= ny < height:
                enqueue(nx, ny)
    box = image.getbbox()
    if box is None:
        raise ValueError("Sticker input contains no foreground")
    return image.crop(box) if crop else image


def expected_registry(grouped, excluded):
    """The reviewed ID registry is authoritative; never guess from names or folders."""
    return json.loads(REGISTRY.read_text("utf-8")), {}


def validate_azure_shield(asset, details):
    """Individual renders supersede the atlas crops, not the shared issuer reference."""
    match = re.fullmatch(r"site/badges/azure-applied-([a-z0-9-]+)-study\.png", asset)
    ids = details.get("credential_ids")
    if (not match or not isinstance(ids, list) or len(ids) != 1
            or not isinstance(ids[0], str) or not ids[0].startswith("microsoft-applied-skills-")):
        raise ValueError("Azure study shield requires one Applied Skill")
    expected = {"tool": "site/tools/render_azure_study.py", "topic": match[1], "supersampling": 4}
    review = details.get("applied_skills_design_review", {})
    if (details.get("generation") != expected or details.get("dimensions") != [432, 456]
            or not re.fullmatch(r"[0-9a-f]{64}", details.get("source_sha256", ""))
            or details.get("visual_review") != "reviewed-study-shields-light-and-dark"
            or review.get("unofficial") is not True or review.get("certification_stars") is not False
            or not review.get("topic_label") or not review.get("distinctive_icon")):
        raise ValueError("Azure study shield requires a reviewed render and a non-tier topic")
    previous = details.get("supersedes", {})
    original = details.get("replaces", {}).get("registry", {})
    if (previous.get("asset") != asset or previous.get("generation", {}).get("tool") != "image_generation"
            or not re.fullmatch(r"[0-9a-f]{40}", previous.get("source_commit", ""))
            or not re.fullmatch(r"[0-9a-f]{64}", previous.get("sha256", ""))
            or previous.get("sha256") == details.get("sha256")
            or original.get("reference_tier") != "applied-skills"
            or original.get("shared_reference") is not True):
        raise ValueError("Azure study shield requires its earlier raster and issuer reference")


def validate_study_edit(asset, details):
    """Separate an original face redesign from a lettering-only edit of a reviewed print."""
    profile = details["original_design"].get("provider_profile")
    recipe, operation = STUDY_EDITS.get(profile, (None, None))
    ids = details.get("credential_ids", [])
    if (not recipe or not isinstance(ids, list) or len(ids) != 1
            or not isinstance(ids[0], str) or not ids[0].startswith(recipe + "-")
            or asset != f"site/badges/{ids[0]}-study.png"
            or details.get("generation") != {"tool": f"site/tools/study_pins/{recipe}.py", "operation": operation}
            or not re.fullmatch(r"[0-9a-f]{64}", details.get("source_sha256", ""))
            or details.get("visual_review") != "reviewed-study-face-and-insets"):
        raise ValueError("Invalid provider study artwork recipe or scope")
    basis = details.get("style_review", {}).get("reference_basis")
    expected_basis = {
        "AWS": "user-supplied-family",
        "Hugging Face": "completion-certificate-not-standalone-badge",
    }.get(profile, "provider-brand-adaptation-no-exact-badge-reference")
    if not basis or (operation == "redraw" and basis != expected_basis):
        raise ValueError("Do not redraw an issuer badge or a reference-family replica")
    if profile == "Anthropic" and not ids[0].startswith("anthropic-claude-certified-"):
        raise ValueError("The supplied Anthropic artwork is for exam studies, not Claude Academy")
    if profile in STUDY_MARKS:
        path, digest = STUDY_MARKS[profile]
        if details.get("identity_mark") != {"asset": path, "sha256": digest}:
            raise ValueError("Provider identity must match the approved mark")
    # Render from the immediate predecessor, but check crop bounds on the original
    # sheet. A lettering inset must never be applied to an already edited print.
    current = details
    seen = {details.get("sha256")}
    while True:
        previous = current.get("previous_raster")
        if (not isinstance(previous, dict)
                or not re.fullmatch(r"[0-9a-f]{40}", previous.get("source_commit", ""))
                or not re.fullmatch(r"[0-9a-f]{64}", previous.get("sha256", ""))
                or previous["sha256"] in seen
                or (operation == "inset" and previous.get("dimensions") != current.get("dimensions"))):
            raise ValueError("Study edits require the previous print and padding must preserve its size")
        if "previous_raster" not in previous:
            return previous
        if (operation != "redraw" or previous.get("generation") != details["generation"]
                or previous.get("identity_mark") != details.get("identity_mark")
                or previous.get("visual_review") != "reviewed-study-face-and-insets"
                or not isinstance(previous.get("dimensions"), list) or len(previous["dimensions"]) != 2
                or not all(type(n) is int and n > 0 for n in previous["dimensions"])
                or not re.fullmatch(r"[0-9a-f]{64}", previous.get("source_sha256", ""))):
            raise ValueError("Only a reviewed redraw with the same identity may precede a redraw")
        seen.add(previous["sha256"])
        current = previous


def validate_study_design(asset, details):
    revision = details.get("original_design", {}).get("revision")
    if details.get("kind") != "study-fallback":
        raise ValueError("Study artwork requires independent fallback provenance")
    if revision == "enamel-v1":
        if not asset.endswith("-marker.svg") or details.get("source_sha256") != details.get("sha256"):
            raise ValueError("Historical fallback must retain its original SVG bytes")
        return
    if revision == "azure-study-png-v2":
        return validate_azure_shield(asset, details)
    # The atlas bounds describe the native crop, not a later independently rendered face.
    crop = validate_study_edit(asset, details) if revision == "provider-study-png-v2" else details
    generation = crop.get("generation", {})
    if (revision not in {"photoreal-png-v1", "provider-study-png-v2"} or not asset.endswith("-study.png")
            or generation.get("tool") != "image_generation"
            or not re.fullmatch(r"[a-z0-9-]+", generation.get("batch", ""))
            or not re.fullmatch(r"[0-9a-f]{64}", generation.get("atlas_sha256", ""))
            or crop.get("source_sha256") != generation.get("atlas_sha256")
            or not details.get("replaces", {}).get("registry")
            or crop.get("visual_review") != "reviewed-generated-sheet-and-transparent-crop"):
        raise ValueError("Generated fallback requires reviewed raster-generation provenance")
    dimensions = crop.get("dimensions")
    grid, cell = generation.get("grid"), generation.get("cell")
    source, box = generation.get("source_dimensions"), generation.get("crop_box")
    for values, length in ((grid, 2), (cell, 2), (source, 2), (box, 4), (dimensions, 2)):
        if not isinstance(values, list) or len(values) != length or any(type(v) is not int for v in values):
            raise ValueError("Generated fallback requires integer crop geometry")
    if (min(grid + source + dimensions) <= 0
            or not 0 <= cell[0] < grid[0] or not 0 <= cell[1] < grid[1]
            or not 0 <= box[0] < box[2] <= source[0]
            or not 0 <= box[1] < box[3] <= source[1]
            or dimensions[0] > box[2] - box[0] + 4
            or dimensions[1] > box[3] - box[1] + 4):
        raise ValueError("Generated fallback crop lies outside its source or was upscaled")
    style = details.get("style_review")
    if style is not None:
        predecessor = details.get("supersedes", {}).get("provenance", {})
        if (style.get("revision") != "reference-shaped-raster-v1"
                or style.get("unofficial") is not True
                or style.get("exact_issuer_artwork_claimed") is not False
                or style.get("reference_basis") not in {
                    "same-programme", "user-supplied-family", "cached-credential-family",
                    "same-programme-with-labelled-adaptations",
                    "programme-themed-adaptation-no-exact-badge-reference",
                    "issuer-course-cover-not-badge",
                    "provider-brand-adaptation-no-exact-badge-reference",
                    "completion-certificate-not-standalone-badge"}
                or predecessor.get("kind") != "study-fallback"
                or not re.fullmatch(r"[0-9a-f]{64}", predecessor.get("sha256", ""))
                or predecessor.get("sha256") == details.get("sha256")
                or "alpha_cleanup" in details):
            raise ValueError("Reference-style artwork must retain independent, unofficial generation lineage")


def validate_registry(registry, grouped, root=ROOT, provenance=None):
    identifiers = {e["id"] for rows in grouped.values() for e in rows}
    if (registry.get("schema_version") != 2
            or set(registry) - {"schema_version", "badges", "providers"}
            or not isinstance(registry.get("badges"), dict)
            or set(registry["badges"]) != identifiers):
        raise ValueError("Artwork must cover exact released credential IDs")
    provider_names = {"Azure" if directory.startswith("certz/Azure/") else
                      "Google" if directory.startswith("certz/Google") else e["provider"]
                      for directory, rows in grouped.items() for e in rows}
    providers = registry.get("providers", {})
    if not isinstance(providers, dict) or set(providers) - provider_names:
        raise ValueError("Unknown provider identity")
    provenance = provenance or json.loads((root / "site" / "badges" / "provenance.json").read_text("utf-8"))
    used = set()
    for identifier, record in list(registry["badges"].items()) + list(providers.items()):
        provider = identifier in providers
        if (not isinstance(record, dict) or not isinstance(record.get("label"), str)
                or not record["label"].strip()):
            raise ValueError(f"Missing artwork explanation: {identifier}")
        if not provider:
            if record.get("status") not in STATUSES or record.get("kind") not in KINDS:
                raise ValueError(f"Invalid artwork semantics: {identifier}")
            fallback = record["kind"] == "study-fallback"
            if fallback:
                if (record["status"] == "verified"
                        or not isinstance(record.get("issuer_artwork_label"), str)
                        or not record["issuer_artwork_label"].strip()):
                    raise ValueError("Fallback must retain unresolved issuer artwork independently")
            elif record["status"] != "verified":
                if record.get("asset") is not None or record["kind"] != "unavailable":
                    raise ValueError("Unresolved/no-badge records cannot invent artwork")
                continue
        if record.get("kind") not in ({"provider-identity", "user-supplied"} if provider else {"issuer-art", "user-supplied", "study-fallback"}):
            raise ValueError("Incorrect asset classification")
        asset = record.get("asset", "")
        if not re.fullmatch(r"site/badges/[a-z0-9-]+\.(?:svg|png|webp)", asset):
            raise ValueError("Unsafe artwork path")
        if not public_source(record.get("source_url")) and (provider or record["kind"] != "user-supplied"):
            raise ValueError("Credential-free public HTTPS source required")
        details = provenance.get("assets", {}).get(asset, {})
        if record.get("asset_revision") and record["asset_revision"] != details.get("sha256", "")[:12]:
            raise ValueError("Artwork cache revision differs from reviewed bytes")
        if record["kind"] == "study-fallback":
            validate_study_design(asset, details)
        if not details.get("permission_basis"):
            raise ValueError("Reuse basis missing")
        scope = details.get("provider_names" if provider else "credential_ids", [])
        if identifier not in scope:
            raise ValueError(f"Asset not authorized for exact identity: {identifier}")
        data = (root / asset).read_bytes()
        if not data or len(data) > MAX_ASSET_BYTES or sha256(data) != details.get("sha256"):
            raise ValueError("Asset bytes differ from reviewed provenance")
        validate_svg(data) if asset.endswith(".svg") else validate_raster(data, not provider)
        used.add(asset)
    if used != set(provenance.get("assets", {})):
        raise ValueError("Provenance must cover only displayable assets")
    return used


def restore_study_fallbacks():
    """Restore original Git blobs, not newly generated or issuer-derived emblems."""
    commit = subprocess.check_output(
        ["git", "-C", str(ROOT), "rev-parse", "--verify", "843fc62^{commit}"],
        text=True).strip()

    def original(path):
        return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{commit}:{path}"])

    previous = json.loads(original("data/badge-artwork.json"))
    old_provenance = json.loads(original("site/badges/provenance.json"))
    registry = json.loads(REGISTRY.read_text("utf-8"))
    provenance = json.loads(PROVENANCE.read_text("utf-8"))
    ledger_path = ART / "credential-dispositions.json"
    ledger = json.loads(ledger_path.read_text("utf-8"))
    grouped, excluded = inventory()
    entries = {entry["id"]: (directory, entry)
               for directory, rows in grouped.items() for entry in rows}
    restored = {}
    scope = defaultdict(list)
    basis = ("Explicit user request on 2026-12-13 to reuse certzDesk's original STUDY/RESEARCH "
             "illustrations when credential artwork is unavailable. Original project geometry, "
             "not issuer artwork, issuer identity verification, or permission to redistribute issuer badges.")
    for identifier, record in registry["badges"].items():
        if record["status"] == "verified":
            continue
        directory, entry = entries[identifier]
        old = previous["badges"].get(directory.removeprefix("certz/"), {})
        if old.get("kind") != "original-marker":
            raise ValueError(f"No original study design for {identifier}")
        asset = old["asset"]
        if not re.fullmatch(r"site/badges/[a-z0-9-]+-marker\.svg", asset):
            raise ValueError("Unsafe original fallback path")
        if asset not in restored:
            data = original(asset)
            validate_svg(data)
            if sha256(data) != old_provenance["assets"][asset]["sha256"]:
                raise ValueError("Original fallback differs from historical provenance")
            target = ROOT / asset
            if target.exists() and target.read_bytes() != data:
                raise ValueError(f"Refusing to replace changed local artwork: {asset}")
            restored[asset] = data
        scope[asset].append(identifier)
        record["issuer_artwork_label"] = record.get("issuer_artwork_label", record["label"])
        record["issuer_artwork_source_url"] = record.get("issuer_artwork_source_url", record.get("source_url"))
        record.update(kind="study-fallback", asset=asset,
                      source_url=f"https://github.com/Zanark/certzDesk/blob/{commit}/{asset}",
                      label=("User-requested " + ("RESEARCH" if identifier in excluded else "STUDY")
                             + " fallback illustration — not issuer artwork or proof of earning: " + entry["name"]))
        ledger["credentials"][identifier]["fallback_display"] = {
            "kind": "study-fallback", "asset": asset, "source_commit": commit,
            "permission_basis": basis,
            "issuer_disposition_unchanged": True,
            "guide_shared_alias": "Original guide illustration; face aliases may refer to an earlier edition."}
    for asset, data in restored.items():
        details = dict(old_provenance["assets"][asset])
        details.update(kind="study-fallback", credential_ids=sorted(scope[asset]),
                       source_commit=commit, source_sha256=sha256(data),
                       source_url=f"https://github.com/Zanark/certzDesk/blob/{commit}/{asset}",
                       permission_basis=basis,
                       transformation="Restored byte-identical from the original Git blob; no regenerated design or alpha modification.")
        provenance["assets"][asset] = details
    provenance["fallback_illustration_review"] = {
        "request": "if artwork is not available for a given badge then default it to the one you created",
        "source_commit": commit, "credential_ids": sum(map(len, scope.values())),
        "unique_original_assets": len(restored), "excluded_research_ids": len(excluded),
        "visible_label": "STUDY fallback · not issuer art",
        "limits": "Issuer source, identity and reuse dispositions remain independent and unchanged; shared-guide aliases are illustrative."}
    provenance["purpose"] = ("Credential/programme references and user-requested original study fallback illustrations; "
                             "never issued credentials or issuer-verified achievement records.")
    provenance["current_registry"] = {
        "credential_ids": len(registry["badges"]),
        "real_or_supplied": sum(r["status"] == "verified" for r in registry["badges"].values()),
        "study_fallback_records": sum(map(len, scope.values())), "provider_logos": len(registry["providers"]),
        "issuer_statuses": {s: sum(r["status"] == s for r in registry["badges"].values()) for s in sorted(STATUSES)}}
    ledger["limits"] = [
        limit.replace("Generic tier logos, course covers, recipient credentials and fabricated replacements are rejected.",
                      "Generic issuer substitutes, course covers and recipient credentials remain rejected. "
                      "Explicitly requested original study fallbacks are separately labelled and do not clear issuer identity or rights.")
        for limit in ledger["limits"]]
    ledger["fallback_illustration_review"] = provenance["fallback_illustration_review"]
    for asset, data in restored.items():
        (ROOT / asset).write_bytes(data)
    validate_registry(registry, grouped, provenance=provenance)
    REGISTRY.write_text(json_text(registry), encoding="utf-8")
    PROVENANCE.write_text(json_text(provenance), encoding="utf-8")
    ledger_path.write_text(json_text(ledger), encoding="utf-8")


def install_supplied_sheets():
    """Install reviewed native-resolution crops of the four explicitly supplied sheets."""
    from PIL import Image
    names = ("c8b6c9", "c04849", "b8244a", "f0c3ce")
    archive = ART / ".review" / "supplied-sheets"
    archive.mkdir(parents=True, exist_ok=True)
    originals = {}
    for name in names:
        filename = f"copilot-image-{name}.png"
        target = archive / filename
        source = target if target.exists() else Path(r"C:\Users\mishrad\AppData\Local\Temp") / filename
        data = source.read_bytes()
        validate_raster(data, False)
        if not target.exists():
            target.write_bytes(data)
        originals[name] = (data, Image.open(BytesIO(data)).convert("RGBA"))
    crops = (
        ("microsoft-azure-administrator-associate", "c8b6c9", (425, 200, 602, 378), "azure-administrator"),
        ("microsoft-azure-network-engineer-associate", "c8b6c9", (47, 200, 221, 378), "azure-network-engineer"),
        ("microsoft-azure-solutions-architect-expert", "c8b6c9", (425, 8, 598, 188), "azure-solutions-architect"),
        ("microsoft-azure-data-fundamentals", "c8b6c9", (823, 403, 979, 564), "azure-data-fundamentals"),
        ("microsoft-azure-ai-fundamentals", "c8b6c9", (206, 403, 362, 564), "azure-ai-fundamentals"),
        ("aws-cloud-practitioner", "c8b6c9", (248, 8, 397, 180), "aws-cloud-practitioner"),
        ("microsoft-azure-developer-associate-retired", "c04849", (260, 160, 439, 341), "azure-developer-retired"),
        ("microsoft-azure-ai-engineer-associate-retired", "b8244a", (694, 140, 772, 229), "azure-ai-engineer-retired"),
        ("aws-solutions-architect-associate", "b8244a", (254, 393, 326, 475), "aws-solutions-architect-associate"),
    )
    registry = json.loads(REGISTRY.read_text("utf-8"))
    provenance = json.loads(PROVENANCE.read_text("utf-8"))
    ledger_path = ART / "credential-dispositions.json"
    ledger = json.loads(ledger_path.read_text("utf-8"))
    basis = ("The user explicitly supplied this sheet and requested its matching certification images. "
             "Ordinary supplied-reference use, not an independently authenticated issuer download "
             "or a general copyright/trademark redistribution licence.")
    matches = []
    for identifier, name, box, stem in crops:
        record = registry["badges"][identifier]
        data, original_image = originals[name]
        crop = original_image.crop(box)
        native_alpha = crop.getchannel("A").getextrema()[0] == 0
        if native_alpha:
            width, height = crop.size
            pixels = crop.load()
            seen = bytearray(width * height)
            queue = deque([(width // 2, height // 2)])
            if not pixels[width // 2, height // 2][3]:
                raise ValueError("Expected opaque badge centre in reviewed native-alpha crop")
            seen[(height // 2) * width + width // 2] = 1
            while queue:
                x, y = queue.popleft()
                for nx in range(max(0, x - 1), min(width, x + 2)):
                    for ny in range(max(0, y - 1), min(height, y + 2)):
                        index = ny * width + nx
                        if not seen[index] and pixels[nx, ny][3]:
                            seen[index] = 1
                            queue.append((nx, ny))
            for y in range(height):
                for x in range(width):
                    if not seen[y * width + x]:
                        red, green, blue, _ = pixels[x, y]
                        pixels[x, y] = (red, green, blue, 0)
        image = crop.crop(crop.getbbox()) if native_alpha else sticker(crop)
        asset = f"site/badges/{stem}-user-sheet.png"
        output = BytesIO()
        image.save(output, format="PNG")
        pixels = output.getvalue()
        validate_raster(pixels)
        source = record.get("issuer_artwork_source_url") or record["source_url"]
        note = ("Unversioned Azure AI Fundamentals illustration; no AI-901 exam or current design equivalence established."
                if identifier == "microsoft-azure-ai-fundamentals" else
                "Exact named credential reference; retired labels remain retired, not successor artwork.")
        record.update(kind="user-supplied", status="verified", asset=asset, source_url=source,
                      label=f"User-supplied reference — not issuer-verified or proof of earning: {ledger['credentials'][identifier]['name']}. {note}")
        details = {
            "kind": "user-supplied", "credential_ids": [identifier],
            "owner": "User-supplied reference; underlying marks remain their respective owners'",
            "permission_basis": basis, "source_url": source,
            "source_filename": f"copilot-image-{name}.png", "source_sha256": sha256(data),
            "source_dimensions": list(original_image.size), "crop_box": list(box),
            "dimensions": list(image.size), "sha256": sha256(pixels), "bytes": len(pixels),
            "transformation": ("Badge-centred native-alpha component preserved unchanged; disjoint neighboring badge fragments removed; transparent padding cropped."
                               if native_alpha else
                               "Native-resolution crop; edge-connected near-white exterior removed, enclosed whites preserved; alpha bounds cropped. No added cutline."),
            "identity_note": note, "reviewed_on": "2026-12-13"}
        (ROOT / asset).write_bytes(pixels)
        provenance["assets"][asset] = details
        disposition = ledger["credentials"][identifier]
        disposition.pop("fallback_display", None)
        disposition.update(display_status="verified-supplied-reference", local_asset=asset,
                           local_identity_status="user-supplied-specific-credential-reference",
                           local_identity_note=note, local_permission_basis=basis,
                           local_source_filename=details["source_filename"],
                           local_source_sha256=details["source_sha256"])
        matches.append({"id": identifier, "asset": asset, "source_filename": details["source_filename"],
                        "crop_box": list(box), "identity_note": note})
    for identifier in ("microsoft-azure-fundamentals", "microsoft-devops-engineer-expert"):
        matches.append({"id": identifier, "asset": registry["badges"][identifier]["asset"],
                        "source_filename": "copilot-image-c8b6c9.png",
                        "decision": "Sheet corroborates the exact named credential; retained the larger, clean preexisting supplied original."})
    used = {r["asset"] for section in ("badges", "providers")
            for r in registry[section].values() if r.get("asset")}
    for asset in list(provenance["assets"]):
        if asset not in used and provenance["assets"][asset]["kind"] == "study-fallback":
            path = ROOT / asset
            if path.exists():
                if sha256(path.read_bytes()) != provenance["assets"][asset]["sha256"]:
                    raise ValueError(f"Refusing to remove changed fallback: {asset}")
                path.unlink()
            del provenance["assets"][asset]
    review = {
        "request": "Use supplied badge sheets for their respective existing certifications.",
        "matches": matches,
        "unmatched": [
            "Salesforce/MuleSoft/Slack sheet copilot-image-f0c3ce.png: no current catalogue credential matches; no new credentials added.",
            "MCT, Microsoft 365, Power Platform, SC-900, Azure IoT/Database/Security/Data Scientist/SAP and legacy TOGAF9 images have no exact current catalogue match.",
            "Azure Data Engineer is not Fabric Data Engineer; Data Scientist is not MLOps Engineer; Developer/AI Engineer are not their differently named successors.",
            "DP-200/DP-201/AZ-300/AZ-301/AZ-400 exam-only and Exam532-passed images are not certification artwork."
        ],
        "limits": "Small AWS Solutions Architect Associate crop remains small; never upscaled into a fabricated higher-resolution original. Native source crop boxes are exclusive-right/bottom."}
    provenance["supplied_sheet_review"] = review
    ledger["supplied_sheet_review"] = review
    fallbacks = sum(r["kind"] == "study-fallback" for r in registry["badges"].values())
    provenance["current_registry"]["real_or_supplied"] = len(registry["badges"]) - fallbacks
    provenance["current_registry"]["study_fallback_records"] = fallbacks
    provenance["current_registry"]["issuer_statuses"] = {
        s: sum(r["status"] == s for r in registry["badges"].values()) for s in sorted(STATUSES)}
    for document in (provenance, ledger):
        document["fallback_illustration_review"].update(
            credential_ids=fallbacks,
            unique_original_assets=sum(d["kind"] == "study-fallback" for d in provenance["assets"].values()))
    grouped, _ = inventory()
    validate_registry(registry, grouped, provenance=provenance)
    REGISTRY.write_text(json_text(registry), encoding="utf-8")
    PROVENANCE.write_text(json_text(provenance), encoding="utf-8")
    ledger_path.write_text(json_text(ledger), encoding="utf-8")


def install_microsoft_references():
    """Use only actual, title-matched credential pages' unchanged shared-tier images."""
    folder = ART / ".review" / "microsoft-learn"
    binding_path = folder / "expanded-page-bindings.json"
    if not binding_path.exists():
        binding_path = folder / "page-bindings.json"
    bindings = json.loads(binding_path.read_text("utf-8"))
    registry = json.loads(REGISTRY.read_text("utf-8"))
    provenance = json.loads(PROVENANCE.read_text("utf-8"))
    ledger_path = ART / "credential-dispositions.json"
    ledger = json.loads(ledger_path.read_text("utf-8"))
    scope = defaultdict(list)
    review = []
    grouped, excluded = inventory()
    entries = {e["id"]: e for rows in grouped.values() for e in rows}
    azure_inventory = json.loads((ROOT / "certz" / "Azure" / "official-inventory.json").read_text("utf-8"))
    inventory_records = {r["local_credential_id"]: r for r in azure_inventory["records"]
                         if r.get("local_credential_id")}
    for identifier, entry in entries.items():
        if identifier not in registry["badges"]:
            registry["badges"][identifier] = {
                "status": "unresolved", "kind": "unavailable", "asset": None,
                "source_url": entry["official_url"], "label": "New credential reference awaiting exact source binding."}
            ledger["credentials"][identifier] = {
                "id": identifier, "name": entry["name"], "roadmap": entry["roadmap"],
                "excluded": identifier in excluded, "status": "source-investigated",
                "identity_status": "issuer-inventory-bound", "display_status": "unresolved",
                "evidence_urls": [entry["official_url"], azure_inventory["browse_url"]],
                "rights_status": "No general issuer-artwork redistribution licence established.",
                "research_complete": True, "research_scope": "Current issuer inventory and exact shared reference binding, not unique badge design or private award."}
        ledger["credentials"][identifier]["roadmap"] = entry["roadmap"]
    basis = ("Explicit user-selected, unchanged official Microsoft Learn reference for independent "
             "educational identification of its published certification listing, linked directly to "
             "the official image. This is a scoped reference-display decision, not a general Microsoft "
             "badge licence, an earned-status claim, or third-party trademark/copyright clearance.")
    for binding in bindings:
        identifier = binding["id"]
        filename = identifier + ("-certification.html" if binding.get("certification_url") else ".html")
        page_bytes = (folder / filename).read_bytes()
        title = re.search(r"<title>(.*?)</title>", page_bytes.decode("utf-8"), re.S).group(1).strip()
        text = page_bytes.decode("utf-8")
        heading_match = re.search(r"<h1\b[^>]*>(.*?)</h1>", text, re.S)
        heading = unescape(re.sub(r"<[^>]+>", "", heading_match[1])).strip() if heading_match else ""
        expected = entries[identifier]["name"]
        if heading not in {expected, expected + " (beta)"}:
            raise ValueError(f"Microsoft page is not the exact named credential: {identifier}")
        urls = binding["badge_urls"]
        if len(urls) > 1:
            header = re.search(r'<figure\b[^>]*class="[^"]*is-128x128[^"]*"[^>]*>(.*?)</figure>', text, re.S)
            image = re.search(r'<img\b[^>]*src="([^"]+)"', header[1]) if header else None
            if not image:
                raise ValueError(f"No actual Microsoft header image: {identifier}")
            from urllib.parse import urljoin
            urls = [urljoin(binding.get("certification_url") or binding["final_url"], image[1])]
        if len(urls) != 1:
            raise ValueError(f"No unambiguous actual Microsoft page image: {identifier}")
        source = urls[0]
        applied_source = "https://learn.microsoft.com/en-us/media/learn/credential/badges/applied-skill.svg"
        if source == applied_source + "?branch=main":
            if (folder / "applied-skills.svg").read_bytes() != (folder / "applied-skills-branch.svg").read_bytes():
                raise ValueError("Canonical Applied Skills image differs from actual page branch")
            tier = "applied-skills"
            source = applied_source
        else:
            match = re.fullmatch(
                r"https://learn\.microsoft\.com/en-us/media/learn/certification/badges/microsoft-certified-(fundamentals|associate|expert|specialty)-badge\.svg",
                source)
            if not match:
                raise ValueError("Unexpected official shared-tier image")
            tier = match[1]
        inventory_record = inventory_records.get(identifier)
        if inventory_record and inventory_record.get("icon_url"):
            if inventory_record["icon_url"].rsplit("/", 1)[-1] != source.rsplit("/", 1)[-1]:
                raise ValueError(f"Microsoft inventory and actual header image disagree: {identifier}")
        data = (folder / (tier + ".svg")).read_bytes()
        validate_svg(data)
        asset = ("site/badges/microsoft-applied-skills-learn.svg" if tier == "applied-skills"
                 else f"site/badges/microsoft-certified-{tier}-learn.svg")
        (ROOT / asset).write_bytes(data)
        scope[asset].append(identifier)
        page = binding.get("certification_url") or binding["final_url"]
        record = registry["badges"][identifier]
        record.update(kind="issuer-art", status="verified", asset=asset, source_url=source,
                      shared_reference=True, reference_tier=tier, credential_source_url=page,
                      reference_label=("Shared Applied Skills reference" if tier == "applied-skills"
                                       else f"Shared {tier} tier reference"),
                      label=f"Official Microsoft Learn shared {tier} reference for {expected}; not a unique named badge, exam-version proof, or issuer-verified achievement.")
        entry = {"id": identifier, "credential_page": page, "credential_page_sha256": sha256(page_bytes),
                 "official_image": source, "asset": asset, "image_sha256": sha256(data),
                 "identity": "Exact named page publishes this shared tier image; not unique credential artwork.",
                 "display_scope": basis}
        if inventory_record:
            entry["browse_uid"] = inventory_record["uid"]
            entry["inventory_path"] = "certz/Azure/official-inventory.json"
            entry["source_conflict_note"] = inventory_record.get("local_review_note")
            entry["observed_local_status"] = inventory_record.get("observed_local_status")
            tasks = inventory_record.get("assessment_tasks", [])
            guide_tasks = inventory_record.get("guide_task_groups", [])
            if tasks and guide_tasks and len(tasks) != len(guide_tasks):
                entry["objective_source_conflict"] = {
                    "assessment_page_tasks": len(tasks), "guide_task_groups": len(guide_tasks),
                    "decision": "Preserve both issuer sources; artwork binding does not reconcile the objective difference."}
            if "create-an-ai-agent" in text and identifier.endswith("build-a-generative-ai-chat-app"):
                entry["related_source_conflict"] = (
                    "The chat-app issuer page links Create an AI agent, which the local inventory retains as retired; "
                    "not a current prerequisite, successor equivalence or source repair.")
        review.append(entry)
        disposition = ledger["credentials"][identifier]
        disposition.pop("fallback_display", None)
        disposition.update(display_status="user-requested-official-shared-tier-reference",
                           local_asset=asset, local_identity_status="exact-page-bound-shared-tier-reference",
                           local_permission_basis=basis, microsoft_learn_reference=entry)
        if "objective_source_conflict" in entry:
            disposition["objective_source_conflict"] = entry["objective_source_conflict"]
        if "related_source_conflict" in entry:
            disposition["related_source_conflict"] = entry["related_source_conflict"]
    for asset, identifiers in scope.items():
        data = (ROOT / asset).read_bytes()
        provenance["assets"][asset] = {
            "kind": "issuer-art", "credential_ids": sorted(identifiers),
            "source_url": registry["badges"][identifiers[0]]["source_url"],
            "sha256": sha256(data), "source_sha256": sha256(data), "bytes": len(data),
            "owner": "Microsoft; copyright and trademarks retained", "permission_basis": basis,
            "transformation": "Unchanged official SVG bytes; no crop, recolouring, traced silhouette or named-credential overlay.",
            "shared_tier_reference": True, "reviewed_on": "2026-12-13"}
    used = {r["asset"] for section in ("badges", "providers")
            for r in registry[section].values() if r.get("asset")}
    for asset in list(provenance["assets"]):
        if asset not in used:
            details = provenance["assets"].pop(asset)
            if details["kind"] == "study-fallback":
                path = ROOT / asset
                if sha256(path.read_bytes()) != details["sha256"]:
                    raise ValueError(f"Refusing to remove changed fallback: {asset}")
                path.unlink()
            else:
                provenance.setdefault("historical_supplied_reference_assets", {})[asset] = details
                if asset.endswith("-user-sheet.png"):
                    archive = ART / ".review" / "superseded-supplied-crops"
                    archive.mkdir(exist_ok=True)
                    path = ROOT / asset
                    if sha256(path.read_bytes()) != details["sha256"]:
                        raise ValueError(f"Refusing to archive changed supplied crop: {asset}")
                    target = archive / path.name
                    target.write_bytes(path.read_bytes())
                    path.unlink()
                    details["local_review_file"] = target.name
    summary = {"request": "Prefer official Microsoft Learn shared tier art, and so on.",
               "bindings": review, "source_identity": f"All {len(review)} actual named credential pages independently fetched HTTP200.",
               "rights": "Public retrieval and user preference do not establish a general issuer-artwork licence; named-badge/rights research remains separate."}
    for document in (provenance, ledger):
        document["microsoft_learn_reference_review"] = summary
        document["fallback_illustration_review"].update(
            credential_ids=sum(r["kind"] == "study-fallback" for r in registry["badges"].values()),
            unique_original_assets=sum(d["kind"] == "study-fallback" for d in provenance["assets"].values()))
    provenance["current_registry"].update(
        real_or_supplied=sum(r["status"] == "verified" for r in registry["badges"].values()),
        study_fallback_records=sum(r["kind"] == "study-fallback" for r in registry["badges"].values()),
        issuer_statuses={s: sum(r["status"] == s for r in registry["badges"].values()) for s in sorted(STATUSES)})
    provenance["current_registry"]["credential_ids"] = len(registry["badges"])
    if set(registry["badges"]) != set(entries):
        raise ValueError("Reconciled artwork registry must cover all and only released IDs")
    if any(r["kind"] == "unavailable" for r in registry["badges"].values()):
        raise ValueError("New reference unavailable; explicit original-fallback reconciliation required")
    validate_registry(registry, grouped, provenance=provenance)
    REGISTRY.write_text(json_text(registry), encoding="utf-8")
    PROVENANCE.write_text(json_text(provenance), encoding="utf-8")
    ledger_path.write_text(json_text(ledger), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate local IDs, provenance and bytes")
    parser.add_argument("--restore-study-fallbacks", action="store_true",
                        help="Restore the explicitly requested original 843fc62 study designs without modifying real artwork")
    parser.add_argument("--install-supplied-sheets", action="store_true",
                        help="Install the explicitly supplied four sheets' reviewed native-resolution matches")
    parser.add_argument("--install-microsoft-references", action="store_true",
                        help="Install cached, reviewed Microsoft page-bound shared-tier references unchanged")
    args = parser.parse_args()
    if args.restore_study_fallbacks:
        restore_study_fallbacks()
    if args.install_supplied_sheets:
        install_supplied_sheets()
    if args.install_microsoft_references:
        install_microsoft_references()
    grouped, excluded = inventory()
    registry = json.loads(REGISTRY.read_text("utf-8"))
    used = validate_registry(registry, grouped)
    print(json_text({"credential_ids": len(registry["badges"]), "excluded_records": len(excluded),
                     "displayable_assets": len(used), "statuses": {
                         s: sum(r["status"] == s for r in registry["badges"].values()) for s in sorted(STATUSES)},
                     "study_fallback_records": sum(r["kind"] == "study-fallback" for r in registry["badges"].values()),
                     "provider_logos": len(registry.get("providers", {}))}).strip())


if __name__ == "__main__":
    main()
