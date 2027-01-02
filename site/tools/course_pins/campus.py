from html import escape


def render(item, badge):
    p = badge.provider
    if p.key == "openlearn":
        # The offset O is white enamel, not a hole in the mounting surface.
        die = ("M24 7H136Q146 7 146 17V95L151 98V125L146 128H132"
               "C117 162 43 162 28 128H14L9 125V98L14 95V17Q14 7 24 7Z")
        ink, shade, glint = "#050545", "#527199", "#e0f8ff"
        imprint = 'y="92" font-size="18" letter-spacing=".5" textLength="111"'
        drawing = '''<path d="M18 75V18Q18 11 25 11H135Q142 11 142 18V75"
    stroke="#88baeb" fill="none" stroke-width="1.2" stroke-linecap="round"/>
  <circle cx="58" cy="42" r="27" fill="url(#paper)" stroke="url(#rim)" stroke-width="3.5"/>
  <path d="M35 42A23 23 0 0 1 64 20" fill="none" stroke="#fff" stroke-width="2.5"/>
  <defs><g id="flight">
    <path d="M0 17L43 0 31 39 21 29 13 34 12 23Z" fill="#558dbc" stroke="#08144b" stroke-width="3"/>
    <path d="M0 17L43 0 12 23Z" fill="#fff"/>
    <path d="M12 23L43 0 17 26 13 34Z" fill="#82d8ff"/>
    <path d="M17 26L43 0 31 39Z" fill="url(#paper)"/>
  </g></defs>
  <use href="#flight" transform="translate(94 17) scale(.94)"/>
  <use href="#flight" transform="translate(72 44) scale(.65)"/>
  <path d="M24 55C31 72 56 80 73 70" fill="none" stroke="#81d8ff" stroke-width="2"
    stroke-linecap="round" stroke-dasharray="3 5"/>
  <path d="M6 99Q47 94 80 100Q113 94 154 99V128Q115 124 80 129Q45 124 6 128Z"
    fill="url(#paper)" stroke="url(#rim)" stroke-width="3"/>
  <path d="M11 101Q45 96 80 102Q115 96 149 101M11 125Q45 121 80 126Q115 121 149 125"
    fill="none" stroke="#729abc"/>
  <path d="M41 132L51 136M119 132L109 136" stroke="#a0dbf1" stroke-width="2"/>'''
    elif p.key == "dlai-stanford":
        # A round signal and a stepped type block share the solid lecture stand.
        die = ("M12 42A34 34 0 0 1 80 42V18L91 7H136L147 18V33H136L147 44V65"
               "L138 74H145L152 81V123L145 130H124L112 151H48L36 130H15L8 123"
               "V81L15 74H25Q12 62 12 42Z")
        ink, shade, glint = "#651c32", "#975449", "#fff3d7"
        imprint = 'y="94" font-family="Cambria,Georgia,serif" font-size="14" textLength="125"'
        drawing = '''<path d="M81 4H151V75H81Z" fill="url(#paper)"/>
  <circle cx="46" cy="42" r="33" fill="url(#paper)" stroke="url(#rim)" stroke-width="2"/>
  <g fill="#f35763">
    <path d="M19 30A29.5 29.5 0 1 0 73 30C79 69 13 69 19 30Z"/>
    <path d="M27 22A22 22 0 1 0 65 22C71 51 21 51 27 22Z"/>
    <path d="M35 17A14 14 0 1 0 57 17C59 35 33 35 35 17Z"/>
    <circle cx="46" cy="19" r="4.2"/>
  </g>
  <path d="M94 10H134L144 20V30H127V25H114V34H135L144 43V62L134 72H94L84 62V52H101V57H114V48H94L84 38V20Z"
    fill="#8c1515"/>
  <path d="M114 13L125 30 120 29 130 43 124 41 135 56 118 53V61L124 66H104L110 61V53L93 56 104 41 98 43 108 29 103 30Z"
    fill="#175e54" stroke="#fff" stroke-width="2.7"/>
  <path d="M114 61V24M106 45L114 52 122 45M109 34L114 39 119 34"
    stroke="#ecfff8" stroke-width="2" fill="none"/>
  <g fill="#ffda8e">
    <circle cx="114" cy="24" r="2.2"/><circle cx="109" cy="34" r="2.2"/><circle cx="119" cy="34" r="2.2"/>
    <circle cx="106" cy="45" r="2.2"/><circle cx="122" cy="45" r="2.2"/>
  </g>
  <path d="M7 77H153M7 100H153" stroke="url(#rim)" stroke-width="2"/>
  <path d="M7 101H153V129H7Z" fill="url(#paper)" stroke="url(#rim)" stroke-width="3"/>
  <path d="M13 105V121L17 125H143L147 121V105" fill="none" stroke="#cb9786"/>
  <path d="M44 130H116L106 147H54Z" fill="#175e54"/>
  <path d="M41 130L52 149H108L119 130" stroke="url(#rim)" stroke-width="2" fill="none"/>'''
    else:
        raise ValueError(f"Unknown campus provider: {p.key}")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="rim" x2=".55" y2="1">
    <stop stop-color="{shade}"/><stop offset=".17" stop-color="#fff"/><stop offset=".34" stop-color="{p.metal}"/>
    <stop offset=".51" stop-color="{shade}"/><stop offset=".72" stop-color="{glint}"/>
    <stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="{shade}"/>
  </linearGradient>
  <radialGradient id="enamel" cx=".33" cy=".25" r=".86">
    <stop stop-color="{p.enamel}"/><stop offset=".61" stop-color="{ink}"/><stop offset="1" stop-color="{p.lining}"/>
  </radialGradient>
  <linearGradient id="paper" x2=".12" y2="1">
    <stop stop-color="{glint}"/><stop offset=".42" stop-color="#fff"/><stop offset=".8" stop-color="{glint}"/>
    <stop offset="1" stop-color="{p.metal}"/>
  </linearGradient>
</defs>
<use href="#die" fill="{ink}" stroke="{ink}" stroke-width="9"/>
<use href="#die" fill="url(#enamel)" stroke="url(#rim)" stroke-width="6"/>
<g clip-path="url(#face)">
  {drawing}
</g>
<use href="#die" fill="none" stroke="{ink}" stroke-width="1.2"/>
<text x="80" fill="#fff" {imprint} lengthAdjust="spacingAndGlyphs">{escape(p.imprint)}</text>
<text x="80" y="119" fill="{ink}" font-size="16" textLength="116" lengthAdjust="spacingAndGlyphs">{escape(badge.label)}</text>
<text x="81" y="141.5" fill="#fff" font-size="11.5" letter-spacing="1.8">STUDY</text>
</svg>'''.encode()
