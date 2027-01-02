from html import escape
from math import cos, radians, sin


def _gear():
    # Leave the bottom quarter open for the projecting book and its plinth.
    points = []
    for angle in range(-126, 127, 18):
        for offset, radius in ((-4.3, 61), (-4.3, 68.5), (4.3, 68.5), (4.3, 61)):
            a = radians(angle + offset)
            points.append(f"{80 + radius * sin(a):.2f} {71.75 - radius * cos(a):.2f}")
    return "M" + " ".join(points) + "L116 101L105 91H55L44 101Z"


GEAR = _gear()
BOOK = "M28 137L53 87Q58 78 80 86Q102 78 107 87L132 137Q108 125 84 137Q80 141 76 137Q52 125 28 137Z"
BASE = "M31 133.5H129L139 156.5H21Z"


def render(item, badge):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{GEAR}{BOOK}{BASE}" clip-rule="nonzero"/></clipPath>
  <linearGradient id="edge" x2=".75" y2="1">
    <stop stop-color="#a6bad5"/><stop offset=".2" stop-color="white"/><stop offset=".42" stop-color="#8791a9"/>
    <stop offset=".69" stop-color="#f7fbff"/><stop offset=".82" stop-color="#7a8aaa"/><stop offset="1" stop-color="#deefff"/>
  </linearGradient>
  <path id="college" d="M33 71a47 47 0 1 1 94 0"/>
  <g id="leaves">
    <path d="M80 106Q76 100 67 108C77 97 79 86 77 75Q70 62 57 69Q68 58 77 69Q73 53 55 49Q69 46 77 57Q77 51 72 45Q81 48 80 60Z"/>
    <path d="M53 50Q59 39 68 45Q72 56 62 53Q57 49 53 50ZM55 69Q61 57 68 63Q71 71 62 70Q57 67 55 69Z"/>
    <path d="M62 53Q41 47 47 65Q51 78 68 73L78 70" stroke="#291973" stroke-width="1.2" fill="none"/>
  </g>
</defs>
<g fill="#291973">
  <path d="{GEAR}" stroke="url(#edge)" stroke-width="2" paint-order="stroke"/>
  <path d="M80 26a45 45 0 1 0 0 90a45 45 0 1 0 0-90Z" fill="#fcfcff"/>
  <path d="{BOOK}" stroke="url(#edge)" stroke-width="3.6" fill="white"/>
  <path d="{BOOK}" stroke="#291973" stroke-width="2.5" fill="white"/>
  <path d="M80 85V137M54 86L34 132Q53 123 80 133Q107 123 126 132L106 86
           M57 85L41 127Q58 121 80 130Q102 121 119 127L103 85" stroke="#291973" stroke-width="1.6" fill="none"/>
  <use href="#leaves"/><use href="#leaves" transform="translate(160) scale(-1 1)"/>
  <path d="M80 32C78 37 69 44 79 47V73H81V47C91 44 82 37 80 32Z"/>
  <path d="M78 117H82V129Q91 134 80 138Q69 134 78 129Z"/>
  <path d="M56 107H104V123H56Z" fill="white"/>
  <path d="{BASE}" stroke="url(#edge)" stroke-width="2.4" paint-order="stroke"/>
</g>
<path d="{badge.path}" transform="translate(55 146) scale(.32) translate(-24 -24)"
  stroke="#f2f6ff" stroke-linejoin="round" stroke-linecap="round" stroke-width="4" fill="none"/>
<text font-size="11" letter-spacing=".8" fill="white"><textPath href="#college" startOffset="50%">{escape(badge.provider.imprint)}</textPath></text>
<text x="80.6" y="119" font-size="10.8" letter-spacing="1" fill="#291973">STUDY</text>
<text x="88" y="150" font-size="12" fill="white">{escape(badge.label)}</text>
</svg>'''.encode()
