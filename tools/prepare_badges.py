"""Validate offline, exact-credential artwork. Never invent badges or award credentials.

The registry is keyed by stable catalogue ID, not shared guide directory. Maintenance
is local only; public discovery URLs are not redistribution permission.
"""

import argparse
from collections import defaultdict, deque
import hashlib
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "site" / "badges"
REGISTRY = ROOT / "data" / "badge-artwork.json"
PROVENANCE = ART / "provenance.json"
MAX_ASSET_BYTES = 2 * 1024 * 1024
KINDS = {"issuer-art", "user-supplied", "unavailable"}
STATUSES = {"verified", "unresolved", "no-badge"}


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root=ROOT):
    release = json.loads((root / "data" / "catalogue-release.json").read_text("utf-8"))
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


def sticker(image, threshold=240, cutline=0, padding=0):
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
    return image.crop(box)


def expected_registry(grouped, excluded):
    """The reviewed ID registry is authoritative; never guess from names or folders."""
    return json.loads(REGISTRY.read_text("utf-8")), {}


def validate_registry(registry, grouped, root=ROOT, provenance=None):
    identifiers = {e["id"] for rows in grouped.values() for e in rows}
    if (registry.get("schema_version") != 2
            or set(registry) - {"schema_version", "badges", "providers"}
            or not isinstance(registry.get("badges"), dict)
            or set(registry["badges"]) != identifiers):
        raise ValueError("Artwork must cover exact released credential IDs")
    provider_names = {"Azure" if directory.startswith("Azure/") else
                      "Google" if directory.startswith("Google") else e["provider"]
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
            if record["status"] != "verified":
                if record.get("asset") is not None or record["kind"] != "unavailable":
                    raise ValueError("Unresolved/no-badge records cannot invent artwork")
                continue
        if record.get("kind") not in ({"provider-identity", "user-supplied"} if provider else {"issuer-art", "user-supplied"}):
            raise ValueError("Incorrect asset classification")
        asset = record.get("asset", "")
        if not re.fullmatch(r"site/badges/[a-z0-9-]+\.(?:svg|png|webp)", asset):
            raise ValueError("Unsafe artwork path")
        if not public_source(record.get("source_url")) and (provider or record["kind"] != "user-supplied"):
            raise ValueError("Credential-free public HTTPS source required")
        details = provenance.get("assets", {}).get(asset, {})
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate local IDs, provenance and bytes")
    args = parser.parse_args()
    grouped, excluded = inventory()
    registry = json.loads(REGISTRY.read_text("utf-8"))
    used = validate_registry(registry, grouped)
    print(json_text({"credential_ids": len(registry["badges"]), "excluded_records": len(excluded),
                     "displayable_assets": len(used), "statuses": {
                         s: sum(r["status"] == s for r in registry["badges"].values()) for s in sorted(STATUSES)},
                     "provider_logos": len(registry.get("providers", {}))}).strip())


if __name__ == "__main__":
    main()
