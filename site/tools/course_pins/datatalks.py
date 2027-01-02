from html import escape


INLAYS = {
    "ai-datatalks-dev-tools": (15.5, '''<rect x="4" y="7" width="36" height="33" rx="6" fill="#384787"/>
    <path d="M4 16V13Q4 7 10 7H34Q40 7 40 13V16Z" fill="#fff8ed"/>
    <path d="M10 11.5H11M16 11.5H17" stroke-width="2.5"/>
    <path d="M11 23L16 28 11 33M20 33H23" stroke="white" stroke-width="3.6"/>
    <path d="M36 18Q37 29 46 31Q37 33 36 44Q34 33 25 31Q34 29 36 18Z" fill="#ffcf4b" stroke-width="2.6"/>'''),
    "fde-datatalks-data-engineering-zoomcamp": (14, '''<path d="M4 12H29V35C29 44 4 44 4 35Z" fill="#40c8d8"/>
    <ellipse cx="16.5" cy="12" rx="12.5" ry="6" fill="#c2fffa"/>
    <path d="M4 21C4 29 29 29 29 21M4 29C4 37 29 37 29 29" stroke-width="2.6"/>
    <path d="M21 22H34V16L45 26 34 36V30H21Z" fill="#fff8d7" stroke-width="2.8"/>'''),
    "fde-datatalks-ml-zoomcamp": (14, '''<path d="M5 6V41H44" stroke-width="4"/>
    <path d="M13 32L21 18 31 23 41 10V34H13Z" fill="#ffc15e" stroke="none"/>
    <path d="M13 32L21 18 31 23 41 10" stroke-width="4"/>
    <g fill="#fff8df" stroke-width="2.4">
      <circle cx="13" cy="32" r="3.2"/><circle cx="21" cy="18" r="3.2"/>
      <circle cx="31" cy="23" r="3.2"/><circle cx="41" cy="10" r="3.2"/>
    </g>'''),
    "fde-datatalks-mlops-zoomcamp": (16, '''<path d="M6 21C9 4 28 0 39 15M30 15L39 16 40 7
      M42 27C39 44 20 48 9 33M18 33L9 32 8 41" stroke-width="4.5"/>
    <path d="M24 13L34 18.5V30L24 35 14 30V18.5Z" fill="#65e6af"/>
    <path d="M14 18.5L24 24 34 18.5 24 13Z" fill="#ebfff5" stroke-width="2.4"/>
    <path d="M24 24V35" stroke-width="2.4"/>'''),
    "fde-datatalks-llm-zoomcamp": (13, '''<path d="M17 17H38Q44 17 44 23V33Q44 38 39 38V44L30 38H17Z" fill="#ff91ba"/>
    <path d="M9 6H31Q37 6 37 12V24Q37 30 31 30H21L11 37V30Q3 30 3 24V12Q3 6 9 6Z" fill="#fff9fa"/>
    <path d="M12 18H12.1M20 18H20.1M28 18H28.1" stroke-width="5"/>'''),
}


def render(item, badge):
    # The masthead has a lilac balloon with rounded DTC lettering, unlike the blue favicon.
    die = ("M38 10C60 6 99 6 121 11Q150 16 152 40Q155 72 151 97C148 124 132 131 103 130"
           "Q101 143 94 153Q90 140 80 132C58 131 39 130 26 123Q11 116 8 95"
           "C6 72 6 51 9 35Q13 15 38 10Z")
    size, inlay = INLAYS[item["id"]]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" fill="#1e2136"
  stroke-linejoin="round" stroke-linecap="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="silver" x2=".45" y2="1">
    <stop stop-color="#666e96"/><stop offset=".18" stop-color="#ffffff"/>
    <stop offset=".34" stop-color="#909abd"/><stop offset=".58" stop-color="#f9fbff"/>
    <stop offset=".76" stop-color="#73799c"/><stop offset="1" stop-color="#e1e9ff"/>
  </linearGradient>
  <radialGradient id="lilac" cx=".39" cy=".32" r=".72">
    <stop stop-color="#d4d8ff"/><stop offset=".58" stop-color="#b9bff0"/>
    <stop offset="1" stop-color="#848dce"/>
  </radialGradient>
  <linearGradient id="ink" x2=".08" y2="1">
    <stop stop-color="#414766"/><stop offset=".42" stop-color="#242844"/><stop offset="1" stop-color="#14172e"/>
  </linearGradient>
  <path id="letters" d="M25 52Q23.5 40 25 27C37 26 44 31 44 40S37 54 25 52Z
    M51 28Q60 27 68 28M59.5 28Q59 40 60 52M92 31C86 23 74 27 74 40C74 53 86 57 93 48"/>
</defs>
<use href="#die" fill="url(#lilac)" stroke="#1e2136" stroke-width="8"/>
<use href="#die" fill="none" stroke="url(#silver)" stroke-width="2.4"/>
<g clip-path="url(#face)" fill="none">
  <path d="M17 31Q23 19 40 16Q58 13 76 13M83 13H90" stroke="#fff" stroke-width="2.4" opacity=".65"/>
  <path d="M88 132L94 143 98 132" fill="#747dbb"/>
  <use href="#letters" stroke="#eef1ff" stroke-width="6.4" y="1.5"/>
  <use href="#letters" stroke="#1e2136" stroke-width="6.2"/>
  <g transform="translate(99 19) scale(.85)" stroke="#1e2136" stroke-width="3.4">
    {inlay}
  </g>
  <rect x="17" y="78" width="126" height="28" rx="8" fill="url(#ink)" stroke="#1e2136" stroke-width="4"/>
  <rect x="17" y="78" width="126" height="28" rx="8" stroke="url(#silver)" stroke-width="1.5"/>
  <path d="M39 117H50M110 117H121" stroke="#464c7b" stroke-width="2.4"/>
</g>
<text x="80" y="72" font-size="13.5" letter-spacing=".2">{escape(badge.provider.imprint)}</text>
<text x="80" y="{92.5 + size * .38:.1f}" font-size="{size}" fill="white">{escape(badge.label)}</text>
<text x="81" y="121" font-size="11.5" letter-spacing="2.2">STUDY</text>
</svg>'''.encode("utf-8")
