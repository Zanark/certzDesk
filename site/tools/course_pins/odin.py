from html import escape


def render(item, badge):
    p = badge.provider
    die = ("M14 6Q13 26 34 34C43 17 58 10 80 10S117 17 126 34Q147 26 146 6"
           "C160 20 156 47 139 55V68L137 70L138 92L133 98L137 103H139L145 110V120L139 127.5H123"
           "Q120 136 108 141L109 135Q104 145 94 150L95 142L80 155L65 142L66 150"
           "Q56 145 51 135L52 141Q40 136 37 127.5H21L15 120V110L21 103H23L27 98L22 92L23 70L21 68V55"
           "C4 47 0 20 14 6Z")
    if item["id"] == "fde-odin-foundations":
        jewel, size = "#4ad1c1", 14
        inlay = f'''<path d="{badge.path}" fill="#147d7e" stroke="#96f7e9" stroke-width="2.8"/>
    <path d="M29 18L34 9L37.5 20L33 18L32 21Z" fill="#fffbe9"/>'''
    elif item["id"] == "fde-odin-ruby":
        jewel, size = "#ff4465", 13.5
        inlay = f'''<path d="M8 16L16 10H32L40 16L24 39Z" fill="{jewel}"/>
    <path d="M8 16H40L32 10H16Z" fill="#ff97a5"/><path d="M24 39L32 16H40Z" fill="#b30c3f"/>
    <path d="{badge.path}" fill="none" stroke="#fff4e9" stroke-width="2.3"/>'''
    else:
        jewel, size = "#ffdb45", 15
        inlay = f'<path d="{badge.path}" fill="none" stroke="{jewel}" stroke-width="4.3"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path d="{die}"/></clipPath>
  <linearGradient id="pewter" x2=".92" y2=".28">
    <stop stop-color="#58626b"/><stop offset=".25" stop-color="#fffaee"/>
    <stop offset=".5" stop-color="#aeb7be"/><stop offset=".8" stop-color="#707884"/><stop offset="1" stop-color="#deddd4"/>
  </linearGradient>
  <linearGradient id="brass" x2=".08" y2="1">
    <stop stop-color="#fff1ad"/><stop offset=".34" stop-color="{p.metal}"/>
    <stop offset=".78" stop-color="#e19b3f"/><stop offset="1" stop-color="#a45820"/>
  </linearGradient>
  <linearGradient id="horn" x2="0" y2="1">
    <stop stop-color="#c06e21"/><stop offset=".36" stop-color="#ffda87"/>
    <stop offset=".65" stop-color="#fff8df"/><stop offset="1" stop-color="#c78d43"/>
  </linearGradient>
  <linearGradient id="slate" x2="0" y2="1"><stop stop-color="#42424a"/><stop offset="1" stop-color="#171923"/></linearGradient>
</defs>
<path d="{die}" fill="{p.lining}" stroke="#1c1921" stroke-width="6"/>
<path d="{die}" fill="none" stroke="url(#pewter)" stroke-width="3.6"/>
<g clip-path="url(#face)">
  <path d="M0 0H160V55H0Z" fill="url(#horn)"/>
  <path d="M26 52Q33 8 80 8T134 52Z" fill="url(#pewter)" stroke="{p.lining}" stroke-width="2"/>
  <path d="M17 61H143V99H17Z" fill="#171722"/>
  <path d="M18 87Q80 76 142 87V158H18Z" fill="#853816"/>
  <g id="wing">
    <path d="M14 6Q11 33 28 42L23 56Q3 41 14 6" fill="#9b622d" opacity=".5"/>
    <path d="M14 52Q17 38 28 30L35 33Q26 43 25 56Z" fill="url(#brass)" stroke="#573d30" stroke-width="1.6"/>
    <path d="M39 49Q44 23 65 13Q51 27 50 49Z" fill="#424955" opacity=".7"/>
    <path d="M46 43Q49 29 58 20" stroke="#fff9de" fill="none"/>
    <path d="M20 65L40 68L44 85L28 101L19 92Z" fill="url(#pewter)" stroke="{p.lining}" stroke-width="2"/>
    <path d="M26 71L33 73L35 84L29 89Z" fill="#5e626b"/>
    <path d="M40 72L67 78Q47 86 40 72Z" fill="#ffebae"/>
    <path d="M80 82C61 78 52 96 33 87Q43 111 80 94Z" fill="url(#brass)" stroke="#572f21" stroke-width="1.6"/>
    <path d="M43 94C56 97 62 86 74 87Q53 101 43 94Z" fill="#fff1bc"/>
    <path d="M35 125L53 142Q46 133 47 125M49 125Q54 140 66 151Q59 133 60 125M62 125L65 142L80 155Q68 138 70 125" fill="url(#brass)"/>
  </g>
  <use href="#wing" transform="translate(160 0) scale(-1 1)"/>
  <path d="M73 126Q73 140 80 151Q87 140 87 126Z" fill="url(#brass)"/>
  <path d="M80 129V149L84 137L84 129Z" fill="#c26224"/>
  <circle cx="80" cy="29" r="19" fill="{p.lining}" stroke="#37333b" stroke-width="2"/>
  <circle cx="80" cy="29" r="17.8" fill="url(#slate)" stroke="url(#brass)" stroke-width="2.4"/>
  <g transform="translate(80 29) scale(.72) translate(-24 -24)" stroke-linecap="round">
    {inlay}
  </g>
  <path d="M19 51Q80 45 141 51V70Q80 64 19 70Z" fill="url(#brass)" stroke="#4a3429" stroke-width="2.4"/>
  <path d="M20 52Q80 46 140 52" stroke="#fff2c8" fill="none"/>
  <path d="M80 48L90 58L87 69L91 87L80 96L69 87L73 69L70 58Z" fill="url(#pewter)" stroke="#25232b" stroke-width="2"/>
  <path d="M80 67L91 87L80 95Z" fill="#545969"/><path d="M80 67L72 86L80 93Z" fill="#fff7dc"/>
  <path d="M80 52L86 58L80 65L74 58Z" fill="{jewel}" stroke="#312c34" stroke-width="1.8"/>
  <path d="M76 58L80 54L83 57L80 56Z" fill="#fff" opacity=".7"/>
  <path d="M14 103H146V127.5H14Z" fill="url(#slate)" stroke="url(#brass)" stroke-width="3"/>
  <g fill="url(#brass)" stroke="#14151c" stroke-width="1.2">
    <circle cx="22" cy="115" r="2.7"/><circle cx="138" cy="115" r="2.7"/>
  </g>
</g>
<text x="46.4" y="63.5" font-size="13.5" letter-spacing=".9" fill="#26212a">{escape(p.imprint)}</text>
<text x="113.8" y="63" font-size="11.5" letter-spacing=".3" fill="#26212a">STUDY</text>
<text x="80" y="120" font-size="{size}" fill="#fff9e8">{escape(badge.label)}</text>
</svg>'''.encode()
