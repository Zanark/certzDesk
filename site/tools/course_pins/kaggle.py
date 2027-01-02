from html import escape


def render(item, badge):
    p = badge.provider
    # The tall k and the notebook loops form the cut; the bridge carries both mounts.
    die = ("M16 7H30Q34 7 34 11V48L49 33Q51 31 54 31H69Q75 31 72 36L53 54H80V21"
           "Q80 14 87 14H89V11A5 5 0 0 1 99 11V14H109V11A5 5 0 0 1 119 11V14"
           "H129V11A5 5 0 0 1 139 11V14H141Q148 14 148 21V95L152 99V124L146 130"
           "H132L123 151H37L28 130H14L8 124V99L12 95V11Q12 7 16 7Z")
    initial = ("M18 11H28Q30 11 30 13V58L52 36H67Q69 36 68 37.5L43 61L70 90.5"
               "Q71 92 69 92H53L30 67V90Q30 92 28 92H18Q16 92 16 90V13Q16 11 18 11Z")
    if item["id"] == "fde-kaggle-intro-machine-learning":
        size = 18
        experiment = '''<path d="M91 52V85H127" fill="none" stroke="#133c54" stroke-width="3"/>
    <path d="M97 79L136 54" stroke="#007eba" stroke-width="4"/>
    <g fill="#ffba35" stroke="#153950" stroke-width="1.7">
      <circle cx="100" cy="66" r="3.6"/><circle cx="114" cy="77" r="3.6"/>
      <circle cx="119" cy="55" r="3.6"/><circle cx="134" cy="66" r="3.6"/>
    </g>'''
    else:
        size = 16
        experiment = '''<g stroke="#103b59">
      <path d="M94 57H104V79H94M104 68H135" fill="none" stroke-width="3.5"/>
      <g fill="#20beff" stroke-width="2.5">
        <circle cx="94" cy="57" r="5"/><circle cx="94" cy="79" r="5"/>
        <path d="M116 58L125 68L116 78L107 68Z" fill="#ffba35"/>
        <rect x="130" y="62" width="10" height="12" rx="2"/>
      </g>
    </g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Segoe UI,Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="steel" x2=".68" y2="1">
    <stop stop-color="#76a6bc"/><stop offset=".18" stop-color="#fff"/>
    <stop offset=".38" stop-color="#7597ac"/><stop offset=".56" stop-color="#f0fcff"/>
    <stop offset=".73" stop-color="#6893a8"/><stop offset=".91" stop-color="#fff"/><stop offset="1" stop-color="#87bace"/>
  </linearGradient>
  <linearGradient id="ink" x2=".2" y2="1">
    <stop stop-color="{p.lining}"/><stop offset=".6" stop-color="#092238"/><stop offset="1" stop-color="#0a1628"/>
  </linearGradient>
  <linearGradient id="paper" x2=".1" y2="1">
    <stop stop-color="#d4edf9"/><stop offset=".3" stop-color="#fff"/><stop offset=".72" stop-color="#f8fdff"/>
    <stop offset="1" stop-color="#c0e3f3"/>
  </linearGradient>
  <linearGradient id="cyan" x2=".16" y2="1">
    <stop stop-color="#66daff"/><stop offset=".2" stop-color="#20beff"/>
    <stop offset=".75" stop-color="#20beff"/><stop offset="1" stop-color="#06a5ef"/>
  </linearGradient>
</defs>
<use href="#die" transform="translate(0 1)" stroke="#071728" stroke-width="8"/>
<use href="#die" fill="url(#ink)" stroke="url(#steel)" stroke-width="5"/>
<g>
  <path d="{initial}" fill="url(#cyan)" stroke="#00263f" stroke-width="2.4" paint-order="stroke"/>
  <path d="M18 54V13H28M34 57L53 38H65M18 90H28M54 90H67" stroke="{p.metal}" stroke-width="1.5" fill="none"/>
  <g stroke-linecap="round">
    <path d="M94 10V19M114 10V19M134 10V19" stroke="url(#steel)" stroke-width="5"/>
    <path d="M84 47H144V81L132 93H84Z" fill="url(#paper)" stroke="url(#steel)" stroke-width="2"/>
    <path d="M99 48V92M114 48V92M129 48V92M85 61H143M85 76H143" stroke="#c3e5f4" fill="none"/>
    <path d="M132 93V81H144Z" fill="#8cdcff" stroke="{p.enamel}" stroke-width="1.5"/>
    {experiment}
  </g>
  <path d="M10 97H150L152 99V124L147 129H13L8 124V99Z" fill="url(#paper)"/>
  <path d="M11 97H149M14 129H146" stroke="url(#steel)" stroke-width="2.5"/>
  <path d="M42 140H50M110 140H118" stroke="#20beff" stroke-width="2.2"/>
</g>
<use href="#die" stroke="#10334b" stroke-width="1.2" fill="none"/>
<text x="114" y="38.5" font-size="{15 if p.imprint.isupper() else 18}" font-weight="600"
  textLength="55" lengthAdjust="spacingAndGlyphs" fill="#20beff">{escape(p.imprint)}</text>
<text x="80" y="{113.5 + size * .35:.1f}" font-size="{size}" fill="#0a243a">{escape(badge.label)}</text>
<text x="81" y="144" font-size="12" letter-spacing="2" fill="#f8fcff">STUDY</text>
</svg>'''.encode("utf-8")
