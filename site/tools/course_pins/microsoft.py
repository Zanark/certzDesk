from html import escape


SUBJECTS = {
    "fde-microsoft-ai-for-beginners": '''<path d="M7 1V6M14 1V6M21 1V6M7 22V27M14 22V27M21 22V27
      M1 7H6M1 14H6M1 21H6M22 7H27M22 14H27M22 21H27" stroke="#81dcff" stroke-width="2.5"/>
    <path d="M4 4H24V24H4Z"/>
    <path d="M9 10L19 14 9 18" stroke="#075689" stroke-width="2" fill="none"/>
    <path d="M7 7H12V12H7ZM7 16H12V21H7Z" fill="#075689"/>
    <path d="M16 11H22V17H16Z" fill="#f68925"/>''',
    "fde-microsoft-generative-ai-for-beginners": '''<path d="M2 17Q2 10 8 7M2 12Q3 6 9 3M3 25Q8 19 15 24T26 19"
      fill="none" stroke="#88e6ff" stroke-width="2.5"/>
    <path d="M3 25L8 11 17 8 20 11 17 20Z"/>
    <path d="M16 7L22 1 27 6 21 12Z" fill="#ffcb48"/>
    <path d="M5 23L12 16" stroke="#093d72" stroke-width="2"/>
    <path d="M10 15a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0" fill="#093d72"/>''',
    "fde-microsoft-ai-agents-for-beginners": '''<path d="M14 5V10M2 14V20M26 14V20" stroke="#89e1ff" stroke-width="3"/>
    <path d="M11 4a3 3 0 1 0 6 0 3 3 0 1 0-6 0" fill="#ffcb48"/>
    <path d="M4 13Q4 8 9 8H19Q24 8 24 13V21Q24 26 19 26H9Q4 26 4 21Z"/>
    <path d="M11 13H17a4 4 0 0 1 0 8H11a4 4 0 0 1 0-8" fill="#093d72"/>
    <path d="M11 16V18M17 16V18" stroke="#89e1ff" stroke-width="2.7"/>''',
    "fde-microsoft-learn": '''<path d="M1 6L14 10 27 6V23Q20 22 14 26Q8 22 1 23Z" fill="#72d4ff"/>
    <path d="M3 3Q9 3 13 6V22Q8 19 3 19ZM25 3Q19 3 15 6V22Q20 19 25 19Z"/>
    <path d="M18 5L23 3V14L20.5 12 18 15Z" fill="#f99b28"/>
    <path d="M6 9L10 10M6 13L10 14" stroke="#1269af" stroke-width="1.7"/>''',
    "fde-azure-well-architected": '''<path d="M2 15Q14 29 26 15" stroke="#6adaff" stroke-width="2.5" fill="none"/>
    <path d="M3 27L10 7H14L6 25ZM25 27L18 7H14L22 25Z"/>
    <path d="M14 2V6" stroke="#fff" stroke-width="3.5"/>
    <path d="M9 8a5 5 0 1 0 10 0 5 5 0 1 0-10 0" fill="#ffcb48"/>
    <path d="M12 8a2 2 0 1 0 4 0 2 2 0 1 0-4 0" fill="#093d72"/>''',
    "fde-azure-administrator": '''<path d="M2 3H26V12H2ZM2 16H26V25H2Z"/>
    <path d="M5 6H9V10H5ZM5 19H9V23H5Z" fill="#049d74"/>
    <path d="M14 7.5H22M14 20.5H22" stroke="#075689" stroke-width="2.6"/>''',
    "fde-azure-architect": '''<path d="M14 1L26 7 14 13 2 7Z"/>
    <path d="M2 9L13 15V27L2 21Z" fill="#75dfff"/>
    <path d="M26 9L15 15V27L26 21Z" fill="#ffcb48"/>''',
    "ai-microsoft-assisted-development": '''<path d="M8 8L2 14 8 20M20 8L26 14 20 20"
      fill="none" stroke="#fff" stroke-width="3.5"/>
    <path d="M17 4L11 24" stroke="#ffcb48" stroke-width="3.5"/>''',
    "ai-microsoft-maintenance": '''<path d="M3 20L14 9 19 14 8 25A3.54 3.54 0 1 1 3 20Z" fill="#ffcb48"/>
    <path d="M27 7C29 16 17 22 12 13C8 6 15-1 21 2L16 7 17 11 21 12Z"/>
    <path d="M4 22a1.8 1.8 0 1 0 3.6 0 1.8 1.8 0 1 0-3.6 0" fill="#093d72"/>''',
}


def render(item, badge):
    p = badge.provider
    # Notch the rim at the gutters but keep solid enamel behind the two pin mounts.
    die = ("M37 5H76L78 7H82L84 5H123V43L121 45V49L123 51V78H144Q152 78 152 86"
           "V144Q152 152 144 152H16Q8 152 8 144V86Q8 78 16 78H37V51L39 49V45L37 43Z")
    size = min(17.5, 194 / len(badge.label))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="nickel" x2=".55" y2="1">
    <stop stop-color="#60758a"/><stop offset=".17" stop-color="#fff"/>
    <stop offset=".36" stop-color="#93aec3"/><stop offset=".54" stop-color="#fbfdff"/>
    <stop offset=".74" stop-color="#59819c"/><stop offset=".92" stop-color="#edfaff"/>
    <stop offset="1" stop-color="#8097a9"/>
  </linearGradient>
  <linearGradient id="blue" x2=".16" y2="1">
    <stop stop-color="{p.enamel}"/><stop offset=".55" stop-color="#084880"/>
    <stop offset="1" stop-color="#062e56"/>
  </linearGradient>
  <g id="pane">
    <path d="M0 0H22V22H0Z"/>
    <path d="M0 0H22L21 1H1V21L0 22Z" fill="#fff" opacity=".26"/>
    <path d="M22 0V22H0L1 21H21V1Z" fill="#122845" opacity=".18"/>
  </g>
</defs>
<use href="#die" fill="{p.lining}" stroke="#203b53" stroke-width="7"/>
<use href="#die" fill="#fff" stroke="url(#nickel)" stroke-width="5"/>
<g clip-path="url(#face)">
  <path d="M8 78H37L8 107ZM152 78H123L152 107Z" fill="{p.metal}" opacity=".3"/>
  <g transform="translate(40.9 7.8) scale(1.7)">
    <use href="#pane" fill="#f25022"/>
    <use href="#pane" x="24" fill="#7fba00"/>
    <use href="#pane" y="24" fill="#00a4ef"/>
    <use href="#pane" x="24" y="24" fill="#ffb900"/>
  </g>
  <path d="M16 109H144Q149 109 149 114V144Q149 149 144 149H16Q11 149 11 144V114Q11 109 16 109Z"
    fill="url(#blue)" stroke="url(#nickel)" stroke-width="2.8" paint-order="stroke"/>
  <path d="M25 137.5H40M120 137.5H135" stroke="{p.metal}" stroke-width="1.1" opacity=".8"/>
  <g transform="translate(45.9 128) scale(.65)" fill="#fff" stroke-linecap="round">
    {SUBJECTS[item["id"]]}
  </g>
</g>
<text x="80" y="104" font-size="20" font-weight="600" letter-spacing="-.35" fill="#666">{escape(p.imprint)}</text>
<text x="80" y="{119.5 + size * .35:.1f}" font-size="{size:.1f}" fill="#fff">{escape(badge.label)}</text>
<text x="92" y="142" font-size="11.5" letter-spacing="1.8" fill="#c4eeff">STUDY</text>
</svg>'''.encode()
