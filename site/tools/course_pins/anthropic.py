from html import escape


# The SVG and the offline exam renderer share the supplied print's coordinate
# system. Follow the outermost profile, closing the neck under the wordmark.
CROP = (57, 14, 457, 414)
CLAY = "#cc785c"
ORIGIN = (148, 363)
PROFILE = (
    (140, 307, 114, 229, 128, 176),
    (143, 116, 211, 78, 261, 79),
    (326, 80, 359, 134, 384, 195),
    (389, 213, 404, 234, 426, 254),
    (438, 268, 420, 273, 407, 282),
    (389, 297, 426, 328, 414, 360),
    (410, 374, 423, 400, 405, 405),
    (359, 410, 183, 410, 143, 405),
    (126, 402, 137, 375, *ORIGIN),
)
HUB = (266, 248)
OUTER_NODES = ((93, 277, 13), (135, 155, 12), (232, 43, 13), (388, 91, 12), (392, 213, 12))
RIM_RADII = (19, 16, 11, 9)


def _profile():
    outline = "M%d %dC" % ORIGIN + " ".join(str(n) for curve in PROFILE for n in curve) + "Z"
    spokes = "".join(f"M{HUB[0]} {HUB[1]}L{x} {y}" for x, y, _ in OUTER_NODES)
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in OUTER_NODES)
    return f'''<g id="profile" stroke-linejoin="round">
    <path d="{outline}"/><path d="{spokes}" fill="none"/>{nodes}
  </g>'''


def render(item, badge):
    p = badge.provider
    plate = "M33 107H127Q136 107 136 116V142Q136 153 125 153H35Q24 153 24 142V116Q24 107 33 107Z"
    subject = badge.label.title().replace("Mcp", "MCP")
    finishes = ("#512c20", "url(#copper)", "#763824", CLAY)
    layers = "".join(f'<use href="#profile" fill="{color}" stroke="{color}" stroke-width="{2 * radius}"/>'
                     for radius, color in zip(RIM_RADII, finishes))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  {_profile()}
  <clipPath id="face"><path id="plate" d="{plate}"/></clipPath>
  <linearGradient id="rim" x2=".66" y2="1">
    <stop stop-color="#935334"/><stop offset=".2" stop-color="#fff5d1"/><stop offset=".38" stop-color="#d69b61"/>
    <stop offset=".52" stop-color="#ffedbf"/><stop offset=".74" stop-color="#98532d"/><stop offset=".9" stop-color="#ffe2ae"/>
  </linearGradient>
  <linearGradient id="copper" href="#rim" gradientUnits="userSpaceOnUse" x1="160" y1="25" x2="368" y2="406"/>
  <linearGradient id="ink" x2=".25" y2="1">
    <stop stop-color="#493c37"/><stop offset="1" stop-color="#1e1918"/>
  </linearGradient>
</defs>
<g transform="translate(29 3.5) scale(.25)">
  <g transform="translate(-{CROP[0]} -{CROP[1]})">{layers}</g>
  {p.mark}
</g>
<use href="#plate" fill="url(#ink)" stroke="#512c20" stroke-width="7"/>
<use href="#plate" fill="none" stroke="url(#rim)" stroke-width="4.5"/>
<use href="#plate" fill="none" stroke="#713923" stroke-width="1"/>
<path d="M34 140H42M118 140H126" stroke="#cd935a" stroke-width="1.5"/>
<path d="{badge.path}" transform="translate(55 140) scale(.37) translate(-24 -24)"
  fill="none" stroke="#ffcf9f" stroke-linejoin="round" stroke-linecap="round" stroke-width="3.6"/>
<text x="80" y="127" text-anchor="middle" font-family="Georgia,Cambria,serif"
  font-weight="700" font-size="15" fill="#fff8eb">{escape(subject)}</text>
<text x="90" y="143.8" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-weight="600"
  font-size="10.8" letter-spacing="1.9" fill="#ffedcf">STUDY</text>
</svg>'''.encode()
