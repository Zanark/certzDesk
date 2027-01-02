from html import escape


def render(item, badge):
    p = badge.provider
    # The enamel bridges the three square inlays and carries the clasp behind the flame.
    left = ("M8 34C21 31 26 44 34 40Q35 34 24 28C42 25 43 44 63 40"
            "C53 36 59 26 45 23C61 18 66 34 76 31")
    right = "C108 24 103 45 115 48C131 51 118 55 139 62Q149 65 152 72"
    die = (left + "V16H74V5H86V16H84V22H87" + right +
           "Q142 68 125 70Q114 81 132 81H144L152 89V145L145 152H15L8 145V89L16 81H26"
           "C43 81 30 70 34 61Q37 54 29 52C18 50 23 40 8 34Z")
    flame = (left + "Q87 28 77 22Q82 21 87 22" + right +
             "C140 66 133 73 124 70C118 68 112 72 102 67Q110 72 112 78"
             "C105 73 98 75 88 67Q99 76 101 85C96 79 87 82 81 76"
             "C75 70 45 86 39 64C50 72 61 67 73 68C43 65 63 49 42 52"
             "C15 56 25 40 8 34Z")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="silver" x2=".48" y2="1">
    <stop stop-color="#63717d"/><stop offset=".18" stop-color="#fff"/>
    <stop offset=".36" stop-color="#84909b"/><stop offset=".52" stop-color="#f8fdff"/>
    <stop offset=".7" stop-color="#71818f"/><stop offset=".87" stop-color="#fff"/>
    <stop offset="1" stop-color="#8c9ca8"/>
  </linearGradient>
  <linearGradient id="white">
    <stop stop-color="#cfdae2"/><stop offset=".16" stop-color="#f7fbfe"/>
    <stop offset=".52" stop-color="#fff"/><stop offset=".87" stop-color="#f7fbfe"/>
    <stop offset="1" stop-color="#cfdae2"/>
  </linearGradient>
  <linearGradient id="ink" x2=".2" y2="1">
    <stop stop-color="#22262b"/><stop offset=".55" stop-color="#060708"/><stop offset="1" stop-color="#12161b"/>
  </linearGradient>
</defs>
<use href="#die" stroke="#141921" stroke-width="7"/>
<use href="#die" fill="url(#white)" stroke="url(#silver)" stroke-width="4.8" paint-order="stroke"/>
<g clip-path="url(#face)">
  <path d="{flame}" fill="url(#ink)"/>
  <path d="M74.5 5H85.5V16H74.5ZM75 79H85V89H75Z" fill="#08090b"/>
  <path d="M73.5 42.5H86.5V55.5H73.5Z" fill="#fff"/>
  <path d="M6 114H154V154H6Z" fill="url(#ink)" stroke="url(#silver)" stroke-width="2.6"/>
  <path d="M49 120V146" stroke="#84909b"/>
  <g transform="translate(11 114) scale(.8)">
    <path d="M7 15L24 8L41 15V33L24 40L7 33Z" fill="{p.enamel}"/>
    <path d="M7 15L24 8L41 15L24 22Z" fill="{p.metal}"/>
    <path d="M24 22L41 15V33L24 40Z" fill="{p.lining}"/>
    <path d="{badge.path}" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/>
  </g>
  <path d="M58 142H69M129 142H140" stroke="{p.metal}" stroke-width="1.5"/>
</g>
<text x="81" y="108" font-size="20" letter-spacing="2" fill="#060709">{escape(p.imprint)}</text>
<text x="99" y="132" font-size="16" fill="#fff">{escape(badge.label)}</text>
<text x="100" y="145" font-size="11.5" letter-spacing="2" fill="{p.metal}">STUDY</text>
</svg>'''.encode()
