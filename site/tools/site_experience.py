"""Quiet, progressively disclosed templates for the certification studio."""

import html
from html.parser import HTMLParser
from itertools import zip_longest
from pathlib import PurePosixPath
import re
import textwrap
from urllib.parse import urlsplit


KIND_LABELS = {
    "professional_certification": "Professional certification",
    "applied_skills": "Applied Skills",
    "digital_badge": "Skill / digital badge",
    "course_certificate": "Course certificate",
    "knowledge_certificate": "Exam-based knowledge certificate",
}


def esc(value):
    return html.escape(str(value), quote=True)


def published_source_path(path):
    """Keep the original public routes independent of the source-tree layout."""
    if path.startswith("certz/"):
        return path.removeprefix("certz/")
    if path.startswith(("site/data/", "site/docs/")):
        return path.removeprefix("site/")
    return path


def reader(path):
    return "read/" + str(PurePosixPath(published_source_path(path)).with_suffix(".html"))


def folder(entry):
    return str(PurePosixPath(entry["roadmap"]).parent)


def badge(entry, artworks, prefix=""):
    record = (artworks or {}).get("badges", {}).get(entry["id"])
    if not record:
        raise ValueError(f"Missing credential artwork record: {entry['id']}")
    fallback = record.get("kind") == "study-fallback"
    if fallback and record.get("status") not in {"unresolved", "no-badge"}:
        raise ValueError("Fallback artwork cannot be verified issuer artwork")
    if record.get("status") != "verified" and not fallback:
        return (f'<span class="credential-art-unavailable" title="{esc(record["label"])}">'
                'Artwork unavailable</span>')
    asset = record["asset"]
    path = PurePosixPath(asset)
    if (not asset.startswith("site/badges/") or str(path) != asset
            or "\\" in asset or any(p.startswith(".") for p in path.parts)):
        raise ValueError(f"Unsafe badge asset: {asset}")
    url = prefix + "assets/badges/" + str(path.relative_to("site/badges"))
    if record.get("asset_revision"):
        url += "?v=" + record["asset_revision"]
    labels = {"issuer-art": "Official issuer artwork", "user-supplied": "User-supplied badge artwork",
              "study-fallback": "User-requested fallback illustration — not issuer artwork"}
    if record["kind"] not in labels:
        raise ValueError("Unsupported verified badge artwork kind")
    label = labels[record["kind"]]
    if record.get("shared_reference"):
        label = "Official Microsoft Learn shared tier reference — not unique credential artwork"
    image = (f'<img class="credential-sticker" src="{esc(url)}" '
            f'alt="{esc(record["label"])}" title="{esc(label)}" '
            'width="144" height="144" loading="lazy" decoding="async">')
    if record.get("shared_reference"):
        return (f'<span class="credential-reference">{image}<span class="artwork-reference-label">'
                f'{esc(record.get("reference_label") or "Shared " + record["reference_tier"] + " tier reference")}</span></span>')
    return (f'<span class="credential-fallback">{image}'
            '<span class="artwork-fallback-label">STUDY fallback · not issuer art</span></span>'
            if fallback else image)


def reader_badges(entries, artworks, prefix, provider_key):
    models = "".join(
        f'<figure class="reader-badge" data-reader-badge data-credential-id="{esc(e["id"])}" '
        f'data-provider="{esc(provider_key(e))}" '
        f'data-badge-code="{esc(e.get("exam") or PurePosixPath(folder(e)).name)}" '
        f'aria-label="Metal study model: {esc(e["name"])}" '
        'title="Display model, not an achievement. Reverse is illustrative, not issuer artwork.">'
        f'<div class="reader-badge-stage">{badge(e, artworks, prefix)}</div>'
        '<figcaption class="reader-badge-caption"><span class="cabinet-sr">'
        'Display model, not an achievement. Reverse is illustrative, not issuer artwork.'
        '</span></figcaption></figure>'
        for e in entries)
    return f'<div class="reader-badges">{models}</div>' if models else ""


def award_control(entry):
    return (f'<label class="collect-check"><input type="checkbox" '
            f'data-award-toggle="{esc(entry["id"])}" '
            f'aria-label="I earned {esc(entry["name"])}" disabled>'
            '<span>Achieved</span></label>')


def card(entry, catalogue, rates, artworks, provider_key, partial=False):
    original, converted = catalogue.fee_cells(entry, rates)
    price = entry.get("price") or {}
    budget = entry.get("budget_estimate")
    category = entry["free_status"]
    status = entry["status"]
    cost_label = ("EXCLUDED RESEARCH" if partial else "FREE" if category == "always_free"
                  else catalogue.GROUPS[category])
    fields = (
        ("Why this route", entry["architect_role"]),
        ("Award type", KIND_LABELS[entry["credential_kind"]]),
        ("Fee basis", budget["basis"] if budget else price.get("basis") or "Not verified / deferred"),
        ("Mandatory extras & runtime", entry["additional_costs"]),
        ("Eligibility, fees & waiver conditions", entry["waiver_summary"]),
        ("Prerequisites", entry["prerequisites_summary"]),
        ("Renewal", entry["renewal_summary"]),
        ("Credential evidence", entry["verified_on"]),
        ("Fee evidence", price.get("verified_on") or "Official checkout fee not verified"),
    )
    details = "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in fields)
    if budget:
        details += (f'<dt>Budget assumptions ({esc(budget["estimated_on"])})</dt>'
                    f'<dd>{esc(budget["rationale"])} Estimates are not official prices.</dd>')
        if budget.get("starting_total"):
            total = catalogue.budget_range(budget, rates, budget["starting_total"])
            details += (f'<dt>Starting without the prerequisite</dt><dd>{esc(total)}. '
                        f'{esc(budget["starting_total"]["basis"])}</dd>')
        details += '<dt>Budget evidence</dt><dd>' + " · ".join(
            f'<a href="{esc(url)}">Source {n + 1} ↗</a>'
            for n, url in enumerate(budget["source_urls"])) + '</dd>'
    record = artworks["badges"][entry["id"]]
    art_label = ("Issuer artwork" if record["kind"] == "issuer-art" else
                 "User-supplied artwork" if record["kind"] == "user-supplied" else
                 "User-requested study fallback illustration" if record["kind"] == "study-fallback" else
                 "No displayable credential artwork")
    art_source = record.get("source_url")
    source_label = ("Illustration source" if record["kind"] == "study-fallback" else
                    "Artwork source" if record["kind"] == "issuer-art" else "Credential information")
    art_link = (f' · <a href="{esc(art_source)}">{source_label} ↗</a>'
                if art_source and urlsplit(art_source).scheme == "https" else "")
    details += f"<dt>Badge artwork</dt><dd>{esc(art_label)}. {esc(record['label'])}{art_link}</dd>"
    if record.get("shared_reference"):
        details += (f'<dt>Official reference binding</dt><dd><a href="{esc(record["credential_source_url"])}">'
                    'Exact named Microsoft Learn credential page ↗</a>. Shared tier artwork, not a unique named badge.</dd>')
    if record["kind"] == "study-fallback":
        details += (f"<dt>Issuer artwork unresolved</dt><dd>{esc(record['issuer_artwork_label'])}. "
                    "Fallback reuse does not resolve issuer identity or permission.</dd>")
    source = price.get("source_url")
    fee_source = (f' · <a href="{esc(source)}">Fee source</a>'
                  if source and urlsplit(source).scheme == "https" else "")
    reason = f'<p class="notice">{esc(entry["deferral_reason"])}</p>' if partial else ""
    search = " ".join(str(entry.get(k, "")) for k in (
        "name", "provider", "architect_role", "credential_kind", "status", "id", "exam"))
    search += " " + folder(entry) + " " + provider_key(entry)
    search += " " + KIND_LABELS[entry["credential_kind"]]
    code = ("Applied Skills" if entry.get("credential_kind") == "applied_skills"
            else entry.get("exam") or PurePosixPath(folder(entry)).name)
    fee_basis = price.get("basis") or "Fee basis not verified / deferred"
    if category == "always_free":
        fee_basis = "Assessment + issued award. Optional product/runtime costs are separate."
    elif budget:
        fee_basis = budget["basis"] + " Not an official price."
        if budget.get("starting_total"):
            fee_basis += (" From scratch incl. one prerequisite: "
                          + catalogue.budget_range(budget, rates, budget["starting_total"]) + ".")
        if status == "retired":
            fee_basis = "Historical comparison only - not bookable. " + fee_basis
    elif category == "azure_deferred":
        original, converted = "Deferred pricing", "INR not estimated"
        fee_basis = "Price not provided here; check the issuer. Not assumed free."
    attribute = "data-partial" if partial else "data-card"
    return f"""<article class="credential-card {esc(category)}" {attribute}
data-search="{esc(search.lower())}" data-provider="{esc(provider_key(entry))}"
data-kind="{esc(entry['credential_kind'])}" data-cost="{esc(category)}" data-status="{esc(status)}"
data-title="{esc(entry['name'])}" data-code="{esc(code)}" data-exam="{esc(entry.get('exam') or '')}">
<div class="card-top"><span class="issuer-label">{esc(provider_key(entry))}</span><span class="badge">{esc(cost_label)}</span></div>
<a class="sticker-stage" href="{esc(reader(entry['roadmap']))}"
aria-label="Explore credential: {esc(entry['name'])}">{badge(entry, artworks)}</a>
<div class="card-identity"><span class="credential-code">{esc(code)}</span>
<h3><a href="{esc(reader(entry['roadmap']))}">{esc(entry['name'])}</a></h3>
<span class="credential-kind">{esc(KIND_LABELS[entry['credential_kind']])}</span>
<span class="credential-status status-{esc(status)}">{esc(status)}</span></div>
{reason}<p class="fee">{esc(original)}<span>{esc(converted)}</span><span class="fee-basis">{esc(fee_basis)}</span></p>
<details class="card-more"><summary>Costs, conditions & prerequisites <span aria-hidden="true">+</span></summary>
<dl>{details}</dl><p><a href="{esc(entry['official_url'])}">Official issuer page ↗</a>{fee_source}</p></details>
<div class="card-bottom"><div class="credential-actions">
<a class="explore-credential" href="{esc(reader(entry['roadmap']))}">Explore credential <span aria-hidden="true">↗</span></a>
<a class="open-route" href="{esc(reader(folder(entry) + '/ROADMAP.md'))}#visual-roadmap">View recommended roadmap <span aria-hidden="true">↗</span></a></div>
{'' if partial else award_control(entry)}</div></article>"""


def certification_shelves(entries):
    professional = [entry for entry in entries if entry["credential_kind"] == "professional_certification"]
    free = [entry for entry in professional if entry["free_status"] == "always_free"
            and entry["status"] in {"active", "retiring"}]
    return professional, free


def library(entries, partial, catalogue, fx, artworks, provider_key, shelf, course_cards=()):
    professional, free = certification_shelves(entries)
    home = shelf == "home"
    selected = {"home": entries, "certifications": professional, "free": free}[shelf]
    providers = sorted({provider_key(e) for e in selected} | {item["provider"] for item, _ in course_cards})

    def options(values):
        return "".join(f'<option value="{esc(k)}">{esc(v)}</option>' for k, v in values)

    provider_options = options((p, p) for p in providers)
    kind_options = options((k, v) for k, v in KIND_LABELS.items()
                           if any(e["credential_kind"] == k for e in selected))
    if course_cards:
        kind_options += options((("course_resource", "Courses & study resources"),))
    professional_count = sum(e["credential_kind"] == "professional_certification" for e in selected)
    cost_options = options((k, "No credential fee" if k == "always_free" else v) for k, v in catalogue.GROUPS.items()
                           if any(e["free_status"] == k for e in selected))
    if course_cards:
        cost_options += options(("course-" + k, v) for k, v in (
            ("free", "Free course learning"), ("limited-free", "Limited free course access"),
            ("paid", "Paid course learning"), ("unknown", "Course learning price unverified"))
            if any(item["learning_cost"] == k for item, _ in course_cards))
    states = sorted({e["status"] for e in selected})
    status_options = options((s, s.replace("_", " ").title()) for s in states)
    selected = sorted(selected, key=lambda e: (
        list(catalogue.GROUPS).index(e["free_status"]), provider_key(e), e["name"]))
    cards = []
    for is_free in (True, False):
        credential_html = (card(e, catalogue, fx["units_per_eur"], artworks, provider_key)
                           for e in selected if (e["free_status"] == "always_free") == is_free)
        course_html = (rendered for item, rendered in course_cards if (item["learning_cost"] == "free") == is_free)
        for credential, course in zip_longest(credential_html, course_html, fillvalue=""):
            cards.extend((credential, course))
    chips = "".join(f'<button type="button" data-provider-shortcut="{esc(p)}">{esc(p)}</button>'
                    for p in ("Azure", "AWS", "Google", "Oracle", "freeCodeCamp", "Harvard University")
                    if p in providers)
    excluded = ""
    if partial and home:
        excluded = (
            '<details class="partial-section"><summary><span>Research shelf</span>'
            f'<span>{len(partial)} excluded guides · not reviewed awards +</span></summary>'
            f'<h2 id="partial-title">Excluded research · outside reviewed catalogue ({len(partial)})</h2>'
            '<p>Excluded from every reviewed and FREE count and from the filters above. '
            'These partial maps and unverified award candidates are not cleared credential routes.</p>'
            '<div class="card-grid">' + "".join(
                card(e, catalogue, fx["units_per_eur"], artworks, provider_key, True)
                for e in partial) + '</div></details>')
    hero_title, hero_copy = {
        "home": ("Your learning desk.", "Browse every credential and course badge. Pick a skill, then find a way to practise it."),
        "certifications": ("Certifications", "Professional certifications only. Compare the assessment, check the fee and find a roadmap."),
        "free": ("Free Certifications", "Professional certifications with no mandatory assessment or issuance fee. Free training for a paid exam is not included."),
    }[shelf]
    total = len(selected) + len(course_cards)
    noun = "badges" if home else "certifications"
    counts = (f'<span><strong>{total}</strong> badges</span>'
              f'<a href="courses.html"><strong>{len(course_cards)}</strong> courses</a>' if home else
              f'<span><strong>{len(professional)}</strong> certifications</span>' if shelf == "certifications" else "")
    counts += f'<a href="free.html"><strong>{len(free)}</strong> free certifications</a>'
    other_free = ('<p class="shelf-links"><a href="index.html?cost=always_free#badge-library">Other zero-fee credentials</a>'
                  '<a href="courses.html">Find free-to-study courses</a></p>' if shelf == "free" else "")
    empty = ("No standing-free professional certifications are listed." if not total else
             "No matches. Try an exam code, a course topic, or reset the filters.")
    return f"""<main id="main" class="studio-main">
<section class="hero studio-hero" data-tour="welcome"><div><span class="eyebrow">CERTZDESK / LIBRARY</span>
<h1>{hero_title}</h1><p class="hero-copy">{hero_copy}</p>
<a class="start-route" href="{reader('certz/ARCHITECT_PATH.md')}#the-route-in-one-picture">New here? Start from zero <span aria-hidden="true">↗</span></a>
</div><div class="studio-stats">{counts}</div></section>
<section id="badge-library" class="library" aria-label="{esc(hero_title)} badge library"><div class="section-heading">
{other_free}
<details class="context-help library-help"><summary aria-label="About this credential library" title="Library help">i</summary><div class="help-panel">
<p class="free-definition"><strong>What FREE includes.</strong> FREE means no mandatory assessment or issuance fee under the dated standing programme. Runtime, optional subscriptions and future prices are separate. A collection tick is self-reported, not issuer verification.</p>
<div class="credential-guide" id="credential-types"><p><strong>Not every credential is a professional certification.</strong>
Professional certifications: {professional_count}. Other credential types: {len(selected) - professional_count}.
Applied Skills assess a focused practical task; skill / digital badges, course certificates and exam-based knowledge certificates are separate award types, not equivalent professional certifications. Check each issuer's requirements.</p>
<p>Course study badges identify resources. They do not appear in your earned records.</p>
<p><strong>Explore credential</strong> opens its overview. <strong>View recommended roadmap</strong> opens this site's suggested learning order, not an issuer requirement or guarantee of readiness.</p></div>
<button class="quiet-button" type="button" data-tour-open hidden>Show me around ↗</button></div></details></div>
<form class="filters" hidden data-library-filters role="search" aria-label="Filter {noun}"><label class="search-label"><span>Search {noun}</span><input type="search" name="q" placeholder="AZ-900, cloud architect, AI…" autocomplete="off"><kbd aria-hidden="true">Ctrl K</kbd></label>
<label class="credential-type-filter">Badge type<select name="kind" aria-describedby="credential-types"><option value="">All badge types</option>{kind_options}</select></label>
<details class="filter-disclosure"><summary>Filters <span aria-hidden="true">⌄</span></summary><div class="filter-fields">
<label>Provider<select name="provider"><option value="">All providers</option>{provider_options}</select></label>
<label>Cost<select name="cost"><option value="">All listed costs</option>{cost_options}</select></label>
<label>Status<select name="status"><option value="">All statuses</option>{status_options}</select></label>
<label>Order<select name="sort"><option value="">Free first</option><option value="name">Name A–Z</option><option value="provider">Provider</option></select></label></div></details><button type="reset">Reset</button>
<div class="provider-shortcuts" aria-label="Quick provider filters"><button type="button" data-provider-shortcut="">All</button>{chips}</div></form>
<div class="library-meta"><p class="results" data-result-noun="{noun}" role="status" aria-live="polite" aria-atomic="true">{total} {noun} shown</p>
<details class="context-help"><summary>Price & evidence notes</summary><div class="help-panel"><p>INR estimates reuse the catalogue's Decimal rules and <a href="{esc(fx['source_url'])}">{esc(fx['observed_on'])} ECB snapshot</a>. A subscription amount is not a programme total. Retired, beta and unverified labels are not booking advice.</p><a href="{reader('site/docs/PRICING.md')}">Full pricing method ↗</a></div></details></div>
<noscript><p class="notice">All entries below are readable without JavaScript. Browser Find searches this page; the FREE link opens its dedicated shelf. Collection recording and the guided tour need JavaScript.</p></noscript>
<p class="empty"{' hidden' if total else ''}>{empty}</p>
<div class="card-grid">{''.join(cards)}</div></section>{excluded}</main>"""


def concept_diagrams(content, native_overview=False):
    """Render the published small TD teaching graphs without a Mermaid runtime."""
    number = 0
    token = re.compile(r'([A-Za-z][A-Za-z0-9_]*)(?:\[("[^"]*"|[^\]\n]+)\])?')

    def replace(match):
        nonlocal number
        number += 1
        source = html.unescape(match[1]).strip()
        editable = ('<details class="diagram-source"><summary>Editable diagram source (Mermaid)</summary>'
                    + match[0] + '</details>')
        if native_overview and number == 1:
            return editable
        lines = [line.strip() for line in source.splitlines() if line.strip()]
        if not lines or lines[0] != "flowchart TD":
            raise ValueError("Teaching diagrams support flowchart TD only")
        nodes, edges = {}, []

        def node(value):
            found = token.fullmatch(value.strip())
            if not found:
                raise ValueError(f"Unsupported teaching diagram node: {value}")
            identifier, label = found.groups()
            if label is not None:
                label = label.strip('"').replace("<br/>", " ").replace("<br>", " ")
                if not label.strip():
                    raise ValueError(f"Empty teaching diagram node: {identifier}")
                if identifier in nodes and nodes[identifier] != label:
                    raise ValueError(f"Conflicting teaching diagram node: {identifier}")
                nodes[identifier] = label
            return identifier

        for line in lines[1:]:
            if line.startswith(("%%", "accTitle:", "accDescr:")):
                continue
            if "-->" not in line:
                node(line)
                continue
            start, end = line.split("-->", 1)
            label = ""
            if end.startswith("|"):
                found = re.match(r'\|("[^"]*"|[^|]+)\|\s*(.+)', end)
                if not found:
                    raise ValueError(f"Unsupported teaching diagram edge: {line}")
                label, end = found.groups()
                label = label.strip('"')
            edges.append((node(start), node(end), label))
        if not nodes or not edges or any(a not in nodes or b not in nodes for a, b, _ in edges):
            raise ValueError("Teaching diagram has missing nodes or relationships")
        prefix = f"certz-concept-{number}"
        positions, y = {}, 24
        for identifier, label in nodes.items():
            wrapped = textwrap.wrap(label, 25, break_long_words=False, break_on_hyphens=False)
            height = 28 + 24 * len(wrapped)
            positions[identifier] = (y, height, wrapped)
            y += height + 86
        height = y - 62
        paths, captions = [], []
        order = list(nodes)
        side_edges = 0
        for start, end, label in edges:
            sy, sh, _ = positions[start]
            ty, th, _ = positions[end]
            adjacent = order.index(end) == order.index(start) + 1
            if adjacent:
                path = f"M200 {sy + sh} V{ty - 5}"
                tx, text_y, rotate = 200, (sy + sh + ty) / 2, ""
            else:
                side_edges += 1
                right = order.index(end) <= order.index(start)
                x = 330 if right else 70
                lane = (348 + 13 * (side_edges % 3)) if right else (52 - 13 * (side_edges % 3))
                sy, ty = sy + sh / 2, ty + th / 2
                path = f"M{x} {sy} C{lane} {sy} {lane} {ty} {x} {ty}"
                tx, text_y = lane, (sy + ty) / 2
                rotate = f' transform="rotate(-90 {tx} {text_y})"'
            paths.append(f'<path class="concept-edge" d="{path}" marker-end="url(#{prefix}-arrow)"/>')
            if label:
                captions.append(f'<text class="concept-edge-label" x="{tx}" y="{text_y}" '
                                f'text-anchor="middle"{rotate}>{esc(label)}</text>')
        boxes = []
        for identifier, (top, box_height, wrapped) in positions.items():
            text = "".join(f'<tspan x="200" y="{top + 28 + index * 24}">{esc(line)}</tspan>'
                           for index, line in enumerate(wrapped))
            boxes.append(f'<rect class="concept-box" x="70" y="{top}" width="260" '
                         f'height="{box_height}" rx="10"/><text class="concept-node-label" '
                         f'text-anchor="middle">{text}</text>')
        relationships = [f'{nodes[a]} to {nodes[b]}' + (f": {label}" if label else "")
                         for a, b, label in edges]
        text = "".join(f"<li>{esc(relationship)}</li>" for relationship in relationships)
        return (f'<figure class="concept-flow"><svg class="concept-map" viewBox="0 0 400 {height}" '
                f'role="img" aria-labelledby="{prefix}-title {prefix}-description">'
                f'<title id="{prefix}-title">Concept map</title>'
                f'<desc id="{prefix}-description">{esc(". ".join(relationships))}.</desc>'
                f'<defs><marker id="{prefix}-arrow" viewBox="0 0 10 10" refX="8" refY="5" '
                'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
                '<path class="concept-arrow" d="M0 0 L10 5 L0 10 Z"/></marker></defs>'
                + "".join(paths + boxes + captions) + '</svg>'
                '<figcaption>Follow the labelled arrows; a return arrow points to an earlier box.</figcaption>'
                '<details><summary>Text relationships &amp; diagram source</summary><ul>'
                + text + '</ul>' + editable + '</details></figure>')

    return re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>',
                  replace, content, flags=re.DOTALL)


class LessonBoundaries(HTMLParser):
    """Split only top-level H2s, never headings nested in existing disclosures."""

    VOID = {"br", "hr", "input", "img"}

    def __init__(self, source):
        super().__init__()
        self.depth = 0
        self.offsets = [0]
        for line in source.splitlines(keepends=True):
            self.offsets.append(self.offsets[-1] + len(line))
        self.boundaries = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        if tag == "h2" and self.depth == 0:
            line, column = self.getpos()
            self.boundaries.append(self.offsets[line - 1] + column)
        if tag not in self.VOID:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag not in self.VOID:
            self.depth = max(0, self.depth - 1)


def lessons(content, headings, always_visible=(), final_target="flow-recall",
            final_label="Back to the recall checkpoint"):
    boundaries = LessonBoundaries(content).boundaries
    if not boundaries:
        return content
    intro = content[:boundaries[0]]
    parts = []
    labels = {identifier: title for tag, identifier, title in headings if tag == "h2"}
    for number, (start, end) in enumerate(zip(
            boundaries, boundaries[1:] + [len(content)]), 1):
        part = content[start:end]
        match = re.match(r'<h2 id="([^"]+)">', part)
        if not match or match[1] not in labels:
            raise ValueError("A disclosed lesson must retain its indexed heading")
        identifier = match[1]
        if identifier in always_visible:
            parts.append(part)
            continue
        next_start = end if end < len(content) else None
        following = (re.match(r'<h2 id="([^"]+)">', content[next_start:])[1]
                     if next_start is not None else final_target)
        target = "#" + following
        next_label = "Next step" if next_start is not None else final_label
        parts.append(
            f'<details class="lesson" data-lesson="{esc(identifier)}">'
            f'<summary><span class="lesson-number">{number:02d}</span>'
            f'<strong>{esc(labels[identifier])}</strong><span class="lesson-open" aria-hidden="true">+</span></summary>'
            f'<div class="lesson-body">{part}<a class="lesson-next" href="{esc(target)}">'
            f'{next_label} <span aria-hidden="true">↓</span></a></div></details>')
    return intro + '<div class="lesson-controls"><button type="button" data-expand-lessons hidden>Expand all notes</button><span>Open only what you need.</span></div><div class="lesson-shelf">' + "".join(parts) + "</div>"
