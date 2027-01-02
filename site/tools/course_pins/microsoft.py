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
    flag = "M39 16C56 5 71 5 89 16S122 27 139 16L121 80C104 91 89 91 71 80S38 69 21 80Z"
    plate = "M24 98H136Q146 98 146 109V141Q146 153 134 153H26Q14 153 14 141V109Q14 98 24 98Z"
    subject = " ".join(word if word == "AI" else word.capitalize() for word in badge.label.split())
    size = 15.5 if len(subject) > 13 else 16
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI Variable Text,Segoe UI,Arial,sans-serif" font-weight="600" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <path id="wave" d="{flag}"/>
  <clipPath id="face"><path id="plate" d="{plate}"/></clipPath>
  <linearGradient id="nickel" x2=".55" y2="1">
    <stop stop-color="#60758a"/><stop offset=".17" stop-color="#fff"/>
    <stop offset=".36" stop-color="#93aec3"/><stop offset=".54" stop-color="#fbfdff"/>
    <stop offset=".74" stop-color="#59819c"/><stop offset=".92" stop-color="#edfaff"/>
    <stop offset="1" stop-color="#8097a9"/>
  </linearGradient>
  <linearGradient id="red" y1=".4" y2=".58">
    <stop stop-color="#e6421d"/><stop offset=".32" stop-color="#ffad42"/>
    <stop offset=".6" stop-color="#ff7025"/><stop offset=".82" stop-color="#e4391d"/>
    <stop offset="1" stop-color="#ad1623"/>
  </linearGradient>
  <linearGradient id="green" y1=".4" y2=".58">
    <stop stop-color="#377509"/><stop offset=".32" stop-color="#7dc122"/>
    <stop offset=".65" stop-color="#a5dc41"/><stop offset="1" stop-color="#4cb126"/>
  </linearGradient>
  <linearGradient id="blue" y1=".4" y2=".58">
    <stop stop-color="#0861b9"/><stop offset=".19" stop-color="#22a6eb"/>
    <stop offset=".38" stop-color="#86d1ff"/><stop offset=".68" stop-color="#287dd4"/>
    <stop offset="1" stop-color="#172d95"/>
  </linearGradient>
  <linearGradient id="gold" y1=".4" y2=".58">
    <stop stop-color="#bc6500"/><stop offset=".24" stop-color="#ffb600"/>
    <stop offset=".64" stop-color="#ffe759"/><stop offset=".83" stop-color="#ffd007"/>
    <stop offset="1" stop-color="#f49b00"/>
  </linearGradient>
  <linearGradient id="enamel" x2=".1" y2="1">
    <stop stop-color="#194f83"/><stop offset=".48" stop-color="#103660"/>
    <stop offset="1" stop-color="#081f3e"/>
  </linearGradient>
</defs>
<path d="M51 69H60V101H51ZM100 78H109V101H100Z" fill="url(#nickel)" stroke="#203b57" stroke-width="2"/>
<g id="flag">
  <use href="#wave" stroke="#16304c" stroke-width="7"/>
  <use href="#wave" fill="#fff" stroke="url(#nickel)" stroke-width="5" paint-order="stroke"/>
  <path d="M41 17C56 7 71 7 86.5 17L79 44C63 35 48 34.5 33.5 44Z" fill="url(#red)"/>
  <path d="M90.5 19C106 28.5 121 29 136 20L128.5 47C113 57 98 56 83 46Z" fill="url(#green)"/>
  <path d="M32 49C47 39 62 40 78 49L70 77C54 67 39 67 24 76Z" fill="url(#blue)"/>
  <path d="M82 51C98 61 113 61 127 52L119 79C104 89 89 89 74 79Z" fill="url(#gold)"/>
</g>
<use href="#plate" fill="url(#enamel)" stroke="#162e54" stroke-width="7"/>
<use href="#plate" fill="none" stroke="url(#nickel)" stroke-width="4.5"/>
<use href="#plate" fill="none" stroke="#526e8a" stroke-width=".9"/>
<text x="80" y="114.5" font-size="12" letter-spacing=".3" fill="#cae6ff">{escape(p.imprint)}</text>
<text x="80" y="131" font-family="Segoe UI Variable Display,Segoe UI,Arial,sans-serif"
  font-size="{size}" fill="#fff">{escape(subject)}</text>
<path d="M28 143H41M119 143H132" stroke="{p.metal}" stroke-width="1.2"/>
<g transform="translate(49 137) scale(.41)" fill="#fff" stroke-linecap="round">
  {SUBJECTS[item["id"]]}
</g>
<text x="89" y="146" font-size="10" letter-spacing="2" fill="#c3e4ff">STUDY</text>
</svg>'''.encode()
