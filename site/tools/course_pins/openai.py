from html import escape


def render(item, badge):
    # The issuer's AI Foundations raster is not a template. The central mark
    # is the separate, complete white Blossom, including its clear space.
    title = {
        "fde-openai-academy-builders": "Builder Community",
        "ai-openai-codex-start": "Codex Basics",
        "ai-openai-codex-workflows": "Codex Workflows",
        "ai-openai-codex-scale": "Scaling Codex",
        "ai-openai-leadership": "AI Leadership",
    }[item["id"]]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="600" text-anchor="middle" fill="white">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="M80 3a77 77 0 1 1 0 154a77 77 0 1 1 0-154Z"/></clipPath>
  <path id="top" d="M20 80a60 60 0 0 1 120 0"/>
  <path id="bottom" d="M10.5 80a69.5 69.5 0 1 0 139 0"/>
  <linearGradient id="sky" x2=".54" y2="1">
    <stop stop-color="#2aa9ee"/><stop offset=".24" stop-color="#328fe8"/><stop offset=".53" stop-color="#977cef"/>
    <stop offset=".78" stop-color="#269eeb"/><stop offset="1" stop-color="#6443d2"/>
  </linearGradient>
  <radialGradient id="iris" cx=".43" cy=".4" r=".55">
    <stop stop-color="#6757e3"/><stop offset=".54" stop-color="#754ce0" stop-opacity=".9"/>
    <stop offset="1" stop-color="#6b50dc" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="ice" cx=".96" cy=".63" r=".65">
    <stop stop-color="#92b7ff"/><stop offset="1" stop-color="#5792f9" stop-opacity="0"/>
  </radialGradient>
</defs>
<circle cx="80" cy="80" r="78" fill="url(#sky)" stroke="#a6cefc" stroke-width="1.2"/>
<circle cx="80" cy="80" r="78" fill="url(#iris)"/>
<circle cx="80" cy="80" r="78" fill="url(#ice)"/>
<g fill="none" stroke="#fff" stroke-width=".86" opacity=".82">
  <circle cx="80" cy="80" r="41.6"/>
  <path d="M55 126a52.4 52.4 0 1 1 50 0M33 35A65 65 0 0 0 27 118M127 35A65 65 0 0 1 133 118"/>
</g>
<g transform="translate(51.36 51.36) scale(.08)">{badge.provider.mark}</g>
<circle cx="27.6" cy="80" r="7.4"/>
<path d="{badge.path}" transform="translate(27.6 80) scale(.263) translate(-24 -24)"
  stroke="#495dcc" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke-width="4"/>
<text font-size="11.6" font-weight="700"><textPath href="#top" startOffset="50%">{escape(badge.provider.imprint)}</textPath></text>
<text font-size="11.2" font-weight="700"><textPath href="#bottom" startOffset="50%">{escape(title)}</textPath></text>
<text x="80.7" y="131" font-size="9" letter-spacing="1.4">STUDY</text>
</svg>'''.encode()
