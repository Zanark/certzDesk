from html import escape


def render(item, badge):
    p = badge.provider
    die = "M45 6H115Q142 6 142 33V137Q142 154 125 154H35Q18 154 18 137V33Q18 6 45 6Z"
    plate = "M32 101H128Q136 101 136 109V137Q136 148 125 148H35Q24 148 24 137V109Q24 101 32 101Z"
    subject = badge.label.title().replace("Mcp", "MCP")
    size = 15 if len(subject) >= 11 else 15.5
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{plate}"/></clipPath>
  <linearGradient id="rim" x2=".66" y2="1">
    <stop stop-color="#935334"/><stop offset=".2" stop-color="#fff5d1"/><stop offset=".38" stop-color="#d69b61"/>
    <stop offset=".52" stop-color="#ffedbf"/><stop offset=".74" stop-color="#98532d"/><stop offset=".9" stop-color="#ffe2ae"/>
  </linearGradient>
  <linearGradient id="ink" x2=".25" y2="1">
    <stop stop-color="#493c37"/><stop offset="1" stop-color="#1e1918"/>
  </linearGradient>
</defs>
<path d="{die}" fill="#cc785c" stroke="#653a2b" stroke-width="7"/>
<path d="{die}" fill="none" stroke="url(#rim)" stroke-width="4.5"/>
<path d="{die}" fill="none" stroke="#8d432e"/>
<g transform="translate(35 8.5) scale(.225)">{p.mark}</g>
<path d="{plate}" fill="url(#ink)" stroke="#843d25" stroke-width="5"/>
<path d="{plate}" fill="none" stroke="url(#rim)" stroke-width="2.4"/>
<path d="M34 135H42M118 135H126" stroke="#cd935a" stroke-width="1.5"/>
<path d="{badge.path}" transform="translate(55 135) scale(.37) translate(-24 -24)"
  fill="none" stroke="#ffcf9f" stroke-linejoin="round" stroke-linecap="round" stroke-width="3.6"/>
<text x="80" y="121" text-anchor="middle" font-family="Georgia,Cambria,serif"
  font-weight="700" font-size="{size}" fill="#fff8eb">{escape(subject)}</text>
<text x="90" y="138.8" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-weight="600"
  font-size="10.8" letter-spacing="1.9" fill="#ffedcf">STUDY</text>
</svg>'''.encode()
