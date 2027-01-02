"""Enamel course signs: the provider determines the cut, the course determines the lower print."""

from html import escape
from typing import NamedTuple


class Sign(NamedTuple):
    crown: str
    field: str
    ink: str
    size: float
    symbol: str


def wheel():
    spokes = "".join(f'<use href="#spoke" transform="rotate({i * 360 / 7:.2f} 80 42)"/>' for i in range(7))
    return f'''<path d="M80 9L106 21L112 49L94 72H66L48 49L54 21Z" fill="#326ce5" stroke="#fff" stroke-width="2"/>
<g stroke="white" fill="none" stroke-linecap="round">
  <circle cx="80" cy="42" r="19.6" stroke-width="4"/>
  <defs><path id="spoke" d="M80 16V36M78.5 34H81.5" stroke-width="3.7"/></defs>
  {spokes}
  <circle cx="80" cy="42" r="6.1" stroke-width="4"/>
</g>'''


REPOSITORY = '''<circle cx="80" cy="43" r="31" fill="#171a21"/>
<path d="M61 35Q59 29 61 23L72 28Q80 26 88 28L99 23Q101 29 99 35
  C106 43 102 56 87 57Q91 60 90 72H70V65Q60 68 57 60L54 57Q59 56 62 61Q65 64 71 61L74 57C59 56 54 44 61 35Z" fill="white"/>'''

FORAGE = '''<path d="M48 23H83L72 34H38ZM68 39L83 25H114L96 43L80 58Z
  M41 48L58 37L80 63L65 72Z" fill="#075ba5"/>
<path d="M88 15L107 10L122 20H82Z" fill="#19a4c4"/>'''

# The crowns meet the common plate at y=76. A seven-unit overlap gives
# the widest provider names solid shoulders, even at a narrow logo's base.
SIGNS = {
    "fsdl": Sign(
        "H42Q16 63 35 46V29C35 1 125 1 125 29V46Q144 63 118 76",
        "#354db0", "white", 16,
        '''<ellipse cx="80" cy="57" rx="46" ry="18" fill="#ccdeff"/>
<g fill="#ffbf51" stroke="#a75521" stroke-width="2">
  <ellipse cx="80" cy="49" rx="38" ry="16"/><ellipse cx="80" cy="39" rx="38" ry="16"/>
  <ellipse cx="80" cy="29" rx="38" ry="16"/>
</g>
<path d="M47 29C55 13 105 11 113 27C110 34 97 27 98 41V50Q93 57 89 51V42C89 34 56 44 47 29Z" fill="#db7619"/>
<path d="M66 25L79 19L94 25L81 32Z" fill="#fff4a5"/>'''),
    "bosi": Sign(
        "H31V34H47L44 10Q57 9 61 24H71Q75 7 87 7V32L106 38V48H129V76",
        "#006e66", "white", 18,
        '''<path fill="#fff9e9" d="M51 72V40L50 17L60 30H75L82 16V39L101 44Q104 61 76 57V72Z"/>
<path d="M57 42L67 40L73 45M84 52H96" stroke="#253e42" stroke-width="3" fill="none"/>
<path d="M39 49L45 55L39 61M92 66H118M104 58V74M116 58V74" stroke="#ffd28a" stroke-width="3"/>'''),
    "langchain": Sign(
        "H46L39 46H46Q33 25 53 5L76 21Q97 11 113 30L105 42L123 60L110 76",
        "#eff9ff", "#08111f", 18,
        '''<path fill="#07111f" d="M54 13L70 29Q84 43 71 56L55 40Q42 27 54 13Z
M75 32Q88 19 103 33L90 46ZM75 51Q88 39 101 52L114 65Q101 78 88 64Z
M48 55H68V73Q50 73 48 55Z"/>'''),
    "made-ml": Sign(
        "H23V26L46 9H70L80 19L90 9H114L137 26V76",
        "#12283d", "white", 16,
        '''<path d="M28 62H131M28 46H131M28 30H131M43 18V70M61 18V70M79 25V70M97 18V70M115 18V70" stroke="#345774"/>
<path d="M40 62V24L61 45L82 24V62M96 24V62H121" fill="none" stroke="#73d9f7" stroke-width="9"/>
<path d="M37 22L61 46L83 22" fill="none" stroke="#fff" stroke-width="4"/>'''),
    "qdrant": Sign(
        "H38V27L80 5L122 27V76", "#131522", "white", 18,
        '''<g transform="translate(8 1) scale(.9)"><path d="M57 60V31L80 18L103 31V64L113 70V25L80 7L47 25V66L80 84V73Z" fill="#ff365d"/>
<path d="M80 28L94 36L80 44L66 36Z" fill="#ff8191"/>
<path d="M66 36L80 44V61L66 53ZM80 70L99 59V71L80 82Z" fill="#ed1846"/>
<path d="M80 44L94 36V53L80 61Z" fill="#ad1237"/></g>'''),
    "n8n": Sign(
        "H27V58C3 58 2 30 26 30Q36 30 36 18C36 2 56 2 56 18Q56 30 63 30Q70 30 70 18"
        "C70 2 90 2 90 18Q90 30 97 30Q104 30 104 18C104 2 124 2 124 18Q124 30 134 30C158 30 157 58 133 58V76",
        "#23162e", "#fff3ee", 20,
        '''<defs><path id="join" d="M-3-20Q-3-23 0-23T3-20V-14Q3-3 14-3H20Q23-3 23 0T20 3H14Q3 3 3 14V20Q3 23 0 23T-3 20V14Q-3 3-14 3H-20Q-23 3-23 0T-20-3H-14Q-3-3-3-14Z"/></defs>
<g fill="#ff90aa"><use href="#join" x="46" y="43"/><use href="#join" x="80" y="43"/><use href="#join" x="114" y="43"/></g>'''),
    "cbre-forage": Sign(
        "H22V42L43 16H79L104 5L134 16V76",
        "#f4fff9", "#00543f", 15,
        FORAGE + '<path d="M31 69V54H42V69M110 69V49H123V69" stroke="#00684a" stroke-width="6" fill="none"/>'),
    "databricks": Sign(
        "H40L31 70V58L39 54L31 50V38L39 34L31 30L80 5L129 30L121 34L129 38V50L121 54L129 58V70L120 76",
        "#fffaf4", "#1b3039", 18, ""),
    "dlai-openai": Sign(
        "H34Q29 5 80 5Q131 5 126 76", "#fff8f5", "#302c5c", 14.5,
        '''<g stroke="#fc3256" stroke-width="6" fill="none">
  <circle cx="80" cy="42" r="30"/><circle cx="80" cy="36" r="21"/><circle cx="80" cy="31" r="12"/>
</g><circle cx="80" cy="29" r="4" fill="#fc3256"/>'''),
    "docker": Sign(
        "H46Q17 70 14 39H28V25H45V12H63V5H83V21H103V34L116 30L124 14Q136 15 140 31L153 35Q147 52 128 51Q118 70 111 76",
        "#edf8ff", "#004da2", 19,
        '''<path d="M23 45H106Q119 45 123 39Q118 30 126 22Q135 27 134 36L145 37Q141 46 125 46Q111 76 71 75Q30 75 23 45Z" fill="#1071df"/>
<path d="M34 32H46V42H34ZM49 32H61V42H49ZM64 32H76V42H64ZM79 32H91V42H79ZM94 32H106V42H94ZM49 19H61V29H49ZM64 19H76V29H64ZM64 7H76V16H64Z" fill="#1475e7"/>
<circle cx="43" cy="53" r="2.8" fill="white"/>'''),
    "forage": Sign(
        "H43L31 47L36 38L24 38L43 17H77L105 6L134 17L123 29L91 67L92 76",
        "#f9faff", "#064886", 19, FORAGE),
    "github-ms": Sign(
        "H26V29H43L48 14L62 7H98L112 14L117 29H134V76", "white", "#223f61", 14.5,
        REPOSITORY + '''<path d="M30 44H42V56H30Z" fill="#f25022"/><path d="M30 58H42V70H30Z" fill="#00a4ef"/>
<path d="M118 44H130V56H118Z" fill="#7fba00"/><path d="M118 58H130V70H118Z" fill="#ffb900"/>'''),
    "github-skills": Sign(
        "H25Q41 74 41 59A41 41 0 1 1 119 59Q119 74 135 76", "#f8fbff", "#202734", 17,
        REPOSITORY),
    "hubspot": Sign(
        "H44Q35 72 45 59L62 43L49 30Q33 34 32 21Q33 7 46 9Q58 9 59 20L76 32L92 26V18Q92 5 103 5Q120 5 113 24L112 30Q140 52 111 76",
        "#fff7f1", "#213949", 19,
        '''<g fill="#ff6132">
  <path d="M46 20L91 58M102 13V37M87 51L61 70" stroke="#ff6132" stroke-width="7"/>
  <circle cx="45" cy="21" r="8"/><circle cx="102" cy="16" r="7"/><circle cx="60" cy="69" r="6"/>
  <circle cx="100" cy="51" r="21"/><circle cx="100" cy="51" r="9" fill="#fff7f1"/>
</g>'''),
    "ibm": Sign(
        "H18V21L29 10H131L142 21V76", "#124bc2", "white", 21,
        '''<path d="M26 28H46M26 38H46M26 48H46M26 58H46M114 28H134M114 38H134M114 48H134M114 58H134"
  stroke="#85c8ff" stroke-width="5"/>
<path d="M52 23Q68 23 80 29Q92 23 108 23V60Q92 60 80 67Q68 60 52 60ZM80 29V67" fill="none" stroke="white" stroke-width="4"/>
<path d="M59 35L73 38M59 44L73 47M87 38L101 35M87 47L101 44" stroke="white" stroke-width="3"/>'''),
    "kubernetes": Sign(
        "H52L40 52L47 19L80 5L113 19L120 52L108 76", "#1f51ac", "white", 17, wheel()),
    "opentelemetry": Sign(
        "H34L25 64L55 35L66 32L82 16L94 6L131 42L116 57V76",
        "#34497f", "white", 15,
        '''<path d="M38 64L46 72L57 61L49 53ZM57 49L69 61L96 34L84 22ZM88 18L117 47L124 40L95 11Z" fill="#ffd05a"/>
<path d="M68 45L78 55M81 31L91 41" stroke="white" stroke-width="4"/>
<circle cx="100" cy="62" r="7" stroke="#a7e3fb" stroke-width="3" fill="none"/>'''),
    "pendo": Sign(
        "H33V41L69 7H119Q124 7 124 13V42L91 76", "#201924", "white", 20,
        '<path d="M41 42L69 14H115V45L85 74V42Z" fill="#ff4778"/>'),
    "portswigger": Sign(
        "H42V10H75L80 15L85 10H118V76", "#fff8f2", "#191c37", 17,
        '''<path d="M48 16H80L65 42H82L69 72H48ZM86 16H112V72H76L96 37H78Z" fill="#ff6633"/>'''),
    "pmi": Sign(
        "H42V7H76L80 11L84 7H118V76", "#fffaf6", "#291653", 18,
        '''<path d="M49 41V12H67A10 10 0 0 1 67 32H55V41ZM55 18V26H67A4 4 0 0 0 67 18Z" fill-rule="evenodd" fill="#141325"/>
<path d="M82 12A14.5 14.5 0 0 1 82 41ZM111 12A14.5 14.5 0 0 0 111 41Z" fill="#ff6808"/>
<path d="M49 45H78V51C69 51 69 67 78 67V73H49V67C58 67 58 51 49 51Z" fill="#04bcd3"/>
<path d="M82 45H91L111 65V73H103L82 52ZM82 58L97 73H89L82 66ZM97 45H105L111 51V59Z" fill="#571d95"/>'''),
    "salesforce": Sign(
        "H21C1 68 5 37 24 33C25 12 49 3 65 17C82 0 111 6 116 27C142 20 163 50 140 76",
        "#0579bc", "white", 18,
        '''<path d="M31 67L65 27L81 47L94 32L125 67Z" fill="#fff"/>
<path d="M40 67L59 46L67 51L70 44L90 67ZM87 52L96 44L115 67H100Z" fill="#07467c"/>
<path d="M63 67Q67 60 76 62L66 55" fill="none" stroke="#9cddff" stroke-width="3"/>'''),
    "skillup": Sign(
        "H27V51H47V31H67V11H122L138 28V76", "#f5f9ff", "#1647bc", 19,
        '''<path d="M38 61H58V42H78V23H98" stroke="#1945bc" stroke-width="12" fill="none"/>
<path d="M80 67L116 31M94 31H116V53" fill="none" stroke="#fc801f" stroke-width="10"/>'''),
    "snowflake": Sign(
        "H43L54 59L45 62L37 48L44 42L37 36L45 22L52 24L48 17L63 9L66 12Q71 0 80 10Q90 0 95 12L98 9L111 10Q121 11 118 21L116 22L124 36L117 42L124 48L116 62L107 59L117 76",
        "#f6fdff", "#067494", 18, ""),
    "yc": Sign(
        "H45V7H115V76", "#fffaf4", "#2f2924", 16.5,
        '''<path fill="#f60" d="M47 9H113V75H47Z"/>
<path d="M65 21L80 45L95 21M80 45V63" stroke="white" stroke-width="5.5" fill="none"/>'''),
    "hp-life": Sign(
        "H41L52 68A37 37 0 1 1 108 68L119 76", "#f5fcff", "#093984", 19,
        '''<clipPath id="disc"><circle cx="80" cy="42" r="34"/></clipPath>
<circle cx="80" cy="42" r="34" fill="#0751c9"/>
<g clip-path="url(#disc)" transform="skewX(-19)" fill="white">
  <path d="M74 6H81V32H92V61H85V38H81V61H74ZM97 32H116V61H104V79H97ZM104 38V55H109V38Z" fill-rule="evenodd"/>
</g>'''),
    "dbt": Sign(
        "H42Q38 69 48 42L42 23Q39 3 61 7L80 16L99 7Q121 3 118 23L112 42Q122 69 118 76",
        "#fff8f6", "#252739", 18,
        '''<path d="M53 25Q47 17 57 12L87 30L83 21L104 11Q115 12 110 23L101 42L110 61Q115 72 104 73L73 55L78 64L57 73Q46 70 51 61L60 42Z
  M74 42L80 48L86 42L80 36Z" fill="#ff6411" fill-rule="evenodd"/>'''),
    "futureskills": Sign(
        "H32L22 57L49 27L66 37L92 9H131V43L115 59L117 76",
        "#fdfaff", "#323780", 14.5,
        '''<path d="M38 65L58 45L74 61L106 29M85 29H106V50" fill="none" stroke="#41479e" stroke-width="10"/>
<path d="M34 49L51 32L68 49L99 18H122V42" fill="none" stroke="#fa9326" stroke-width="6"/>'''),
}


def render(item, badge):
    p = badge.provider
    sign = SIGNS[p.key]
    die = "M8 82Q8 69 21 69H139Q152 69 152 82V139Q152 152 139 152H21Q8 152 8 139ZM21 76" + sign.crown + "Z"
    emblem = sign.symbol
    if p.key == "snowflake":
        emblem = f'<g fill="#159ecd" transform="translate(46.5 6.5) scale(.44)">{p.mark}</g>'
    elif p.key == "databricks":
        emblem = f'<g fill="#ff3621" transform="translate(48 10) scale(.4)">{p.mark}</g>'
    size = min(17, 174 / len(badge.label))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="metal" x2=".57" y2="1">
    <stop stop-color="#66727b"/><stop offset=".18" stop-color="white"/><stop offset=".4" stop-color="{p.metal}"/>
    <stop offset=".58" stop-color="#637181"/><stop offset=".77" stop-color="#fcf7ec"/><stop offset="1" stop-color="{p.metal}"/>
  </linearGradient>
  <linearGradient id="enamel" x2=".22" y2="1">
    <stop stop-color="{p.lining}"/><stop offset=".42" stop-color="{p.lining}"/><stop offset="1" stop-color="#101526"/>
  </linearGradient>
</defs>
<use href="#die" stroke="{p.lining}" stroke-width="7"/>
<use href="#die" stroke="url(#metal)" stroke-width="4.8" fill="{sign.field}" paint-order="stroke"/>
{emblem}
<text x="80" y="{87.4 + sign.size * .35:.1f}" font-size="{sign.size}" fill="{sign.ink}">{escape(p.imprint)}</text>
<rect x="11" y="101" width="138" height="48" rx="10" fill="url(#enamel)" stroke="url(#metal)" stroke-width="2.5" paint-order="stroke"/>
<text x="80" y="{116 + size * .35:.1f}" font-size="{size:.1f}" fill="#fff">{escape(badge.label)}</text>
<path d="M25 136H39M121 136H135" fill="none" stroke="{p.metal}" stroke-width="1.5"/>
<path d="{badge.path}" transform="translate(53.5 136) scale(.44) translate(-24 -24)"
  fill="none" stroke="{p.metal}" stroke-width="3.8" stroke-linecap="round"/>
<text x="91" y="140.2" font-size="11.5" font-weight="600" letter-spacing="1.8" fill="#fff">STUDY</text>
</svg>'''.encode()
