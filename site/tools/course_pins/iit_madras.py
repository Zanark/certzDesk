from html import escape


def render(item, badge):
    # The Madras outline is round; the tall flame and gold field occupy the center.
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-weight="700">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="M80 4a76 76 0 1 1 0 152a76 76 0 1 1 0-152Z"/></clipPath>
  <linearGradient id="brass" x2=".64" y2="1">
    <stop stop-color="#ffe8a4"/><stop offset=".21" stop-color="#a85619"/><stop offset=".4" stop-color="#fff4c7"/>
    <stop offset=".73" stop-color="#985024"/><stop offset=".9" stop-color="#ffd17a"/><stop offset="1" stop-color="#fff3cd"/>
  </linearGradient>
  <radialGradient id="gold" cx=".39" cy=".26" r=".74">
    <stop stop-color="#f7d87e"/><stop offset=".68" stop-color="#dca949"/><stop offset="1" stop-color="#cb903a"/>
  </radialGradient>
  <path id="college" d="M20 80a60 60 0 1 1 120 0"/>
  <path id="subject" d="M10.5 80a69.5 69.5 0 1 0 139 0"/>
</defs>
<circle cx="80" cy="80" r="78" fill="#45150d"/>
<circle cx="80" cy="80" r="75.7" fill="#781f19" stroke="url(#brass)" stroke-width="3"/>
<circle cx="80" cy="80" r="56" fill="url(#gold)" stroke="#fffbeb" stroke-width="1.9"/>
<g stroke="#271815" stroke-linejoin="round">
  <path d="M41 84C43 116 117 116 119 84Z" fill="#781f19" stroke-width="2"/>
  <path d="M41 84C41 74 119 74 119 84Q100 92 80 86Q59 92 41 84Z" fill="#fffdf2" stroke-width="1.5"/>
  <path d="M80 31C78 43 55 60 74 87L80 86L86 87C105 60 82 43 80 31Z" fill="#fffdf4" stroke-width="1.5"/>
  <path d="M80 86V67" stroke-width="2.6"/>
  <path d="M80 72C76 72 77 68 71 66L75 65Q70 62 74 50L77 53L80 49L83 53L86 50Q90 62 85 65L89 66C83 68 84 72 80 72Z" fill="#de2419" stroke-width="1.45"/>
  <path d="M76 64Q75 60 80 51Q85 60 84 64Q80 62 76 64ZM80 72Q74 66 80 65Q86 66 80 72Z" fill="#d12717" stroke-width="1.25"/>
</g>
<path d="M56 106L76 109L73 111L102 115L80 114L83 112L67 111L70 109Z" fill="#fff8df"/>
<path d="{badge.path}" transform="translate(14.5 80) scale(.29) translate(-24 -24)" fill="none"
  stroke="#ffe7b0" stroke-linecap="round" stroke-linejoin="round" stroke-width="6"/>
<circle cx="145.5" cy="80" r="2.6" fill="#ffe7b0"/>
<text font-size="13.8" letter-spacing="1.4" fill="white"><textPath href="#college" startOffset="50%">{escape(badge.provider.imprint)}</textPath></text>
<text font-size="12.6" letter-spacing=".7" fill="white"><textPath href="#subject" startOffset="50%">{escape(badge.label)}</textPath></text>
<text x="81" y="126.5" font-size="10.6" letter-spacing="1.7" fill="#561711">STUDY</text>
</svg>'''.encode()
