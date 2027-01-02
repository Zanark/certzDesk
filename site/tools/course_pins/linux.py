from html import escape


LF_FRAME = '''<path d="M37 34V7H123V93H98V78H108V22H52V34Z" fill="#003778"/>
  <path d="M37 43H52V78H89V93H37Z" fill="#0094ff"/>
  <path d="M37 7H123L119 11H41V30L37 34ZM37 43H52L48 47H41V89L37 93Z" fill="#fff" opacity=".24"/>
  <path d="M123 7V93H98L102 89H119V11ZM37 93L41 89H85L89 93Z" fill="#001e51" opacity=".35"/>
  <path d="M52 34V22H108V78H98M52 43V78H89" fill="none" stroke="#062858" stroke-width="1.5"/>'''

CNCF_FRAME = '''<g id="corners">
    <path d="M37 35V14L44 7H65V20H50V35ZM95 7H116L123 14V35H110V20H95Z" fill="#0086ff"/>
    <path d="M37 35V14L44 7H65L62 10H45L40 15V32ZM95 7H116L123 14V35L120 32V15L115 10H98Z"
      fill="#fff" opacity=".34"/>
    <path d="M65 11H95V20H76L83 27H73L65 19ZM41 35H50L57 42V52L50 45V65H41Z"
      fill="#93eaff"/>
  </g>
  <use href="#corners" transform="rotate(180 80 50)"/>'''

SUBJECTS = {
    "fde-linux-introduction": '''<rect x="59" y="32" width="42" height="32" rx="4" fill="#062958"/>
    <path d="M67 42L74 48 67 54" stroke="#fff" stroke-width="4.5"/>
    <path d="M81 54H92" stroke="#70f6df" stroke-width="4"/>
    <path d="M71 69H89" stroke="#003778" stroke-width="3.5"/>''',
    "fde-linux-kubernetes": '''<path d="M80 28L101 39V61L80 72 59 61V39Z" fill="#006cdc"/>
    <path d="M59 39L80 28 101 39 80 50Z" fill="#67e7ff"/>
    <path d="M80 50L101 39V61L80 72Z" fill="#003778"/>
    <path d="M59 39L80 50 101 39M80 50V72" stroke="#fff" stroke-width="3"/>
    <path d="M80 28L101 39V61L80 72 59 61V39Z" stroke="#003778" stroke-width="2"/>''',
    "fde-ckad": '''<path d="M71 42L63 50 71 58M89 42L97 50 89 58" stroke="#fff" stroke-width="5"/>
    <path d="M83 35L77 65" stroke="#93eaff" stroke-width="4.5"/>''',
    "fde-cka": '''<path d="M65 38H95M65 50H95M65 62H95" stroke="#fff" stroke-width="3.5"/>
    <g fill="#93eaff" stroke="#092558" stroke-width="1.5">
      <circle cx="73" cy="38" r="5.5"/><circle cx="88" cy="50" r="5.5"/><circle cx="77" cy="62" r="5.5"/>
    </g>''',
}


def render(item, badge):
    p = badge.provider
    # The split and the diagonal links are enamel, not holes through the clasp mounts.
    if p.key == "cncf":
        crown = "M36 78V65L40 61V39L36 35V13L43 6H65L69 10H91L95 6H117L124 13V35L120 39V61L124 65V78"
        frame, field, plate = CNCF_FRAME, "navy", "ice"
        imprint_size, ink, lettering, accent = 13.5, "#fff", "#092558", p.enamel
    else:
        crown = "M36 78V43H45V34H36V6H124V78"
        frame, field, plate = LF_FRAME, "ice", "navy"
        imprint_size, ink, lettering, accent = 12, "#003778", "#fff", p.metal
    die = crown + "L144 84L152 92V130L145 137H123L112 152H48L37 137H15L8 130V92L16 84Z"
    size = 13 if len(badge.label) > 12 else 16.5
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160"
  font-family="Arial,sans-serif" font-weight="700" text-anchor="middle" stroke-linejoin="round">
<title>{escape(item["title"])} - original CertzDesk study badge</title>
<defs>
  <clipPath id="face"><path id="die" d="{die}"/></clipPath>
  <linearGradient id="steel" x2=".48" y2="1">
    <stop stop-color="#657d95"/><stop offset=".19" stop-color="#fff"/><stop offset=".36" stop-color="{p.metal}"/>
    <stop offset=".51" stop-color="#526b87"/><stop offset=".7" stop-color="#f7fcff"/>
    <stop offset=".87" stop-color="#94afc6"/><stop offset="1" stop-color="#fff"/>
  </linearGradient>
  <linearGradient id="ice" x2=".16" y2="1">
    <stop stop-color="#d3e6f4"/><stop offset=".4" stop-color="#fff"/><stop offset="1" stop-color="#e1f4ff"/>
  </linearGradient>
  <linearGradient id="navy" x2=".22" y2="1">
    <stop stop-color="{p.lining}"/><stop offset=".46" stop-color="#092558"/><stop offset="1" stop-color="#061732"/>
  </linearGradient>
</defs>
<use href="#die" fill="#091c37" stroke="#091c37" stroke-width="6"/>
<use href="#die" fill="url(#{field})" stroke="url(#steel)" stroke-width="4" paint-order="stroke"/>
<g clip-path="url(#face)">
  {frame}
  <g fill="none" stroke-linecap="round">
    {SUBJECTS[item["id"]]}
  </g>
  <path d="M8 111H152V156H8Z" fill="url(#{plate})" stroke="url(#steel)" stroke-width="2"/>
  <path d="M45 141H52M108 141H115" stroke="{accent}" stroke-width="1.7"/>
  <g fill="url(#steel)" stroke="#29415e" stroke-width="1.2">
    <circle cx="24" cy="91" r="3.3"/><circle cx="136" cy="91" r="3.3"/>
  </g>
</g>
<text x="80" y="107" font-size="{imprint_size}" fill="{ink}">{escape(p.imprint)}</text>
<text x="80" y="{123.5 + size * .35:.1f}" font-size="{size}" fill="{lettering}">{escape(badge.label)}</text>
<text x="81" y="145" font-size="11.5" letter-spacing="2" fill="{lettering}">STUDY</text>
</svg>'''.encode("utf-8")
