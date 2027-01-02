from html import escape


_INLAYS = {
    "mba-saylor-strategic-management": '''
    <path d="M10 37Q10 31 19 26L24 19L16 23L9 22L6 16L15 10L16 4L22 7L27 4
      C39 9 39 24 37 37Z"/>
    <path d="M28 9Q36 17 32 33H25Q32 21 28 9ZM10 16L13 17L10 19Z" fill="#173140"/>
    <circle cx="18" cy="13" r="2" fill="#173140"/>
    <path d="M8 37H39L42 43H5Z" fill="url(#gold)"/>''',
    "mba-saylor-strategic-it": '''
    <path d="M15 4V44M24 4V44M33 4V44M4 15H44M4 24H44M4 33H44"
      stroke="#ffd396" stroke-width="4"/>
    <rect x="9" y="9" width="30" height="30" rx="4"/>
    <rect x="13" y="13" width="22" height="22" rx="2" fill="#173140"/>
    <path d="M18 30L30 18M21 18H30V27" fill="none" stroke="#a4e3ff" stroke-width="3.5"/>''',
    "mba-saylor-microeconomics": '''
    <g fill="none" stroke-width="3.5">
      <path d="M5 6V42H44" stroke="#a4e3ff"/>
      <path d="M12 10Q22 29 42 34" stroke="#ffd396"/>
      <path d="M12 35Q31 26 42 7" stroke="#fff"/>
    </g>
    <circle cx="26" cy="25" r="5" stroke="#173140" stroke-width="2" fill="#ffd396"/>''',
    "mba-saylor-international-business": '''
    <g fill="none" stroke="#f8fdff" stroke-width="3">
      <circle cx="22" cy="25" r="18"/>
      <ellipse cx="22" cy="25" rx="8.5" ry="18"/>
      <path d="M4 25H40M8 14Q22 20 36 14M8 36Q22 30 36 36"/>
    </g>
    <path d="M14 24L44 4L36 34L27 26L20 32L21 25Z" fill="url(#gold)" stroke="#173140" stroke-width="2"/>
    <path d="M22 26L38 11L27 26L21 30Z" fill="#a9581b"/>''',
    "mba-saylor-managerial-accounting": '''
    <rect x="8" y="5" width="34" height="38" rx="3"/>
    <path d="M10 6H15V42H10ZM19 11H37V16H19Z" fill="#2a6887"/>
    <path d="M19 22H36M19 29H36M19 36H36M26 22V36" stroke="#173140" stroke-width="3"/>
    <path d="M5 13H11M5 24H11M5 35H11" stroke="#ffd396" stroke-width="4"/>''',
    "mba-saylor-financial-management": '''
    <path d="M5 23L17 13L24 17L39 5M29 5H39V15" stroke="#f8fdff" fill="none" stroke-width="4"/>
    <g fill="url(#gold)" stroke="#173140" stroke-width="2">
      <path d="M20 26H44V39C44 46 20 46 20 39Z"/>
      <ellipse cx="32" cy="26" rx="12" ry="4.5"/>
      <path d="M20 32C20 39 44 39 44 32M5 34H26V40C26 46 5 46 5 40Z"/>
      <ellipse cx="15.5" cy="34" rx="10.5" ry="4"/>
    </g>''',
    "mba-saylor-managing-people": '''
    <g fill="url(#gold)">
      <circle cx="10" cy="19" r="6"/><circle cx="38" cy="19" r="6"/>
      <path d="M2 38V34Q2 27 10 27H38Q46 27 46 34V38Z"/>
    </g>
    <g stroke="#173140" stroke-width="3">
      <circle cx="24" cy="14" r="9"/>
      <path d="M10 42V36Q10 24 24 24Q38 24 38 36V42Z"/>
    </g>''',
    "mba-saylor-negotiation": '''
    <path d="M45 22Q45 18 41 18H20Q16 18 16 22V33Q16 37 20 37H32L41 44V37Q45 37 45 33Z"
      fill="url(#gold)"/>
    <path d="M3 10Q3 6 7 6H29Q33 6 33 10V22Q33 26 29 26H17L7 34V26Q3 26 3 22Z"
      stroke="#173140" stroke-width="2.5"/>
    <path d="M10 13H25M10 19H19M25 32H38" stroke="#173140" stroke-width="3"/>''',
    "mba-saylor-organizational-change": '''
    <path d="M3 21A21 21 0 0 1 38 9L43 4V19H28L34 13A15 15 0 0 0 9 21Z"/>
    <path d="M45 27A21 21 0 0 1 10 39L5 44V29H20L14 35A15 15 0 0 0 39 27Z" fill="url(#gold)"/>
    <path d="M24 17L31 24L24 31L17 24Z" fill="#98dfff"/>''',
    "mba-saylor-marketing-management": '''
    <path d="M9 28H17L22 41H13Z" fill="url(#gold)"/>
    <path d="M4 17H15L33 7V36L15 27H4Z"/>
    <path d="M15 17V27M29 15V28" stroke="#296487" stroke-width="3"/>
    <path d="M40 21H45M39 13L43 10M39 29L43 32" stroke="#ffd396" stroke-width="3.5"/>''',
    "mba-saylor-innovation": '''
    <path d="M17 32C17 27 10 26 10 17A14 14 0 0 1 38 17C38 26 31 27 31 32Z"/>
    <path d="M20 24Q13 13 32 11Q32 28 22 25L28 16Q22 20 20 28H17Z" fill="#17668a"/>
    <path d="M18 36H30M21 42H27M4 18H6M42 18H44M6 7L8 9M40 9L42 7"
      stroke="#ffd396" stroke-width="3.5"/>''',
    "mba-saylor-project-management": '''
    <rect x="4" y="8" width="40" height="34" rx="4"/>
    <path d="M4 17V12Q4 8 8 8H40Q44 8 44 12V17Z" fill="url(#gold)"/>
    <path d="M14 5V12M34 5V12" stroke="#f8fdff" stroke-width="4"/>
    <path d="M10 23H22M16 30H31M26 36H38" stroke="#173140" stroke-width="3.5"/>''',
    "mba-saylor-operations": '''
    <path d="M9 14L24 6L39 14V32H9Z"/>
    <path d="M9 14L24 22L39 14V32H9Z" fill="#9edcf9"/>
    <path d="M24 22L39 14V32H24Z" fill="#469dcc"/>
    <path d="M17 10L32 18V25L28 27V20L13 12Z" fill="#173140"/>
    <rect x="3" y="35" width="42" height="9" rx="4.5" fill="url(#gold)"/>
    <path d="M9 39.5H10M19 39.5H20M29 39.5H30M38 39.5H39" stroke="#173140" stroke-width="4"/>''',
    "mba-saylor-data-decisions": '''
    <path d="M22 6V26L36 40A20 20 0 1 1 22 6Z"/>
    <path d="M26 3Q44 4 45 22H26Z" fill="url(#gold)"/>
    <path d="M27 26H43Q43 32 39 37Z" fill="#8ad6ff"/>''',
    "mba-saylor-ethical-strategy": '''
    <path d="M24 5V40M14 41H34M6 12H42" stroke="#ffd396" stroke-width="4"/>
    <path d="M3 29L11 13L19 29M29 29L37 13L45 29" stroke="#f8fdff" stroke-width="2.5" fill="none"/>
    <path d="M2 28H20Q18 35 11 35Q4 35 2 28ZM28 28H46Q44 35 37 35Q30 35 28 28Z"/>
    <circle cx="24" cy="12" r="4.5" fill="url(#gold)" stroke="#173140" stroke-width="1.8"/>''',
}


def render(item, badge):
    # The S-shaped gutter divides two enamel leaves without cutting through the pin mounts.
    face = ("M8 9Q48 5 80 19Q112 5 152 9L143 77L146 81V102H147L152 107V129L147 134"
            "H125L117 153H43L35 134H13L8 129V107L13 102H14V81L17 77Z")
    width = min(117, len(badge.label) * 11.5)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" font-weight="700" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{face}"/></clipPath>
  <linearGradient id="copper" x2=".65" y2="1">
    <stop stop-color="#b66a34"/><stop offset=".16" stop-color="#fff4cd"/>
    <stop offset=".36" stop-color="{badge.provider.metal}"/><stop offset=".53" stop-color="#fff2c3"/>
    <stop offset=".74" stop-color="#dc8d4c"/><stop offset=".91" stop-color="#ffe6b6"/>
    <stop offset="1" stop-color="#ad5829"/>
  </linearGradient>
  <linearGradient id="paper" x2=".2" y2="1">
    <stop stop-color="#daeff9"/><stop offset=".47" stop-color="#fff"/><stop offset="1" stop-color="#e5f2f9"/>
  </linearGradient>
  <linearGradient id="gold" x2=".3" y2="1">
    <stop stop-color="#fff0bc"/><stop offset="1" stop-color="#ffb459"/>
  </linearGradient>
  <linearGradient id="sky" x2=".4" y2="1">
    <stop stop-color="#469dcc"/><stop offset=".5" stop-color="#61b7e2"/><stop offset="1" stop-color="#288bc5"/>
  </linearGradient>
  <radialGradient id="ink" cx=".5" cy=".47" r=".64">
    <stop stop-color="#224e68"/><stop offset=".66" stop-color="#173140"/><stop offset="1" stop-color="#0b202d"/>
  </radialGradient>
</defs>
<use href="#die" fill="url(#ink)" stroke="#101e2a" stroke-width="8"/>
<use href="#die" fill="none" stroke="url(#copper)" stroke-width="6"/>
<g clip-path="url(#face)">
  <path d="M6 4H154V77Q115 73 80 79Q45 73 6 77Z" fill="url(#paper)"/>
  <path d="M6 6Q49 3 77 18C60 31 60 44 71 57Q79 68 64 77Q38 72 16 74Z" fill="url(#ink)"/>
  <path d="M153 6Q102 4 82 19C65 32 65 42 77 56C83 64 80 71 69 77L80 79Q95 75 108 74L105 65L93 67
    C97 54 82 46 82 38C82 25 110 18 141 18L137 45L147 48Z" fill="url(#sky)"/>
  <g fill="none" stroke="#b0d5e9" stroke-linecap="round" stroke-width="1.4">
    <path d="M13 14Q40 11 69 21M14 18L21 69Q42 68 61 72"/>
    <path d="M87 20Q113 10 147 13L144 44"/>
    <path d="M94 32Q109 26 130 26M99 38Q113 33 129 33" stroke-width="2.6"/>
  </g>
  <path d="M106 41L138 50L126 56L138 67L132 73L120 61L115 73Z" fill="#173140"/>
  <path d="M22 90H30M130 90H138" stroke="#ffd396" stroke-linecap="round" stroke-width="2.5"/>
  <path d="M6 102H154V134H6Z" fill="url(#paper)" stroke="url(#copper)" stroke-width="2"/>
  <path d="M46 142.5H52M108 142.5H114" stroke="#b0d5e9" stroke-width="1.6"/>
</g>
<use href="#die" fill="none" stroke="#173140" stroke-width="1.6"/>
<g transform="translate(21.5 24) scale(.85)" fill="#f8fdff" stroke-linecap="round">
  {_INLAYS[item["id"]]}
</g>
<text x="80" y="97" font-family="Arial Black,Segoe UI,Arial,sans-serif" font-size="20" font-weight="900"
  textLength="86" lengthAdjust="spacingAndGlyphs" fill="#fff">{escape(badge.provider.imprint)}</text>
<text x="80" y="125" font-size="18" textLength="{width}" lengthAdjust="spacingAndGlyphs"
  fill="#102c3d">{escape(badge.label)}</text>
<text x="81.5" y="146.5" letter-spacing="3" font-size="11" fill="#fff">STUDY</text>
</svg>'''.encode()
