"""Original course enamel artwork. These IDs are not issued credentials."""

from html import escape
import re
from typing import NamedTuple
from urllib.parse import urlsplit


DATA_PATH = "site/data/course-artwork.json"
ASSET_DIR = "assets/course-badges/"
STYLESHEET = ASSET_DIR + "palettes.css"
BRAND_GUIDE = "https://design.freecodecamp.org/handbook/#brand"
BRAND_ASSETS = {
    "site/course-brand/fcc-glyph.svg": ASSET_DIR + "fcc-glyph.svg",
    "site/course-brand/LICENSE-freecodecamp.txt": ASSET_DIR + "LICENSE-freecodecamp.txt",
}


def provider_identity(name, profile):
    reference = (f'<p>{escape(profile.direction)} '
                 f'<a href="{escape(profile.reference)}" rel="noreferrer">Provider reference</a>.</p>')
    if name != "freeCodeCamp":
        return reference
    return reference + f'''<figure class="course-brand-mark">
<div><img src="{ASSET_DIR}fcc-glyph.svg" width="64" height="44" alt="freeCodeCamp glyph" loading="lazy"></div>
<figcaption>Official provider mark, shown separately under the <a href="{BRAND_GUIDE}">brand guidelines</a>.
CertzDesk's campfire silhouettes are original illustrations, not official marks or awards.
<a href="{ASSET_DIR}LICENSE-freecodecamp.txt">Design source license</a>.</figcaption></figure>'''

SHAPES = {
    "arch": "M18 127V72C18 40 46 16 80 16s62 24 62 56v55l-11 13H29Z",
    "capsule": "M16 62C16 39 36 21 59 21h42c23 0 43 18 43 41v36c0 23-20 41-43 41H59c-23 0-43-18-43-41Z",
    "facet": "M40 17h80l24 27v69l-24 27H40l-24-27V44Z",
    "medallion": "M80 14a66 66 0 1 1 0 132 66 66 0 1 1 0-132Z",
    "octagon": "M46 16h68l29 29v70l-29 29H46l-29-29V45Z",
    "shield": "M15 29L80 15l65 14v56c0 25-26 46-65 61-39-15-65-36-65-61Z",
    "tablet": "M26 23h104l13 13v91l-11 11H25l-8-10V34Z",
    "tag": "M38 20h84l20 22v85l-13 12H31l-13-12V42Z",
    "ticket": "M25 25h110l9 9v32a14 14 0 0 0 0 28v32l-9 9H25l-9-9V94a14 14 0 0 0 0-28V34Z",
    "pennant": "M20 24h120v95l-60 24-60-24Z",
    "campfire": "M84 9C105 28 99 49 111 53c7 3 12-4 12-14 16 15 24 33 24 56 0 23-16 42-38 49H51C26 137 13 119 13 97c0-23 10-43 27-57-2 12 4 18 11 15C64 50 69 20 84 9Z",
}
FORMS = {
    "capsule": ("lift", 2, 2, 46, "42px"),
    "crate": ("top", 3, 2, 48, "5px"),
    "crystal": ("lift", 2, 2, 42, "4px 36px"),
    "drawer": ("slide", 3, 2, 40, "5px 16px"),
    "folio": ("book", 3, 2, 44, "5px 24px 24px 5px"),
    "gallery": ("fixed", 3, 2, 18, "18px"),
    "hexagon": ("lift", 2, 2, 40, "27px"),
    "instrument": ("top", 2, 2, 44, "18px 18px 5px 5px"),
    "ledger": ("book", 2, 2, 46, "5px 22px 22px 5px"),
    "module": ("slide", 3, 2, 40, "5px"),
    "portfolio": ("fixed", 2, 2, 18, "5px 18px"),
    "satchel": ("top", 3, 2, 46, "24px 24px 9px 9px"),
    "shield": ("fixed", 2, 2, 20, "13px 13px 36px 36px"),
    "toolbox": ("split", 3, 2, 46, "12px"),
    "transit": ("slide", 2, 2, 44, "26px 8px"),
    "trunk": ("split", 3, 2, 48, "20px"),
    "vault": ("book-right", 2, 2, 42, "4px 25px"),
    "window": ("fixed", 3, 2, 18, "5px 5px 22px 22px"),
}
HEX = re.compile(r"#[a-fA-F0-9]{6}")
KEY = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
DRAWING = re.compile(r"[Mm][MmLlHhVvCcSsQqTtAaZz0-9., +\-]{10,519}")


class Provider(NamedTuple):
    key: str
    shape: str
    form: str
    metal: str
    enamel: str
    lining: str
    design: str
    reference: str
    imprint: str
    motif: str
    direction: str


class Badge(NamedTuple):
    provider: Provider
    label: str
    path: str
    url: str
    accent: str = ""

    @property
    def case_url(self):
        return "course-cases.html#course-case-" + self.provider.key


def prepare(model, resources, revision):
    if model.get("schema_version") != 1:
        raise ValueError("Unsupported course artwork schema")
    providers, badges, identities = model["providers"], model["badges"], model["identities"]
    if set(providers) != {item["provider"] for item in resources}:
        raise ValueError("Course case designs must cover exactly the reviewed providers")
    if set(badges) != {item["id"] for item in resources}:
        raise ValueError("Course artwork must cover exactly the reviewed resources")
    if set(identities) != set(providers):
        raise ValueError("Every course provider needs an artwork reference")
    keys, designs, drawings = set(), set(), set()
    parsed = {}
    for name, row in providers.items():
        if not isinstance(row, list) or len(row) != 7 or not all(isinstance(s, str) for s in row):
            raise ValueError(f"Incomplete course case design: {name}")
        identity = identities[name]
        if not isinstance(identity, list) or len(identity) != 4 or not all(isinstance(s, str) for s in identity):
            raise ValueError(f"Incomplete provider artwork reference: {name}")
        profile = Provider(*row, *identity)
        url = urlsplit(profile.reference)
        if (not KEY.fullmatch(profile.key) or profile.key in keys or profile.shape not in SHAPES
                or profile.form not in FORMS or not profile.design.strip() or profile.design in designs
                or url.scheme != "https" or not url.hostname or "." not in url.hostname
                or url.username or url.password or url.port not in (443, None)
                or any(c.isspace() for c in profile.reference)
                or not re.fullmatch(r"[A-Z0-9]+[A-Z0-9 /.-]{0,20}", profile.imprint)
                or not DRAWING.fullmatch(profile.motif) or not profile.direction.strip()
                or not all(HEX.fullmatch(color) for color in profile[3:6])):
            raise ValueError(f"Invalid or duplicate course case design: {name}")
        keys.add(profile.key)
        designs.add(profile.design)
        parsed[name] = profile
    art = {}
    for item in resources:
        identifier = item["id"]
        row = badges[identifier]
        profile = parsed[item["provider"]]
        campfire = profile.shape == "campfire"
        if (not KEY.fullmatch(identifier) or not isinstance(row, list) or len(row) != (3 if campfire else 2)
                or not all(isinstance(s, str) for s in row)
                or not re.fullmatch(r"[A-Z0-9][A-Z0-9 /+.-]{1,18}", row[0])
                or not DRAWING.fullmatch(row[1]) or row[1] in drawings
                or (campfire and (not HEX.fullmatch(row[2]) or not re.fullmatch(r"[A-Z]{2,6}", row[0])))):
            raise ValueError(f"Missing, duplicate or unsafe original course design: {identifier}")
        drawings.add(row[1])
        art[identifier] = Badge(profile, row[0], row[1], f"{ASSET_DIR}{identifier}.svg?v={revision}",
                                row[2] if campfire else "")
    return art


def campfire_svg(item, badge):
    outline, accent = SHAPES["campfire"], badge.accent
    inner = "translate(80 82) scale(.91) translate(-80 -82)"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <linearGradient id="rim" x2=".76" y2="1">
    <stop stop-color="#f8f6ea"/><stop offset=".26" stop-color="{accent}"/>
    <stop offset=".43" stop-color="#5a617d"/><stop offset=".59" stop-color="#e7eaf0"/>
    <stop offset=".78" stop-color="{accent}"/><stop offset="1" stop-color="#45445b"/>
  </linearGradient>
  <radialGradient id="enamel" cx=".49" cy=".39" r=".65">
    <stop stop-color="#2b294a"/><stop offset=".69" stop-color="#14152e"/><stop offset="1" stop-color="#0b0c1e"/>
  </radialGradient>
  <radialGradient id="wash" cx=".5" cy=".47" r=".63">
    <stop stop-color="{accent}" stop-opacity=".32"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="foil" x2="0" y2="1">
    <stop stop-color="#fff8e8"/><stop offset=".8" stop-color="{accent}"/>
  </linearGradient>
  <clipPath id="enamel-face"><path d="{outline}" transform="{inner}"/></clipPath>
</defs>
<path d="{outline}" transform="translate(0 3)" fill="#100f24" stroke="#313049" stroke-width="2" stroke-linejoin="round"/>
<path d="{outline}" fill="url(#rim)" stroke="#fff4e8" stroke-opacity=".58" stroke-width=".8" stroke-linejoin="round"/>
<path d="{outline}" transform="{inner}" fill="url(#enamel)" stroke="#141329" stroke-width="1.8"/>
<g clip-path="url(#enamel-face)">
  <path d="M22 104Q75 50 145 50v61H22Z" fill="url(#wash)"/>
  <path d="M18 88Q61 57 77 30q-5 33-37 70ZM102 66q17 3 22-11l16 30-22 8Z" fill="{accent}" opacity=".085"/>
  <path d="M21 112c20 22 101 26 118-2M22 115c26 24 94 27 116-1"
    fill="none" stroke="{accent}" opacity=".32" stroke-width=".65"/>
</g>
<path d="{outline}" transform="translate(80 82) scale(.864) translate(-80 -82)" fill="none"
  stroke="{accent}" stroke-opacity=".51" stroke-width=".85"/>
<path d="M84 32c5 7 9 11 9 17a9 9 0 0 1-18 0c0-5 4-10 9-17Z" fill="{accent}" opacity=".14"/>
<path d="M84 37l4 8-4 8-4-8Z" fill="{accent}"/>
<g transform="translate(48.8 52) scale(1.3)" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="{badge.path}" transform="translate(0 1.65)" stroke="#090a1c" stroke-width="4.25"/>
  <path d="{badge.path}" stroke="url(#foil)" stroke-width="2.65"/>
</g>
<path d="M35 105h8m74 0h8M33 105h.1m94 0h.1" stroke="{accent}" stroke-opacity=".8" stroke-width="1.25" stroke-linecap="round"/>
<text x="80" y="122" fill="#fffdf8" text-anchor="middle" clip-path="url(#enamel-face)"
  font-family="monospace" font-size="15" font-weight="700" letter-spacing="1">{escape(badge.label)}</text>
</svg>'''.encode()


def svg(item, badge):
    if badge.accent:
        return campfire_svg(item, badge)
    profile = badge.provider
    if profile.key in {"iit-madras", "iit-kharagpur"}:
        return institute_medallion(item, badge)
    shape = SHAPES[profile.shape]
    size = min(14, 146 // len(badge.label))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <linearGradient id="alloy" x2=".82" y2="1" gradientUnits="objectBoundingBox">
    <stop stop-color="#f8f2e7"/><stop offset=".18" stop-color="{profile.metal}"/>
    <stop offset=".39" stop-color="{profile.enamel}"/><stop offset=".54" stop-color="#e6e9eb"/>
    <stop offset=".73" stop-color="{profile.metal}"/><stop offset="1" stop-color="{profile.lining}"/>
  </linearGradient>
  <linearGradient id="enamel" x2=".85" y2="1" gradientUnits="objectBoundingBox">
    <stop stop-color="{profile.enamel}"/><stop offset=".72" stop-color="{profile.lining}"/>
    <stop offset="1" stop-color="{profile.lining}"/>
  </linearGradient>
  <linearGradient id="ink" x2="0" y2="1" gradientUnits="objectBoundingBox">
    <stop stop-color="#fff9ee"/><stop offset="1" stop-color="{profile.metal}"/>
  </linearGradient>
  <clipPath id="face"><path d="{shape}" transform="translate(80 80) scale(.9) translate(-80 -80)"/></clipPath>
</defs>
<path d="{shape}" transform="translate(0 3)" fill="{profile.lining}" stroke="{profile.lining}" stroke-width="2.5" stroke-linejoin="round"/>
<path d="{shape}" fill="url(#alloy)" stroke="#fff9ed" stroke-opacity=".7" stroke-width="1" stroke-linejoin="round"/>
<path d="{shape}" transform="translate(80 80) scale(.91) translate(-80 -80)" fill="url(#enamel)" stroke="{profile.lining}" stroke-width="2.2"/>
<g clip-path="url(#face)">
  <path d="M12 41L152 10v17L9 68Z" fill="#ffffff" opacity=".08"/>
  <path d="{profile.motif}" transform="translate(30 20) scale(2.1)" fill="none" stroke="{profile.metal}" stroke-width="1.15" opacity=".21"/>
</g>
<path d="{shape}" transform="translate(80 80) scale(.865) translate(-80 -80)" fill="none" stroke="{profile.metal}" stroke-opacity=".4" stroke-width=".8"/>
<path d="M45 42h70" stroke="{profile.metal}" stroke-opacity=".38" stroke-width=".8"/>
<text x="80" y="37" fill="#fffdf7" text-anchor="middle" font-family="monospace" font-weight="700" font-size="8" letter-spacing=".8">{escape(profile.imprint)}</text>
<g transform="translate(56 44)" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="{badge.path}" transform="translate(0 1.5)" stroke="{profile.lining}" stroke-width="3.6"/>
  <path d="{badge.path}" stroke="url(#ink)" stroke-width="2.45"/>
</g>
<path d="M51 95h-4m62 0h4" stroke="{profile.metal}" opacity=".68" stroke-linecap="round"/>
<text x="80" y="104" fill="#fffdf7" text-anchor="middle" font-family="monospace" font-size="{size}" font-weight="700">{escape(badge.label)}</text>
<text x="80" y="119" fill="{profile.metal}" text-anchor="middle" font-family="monospace" font-size="7" font-weight="700" letter-spacing="1.8">STUDY</text>
</svg>'''.encode()


def institute_medallion(item, badge):
    p = badge.provider
    accent = "#a74b2c" if p.key == "iit-madras" else "#316856"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <linearGradient id="brass" x2=".8" y2="1"><stop stop-color="#fff5c9"/>
    <stop offset=".27" stop-color="{p.metal}"/><stop offset=".58" stop-color="{accent}"/>
    <stop offset=".8" stop-color="{p.metal}"/><stop offset="1" stop-color="{p.lining}"/></linearGradient>
  <radialGradient id="field"><stop stop-color="#f8e6ab"/><stop offset="1" stop-color="{p.metal}"/></radialGradient>
</defs>
<circle cx="80" cy="82" r="70" fill="{p.lining}"/>
<circle cx="80" cy="79" r="70" fill="url(#brass)"/>
<circle cx="80" cy="79" r="66" fill="{p.enamel}" stroke="{p.lining}"/>
<circle cx="80" cy="79" r="48" fill="url(#field)" stroke="#fff4d1" stroke-width="1.6"/>
<circle cx="80" cy="79" r="44" fill="none" stroke="{accent}" opacity=".36"/>
<text x="80" y="28" fill="#fffae9" text-anchor="middle" font-family="monospace" font-size="8" font-weight="700" letter-spacing=".75">{escape(p.imprint)}</text>
<g transform="translate(52 35) scale(1.17)" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="{p.motif}" transform="translate(0 1)" stroke="#fff5d5" stroke-width="4"/>
  <path d="{p.motif}" stroke="{p.enamel}" stroke-width="3"/>
</g>
<path d="M62 89h36" stroke="{p.enamel}" opacity=".65"/>
<g transform="translate(70.5 90) scale(.39)" fill="none" stroke="{p.enamel}" stroke-width="3" stroke-linecap="round"><path d="{badge.path}"/></g>
<text x="80" y="117" fill="{p.lining}" text-anchor="middle" font-family="monospace" font-size="8" font-weight="700">{escape(badge.label)}</text>
<text x="80" y="139" fill="#fff5d6" text-anchor="middle" font-family="monospace" font-size="7" letter-spacing="2">STUDY</text>
</svg>'''.encode()


def assets(resources, art):
    output = {ASSET_DIR + item["id"] + ".svg": svg(item, art[item["id"]]) for item in resources}
    profiles = sorted({badge.provider for badge in art.values()})
    css = []
    for profile in profiles:
        key, metal, enamel, lining = profile.key, profile.metal, profile.enamel, profile.lining
        radius = FORMS[profile.form][-1]
        css.append(
            f".case-course-{key}{{--case-radius:{radius};--case-metal:{metal};--case-dark:{enamel};"
            f"--case-velvet:{lining};--cabinet-radius:{radius};--cabinet-trim:{metal};"
            f"--cabinet-velvet:{lining};--cabinet-velvet-light:{enamel};"
            f"--cabinet-metal:linear-gradient(147deg,#e4e6e8,{metal} 17%,{enamel} 38%,"
            f"{metal} 62%,{lining} 84%,{enamel})}}\n"
            f'.badge-spin[data-study-metal="{key}"]{{--badge-back-alloy:linear-gradient(28deg,'
            f'{lining},{enamel} 22%,{metal} 48%,#e0e5e9 55%,{enamel} 73%,{lining})}}\n'
        )
    output[STYLESHEET] = "".join(css).encode()
    return output
