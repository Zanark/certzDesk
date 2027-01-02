from html import escape


def render(item, badge):
    p = badge.provider
    shield = ("M12 9H148Q150 9 150 11V73C150 113 132 135 80 151"
              "C28 135 10 113 10 73V11Q10 9 12 9Z")
    # The two shoulder books frame a subject; the third opens into the nameplate.
    plate = "M9 85Q44 77 80 86Q116 77 151 85V115Q113 108 80 117Q47 108 9 115Z"
    subject = {
        "fde-cs50x": '''<rect x="3" y="7" width="42" height="34" rx="4"/>
  <path d="M6 15H42V38H6ZM8 10H11V13H8ZM14 10H17V13H14Z" fill="#621124"/>
  <path d="M12 21L19 27 12 33" fill="none" stroke="#fff8dd" stroke-width="3.5"/>
  <path d="M25 33H35" stroke="#ffce79" stroke-width="3.5"/>''',
        "fde-cs50-python": '''<path d="M3 37C13 40 33 39 33 32C33 25 8 34 8 19Q8 9 23 9
    C30 1 41 8 41 14Q41 19 24 17C19 14 15 17 16 19C18 24 41 16 41 31C41 44 13 47 3 37Z"/>
  <circle cx="33" cy="11.5" r="2" fill="#520e23"/>
  <path d="M40 15L44 17 46 16M44 17L45 20" fill="none" stroke="#ffce79" stroke-width="1.7"/>''',
        "fde-cs50-web": '''<g stroke="#fff9eb" stroke-width="3" fill="none">
    <circle cx="23" cy="23" r="18"/><ellipse cx="23" cy="23" rx="8" ry="18"/>
    <path d="M5 23H41M9 12Q23 18 37 12M9 34Q23 28 37 34"/>
  </g>
  <path d="M28 24L45 33 39 35 43 41 39 44 34 38 30 43Z" fill="#ffce79" stroke="#6f1024" stroke-width="2"/>''',
        "fde-cs50-sql": '''<ellipse cx="24" cy="11" rx="18" ry="6" fill="#ffda98"/>
  <path d="M6 16Q24 25 42 16V21Q24 31 6 21ZM6 25Q24 34 42 25V30Q24 40 6 30Z
    M6 34Q24 43 42 34V39Q24 49 6 39Z"/>''',
        "fde-cs50-cybersecurity": '''<path d="M13 22V16A11 11 0 0 1 35 16V22" stroke="#ffda98" stroke-width="5" fill="none"/>
  <rect x="7" y="19" width="34" height="24" rx="4"/>
  <path d="M22 32A4 4 0 1 1 26 32L27 38H21Z" fill="#641027"/>''',
    }.get(item["id"], f'<path d="{badge.path}" fill="none" stroke="#fff9eb" stroke-width="3"/>')
    size = 19 if len(badge.label) <= 8 else min(16, 190 / len(badge.label))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{shield}"/></clipPath>
  <linearGradient id="brass" x2=".52" y2="1">
    <stop stop-color="#985126"/><stop offset=".16" stop-color="#fff5cc"/>
    <stop offset=".36" stop-color="#dda758"/><stop offset=".53" stop-color="#fff3c5"/>
    <stop offset=".71" stop-color="#af692b"/><stop offset=".89" stop-color="#ffe1a2"/>
    <stop offset="1" stop-color="#a55e29"/>
  </linearGradient>
  <radialGradient id="crimson" cx=".4" cy=".32" r=".77">
    <stop stop-color="#c52742"/><stop offset=".47" stop-color="{p.enamel}"/>
    <stop offset="1" stop-color="{p.lining}"/>
  </radialGradient>
  <linearGradient id="ivory" x2=".05" y2="1">
    <stop stop-color="#fff1cc"/><stop offset=".3" stop-color="#fffdf2"/>
    <stop offset=".7" stop-color="#fffaf0"/><stop offset="1" stop-color="{p.metal}"/>
  </linearGradient>
  <g id="book" stroke-linejoin="round">
    <path d="M-17-9Q-7-11 0-7Q7-11 17-9V11Q8 9 0 13Q-8 9-17 11Z"
      fill="url(#brass)" stroke="#561122" stroke-width="1.6"/>
    <path d="M-15-11Q-6-13 0-8Q6-13 15-11V8Q6 6 0 10Q-6 6-15 8ZM0-8V10"
      fill="url(#ivory)" stroke="#8d462e" stroke-width="1.1"/>
    <path d="M-12-5Q-8-6-4-4M4-4Q8-6 12-5M-12 0Q-8-1-4 1M4 1Q8-1 12 0"
      stroke="#b37b50" fill="none" stroke-width="1.5"/>
  </g>
</defs>
<g stroke-linejoin="round">
  <path d="{shield}" fill="#41101d" stroke="#41101d" stroke-width="10"/>
  <path d="{shield}" fill="url(#crimson)" stroke="url(#brass)" stroke-width="8"/>
  <g clip-path="url(#face)">
    <path d="M10 59Q83 62 151 13V8H9Z" fill="#fff" opacity=".06"/>
    <path d="{shield}" transform="translate(3.2 3.2) scale(.96)" fill="none" stroke="{p.metal}" stroke-width=".8"/>
    <path d="{plate}" stroke="{p.lining}" stroke-width="7"/>
    <path d="{plate}" stroke="url(#brass)" stroke-width="5" fill="url(#ivory)" paint-order="stroke"/>
    <path d="M9 87Q44 79 80 88Q116 79 151 87M9 113Q47 106 80 115Q113 106 151 113M80 86V90M80 112V117"
      fill="none" stroke="#c99860" stroke-width=".85"/>
  </g>
  <path d="{shield}" fill="none" stroke="#681926" stroke-width="1.4"/>
</g>
<use href="#book" transform="translate(34 57) rotate(-6)"/>
<use href="#book" transform="translate(126 57) rotate(6)"/>
<g transform="translate(56 34)" fill="url(#ivory)" stroke-linecap="round" stroke-linejoin="round">
  {subject}
</g>
<text x="80.5" y="32" text-anchor="middle" font-family="Georgia,Times New Roman,serif" font-weight="700"
  font-size="20" letter-spacing="1" fill="#fff9e7">{escape(p.imprint)}</text>
<text x="80" y="{99.4 + size * .35:.1f}" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif"
  font-weight="700" font-size="{size:.1f}" fill="#4c0c21">{escape(badge.label)}</text>
<text x="81" y="132" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-weight="700"
  font-size="12" letter-spacing="2" fill="#fff0ce">STUDY</text>
</svg>'''.encode()
