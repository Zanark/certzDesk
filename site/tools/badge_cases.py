"""Local, self-reported pin cases; no issuer verification or account integration.

The site builder supplies reviewed entries and a whole schema_version/badges registry.
Load collection.css, then deferred collection-data.js and collection.js on all
award-toggle pages. The data script defines window.CertzCollectionCatalogue as
the complete reviewed entry["id"] array, not the current page's subset.
"""

from collections import defaultdict
from html import escape
from pathlib import PurePosixPath
import re
from urllib.parse import quote, urlsplit


PROFILES = {
    "Azure": ("AZ", "Fixed-glass gallery placard", "azure"),
    "AWS": ("aws", "Expedition equipment chest", "aws"),
    "Google": ("G", "Panoramic studio gallery", "google"),
    "Anthropic": ("A", "Archival folio", "anthropic"),
    "Hugging Face": ("HF", "Sunburst keepsake tin", "huggingface"),
    "IBM SkillsBuild": ("IBM", "Striped mainframe drawer", "ibm"),
    "Neo4j": ("N4", "Connected constellation tray", "neo4j"),
    "Redis": ("R", "Stacked module locker", "redis"),
    "Cisco": ("C", "Bridge-line instrument case", "cisco"),
    "OpenAI": ("AI", "Orbital hexagonal cabinet", "openai"),
    "Linux Foundation / CNCF": ("LF", "Riveted workshop crate", "linux"),
    "HashiCorp": ("H", "Faceted vault", "hashicorp"),
    "The Open Group": ("OG", "Architectural blueprint portfolio", "opengroup"),
    "Cloud Security Alliance": ("CSA", "Shielded cloud strongbox", "csa"),
    "ISC2": ("ISC2", "Security seal capsule", "isc2"),
    "IAPP": ("IAPP", "Privacy ledger case", "iapp"),
    "FinOps Foundation": ("FO", "Treasury coin cabinet", "finops"),
    "Oracle": ("O", "Ceramic instrument drawer", "oracle"),
    "Databricks": ("DB", "Stepped foundry case", "databricks"),
    "Snowflake": ("SF", "Frost-cut crystal chest", "snowflake"),
    "MongoDB": ("M", "Botanical specimen box", "mongodb"),
    "NVIDIA": ("NV", "RTX 4050-inspired graphics-card case", "nvidia"),
    "Red Hat": ("RH", "Stitched field satchel", "redhat"),
    "Confluent": ("CF", "Streamline transit case", "confluent"),
    "GitHub": ("GH", "Repository specimen cabinet", "github"),
    "CompTIA": ("CT", "Technical tool chest", "comptia"),
    "ISACA": ("IS", "Audit index cabinet", "isaca"),
    "Microsoft": ("MS", "Four-pane engineering portfolio", "microsoft"),
}


CASE_LAYOUTS = {
    "azure": ("placard", 5, 2, 14),
    "aws": ("trunk", 5, 2, 48),
    "google": ("gallery", 4, 3, 18),
    "anthropic": ("folio", 3, 2, 44),
    "huggingface": ("capsule", 3, 2, 46),
    "ibm": ("drawer", 3, 2, 40),
    "neo4j": ("constellation", 3, 2, 42),
    "redis": ("module", 3, 2, 40),
    "cisco": ("instrument", 3, 2, 44),
    "openai": ("hexagon", 2, 2, 40),
    "linux": ("crate", 4, 2, 48),
    "hashicorp": ("vault", 3, 2, 42),
    "opengroup": ("portfolio", 2, 2, 18),
    "csa": ("shield", 2, 2, 20),
    "isc2": ("seal", 2, 2, 42),
    "iapp": ("ledger", 2, 2, 46),
    "finops": ("coin", 2, 2, 44),
    "oracle": ("ceramic", 4, 2, 38),
    "databricks": ("stepped", 3, 2, 40),
    "snowflake": ("crystal", 2, 2, 42),
    "mongodb": ("specimen", 2, 2, 44),
    "nvidia": ("deck", 4, 2, 20),
    "redhat": ("satchel", 2, 2, 46),
    "confluent": ("transit", 3, 2, 44),
    "github": ("repository", 3, 2, 48),
    "comptia": ("toolbox", 3, 2, 46),
    "isaca": ("index", 2, 2, 24),
    "microsoft": ("window", 2, 2, 18),
}

CASE_OPENINGS = {
    **dict.fromkeys(("placard", "gallery", "portfolio", "shield", "index", "window"), "fixed"),
    "deck": "slide-left",
    "trunk": "split", "toolbox": "split",
    "folio": "book", "ledger": "book", "vault": "book-right",
    "capsule": "lift", "hexagon": "lift", "crystal": "lift",
    "coin": "pivot", "drawer": "slide", "module": "slide", "transit": "slide",
}


def directory(entry):
    """Validate guide paths used only for artwork and navigation, not awards."""
    path = entry.get("roadmap", "")
    if not isinstance(path, str) or "\\" in path or len(path) > 240:
        return None
    parts = path.split("/")
    if len(parts) < 3 or parts[-1] != "README.md":
        return None
    if any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", p) or p in {".", ".."}
           for p in parts):
        return None
    return str(PurePosixPath(path).parent).removeprefix("certz/")


def provider_key(entry):
    """Shared display brand used by library filters and collection cases."""
    folder = directory(entry) or ""
    lane = folder.split("/")[0]
    if lane == "Azure":
        return "Azure"
    if lane.startswith("Google"):
        return "Google"
    return str(entry.get("provider", lane))


def _artwork(artworks, identifier, section="badges"):
    if not isinstance(artworks, dict) or artworks.get("schema_version") != 2:
        return None
    badges = artworks.get(section)
    item = badges.get(identifier, {}) if isinstance(badges, dict) else {}
    if not isinstance(item, dict):
        return None
    asset = item.get("asset", "")
    kinds = ({"provider-identity", "user-supplied"} if section == "providers"
             else {"issuer-art", "user-supplied", "study-fallback"})
    if (item.get("kind") not in kinds
            or (section == "badges" and (
                item.get("status") not in {"unresolved", "no-badge"} if item.get("kind") == "study-fallback"
                else item.get("status") != "verified"))
            or not isinstance(asset, str)
            or not re.fullmatch(r"site/badges/[A-Za-z0-9][A-Za-z0-9._-]*\.(?:svg|png|webp|jpg|jpeg)", asset)):
        return None
    return item


def _source_link(source):
    try:
        parsed = urlsplit(source)
        return (parsed.scheme == "https" and bool(parsed.netloc)
                and not parsed.username and not parsed.password
                and parsed.port in (None, 443) and not parsed.query
                and not any(ord(char) < 33 for char in source))
    except (ValueError, TypeError):
        return False


def render_collection(entries, artworks):
    """Return a complete top-level collection main, with empty-by-default slots."""
    groups = defaultdict(list)
    seen = set()
    for entry in entries:
        folder = directory(entry)
        identifier = entry.get("id", "")
        if (not folder or not isinstance(identifier, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,239}", identifier)
                or identifier in seen or entry.get("deferral_reason")
                or entry.get("partial") or entry.get("reviewed") is False
                or entry.get("excluded")):
            continue
        seen.add(identifier)
        groups[provider_key(entry)].append((folder, entry))
    cases = []
    for index, name in enumerate(sorted(groups, key=lambda n: (n != "Azure", n != "Google", n))):
        _, design, style = PROFILES.get(name, (
            "".join(word[0] for word in name.split())[:3], "Collector's engraved cabinet", "custom"))
        form, columns, rows, tilt = CASE_LAYOUTS.get(style, ("trunk", 4, 2, 48))
        logo = _artwork(artworks, name, "providers")
        if logo and _source_link(str(logo.get("source_url", ""))):
            plaque = (f'<a class="case-plaque case-plaque-logo" href="{escape(logo["source_url"])}" '
                      f'rel="noopener noreferrer" aria-label="{escape(str(logo.get("label") or name))} — provider identity source">'
                      f'<img src="assets/badges/{escape(logo["asset"].split("/")[-1])}" '
                      f'alt="{escape(str(logo.get("label") or name))}" loading="lazy" decoding="async"></a>')
            identity_note = (escape(str(logo.get("label") or name)) +
                             (". User-supplied provider reference; the link identifies the company, not an independently downloaded image."
                              if logo["kind"] == "user-supplied" else
                              ". Provider identity artwork. The plaque links to its source; it is not proof of an achievement."))
        else:
            plaque = ""
            identity_note = "Company logo not cleared for display. The case uses the provider name only; no substitute logo is invented."
        slots = []
        for folder, entry in sorted(groups[name], key=lambda pair: pair[1]["name"]):
            art = _artwork(artworks, entry["id"])
            label = str(entry.get("exam") or folder.split("/")[-1])
            if len(label) > 24:
                label = folder.split("/")[-1]
            applied_skills = entry.get("credential_kind") == "applied_skills"
            if applied_skills:
                label = re.sub(r"^Microsoft Applied Skills:\s*", "", str(entry["name"]), count=1)
            caption_class = "pin-code pin-code-name" if applied_skills else "pin-code"
            if art:
                asset_url = "assets/badges/" + art["asset"].split("/")[-1]
                if art.get("asset_revision"):
                    asset_url += "?v=" + art["asset_revision"]
                visual = (f'<img class="pin-art" src="{escape(asset_url)}" '
                          f'alt="{escape(str(art.get("label") or entry["name"]))}" loading="lazy" decoding="async">')
                kind = art["kind"]
                description = escape(str(art.get("label") or entry["name"])) + ". " + {
                               "issuer-art": "Issuer artwork; local record is not issuer-verified.",
                               "user-supplied": "User-supplied artwork; local record is not issuer-verified.",
                               "study-fallback": "User-requested original study fallback, not issuer artwork or an issued award. "
                                                 "Guide-shared face aliases may describe an earlier edition. "
                                                 + escape(str(art.get("issuer_artwork_label", ""))),
                               }[kind]
                source = str(art.get("source_url", ""))
                source_label = ("Illustration source" if kind == "study-fallback" else
                                "Credential information" if kind == "user-supplied" else "Artwork source")
                attribution = (f' <a href="{escape(source)}" rel="noopener noreferrer">{source_label}</a>'
                               if _source_link(source) else "")
                if kind == "issuer-art" and attribution:
                    visual = (f'<a class="pin-art-link" href="{escape(source)}" rel="noopener noreferrer" '
                              f'aria-label="{escape(str(art.get("label") or entry["name"]))} — programme artwork, not proof of earning">{visual}</a>')
            else:
                visual = ""
                record = (artworks or {}).get("badges", {}).get(entry["id"], {})
                description = escape(str(record.get("label") or "Credential artwork unresolved; no replacement invented."))
                attribution = ""
            recess = ('<span class="pin-recess">'
                      f'<img class="pin-silhouette" src="{escape(asset_url)}" alt="" aria-hidden="true" '
                      'loading="lazy" decoding="async">'
                      f'<span class="pin-enamel">{visual}</span></span>' if art else
                      '<span class="pin-art-unavailable">Artwork unavailable</span>')
            slots.append(f'''<li class="pin-slot" data-pin-id="{escape(entry["id"])}" data-pin-directory="{escape(folder)}">
<details class="pin-inspector"><summary class="pin-trigger" aria-label="Inspect {escape(label)} — {escape(entry["name"])}">
{recess}
<span class="{caption_class}">{escape(label)}</span><span class="pin-mark" aria-hidden="true">○</span></summary>
<div class="pin-information"><a class="pin-title" href="read/{quote(folder, safe='/')}/README.html">{escape(entry["name"])}</a>
<span class="pin-state">Empty slot</span>
<span class="pin-credential-status">Reviewed credential status: {escape(str(entry.get("status", "unverified")))}</span>
<label class="pin-award"><input type="checkbox" data-award-toggle="{escape(entry["id"])}" disabled> I earned this credential</label>
<p class="pin-provenance">{description}{attribution}</p></div></details></li>''')
        cases.append(f'''<details class="case-shell case-{style}" data-case-provider="{escape(name)}" data-case-form="{form}" data-case-opening="{CASE_OPENINGS.get(form, 'top')}" data-case-columns="{columns}" data-case-rows="{rows}" data-case-tilt="{tilt}" data-case-design="{escape(design)}" id="case-{index}">
<summary class="case-lid" title="{escape(design)}">{plaque}
<span class="case-heading"><span class="case-provider">{escape(name)}</span></span>
<span class="case-count" data-case-count>0 / {len(slots)}</span><span class="case-latch" aria-hidden="true">Open / close</span></summary>
<div class="case-interior"><details class="case-identity-source"><summary>About this case identity</summary><p>{identity_note}</p></details>
<p class="case-completion" role="status"></p><ul class="case-cushion">{''.join(slots)}</ul></div></details>''')
    return collection_page(cases, groups, len(seen))


def render_course_collection(resources, art, forms, identity):
    groups = defaultdict(list)
    for item in resources:
        groups[item["provider"]].append(item)
    providers = sorted(groups, key=lambda name: (name != "freeCodeCamp", name.casefold()))
    cases = []
    for name in providers:
        slots = []
        for item in sorted(groups[name], key=lambda item: item["title"].casefold()):
            badge = art[item["id"]]
            asset = escape(badge.url)
            title = escape(item["title"])
            slots.append(f'''<li class="pin-slot" data-course-pin="{escape(item["id"])}">
<details class="pin-inspector"><summary class="pin-trigger" aria-label="Inspect {title} study badge">
<span class="pin-recess"><img class="pin-silhouette" src="{asset}" alt="" aria-hidden="true" loading="lazy" decoding="async">
<span class="pin-enamel"><img class="pin-art" src="{asset}" alt="" loading="lazy" decoding="async"></span></span>
<span class="pin-code">{escape(badge.label)}</span></summary>
<div class="pin-information"><a class="pin-title" href="courses.html#{escape(item["id"])}">{title}</a>
<p class="pin-provenance">Original CertzDesk study artwork. Not a provider badge or proof of completion.</p>
<a class="pin-study-source" href="{escape(item["source_url"])}" rel="noreferrer">Visit the provider</a></div></details></li>''')
        profile = art[groups[name][0]["id"]].provider
        opening, columns, rows, tilt, _ = forms[profile.form]
        cases.append(f'''<details class="case-shell case-course-{profile.key}" data-case-provider="{escape(name)}" data-case-form="{profile.form}" data-case-opening="{opening}" data-case-columns="{columns}" data-case-rows="{rows}" data-case-tilt="{tilt}" data-case-design="{escape(profile.design)}" data-study-metal="{profile.key}">
<summary class="case-lid"><span class="case-heading"><span class="case-provider">{escape(name)}</span>
<span class="course-case-design">{escape(profile.design)}</span></span>
<span class="case-count">{len(slots)} {'badge' if len(slots) == 1 else 'badges'}</span><span class="case-latch" aria-hidden="true">Open / close</span></summary>
<div class="case-interior" id="course-case-{profile.key}"><button type="button" class="course-showroom-link" data-study-showroom hidden>View in 3D <span aria-hidden="true">↑</span></button>
<details class="case-identity-source"><summary>About this case</summary>
<p>{escape(profile.design)}. The provider name identifies the resources, not the maker of these badges.</p>{identity(name, profile)}</details>
<ul class="case-cushion">{''.join(slots)}</ul></div></details>''')
    return collection_page(cases, providers, len(resources), study=True)


def collection_page(cases, providers, count, study=False):
    options = "".join(f'<option value="{escape(n)}">{escape(n)}</option>' for n in providers)
    title = "Course badge cases" if study else "Your badge cases"
    help_copy = ('''<p>These are study badges, not achievements. Pick a provider and select a badge to
inspect its front and reverse. Choose Side to see the pin stand above the metal.
Single view fits all that provider's badges in one tray.
Turn it off for larger, paginated badges. Course links open the catalogue and its provider evidence.</p>
<p>Drag the case to orbit, scroll to zoom, or use Case controls. The cases below work without JavaScript.</p>'''
                 if study else '''
<p class="collection-disclaimer">Self-reported on this browser, not issuer-verified. Pins do not certify exam completion. No accounts, uploads or remote verification services.</p>
<p>A new browser starts with the site owner's self-reported AZ-900 and AI-901 only. Existing records and explicitly cleared collections are preserved. Clear the starting set if it is not your record before recording your own achievements.</p>
<p>Drag the case to orbit freely, including over the top and underneath.
Drag around its edge to roll; Shift-drag or right-drag to pan. Scroll to zoom.
On touchscreens use one finger to orbit and two fingers to pan or pinch.
Case controls provides full-axis sliders and zoom. Reset view restores the
case orientation, position and zoom without changing your collection.
With the view focused, arrow keys orbit, Shift-arrows roll, Alt-arrows pan,
plus/minus zoom and Home resets. Select a badge to lift it into a slowly turning
metal study model. Drag the badge or use Front, Back and Pause turn to inspect
it. Choose Side to see the raised needle and catch. The reverse is an illustrative mounting, not issuer artwork.
Its overview and recommended roadmap remain below the view.
Uncheck “Recorded only” to preview the catalogue without recording achievements.
Single view fits all badges matching that filter into one tray and is on by default for every provider.
Turn it off for larger badges in paginated trays.
Use the static cases below to manage your collection.</p>
<p>Open a provider case, then activate a pin’s code to inspect its full credential name, source and achievement checkbox.
Select “I earned this credential” only when you choose to record that specific achievement; credentials sharing a guide remain separate.
This is your personal checklist, not an issuer record. Real/supplied artwork discloses its source and reuse scope.
Where issuer artwork is unresolved, each pin's inspection details identify the user-requested original study illustration and its source; these are not issuer badges.
Fallback permission does not resolve issuer identity or rights. Shared-guide illustrations may retain an earlier edition's face alias.</p>
<p>The Azure tutorial uses memory only: “Tutorial demo — not earned”. Escape or Exit demo restores your real collection without saving demo pins.</p>''')
    total = (f'<p class="collection-total">{count} study badges · {len(providers)} providers</p>' if study else
             f'<p class="collection-total" data-collection-total>0 / {count} pins recorded</p>')
    recorded_control = ('' if study else '<label class="cabinet-recorded-control"><input type="checkbox" '
                        'data-cabinet-earned checked> Recorded only</label>')
    single_view_help = ("Fit all course badges into one tray." if study else
                        "Fit all badges matching Recorded only into one tray.")
    records_tools = ('' if study else '''
<details class="collection-backup" data-collection-backup><summary>Backup and local data</summary>
<div class="collection-backup-controls"><button type="button" data-collection-action="export">Export JSON</button>
<label class="collection-import">Import JSON <input type="file" accept=".json,application/json" data-collection-import></label>
<button type="button" data-collection-action="clear">Clear local achievements</button></div>
<p>Recording requires browser Web Locks to serialize edits across current-version tabs. Reload older editing tabs after an update.
If protection is unavailable or blocked, mutations remain disabled; valid records can still be read and exported.</p>
<p>Export saves a portable JSON file to your device. Import replaces your collection after confirmation. Stored only in this browser; export before clearing browser data.</p></details>''')
    records_status = ('' if study else '''
<p class="collection-warning" data-collection-warning role="alert" hidden></p>
<p class="collection-demo" data-collection-demo role="status" hidden>Tutorial demo — not earned <button type="button" data-collection-action="exit-demo">Exit demo</button></p>
<p class="collection-readonly" data-collection-lock role="status" hidden>Tutorial is read-only. Your real collection will not be changed by tour controls.</p>''')
    noscript = ("Open any provider case below to browse its study badges." if study else
                "JavaScript is required to record achievements. All cases remain browsable; nothing has been recorded.")
    return f'''<main id="main" class="collection-main{' course-collection' if study else ''}" data-collection-mode="{'study' if study else 'credential'}">
<header class="collection-intro"><h1 class="{'' if study else 'cabinet-sr'}">{title}</h1>
{total}<details class="collection-help" data-collection-help><summary aria-label="Collection help" title="Collection help"><span aria-hidden="true">?</span></summary>
<div class="collection-help-content">{help_copy}</div></details></header>
<nav class="case-mode-nav" aria-label="Badge case collections"><a href="collection.html" {'aria-current="page"' if not study else ''}>Credential cases</a>
<a href="course-cases.html" {'aria-current="page"' if study else ''}>Course cases</a></nav>
<section class="cabinet-showroom cabinet-closed" data-cabinet-showroom aria-label="Interactive three-dimensional badge case" hidden>
<header class="cabinet-toolbar">
<label class="cabinet-provider-label"><span class="cabinet-sr">Provider case</span><select data-cabinet-provider>{options}</select></label>
{recorded_control}
<label class="cabinet-recorded-control cabinet-single-view-control" title="{single_view_help} Turn off for larger paginated badges."><input type="checkbox" data-cabinet-single-view checked> Single view</label>
<button type="button" class="cabinet-lid-control" data-cabinet-lid aria-pressed="true">Open lid</button></header>
<p class="cabinet-preview-note" data-cabinet-preview-note>{'Study badges · not awards.' if study else 'Recorded on this browser · not issuer-verified.'}</p>
<div class="cabinet-stage" data-cabinet-stage tabindex="0" role="group" aria-label="3D case view. Drag to orbit; arrow keys rotate; Home resets.">
<div class="cabinet-spotlight" aria-hidden="true"></div>
<div class="cabinet-orbit" data-cabinet-orbit>
<div class="cabinet-case" data-cabinet-case>
<div class="cabinet-bottom" aria-hidden="true"></div>
<div class="cabinet-wall cabinet-wall-back" aria-hidden="true"></div>
<div class="cabinet-wall cabinet-wall-left" aria-hidden="true"></div>
<div class="cabinet-wall cabinet-wall-right" aria-hidden="true"></div>
<div class="cabinet-wall cabinet-wall-front" aria-hidden="true"><span class="cabinet-engraving" data-cabinet-engraving></span><i class="cabinet-lock"></i></div>
<div class="cabinet-bed"><div class="cabinet-velvet" aria-hidden="true"></div><div class="cabinet-pins" data-cabinet-pins></div></div>
<div class="cabinet-hinge cabinet-hinge-left" aria-hidden="true"></div><div class="cabinet-hinge cabinet-hinge-right" aria-hidden="true"></div>
<div class="cabinet-glass-lid" aria-hidden="true"><div class="cabinet-glass-pane"><span class="cabinet-glass-mark" data-cabinet-glass-mark></span></div><div class="cabinet-glass-rim"></div>
<div class="cabinet-gpu-shroud" data-cabinet-gpu-cover title="Drag the cover left, or use Slide cover left">
<span class="gpu-fan gpu-fan-left"><i>NV</i></span><span class="gpu-fan gpu-fan-right"><i>NV</i></span>
<span class="gpu-wordmark">GEFORCE RTX<strong>4050</strong><small>STUDY CASE</small></span>
<span class="gpu-cover-grip"></span></div></div>
<div class="cabinet-glass-lid cabinet-glass-secondary" aria-hidden="true"><div class="cabinet-glass-pane"></div><div class="cabinet-glass-rim"></div></div>
<div class="cabinet-corner cabinet-corner-left" aria-hidden="true"></div><div class="cabinet-corner cabinet-corner-right" aria-hidden="true"></div>
<div class="cabinet-architecture" aria-hidden="true"><i class="cabinet-spine"></i><i class="cabinet-handle"></i><i class="cabinet-rail cabinet-rail-left"></i><i class="cabinet-rail cabinet-rail-right"></i><i class="cabinet-pedestal"></i><i class="cabinet-tier cabinet-tier-one"></i><i class="cabinet-tier cabinet-tier-two"></i></div>
</div></div>
<section class="badge-inspection" data-cabinet-inspection aria-label="Three-dimensional badge inspection" hidden>
<header class="badge-inspection-header"><span data-cabinet-inspection-name></span><button type="button" data-cabinet-return>Back to case</button></header>
<div class="badge-presentation" data-cabinet-presentation aria-label="Drag horizontally to rotate the badge">
<div class="badge-lift" data-cabinet-lift><div class="badge-hover"><div class="badge-spin" data-cabinet-spin></div></div></div>
<div class="badge-display-shadow" aria-hidden="true"></div></div>
<div class="badge-inspection-controls">
<div class="badge-turn-buttons"><button type="button" data-cabinet-front>Front</button><button type="button" data-cabinet-back>Back</button><button type="button" data-cabinet-side title="See the gap under the pin">Side</button><button type="button" data-cabinet-auto aria-pressed="false">Pause turn</button></div>
<label class="badge-rotation-label"><span class="cabinet-sr">Badge rotation</span><input type="range" min="-180" max="180" value="-18" data-cabinet-rotation aria-label="Badge rotation"></label>
<p>Metal study model · reverse is illustrative.</p></div>
</section></div>
<div class="cabinet-console">
<details class="cabinet-view-controls"><summary>Case controls</summary><fieldset class="cabinet-camera"><legend>View angle</legend><label>Turn <input data-cabinet-turn type="range" min="-180" max="180" value="-12"></label><label>Tilt <input data-cabinet-tilt type="range" min="-180" max="180" value="24"></label><label>Roll <input data-cabinet-roll type="range" min="-180" max="180" value="0"></label><label>Zoom <input data-cabinet-zoom type="range" min="25" max="200" value="100" aria-label="Case zoom percent"></label></fieldset>
<div class="cabinet-material"><span class="cabinet-swatch" data-cabinet-swatch aria-hidden="true"></span><strong data-cabinet-material></strong></div></details>
<button type="button" data-cabinet-reset title="Reset case orientation, position and zoom">Reset view</button>
<div class="cabinet-pages"><button type="button" data-cabinet-previous aria-label="Previous tray">←</button><span data-cabinet-page role="status"></span><button type="button" data-cabinet-next aria-label="Next tray">→</button></div>
</div>
<section class="cabinet-inspector" data-cabinet-inspector aria-label="Selected badge" hidden></section>
</section>
<h2 class="collection-records-heading cabinet-sr">All provider cases</h2>{records_status}
<section class="collection-tools" aria-label="Find your pins"{' hidden' if study else ''}>
<label>Find a pin <input type="search" data-collection-search maxlength="160" placeholder="{'Course or provider' if study else 'Credential or provider'}"></label>
<label>Provider <select data-collection-filter><option value="">All providers</option>{options}</select></label>
{records_tools}</section>
<p class="collection-status" data-collection-status role="status"></p>
<noscript><p class="collection-warning">{noscript}</p></noscript>
<section class="collection-cases" aria-label="Provider enamel-pin cases">{''.join(cases)}</section>
<p class="collection-empty" data-collection-empty hidden>No pins match this search.</p>
</main>'''
