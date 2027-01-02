from html import escape


def render(item, badge):
    p = badge.provider
    face = "M80 8.5a71.5 71.5 0 1 1 0 143a71.5 71.5 0 1 1 0-143Z"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{face}"/></clipPath>
  <linearGradient id="rim" x2=".55" y2="1">
    <stop stop-color="#a55e1c"/><stop offset=".18" stop-color="#fff4bf"/>
    <stop offset=".38" stop-color="{p.metal}"/><stop offset=".56" stop-color="#925018"/>
    <stop offset=".75" stop-color="#fff0a5"/><stop offset="1" stop-color="#b36b24"/>
  </linearGradient>
  <radialGradient id="enamel" cy=".405" r=".64">
    <stop stop-color="#d2571e"/><stop offset=".38" stop-color="{p.enamel}"/>
    <stop offset="1" stop-color="#440c1c"/>
  </radialGradient>
  <linearGradient id="brass">
    <stop stop-color="#9c4b10"/><stop offset=".12" stop-color="#ffc552"/>
    <stop offset=".31" stop-color="#fff5b3"/><stop offset=".5" stop-color="#ffca54"/>
    <stop offset=".76" stop-color="#bd651a"/><stop offset=".93" stop-color="#ffda6b"/>
    <stop offset="1" stop-color="#b46115"/>
  </linearGradient>
  <linearGradient id="plate" x2=".06" y2="1">
    <stop stop-color="#ffdf83"/><stop offset=".35" stop-color="#fff0ad"/>
    <stop offset="1" stop-color="{p.metal}"/>
  </linearGradient>
</defs>
<circle cx="80" cy="80" r="77.5" fill="{p.lining}"/>
<circle cx="80" cy="80" r="76.5" fill="url(#rim)"/>
<circle cx="80" cy="80" r="73.5" fill="{p.lining}"/>
<path d="{face}" fill="url(#enamel)" stroke="url(#rim)" stroke-width="1.5"/>
<g fill="none" stroke="#ffdb86" stroke-linecap="round" stroke-linejoin="round">
  <path d="M47 24Q56 19 67 18M93 18Q104 19 113 24M46 135H53M107 135H114" stroke-width="1.4"/>
  <path d="{badge.path}" transform="translate(70.4 10.4) scale(.4)" stroke-width="5.5"/>
  <path d="M34 38A62 62 0 0 0 19 68M18 80Q18 87 21 96M126 38A62 62 0 0 1 141 68M142 80Q142 87 139 96" stroke="{p.metal}"/>
</g>
<g fill="url(#plate)">
  <circle cx="18.5" cy="74" r="2.7"/><circle cx="141.5" cy="74" r="2.7"/>
  <path d="M68 57L56 48L58 53ZM63 61L42 53L45 57ZM60 65L48 63L49 66Z
           M92 57L104 48L102 53ZM97 61L118 53L115 57ZM100 65L112 63L111 66Z"/>
</g>
<g stroke="#4a160e" stroke-linejoin="round" stroke-width="1.6">
  <path d="M73 89H87C85 94 89 94 96 96L99 99H61L64 96C71 94 75 94 73 89Z" fill="url(#brass)"/>
  <path d="M39 70Q52 68 74 72H86Q108 68 121 70Q80 97 39 70Z" fill="#612215" stroke="#ffd771"/>
  <path d="M80 74V66" stroke-width="3"/>
  <path d="M80 70C63 68 73 54 83 47C80 56 95 60 87 68Q85 70 80 70Z" fill="#ff6816" stroke="#ffdd69" stroke-width="2.2"/>
  <path d="M80 70C72 68 79 62 80 56C88 64 86 68 80 70Z" fill="#fffad9" stroke="none"/>
  <path d="{p.motif}" transform="translate(32 20) scale(2 1.8)" stroke-width="1" fill="url(#brass)"/>
  <path d="M38 69Q80 81 122 69Q121 78 80 78Q39 78 38 69Z" fill="url(#plate)" stroke-width="1"/>
  <path d="M47 76Q80 83 113 76" fill="none" stroke="#fee5a3"/>
  <path d="M51 81Q80 93 109 81Q80 103 51 81Z" fill="#923316" stroke="none" opacity=".6"/>
  <path d="M65 96H95" fill="none" stroke="#914111" stroke-width="1.2"/>
</g>
<g clip-path="url(#face)">
  <path d="M10 101H150V125H10Z" fill="{p.lining}"/>
  <path d="M10 103H150V123H10Z" fill="url(#plate)" stroke="#ffea9e"/>
</g>
<text x="80" y="42" fill="#fff3ce" font-family="Cambria,Georgia,serif" font-size="15" font-weight="700"
  text-anchor="middle" textLength="82" lengthAdjust="spacingAndGlyphs">{escape(p.imprint)}</text>
<text x="80" y="118" fill="#4a1019" font-family="Segoe UI,Arial,sans-serif" font-size="14" font-weight="700"
  text-anchor="middle" textLength="99" lengthAdjust="spacingAndGlyphs">{escape(badge.label)}</text>
<text x="81" y="139" fill="#ffdf8f" font-family="Segoe UI,Arial,sans-serif" font-size="11" font-weight="700"
  text-anchor="middle" letter-spacing="2">STUDY</text>
</svg>'''.encode()
