from html import escape


def render(item, badge):
    p = badge.provider
    # The three type slugs join behind the book, leaving open slots at the top.
    die = ("M8 62L14 59V11L18 7H60L64 11V40H73V11L77 7H87L91 11V40H100V11L104 7H142"
           "L146 11V59L152 62V125L147 130H132L120 151H40L28 130H13L8 125Z")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{die}"/></clipPath>
  <linearGradient id="steel" x2=".43" y2="1">
    <stop stop-color="#9ca5ac"/><stop offset=".18" stop-color="#fffdf5"/>
    <stop offset=".4" stop-color="#838894"/><stop offset=".58" stop-color="#fefefe"/>
    <stop offset=".73" stop-color="#a5a6aa"/><stop offset=".89" stop-color="#fff"/><stop offset="1" stop-color="#818691"/>
  </linearGradient>
  <linearGradient id="crimson" x2=".12" y2="1">
    <stop stop-color="#d64254"/><stop offset=".44" stop-color="#b61936"/>
    <stop offset=".8" stop-color="{p.enamel}"/><stop offset="1" stop-color="#741029"/>
  </linearGradient>
  <linearGradient id="graphite" x2=".2" y2="1">
    <stop stop-color="#656971"/><stop offset=".56" stop-color="#393d45"/><stop offset="1" stop-color="#21252d"/>
  </linearGradient>
  <linearGradient id="paper">
    <stop stop-color="#d6d8dd"/><stop offset=".14" stop-color="#fffdfa"/><stop offset=".35" stop-color="#fff"/>
    <stop offset=".5" stop-color="#c2c5cb"/><stop offset=".65" stop-color="#fff"/>
    <stop offset=".86" stop-color="#fffdfa"/><stop offset="1" stop-color="#d6d8dd"/>
  </linearGradient>
</defs>
<path d="{die}" transform="translate(0 1)" stroke="#231f26" stroke-width="8" stroke-linejoin="round"/>
<path d="{die}" fill="#28252d" stroke="url(#steel)" stroke-width="5" stroke-linejoin="round"/>
<g clip-path="url(#face)">
  <path d="M14 7H64V62H14ZM100 7H146V62H100Z" fill="url(#crimson)"/>
  <path d="M73 7H91V62H73Z" fill="url(#graphite)"/>
  <path d="M14 7H64L60 12H18ZM73 7H91L88 12H76ZM100 7H146L142 12H104Z" fill="#fff" opacity=".32"/>
  <path d="M14 7L18 12V60H14ZM73 7L76 12V60H73ZM100 7L104 12V60H100Z" fill="#fff" opacity=".14"/>
  <path d="M64 7L60 12V60H64ZM91 7L88 12V60H91ZM146 7L142 12V60H146Z" fill="#160c20" opacity=".3"/>
  <path d="M8 86H152V130H8Z" fill="url(#graphite)"/>
  <path d="M28 130H132V151H28Z" fill="url(#crimson)" stroke="url(#steel)" stroke-width="1.6"/>
  <path d="M41 140H49M111 140H119" stroke="{p.metal}" stroke-width="2"/>
  <path d="M7 62Q44 48 80 62Q116 48 153 62V101Q115 89 80 105Q45 89 7 101Z" fill="{p.enamel}" stroke="{p.lining}"/>
  <path d="M9 62Q45 48 80 63Q115 48 151 62V98Q116 86 80 102Q44 86 9 98Z" fill="url(#steel)"/>
  <path d="M10 61Q45 49 80 63Q115 49 150 61V94Q115 82 80 98Q45 82 10 94Z" fill="url(#paper)" stroke="#494951"/>
  <path d="M17 67l15-3m-15 10 12-2m-12 9 15-3M143 67l-15-3m15 10-12-2m12 9-15-3" stroke="#afb2b9" stroke-width="2.25"/>
  <path d="M60 62L65 67L52 74.5L65 82L60 87L40 74.5ZM100 62L95 67L108 74.5L95 82L100 87L120 74.5Z" fill="#2a2d34"/>
  <path d="M82 65H90L78 91H70Z" fill="url(#crimson)"/>
</g>
<text x="39 82 123" y="49" text-anchor="middle" font-family="Arial,sans-serif" font-size="42" font-weight="700"
  stroke="#fffdf9" stroke-width="1.8" fill="#fffdf9">{escape(p.imprint)}</text>
<text x="80" y="122" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-size="16.5" font-weight="700"
  fill="#fff">{escape(badge.label)}</text>
<text x="81" y="144.5" text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-size="13" font-weight="700"
  letter-spacing="2" fill="#fff">STUDY</text>
</svg>'''.encode()
