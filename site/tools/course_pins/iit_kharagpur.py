from html import escape
from math import cos, sin, tau


def render(item, badge):
    p = badge.provider
    profile = ((-.35, 70), (-.26, 74.5), (-.21, 75.5), (.21, 75.5), (.26, 74.5), (.35, 70))
    teeth = []
    for tooth in range(16):
        for offset, radius in profile:
            angle = (tooth + offset) * tau / 16
            teeth.append(f"{80 + radius * sin(angle):.2f} {79 - radius * cos(angle):.2f}")
    gear = "M" + "L".join(teeth) + "Z"
    face = "M80 13a66 66 0 1 1 0 132 66 66 0 1 1 0-132Z"
    pads = ((50, 37), (65, 30), (95, 30), (110, 37))
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="3.3"/>' for x, y in pads)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <path id="gear" d="{gear}"/>
  <clipPath id="face"><path d="{face}"/></clipPath>
  <linearGradient id="steel" x2=".56" y2="1">
    <stop stop-color="#668db2"/><stop offset=".19" stop-color="#fff"/>
    <stop offset=".37" stop-color="{p.metal}"/><stop offset=".54" stop-color="#517ba3"/>
    <stop offset=".77" stop-color="#eefaff"/><stop offset="1" stop-color="#6286a6"/>
  </linearGradient>
  <radialGradient id="blue" cx=".42" cy=".22" r=".8">
    <stop stop-color="#217bcc"/><stop offset=".52" stop-color="{p.enamel}"/>
    <stop offset="1" stop-color="{p.lining}"/>
  </radialGradient>
  <linearGradient id="porcelain" x2=".09" y2="1">
    <stop stop-color="#dcedfc"/><stop offset=".42" stop-color="#fff"/><stop offset="1" stop-color="#c4dff4"/>
  </linearGradient>
</defs>
<g stroke-linejoin="round">
  <use href="#gear" transform="translate(0 .8)" fill="{p.lining}" stroke="{p.lining}" stroke-width="4.6"/>
  <use href="#gear" fill="url(#steel)" stroke="url(#porcelain)" stroke-width="1.2"/>
  <use href="#gear" transform="translate(80 79) scale(.972) translate(-80 -79)" fill="none" stroke="#214e77" stroke-opacity=".45"/>
  <circle cx="80" cy="79" r="68.4" fill="{p.lining}"/>
  <circle cx="80" cy="79" r="67" fill="url(#steel)"/>
  <path d="{face}" fill="url(#blue)"/>
  <g clip-path="url(#face)">
    <path d="M12 93H148V121H12Z" fill="url(#porcelain)" stroke="{p.lining}" stroke-width="1.6"/>
    <path d="M42 129H54M106 129H118" stroke="{p.metal}" stroke-width="1.3"/>
  </g>
  <g fill="none" stroke="#e9f9ff" stroke-width="3.6">
    <path d="M80 60V25M65 30V34L80 46L95 34V30M50 37V40L56 46H70L80 56L90 46H104L110 40V37"/>
    <g fill="{p.enamel}" stroke="#9ef4ff" stroke-width="3">{nodes}</g>
    <circle cx="80" cy="25" r="4.7" fill="#ffbf54" stroke-width="2.2"/>
  </g>
  <g stroke="{p.lining}" stroke-width="1.8">
    <path d="M40 55Q61 53 80 63Q99 53 120 55V65Q99 63 80 73Q61 63 40 65Z" fill="#7acbff"/>
    <path d="M44 51Q62 49 80 59Q98 49 116 51V61Q98 59 80 69Q62 59 44 61ZM80 59V69" fill="url(#porcelain)"/>
    <path d="M49 56Q61 56 75 62M85 62Q99 56 111 56" fill="none" stroke="#87b3da" stroke-width="1.2" stroke-linecap="round"/>
  </g>
</g>
<path d="{badge.path}" transform="translate(44 107) scale(.53) translate(-24 -22.5)" fill="none"
  stroke="{p.enamel}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
<text x="80" y="88" fill="#fff" text-anchor="middle" font-family="Arial,sans-serif"
  font-size="14.2" font-weight="700" letter-spacing=".15">{escape(p.imprint)}</text>
<text x="92" y="114.5" fill="{p.lining}" text-anchor="middle" font-family="Arial,sans-serif"
  font-size="21" font-weight="700" letter-spacing=".1">{escape(badge.label)}</text>
<text x="80.8" y="133" fill="#edfaff" text-anchor="middle" font-family="Arial,sans-serif"
  font-size="11" font-weight="700" letter-spacing="1.6">STUDY</text>
</svg>'''.encode()
