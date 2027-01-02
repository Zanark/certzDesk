from html import escape


def render(item, badge):
    # The stepped F and the round subject lens meet below the two teal bars.
    die = ("M24 6H66L70 10V28L66 32H64V49H79A37 37 0 1 1 135 75Q132 95 123 106"
           "H145L152 113V129L145 136H124L114 154H46L36 136H15L8 129V113L14 106V20L18 16H24Z")
    # Follow the beveled edges directly. Clipping this row against the whole
    # compound silhouette caused a visible hitch on the first library scroll.
    stripe = "M8.86 112H151L152 113V129L147 134H13L8 129V113Z"
    practical = item["id"] == "fde-fastai-practical-deep-learning"
    if practical:
        subject = '''<path d="M10 20V12H18M42 12H50V20M10 40V48H18M42 48H50V40"
      fill="none" stroke="#ecffff" stroke-width="3"/>
    <path d="M30 41V46M37 40V46" stroke="#ffb744" stroke-width="2.5"/>
    <path d="M45 22L55 25L45 29Z" fill="#ffb744"/>
    <path d="M18 35Q21 26 29 23C32 10 48 13 47 26Q46 42 33 43Q23 43 18 35Z" fill="#ffa235"/>
    <path d="M31 25Q38 29 47 26Q46 42 33 43Q23 43 18 35Z" fill="#fff0c8"/>
    <path d="M12 43L22 29Q28 21 37 27Q30 41 12 43Z" fill="#50ced0" stroke="#093443" stroke-width="2"/>
    <circle cx="40" cy="22" r="2.6" fill="#082534"/>'''
    else:
        subject = '''<clipPath id="scene"><circle cx="30" cy="30" r="30"/></clipPath>
    <g clip-path="url(#scene)">
      <path d="M18 0H60V60H18V48H12V42H18V35H25V28H18V21H25V14H18Z" fill="#6960b6"/>
      <circle cx="39" cy="17" r="8" fill="#ffcb68"/>
      <path d="M18 42L34 22L45 35L51 28L62 41V60H18Z" fill="#84e3df"/>
      <path d="M34 22L45 35L49 44L35 37Z" fill="#34999f"/>
      <path d="M24 34.5L34 22L44 34L36 31L33 35L30 31Z" fill="#fffaf2"/>
      <path d="M18 48L29 39L39 45L52 36L63 43V60H18Z" fill="#166275"/>
      <path d="M11 14H16V19H11ZM5 26H10V31H5ZM18 29H23V34H18Z" fill="#afadff"/>
      <path d="M9 35H14V40H9ZM18 43H23V48H18ZM12 50H16V54H12Z" fill="#86d1d7"/>
    </g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="nickel" x2=".5" y2="1">
    <stop stop-color="#829da6"/><stop offset=".18" stop-color="#fffdf3"/><stop offset=".4" stop-color="#65818d"/>
    <stop offset=".6" stop-color="#ecffff"/><stop offset=".78" stop-color="#74919d"/><stop offset="1" stop-color="#f6ffff"/>
  </linearGradient>
  <radialGradient id="enamel" cx=".23" cy=".08" r=".95">
    <stop stop-color="#184354"/><stop offset=".65" stop-color="#082735"/><stop offset="1" stop-color="#071b29"/>
  </radialGradient>
  <linearGradient id="pearl" x2=".9" y2=".1">
    <stop stop-color="#cae6e8"/><stop offset=".42" stop-color="#fff"/><stop offset="1" stop-color="#d7eeee"/>
  </linearGradient>
</defs>
<use href="#die" fill="#041824" stroke="#041824" stroke-width="7"/>
<use href="#die" fill="url(#enamel)" stroke="url(#nickel)" stroke-width="4.5"/>
<g>
  <path d="M28 13h6.5v6.5H28ZM36 13h6.5v6.5H36ZM20 21h6.5v6.5H20ZM36 21h6.5v6.5H36Z
    M28 29h6.5v6.5H28ZM20 37h6.5v6.5H20ZM28 37h6.5v6.5H28ZM36 45h6.5v6.5H36Z
    M20 53h6.5v6.5H20ZM28 53h6.5v6.5H28ZM36 53h6.5v6.5H36ZM36 61h6.5v6.5H36Z
    M28 69h6.5v6.5H28ZM36 69h6.5v6.5H36Z" fill="#86d1d7"/>
  <path d="M44 13H65V27.5H44ZM44 34H59V43.5H44Z" fill="#54a4a2"/>
  <path d="M89 78C114 81 75 104 56 102Q50 101 54 98C42 108 56 111 74 106C104 97 121 73 89 78Z" fill="#54a4a2"/>
  <g transform="translate(85.5 13.5)">
    <circle cx="30" cy="30" r="32" fill="#0d3646" stroke="url(#nickel)" stroke-width="2.4"/>
    {subject}
  </g>
  <path d="{stripe}" fill="url(#pearl)"/>
  <path d="M9.8 112H150M14 134H146" stroke="url(#nickel)" stroke-width="2"/>
  <path d="M44 142H51M109 142H116" stroke="#54a4a2" stroke-width="2"/>
</g>
<text x="50.5" y="95" font-size="22" fill="#86d1d7">{escape(badge.provider.imprint)}</text>
<text x="80" y="128" font-size="{16 if practical else 15}" fill="#092637">{escape(badge.label)}</text>
<text x="81" y="147" font-size="11.5" letter-spacing="2" fill="#e8ffff">STUDY</text>
</svg>'''.encode()
