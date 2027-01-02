from html import escape


def render(item, badge):
    accelerated = item["id"] == "ai-nptel-accelerated"
    ground, ink = ("claret", "ivory") if accelerated else ("ivory", "claret")
    die = ("M45 6H115Q127 6 129 26C148 25 156 40 141 65C160 79 154 91 143 98"
           "L151 100 149 133Q148 142 142 141C118 141 102 148 84 152Q80 154 76 152"
           "C58 148 42 141 18 141Q12 142 11 133L9 100 17 98C6 91 0 79 19 65"
           "C4 40 12 25 31 26Q33 6 45 6Z")
    if accelerated:
        subject = f'''<g transform="translate(56 42.6)" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="{badge.path}" stroke="#fff8e9" stroke-width="3"/>
    <path d="M21 30L36 16 26 33Z" fill="#ffc53d"/>
    <circle cx="24" cy="30.5" r="3.5" fill="url(#gold)" stroke="#62102b"/>
  </g>'''
    else:
        subject = '''<g stroke="#831537" stroke-width="2.6" stroke-linejoin="round">
    <path d="M60 63Q72 62 80 68Q88 62 100 63V76Q89 75 80 81Q71 75 60 76Z" fill="#ffc53d"/>
    <path d="M64 59Q73 60 80 65Q87 60 96 59V72Q87 73 80 77Q73 73 64 72ZM80 65V77" fill="#fffdf2"/>
    <path d="M76 51L86 55.5 76 60Z" fill="#a61e42" stroke-width="1.5"/>
  </g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{die}"/></clipPath>
  <linearGradient id="gold" x2=".55" y2="1">
    <stop stop-color="#b46a1b"/><stop offset=".18" stop-color="#fff5cc"/><stop offset=".36" stop-color="#ffc53d"/>
    <stop offset=".55" stop-color="#ae5f14"/><stop offset=".8" stop-color="#ffe49c"/><stop offset="1" stop-color="#cb801b"/>
  </linearGradient>
  <radialGradient id="claret" cx=".36" cy=".2" r=".88">
    <stop stop-color="#ad2049"/><stop offset=".55" stop-color="#8c1736"/><stop offset="1" stop-color="#530d27"/>
  </radialGradient>
  <linearGradient id="ivory" x2=".22" y2="1">
    <stop stop-color="#fff6df"/><stop offset=".42" stop-color="#fff"/><stop offset="1" stop-color="#ffedbd"/>
  </linearGradient>
  <path id="orbit" d="M80 43C49 34 21 32 17 43C13 54 49 82 80 92C111 102 139 103 143 92C147 81 111 52 80 43Z"/>
  <g id="strand" fill="none">
    <use href="#orbit" stroke="#5c1327" stroke-width="8.4"/>
    <use href="#orbit" stroke="url(#gold)" stroke-width="6.6"/>
    <use href="#orbit" stroke="url(#{ink})" stroke-width="3.7"/>
  </g>
  <clipPath id="cross"><path d="M55 30H105V100H55Z"/></clipPath>
</defs>
<g stroke-linejoin="round">
  <path d="{die}" fill="#421224" stroke="#421224" stroke-width="8"/>
  <path d="{die}" fill="url(#{ground})" stroke="url(#gold)" stroke-width="5.5"/>
</g>
<g clip-path="url(#face)">
  <use href="#strand"/>
  <use href="#strand" transform="translate(160) scale(-1 1)"/>
  <use href="#strand" clip-path="url(#cross)"/>
  {subject}
  <path d="M6 102Q41 95 80 102Q119 95 154 102V156H6Z" fill="url(#{ink})" stroke="url(#gold)" stroke-width="3"/>
  <path d="M18 131Q32 129 49 133M111 133Q128 129 142 131" stroke="url(#gold)" stroke-width="2" fill="none"/>
</g>
<path d="{die}" fill="none" stroke="#67152d" stroke-width="1.2"/>
<text x="80" y="28" fill="url(#{ink})" font-family="Georgia,serif" font-weight="700" font-size="17"
  letter-spacing=".8" text-anchor="middle">{escape(badge.provider.imprint)}</text>
<text x="80" y="121" fill="url(#{ground})" font-family="Segoe UI,Arial,sans-serif" font-weight="700"
  font-size="{17.5 if accelerated else 15.25}" text-anchor="middle">{escape(badge.label)}</text>
<text x="80" y="137" fill="{'#8c1736' if accelerated else '#ffe395'}" font-family="Segoe UI,Arial,sans-serif"
  font-weight="700" font-size="11.5" letter-spacing="2" text-anchor="middle">STUDY</text>
</svg>'''.encode()
