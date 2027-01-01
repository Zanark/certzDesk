"""Original course enamel artwork. These IDs are not issued credentials."""

from hashlib import sha256
from html import escape
from math import cos, sin, tau
from pathlib import Path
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
INLINE_MARKS = {
    "AWS": ("site/course-brand/aws-cloud.svg", "86306a4563bc62e9d9de2df445a58376bcffb911d6f0be6a2e171e85d542f0cc"),
    "Hugging Face": ("site/course-brand/hf-logo.svg", "942cad1ccda905ac5a659dfd2d78b344fccfb84a8a3ac3721e08f488205638a0"),
}


def provider_identity(name, profile):
    reference = (f'<p>{escape(profile.direction)} '
                 f'<a href="{escape(profile.reference)}" rel="noreferrer">Provider reference</a>.</p>')
    if name != "freeCodeCamp":
        return reference
    return reference + f'''<figure class="course-brand-mark">
<div><img src="{ASSET_DIR}fcc-glyph.svg" width="64" height="44" alt="freeCodeCamp glyph" loading="lazy"></div>
<figcaption>Official provider mark, shown separately under the <a href="{BRAND_GUIDE}">brand guidelines</a>.
The parentheses and open flame inspired the shape of these course pins. The pins are not official marks or awards.
<a href="{ASSET_DIR}LICENSE-freecodecamp.txt">Design source license</a>.</figcaption></figure>'''

def gear_outline():
    points = []
    for tooth in range(18):
        for offset, radius in ((-.35, 67), (-.25, 74), (.25, 74), (.35, 67)):
            angle = (tooth + offset) * tau / 18
            points.append(f"{80 + radius * sin(angle):.2f} {78 - radius * cos(angle):.2f}")
    return "M" + "L".join(points) + "Z"


SHAPES = {
    "arch": "M16 140V60Q16 18 80 8Q144 18 144 60V140H130L80 148L30 140Z",
    "blueprint": "M14 28H35V15H125V28H146V134H123V144H37V134H14Z",
    "campfire": (
        "M34 10C28 10 10 30 10 56Q10 83 25 98C30 104 34 106 36 103C39 100 35 97 34 96"
        "Q17 80 17 56Q17 33 33 18C36 15 40 10 34 10Z"
        "M75 15C77 30 66 46 60 54C41 81 68 98 68 98C61 90 61 80 70 66Q77 56 81 48"
        "C87 60 79 70 85 76Q88 80 96 79C101 85 94 95 91 98C109 85 111 65 99 51"
        "Q94 60 92 58C88 57 104 38 75 15Z"
        "M126 10C132 10 150 30 150 56Q150 83 135 98C130 104 126 106 124 103C121 100 125 97 126 96"
        "Q143 80 143 56Q143 33 127 18C124 15 120 10 126 10Z"
    ),
    "cargo": "M22 18H138V27H147V113L128 139H32L13 113V27H22Z",
    "cloud": "M30 129C-2 124 0 82 15 72C7 45 26 24 51 28C63 3 104 1 116 28C140 24 154 48 145 69C166 91 150 130 128 129Q113 151 80 143Q47 151 30 129Z",
    "corner": "M16 17H134L145 28V116H135V142H30L16 128Z",
    "facet": "M80 6L143 34V123L80 151L17 123V34Z",
    "folio": "M36 16H136Q145 16 145 26V133Q145 143 136 143H36Q15 143 15 123V36Q15 16 36 16Z",
    "gear": gear_outline(),
    "guard": "M80 8Q115 24 146 22V83Q146 125 80 152Q14 125 14 83V22Q45 24 80 8Z",
    "helm": "M80 6L136 32L151 91L112 143H48L9 91L24 32Z",
    "helm-horns": "M10 13Q20 27 40 24Q80 5 120 24Q140 27 150 13Q154 40 139 52L145 112L80 151L15 112L21 52Q6 40 10 13Z",
    "hexagon": "M80 5L146 42V116L80 153L14 116V42Z",
    "hub": "M80 8A71 71 0 0 1 151 79V120L132 139H28L9 120V79A71 71 0 0 1 80 8Z",
    "ice": "M80 6L138 21L150 61L135 118L80 151L25 118L10 61L22 21Z",
    "instrument": "M31 14H129L145 30V57H152V98H145V129L129 144H31L15 129V98H8V57H15V30Z",
    "letterpress": "M17 15H130V24H143V143H30V134H17Z",
    "links": "M21 79C-4 37 36 1 80 20C125 1 164 37 139 79C164 121 125 157 80 138C36 157-4 121 21 79Z",
    "mainframe": "M16 17H144V127L129 142H16Z",
    "manual": "M29 13H117L143 39V143H29Q16 143 16 130V26Q16 13 29 13Z",
    "medallion": "M80 8a71 71 0 1 1 0 142 71 71 0 1 1 0-142Z",
    "nodes": "M25 46A20 20 0 1 1 54 20H106A20 20 0 1 1 135 46V60A20 20 0 0 1 135 98V112A20 20 0 1 1 106 138H54A20 20 0 1 1 25 112V98A20 20 0 0 1 25 60Z",
    "notebook": "M26 14H129Q144 14 144 29V129Q144 144 129 144H26V135H16V23H26Z",
    "octagon": "M45 12H115L146 43V115L115 146H45L14 115V43Z",
    "pages": "M12 23Q46 6 80 21Q114 6 148 23V132Q114 126 80 147Q46 126 12 132Z",
    "plot": "M13 38L34 17H65V11H95V17H126L147 38V119L126 140H34L13 119Z",
    "prism": "M80 6L143 28V109L132 116L141 135L111 128L80 151L17 116V28Z",
    "repository": "M31 12H129Q145 12 145 28V108Q145 118 134 123L89 146Q80 151 71 146L26 123Q15 118 15 108V28Q15 12 31 12Z",
    "rise": "M15 34L36 15H144V121L121 142H15Z",
    "shield": "M14 14H146V77Q146 125 80 151Q14 125 14 77Z",
    "speech": "M32 16H128Q146 16 146 34V118Q146 136 128 136H67L38 150V136H32Q14 136 14 118V34Q14 16 32 16Z",
    "stack": "M24 23V15H136V23H143V31H150V116L80 149L10 116V31H17V23Z",
    "stairs": "M15 24H97V13H145V128H108V142H15Z",
    "strata": "M80 7L145 27V112L131 117V126L80 150L29 126V117L15 112V27Z",
    "sun": "M80 7Q98 7 113 18Q144 27 149 61Q155 79 149 98Q144 129 113 140Q96 151 80 151Q64 151 47 140Q16 129 11 98Q5 79 11 61Q16 27 47 18Q62 7 80 7Z",
    "tablet": "M14 42L39 16H146V116L121 142H14Z",
    "ticket": "M25 17H135L146 28V65A14 14 0 0 0 146 93V130L135 141H25L14 130V93A14 14 0 0 0 14 65V28Z",
    "tile": "M23 15H137Q144 15 144 22V136Q144 143 137 143H23Q16 143 16 136V22Q16 15 23 15Z",
    "wave": "M10 70Q10 26 49 20L103 12Q150 8 150 66V88Q150 132 111 138L57 146Q10 150 10 92Z",
    "weave": "M35 12H125L148 35L140 79L148 123L125 146H35L12 123L20 79L12 35Z",
    "window": "M80 7L134 21Q144 24 144 36V109L128 126L80 151L32 126L16 109V36Q16 24 26 21Z",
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
    mark: str = ""


class Badge(NamedTuple):
    provider: Provider
    label: str
    path: str
    url: str
    accent: str = ""

    @property
    def case_url(self):
        return "course-cases.html#course-case-" + self.provider.key


def prepare(model, resources, revision, *, read=None):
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
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 /.-]{0,20}", profile.imprint)
                or not DRAWING.fullmatch(profile.motif) or not profile.direction.strip()
                or not all(HEX.fullmatch(color) for color in profile[3:6])):
            raise ValueError(f"Invalid or duplicate course case design: {name}")
        keys.add(profile.key)
        designs.add(profile.design)
        if name in INLINE_MARKS:
            # Only the two reviewed, path-only marks may enter a generated SVG.
            path, expected = INLINE_MARKS[name]
            raw = read(path) if read else (Path(__file__).resolve().parents[2] / path).read_bytes()
            raw = raw.replace(b"\r\n", b"\n")
            if sha256(raw).hexdigest() != expected:
                raise ValueError(f"Unreviewed course mark: {name}")
            profile = profile._replace(mark=raw.decode("utf-8").strip())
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
    accent = badge.accent
    plate = "M38 111H122A18 18 0 0 1 140 129V133A18 18 0 0 1 122 151H38A18 18 0 0 1 20 133V129A18 18 0 0 1 38 111Z"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <path id="flame" d="{SHAPES["campfire"]}"/>
  <linearGradient id="rim" x2=".4" y2="1">
    <stop stop-color="#fff"/><stop offset=".3" stop-color="{accent}"/>
    <stop offset=".6" stop-color="#e2edf6"/><stop offset="1" stop-color="{accent}"/>
  </linearGradient>
  <linearGradient id="porcelain" x2=".15" y2="1">
    <stop stop-color="#f8faff"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#bfd0e1"/>
  </linearGradient>
  <linearGradient id="enamel" x2="0" y2="1">
    <stop stop-color="#343452"/><stop offset="1" stop-color="#0a0a23"/>
  </linearGradient>
  <clipPath id="enamel-face"><path d="{plate}"/></clipPath>
</defs>
<g stroke-linejoin="round">
  <use href="#flame" transform="translate(0 1)" fill="#0a0a23" stroke="#0a0a23" stroke-width="4"/>
  <use href="#flame" fill="url(#porcelain)" stroke="url(#rim)" stroke-width="1.2"/>
  <path d="{plate}" fill="#0a0a23" stroke="#0a0a23" stroke-width="5"/>
  <path d="{plate}" fill="url(#enamel)" stroke="url(#rim)" stroke-width="2.6"/>
</g>
<path d="M56 120V142" stroke="#9395ac" stroke-width=".8"/>
<path d="{badge.path}" transform="translate(24 116.6) scale(.6)" fill="none" stroke="{accent}"
  stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>
<text x="96" y="137" fill="#fff" text-anchor="middle" clip-path="url(#enamel-face)"
  font-family="Consolas,monospace" font-size="17" font-weight="700" letter-spacing="1">{escape(badge.label)}</text>
</svg>'''.encode()


# Light enamel needs dark ink; a pale metallic line disappears on a small pin.
PORCELAIN = {
    "anthropic": ("#f7f1e7", "#352621", "#b85132"),
    "bosi": ("#fff1cf", "#153942", "#156256"),
    "google": ("#ffffff", "#233750", "#265eba"),
    "google-cloud": ("#f7fbff", "#203550", "#286bd1"),
    "hubspot": ("#fff6ee", "#183953", "#bd401e"),
    "kaggle": ("#e8faff", "#14415b", "#036e9c"),
    "mit": ("#f8f8f6", "#30313b", "#991a40"),
    "nptel": ("#fff0d5", "#59231e", "#a73521"),
    "helsinki": ("#f3fafb", "#162a3e", "#206285"),
    "skillup": ("#fffdf8", "#173360", "#1356b1"),
}
INLAYS = {
    "anthropic": '<path d="M21 16v128M25 18v125" stroke-width="1.4"/>',
    "bosi": '<path d="M25 12v132M29 12v132M116 12v28h28M25 131h121" stroke-width="2"/>',
    "cbre-forage": '<path d="M10 40h13v62H10m140-62h-13v62h13M14 124h132"/>',
    "datatalks": '<path d="M27 51v27m6-17v23m94-23v23m6-33v27" stroke-width="2.6"/>',
    "databricks": '<path d="M13 12l67 15 67-15m-134 99 67 27 67-27" stroke="#ff654a" stroke-width="5"/>',
    "docker": '<path d="M9 48h142M24 56v36m7-36v36m98-36v36m7-36v36M9 116h142"/>',
    "fsdl": '<path d="M14 28h23m86 0h23M10 99l26 12m88 0 26-12M10 107l42 20m56 0 42-20" stroke-width="3"/>',
    "hubspot": '<path d="M16 80h14l9-14m82 0 9 14h14"/><circle cx="39" cy="66" r="3"/><circle cx="121" cy="66" r="3"/>',
    "ibm": '<path d="M10 17h140M10 23h140M10 29h140m-140 99h140m-140 6h140" stroke-width="3"/>',
    "kaggle": '<path d="M20 25v110m9-110v110" stroke-width="3" stroke="#20b9e7"/>',
    "langchain": '<path d="M32 49q-11 12 0 25l5 6m1-14-6 8q-10 12 0 20M128 49q11 12 0 25l-5 6m-1-14 6 8q10 12 0 20" stroke-width="2.5" stroke-linecap="round"/>',
    "linux": '<path d="M18 56V22h32m60 115h29v-33" stroke-width="7"/>',
    "cncf": '<path d="M23 66V42l22-22h24m68 72v24l-22 22H91" stroke-width="4"/>',
    "made-ml": '<path d="M26 32v62m9-45v45m9-45v45m72-45v45m9-45v45m9-62v62M18 57h31m-31 14h31M18 85h31m62-28h31m-31 14h31m-31 14h31" opacity=".63"/>',
    "mit": '<path d="M18 28h10v60H18zM31 28h4v36h-4zM117 127h27v7h-27z" fill="currentColor" stroke="none"/>',
    "microsoft": '<path d="M10 52h140" stroke-width="3" stroke-dasharray="33 4" opacity=".8"/>',
    "n8n": '<path d="M35 27v34l-12 18 12 18v34m90-104v34l12 18-12 18v34" stroke-width="2.4"/>' +
           "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#ff7899" stroke="#36152f" stroke-width="1.5"/>'
                   for x in (35, 125) for y in (27, 61, 97, 131)),
    "nptel": '<path d="M18 78a62 62 0 0 1 124 0M28 111a62 62 0 0 0 104 0" stroke="#d89943" stroke-width="3"/>',
    "openai": '<circle cx="80" cy="79" r="62"/><circle cx="80" cy="79" r="56" stroke-dasharray="31 56"/>',
    "openlearn": '<path d="M17 26q32-12 63 0 31-12 63 0M20 126q29-4 60 13 31-17 60-13"/>',
    "opentelemetry": '<path d="M13 86h15l5-26 6 24 4-8h8m58 0h8l4-10 6 22 6-25 5 23h16" stroke-width="2.5"/>',
    "pendo": '<path d="M95 20h44v44m-14-31 26-26" stroke="#ff709f" stroke-width="6"/>',
    "portswigger": '<path d="M11 24v66l27 30m111-96v66l-27 30" stroke="#ff713e" stroke-width="9"/>',
    "pmi": '<path d="M15 24h60" stroke="#f8a058" stroke-width="6"/><path d="M83 24h66" stroke="#55c9bd" stroke-width="6"/>',
    "qdrant": '<path d="M16 33l28 16v40l-28 15m128-71-28 16v40l28 15" fill="#ef4166" stroke-width="2"/><path d="M17 39l14 15v29L16 99m127-60-14 15v29l15 16" stroke-width="2"/>',
    "salesforce": '<path d="M6 106l22-30 14 15 7-6m62 2 8 5 15-16 20 27" stroke-width="2.5"/>',
    "saylor": '<path d="M27 92V55M32 92V55M128 92V55M133 92V55M22 52h15m86 0h15" stroke-width="1.6"/>',
    "skillup": '<path d="M90 149l37-29h26M10 99l20-17" stroke="#f48a32" stroke-width="8"/>',
    "snowflake": '<path d="M20 50l22 22-22 22M140 50l-22 22 22 22M9 72h33m76 0h33" stroke-width="2"/>',
    "odin": '<path d="M12 22l16 36-6 53 37 25m89-114-16 36 6 53-37 25" stroke-width="3"/>',
    "hp-life": '<path d="M9 101l32-82m-19 82 32-82m52 121 32-82m-19 82 32-82" stroke-width="4"/>',
    "dbt": '<path d="M12 42l23 30-23 30M148 42l-23 30 23 30" stroke="#ff8067" stroke-width="4"/>',
    "fastai": '<path d="M10 64h23M10 73h32M10 82h23M148 64h-23m23 9h-32m32 9h-23" stroke-width="3"/>',
    "kubernetes": '<path d="M40 55q-8 17 0 34M120 55q8 17 0 34" stroke-width="10" stroke-dasharray="3 7"/>',
    "harvard": '<path d="M14 23h132M19 27h122M34 117l46 26 46-26" stroke-width="1.3"/>',
    "yc": '<path d="M15 21h130M15 135h130" stroke-width="4"/>',
    "futureskills": '<path d="M15 116l19-19m92-38 19-19" stroke-width="6"/>',
}


def face_inlay(profile):
    if profile.key in {"google", "google-cloud"}:
        return "".join(
            f'<path d="M80 14a65 65 0 0 1 65 65" transform="rotate({n * 90} 80 79)" '
            f'stroke="{color}" stroke-width="5"/>'
            for n, color in enumerate(("#d85543", "#e6a51a", "#17925c", "#3974d4")))
    if profile.shape in {"ticket", "repository"}:
        default = '<path d="M19 25h122m-122 91h122" stroke-dasharray="3 4"/>'
    else:
        default = '<path d="M37 96h86" stroke-width="1.5"/>'
    return INLAYS.get(profile.key, default)


def signature(profile, ink, accent):
    length = len(profile.imprint)
    size = min(12, 93 / length)
    x, y = 92, 42
    mark = f"translate({65 - length * size * .71 / 2:.1f} 26) scale(.5)"
    # The circular inlay narrows above the shoulder. Inset the whole imprint, including its mark.
    if profile.key == "google":
        x, y, mark = 89, 46, "translate(38 30) scale(.5)"
    elif profile.key == "google-cloud":
        x, y, size, mark = 89, 47, 7.5, "translate(33 32) scale(.45)"
    return f'''<path d="{profile.motif}" transform="{mark}"
  fill="none" stroke="{accent}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<text x="{x}" y="{y}" fill="{ink}" font-size="{size:.1f}" letter-spacing=".3">{escape(profile.imprint)}</text>'''


def svg(item, badge):
    if badge.accent:
        return campfire_svg(item, badge)
    profile = badge.provider
    if profile.key == "hashicorp":
        return hashicorp_svg(item, badge)
    if profile.mark:
        return marked_course_svg(item, badge)
    if profile.key in {"iit-madras", "iit-kharagpur"}:
        return institute_medallion(item, badge)
    shape = SHAPES[profile.shape]
    paper = profile.key in PORCELAIN
    field, ink, accent = PORCELAIN.get(profile.key, (profile.enamel, "#fffdf8", profile.metal))
    base = "#fff" if paper else profile.lining
    max_size = 14 if profile.key in {"google", "google-cloud"} else 16
    size = min(max_size, 132 / len(badge.label))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <linearGradient id="alloy" x2=".55" y2="1">
    <stop stop-color="#7a838b"/><stop offset=".18" stop-color="#fbf9ed"/>
    <stop offset=".38" stop-color="{profile.metal}"/><stop offset=".53" stop-color="#74818a"/>
    <stop offset=".74" stop-color="#ececea"/><stop offset="1" stop-color="#626f78"/>
  </linearGradient>
  <linearGradient id="enamel" x2=".27" y2="1">
    <stop stop-color="{field}"/><stop offset=".26" stop-color="{field}"/>
    <stop offset="1" stop-color="{base}"/>
  </linearGradient>
  <linearGradient id="ink" x2="0" y2="1">
    <stop stop-color="{ink}"/><stop offset=".86" stop-color="{accent}"/>
  </linearGradient>
  <clipPath id="face"><path d="{shape}" transform="translate(80 80) scale(.93) translate(-80 -80)"/></clipPath>
</defs>
<path d="{shape}" transform="translate(0 2)" fill="{profile.lining}" stroke="{profile.lining}" stroke-width="2" stroke-linejoin="round"/>
<path d="{shape}" fill="url(#alloy)" stroke="#f7f4ea" stroke-opacity=".65" stroke-linejoin="round"/>
<path d="{shape}" transform="translate(80 80) scale(.942) translate(-80 -80)" fill="url(#enamel)" stroke="{profile.lining}" stroke-width="1.4"/>
<g clip-path="url(#face)">
  <path d="M0 96H160V155H0Z" fill="{profile.lining}" opacity="{'.06' if paper else '.36'}"/>
  <g fill="none" stroke="currentColor" color="{accent}" opacity="{'.95' if profile.key in ('google', 'google-cloud') else '.63'}">{face_inlay(profile)}</g>
  <path d="M0 68Q86 53 160 15V0H0Z" fill="#fff" opacity=".075"/>
</g>
<g text-anchor="middle" font-family="Arial,sans-serif" font-weight="700">{signature(profile, ink, accent)}</g>
<g transform="translate(53 45) scale(1.125)" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="{badge.path}" transform="translate(0 1.2)" stroke="{profile.lining}" stroke-opacity="{'.14' if paper else '.8'}" stroke-width="3.5"/>
  <path d="{badge.path}" stroke="url(#ink)" stroke-width="2.9"/>
</g>
<text x="80" y="111" fill="{ink}" text-anchor="middle" font-family="Arial,sans-serif" font-size="{size:.1f}" font-weight="700">{escape(badge.label)}</text>
<text x="80" y="125" fill="{accent}" text-anchor="middle" font-family="monospace" font-size="7.5" font-weight="700" letter-spacing="1.5">STUDY</text>
</svg>'''.encode()


def marked_course_svg(item, badge):
    p = badge.provider
    # Align the painted bounds, not the transparent padding in the original viewBox.
    if p.key == "aws":
        position = "translate(6.3 9) scale(.043)"
        light, dark = "#324a64", "#101e30"
    else:
        position = "translate(17 -10) scale(.49)"
        light, dark = "#58404c", "#261b28"
    plate = "M26 92H134Q147 92 147 105V138Q147 151 134 151H26Q13 151 13 138V105Q13 92 26 92Z"
    size = min(16, 123 / len(badge.label))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <linearGradient id="metal" x2=".55" y2="1">
    <stop stop-color="#fff5c7"/><stop offset=".23" stop-color="{p.metal}"/>
    <stop offset=".48" stop-color="#fff1c8"/><stop offset=".65" stop-color="#995d23"/>
    <stop offset=".83" stop-color="#ffe6a1"/><stop offset="1" stop-color="{p.metal}"/>
  </linearGradient>
  <linearGradient id="cover" x2=".18" y2="1">
    <stop stop-color="{light}"/><stop offset=".7" stop-color="{p.lining}"/><stop offset="1" stop-color="{dark}"/>
  </linearGradient>
  <clipPath id="face"><path d="{plate}"/></clipPath>
</defs>
<path d="{plate}" fill="{p.lining}" stroke="{dark}" stroke-width="7"/>
<path d="{plate}" fill="url(#cover)" stroke="url(#metal)" stroke-width="4"/>
<g transform="{position}">{p.mark}</g>
<circle cx="34" cy="123" r="15" fill="#fffaf1" stroke="url(#metal)" stroke-width="2"/>
<path d="{badge.path}" transform="translate(34 123) scale(.52) translate(-24 -24)"
  stroke="{p.lining}" stroke-width="3.7" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<text x="97" y="121" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-size="{size:.1f}"
  font-weight="700" fill="#fffaf0">{escape(badge.label)}</text>
<text x="98" y="139" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-size="10"
  font-weight="600" letter-spacing="2" fill="{p.metal}">STUDY</text>
</svg>'''.encode()


def hashicorp_svg(item, badge):
    p = badge.provider
    die = ("M77 9Q80 8 83 9L142 32Q147 34 147 39V121Q147 126 142 128"
           "L83 151Q80 152 77 151L18 128Q13 126 13 121V39Q13 34 18 32Z")
    tutorial = item["id"] == "fde-terraform-tutorials"
    glint = ("M6 13L16 8 26 13 16 18ZM26 18L41 25 31 30 25 27 26 26Z"
             if tutorial else "M7 11L23 19V35L7 27Z")
    fold = '<path d="M25 27L31 30 41 25M31 30V42" stroke-width="2"/>' if tutorial else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{die}"/></clipPath>
  <linearGradient id="silver" x2=".42" y2="1">
    <stop stop-color="#aba4c6"/><stop offset=".17" stop-color="#fff"/>
    <stop offset=".34" stop-color="{p.metal}"/><stop offset=".54" stop-color="#8c819f"/>
    <stop offset=".78" stop-color="#fff"/><stop offset="1" stop-color="#9b90b2"/>
  </linearGradient>
  <radialGradient id="amethyst" cx=".4" cy=".28" r=".78">
    <stop stop-color="#7b42c6"/><stop offset=".48" stop-color="{p.enamel}"/>
    <stop offset="1" stop-color="#2d1256"/>
  </radialGradient>
  <linearGradient id="ivory" x2="0" y2="1">
    <stop stop-color="#f1ebff"/><stop offset=".35" stop-color="#fff"/><stop offset="1" stop-color="#dfdaf2"/>
  </linearGradient>
</defs>
<path d="{die}" fill="{p.lining}" stroke="{p.lining}" stroke-width="7"/>
<path d="{die}" fill="url(#amethyst)" stroke="url(#silver)" stroke-width="5"/>
<g clip-path="url(#face)">
  <path d="M13 34L44 21 31 45V82L13 94ZM147 34L116 21 129 45V82L147 94Z
           M13 119H31L55 142L13 128ZM147 119H129L105 142L147 128Z" fill="#fff" opacity=".1"/>
  <path d="M13 34L31 45V82L13 70ZM147 34L129 45V82L147 70Z" fill="{p.metal}" opacity=".35"/>
  <path d="M13 34L31 45V82M147 34L129 45V82" fill="none" stroke="#fff" stroke-opacity=".32" stroke-width=".6"/>
  <path d="M13 94H147V119H13Z" fill="url(#ivory)" stroke="#35165f" stroke-width=".9"/>
</g>
<path d="{die}" fill="none" stroke="{p.lining}"/>
<g transform="translate(50.72 36) scale(1.22)" fill="none" stroke="url(#ivory)" stroke-linecap="round" stroke-linejoin="round">
  <path d="{badge.path}" transform="translate(0 .9)" stroke="#2e0b57" stroke-opacity=".65" stroke-width="2.9"/>
  <path d="{glint}" fill="{p.metal}" opacity=".55" stroke="none"/>
  {fold}
  <path d="{badge.path}" stroke-width="2.5"/>
</g>
<text x="80" y="40" fill="#fff" font-family="Segoe UI,Arial,sans-serif" font-size="12" font-weight="700" letter-spacing=".45" text-anchor="middle">{escape(p.imprint)}</text>
<text x="80" y="{112 if tutorial else 111.5}" fill="#271743" font-family="Segoe UI,Arial,sans-serif" font-size="{16 if tutorial else 13.5}" font-weight="700" text-anchor="middle">{escape(badge.label)}</text>
<text x="80" y="135" fill="#fff" font-family="Segoe UI,Arial,sans-serif" font-size="10.5" font-weight="600" letter-spacing="1.6" text-anchor="middle">STUDY</text>
</svg>'''.encode()


def institute_medallion(item, badge):
    p = badge.provider
    shape = SHAPES[p.shape]
    if p.key == "iit-madras":
        field = "#dca94f"
        emblem = f'''<g stroke="#391d19" stroke-linejoin="round" stroke-width="1.8">
  <path d="M80 36C75 52 58 61 73 79H87C102 61 83 52 80 36Z" fill="#fff8ec"/>
  <path d="M80 51C77 58 71 63 80 70C89 63 83 58 80 51Z" fill="#cd351d"/>
  <path d="M80 70V81" stroke-width="3"/>
  <path d="M43 75Q49 68 80 76Q111 68 117 75Q80 88 43 75Z" fill="#fff9ea"/>
  <path d="{p.motif}" transform="translate(35 22.5) scale(1.875)" fill="{p.enamel}" stroke-width="1.1"/>
</g>'''
    else:
        field = "#f6f5ec"
        emblem = f'''<g transform="translate(44 32) scale(1.5)" stroke="{p.enamel}" stroke-width="2.4" stroke-linejoin="round" fill="none">
  <path d="{p.motif}"/>
  <circle cx="24" cy="6" r="2"/><circle cx="9" cy="14" r="2"/><circle cx="39" cy="14" r="2"/>
  <circle cx="16" cy="8" r="2"/><circle cx="32" cy="8" r="2"/>
</g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <linearGradient id="edge" x2=".64" y2="1"><stop stop-color="#f7f3df"/>
    <stop offset=".25" stop-color="{p.metal}"/><stop offset=".54" stop-color="{p.lining}"/>
    <stop offset=".79" stop-color="{p.metal}"/><stop offset="1" stop-color="#737674"/></linearGradient>
  <radialGradient id="field" cx=".35" cy=".28" r=".82"><stop stop-color="#fff9ee"/>
    <stop offset=".65" stop-color="{field}"/><stop offset="1" stop-color="{field}"/></radialGradient>
  <path id="top" d="M26 79a54 54 0 0 1 108 0"/>
  <path id="bottom" d="M18 79a62 62 0 0 0 124 0"/>
</defs>
<path d="{shape}" fill="{p.enamel}" stroke="url(#edge)" stroke-width="3.5" stroke-linejoin="round"/>
<circle cx="80" cy="79" r="66" fill="none" stroke="{p.metal}"/>
<circle cx="80" cy="79" r="49" fill="url(#field)" stroke="#fff7e9" stroke-width="2"/>
<g text-anchor="middle" fill="#fffaed" font-family="Arial,sans-serif" font-weight="700" letter-spacing="1.3">
  <text font-size="12"><textPath href="#top" startOffset="50%">{escape(p.imprint)}</textPath></text>
  <text font-size="10.5"><textPath href="#bottom" startOffset="50%">{escape(badge.label)}</textPath></text>
</g>
<circle cx="22" cy="79" r="2.5" fill="{p.metal}"/><circle cx="138" cy="79" r="2.5" fill="{p.metal}"/>
{emblem}
<path d="{badge.path}" transform="translate(68 95) scale(.5)" fill="none" stroke="{p.enamel}" stroke-width="3" stroke-linecap="round"/>
<text x="80" y="121" fill="{p.lining}" text-anchor="middle" font-family="monospace" font-size="7" letter-spacing="1.5">STUDY</text>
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
            f'[data-study-metal="{key}"]{{--badge-back-tint:{enamel};--badge-back-accent:{metal}}}\n'
        )
    output[STYLESHEET] = "".join(css).encode()
    return output
