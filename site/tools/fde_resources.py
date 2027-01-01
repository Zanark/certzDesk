"""Validate and render a separate, evidence-dated FDE learning catalogue."""

from datetime import date
from html import escape
import re
from urllib.parse import urlsplit


DATA_PATH = "site/data/fde-resources.json"
CATEGORIES = {
    "foundations": "Programming foundations",
    "full-stack": "Full-stack & API integration",
    "ai": "AI engineering & evaluation",
    "data": "Data engineering & analytics",
    "cloud": "Cloud & infrastructure",
    "delivery": "Delivery & reliability",
    "customer": "Customer discovery & adoption",
    "security": "Security & governance",
}
LEARNING_COSTS = {
    "free": "Free learning",
    "limited-free": "Limited free access",
    "paid": "Paid learning",
    "unknown": "Learning price unverified",
}
CREDENTIAL_COSTS = {
    "free": "Free credential (completion conditions apply)",
    "paid": "Paid certificate / exam",
    "none": "No credential claimed",
    "unknown": "Credential cost unverified",
}
TYPES = {
    "course": "Course",
    "path": "Learning path",
    "platform": "Provider catalogue",
    "book": "Reference / tutorials",
    "certification": "Certification prep / exam",
}
ACCESS = {
    "global-online": "Global online resource",
    "india-online": "India-focused online resource",
    "cohort": "Cohort / enrolment window",
}
LEVELS = {"beginner", "intermediate", "advanced", "mixed"}
TEXT_FIELDS = {
    "id", "title", "provider", "category", "type", "learning_cost",
    "credential_cost", "access", "level", "description", "fde_use",
    "practice", "prerequisites", "source_url", "cost_url", "notes", "verified_date",
}


def public_url(value):
    parsed = urlsplit(value)
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username
            or parsed.password or parsed.port not in (None, 443)
            or "." not in parsed.hostname or any(c.isspace() for c in value)):
        raise ValueError(f"Expected a public HTTPS evidence URL: {value!r}")
    return value


def validate(model):
    if model.get("schema_version") != 1:
        raise ValueError("Unsupported FDE catalogue schema")
    cutoff = date.fromisoformat(model["reviewed_on"])
    if cutoff > date.today():
        raise ValueError("FDE evidence cutoff cannot be in the future")
    if not isinstance(model.get("scope"), str) or not model["scope"].strip():
        raise ValueError("FDE catalogue needs an explicit scope")
    resources = model.get("resources")
    if not isinstance(resources, list) or not resources:
        raise ValueError("FDE catalogue must contain reviewed resources")
    seen, titles = set(), set()
    for item in resources:
        if not isinstance(item, dict) or any(
            not isinstance(item.get(key), str) or not item[key].strip()
            for key in TEXT_FIELDS
        ):
            raise ValueError("Every FDE resource needs complete text and evidence fields")
        identifier = item["id"]
        identity = (item["provider"].casefold(), item["title"].casefold())
        if (not re.fullmatch(r"fde-[a-z0-9]+(?:-[a-z0-9]+)*", identifier)
                or identifier in seen or identity in titles):
            raise ValueError(f"Duplicate or invalid FDE resource: {identifier}")
        seen.add(identifier)
        titles.add(identity)
        for field, choices in (
            ("category", CATEGORIES), ("type", TYPES), ("learning_cost", LEARNING_COSTS),
            ("credential_cost", CREDENTIAL_COSTS), ("access", ACCESS), ("level", LEVELS),
        ):
            if item[field] not in choices:
                raise ValueError(f"Unknown FDE {field}: {item[field]}")
        for field in ("source_url", "cost_url"):
            public_url(item[field])
        if date.fromisoformat(item["verified_date"]) > cutoff:
            raise ValueError(f"Resource evidence exceeds catalogue cutoff: {identifier}")
        if item["type"] == "certification" and item["credential_cost"] == "none":
            raise ValueError(f"Certification needs explicit assessment cost: {identifier}")
    for source in model.get("role_sources", []):
        public_url(source["url"])
        if not source.get("label"):
            raise ValueError("FDE role sources need labels")
    for stage in model.get("route", []):
        if not stage.get("title") or not stage.get("task") or not stage.get("recall"):
            raise ValueError("Each FDE route stage needs practice and revision")
        if stage["category"] not in CATEGORIES:
            raise ValueError("FDE route refers to an unknown category")
        if any(identifier not in seen for identifier in stage.get("resources", [])):
            raise ValueError("FDE route refers to an absent resource")
    return sorted(resources, key=lambda item: (
        list(LEARNING_COSTS).index(item["learning_cost"]),
        list(CATEGORIES).index(item["category"]),
        item["provider"].casefold(), item["title"].casefold(),
    ))


def options(choices, placeholder):
    return '<option value="">' + escape(placeholder) + "</option>" + "".join(
        f'<option value="{escape(key, quote=True)}">{escape(value)}</option>'
        for key, value in choices.items()
    )


def badge_image(art, classes=""):
    return (f'<img class="{escape(classes)}" src="{escape(art.url)}" alt="" width="160" height="160" '
            'loading="lazy" decoding="async">')


def library_card(item, art):
    e = escape
    title = e(item["title"])
    url = f'courses.html#{e(item["id"])}'
    search = " ".join((item["id"], item["title"], item["provider"], item["description"],
                       CATEGORIES[item["category"]], TYPES[item["type"]]))
    return f'''<article class="credential-card course-library-card" data-course-library-card
data-search="{e(search)}" data-provider="{e(item["provider"])}" data-kind="course_resource"
data-cost="course-{e(item["learning_cost"])}" data-title="{title}" data-code="{e(art.label)}"
data-study-metal="{e(art.provider.key)}">
<div class="card-top"><span class="issuer-label">{e(item["provider"])}</span><span class="badge course-chip">{e(LEARNING_COSTS[item["learning_cost"]])}</span></div>
<a class="sticker-stage" href="{url}" aria-label="View course details: {title}">{badge_image(art, "credential-sticker")}</a>
<div class="card-identity"><span class="credential-code">{e(CATEGORIES[item["category"]])}</span>
<h3><a href="{url}">{title}</a></h3><span class="course-card-kind">{e(TYPES[item["type"]])}</span></div>
<p class="fee">Study badge<span>{e(CREDENTIAL_COSTS[item["credential_cost"]])}</span></p>
<div class="card-bottom"><div class="credential-actions"><a class="explore-credential" href="{url}">Course details <span aria-hidden="true">↗</span></a>
<a class="open-route" href="{e(art.case_url)}">Open provider case <span aria-hidden="true">↗</span></a></div></div></article>'''


def card(item, art):
    e = lambda value: escape(str(value), quote=True)
    search = " ".join(item[key] for key in (
        "title", "provider", "description", "fde_use", "prerequisites", "notes",
        "category", "type", "access",
    )) + " " + CATEGORIES[item["category"]]
    attributes = {
        "search": search.casefold(), "category": item["category"],
        "provider": item["provider"], "learning": item["learning_cost"],
        "credential": item["credential_cost"], "type": item["type"],
        "access": item["access"], "level": item["level"],
    }
    attrs = " ".join(f'data-{key}="{e(value)}"' for key, value in attributes.items())
    assessment = "Exam / assessment" if item["type"] == "certification" else "Credential"
    return f"""<article class="fde-card" id="{e(item['id'])}" data-fde-card {attrs}>
<header class="course-card-head">
<a class="course-sticker" href="{e(art.case_url)}" aria-label="Find the {e(item['title'])} study badge in its provider case">{badge_image(art)}</a>
<div><p class="eyebrow">{e(item['provider'])}</p>
<h3><a href="{e(item['source_url'])}" rel="noreferrer">{e(item['title'])}</a></h3>
<p class="fde-meta">{e(TYPES[item['type']])} · {e(item['level'].title())}</p>
<p class="course-study-label">Study badge · not an award</p></div></header>
<div class="fde-costs"><span>{e(LEARNING_COSTS[item['learning_cost']])}</span>
<span>{assessment}: {e(CREDENTIAL_COSTS[item['credential_cost']])}</span></div>
<p>{e(item['description'])}</p>
<details><summary>Practice, prerequisites &amp; cost evidence</summary><dl>
<dt>How you might use it on a customer project</dt><dd>{e(item['fde_use'])}</dd>
<dt>Suggested portfolio exercise (our recommendation)</dt><dd>{e(item['practice'])}</dd>
<dt>Starting knowledge</dt><dd>{e(item['prerequisites'])}</dd>
<dt>Skill area</dt><dd>{e(CATEGORIES[item['category']])}</dd>
<dt>Access</dt><dd>{e(ACCESS[item['access']])}. This labels the resource, not a verified exam appointment or admission.</dd>
<dt>Price and availability caveats</dt><dd>{e(item['notes'])}</dd>
<dt>Evidence checked</dt><dd><time datetime="{e(item['verified_date'])}">{e(item['verified_date'])}</time>.
Recheck the provider before enrolment; this is not a live price feed.</dd></dl>
<a href="{e(item['cost_url'])}" rel="noreferrer">Official cost / access evidence</a></details>
</article>"""


def render(model, resources, art):
    providers = {name: name for name in sorted({r["provider"] for r in resources})}
    free = sum(item["learning_cost"] == "free" for item in resources)
    records = {item["id"]: item for item in resources}
    featured = ("fde-fcc-frontend", "fde-cs50x", "fde-datatalks-data-engineering-zoomcamp")
    featured = [records[key] for key in featured if key in records] or resources[:3]
    display = "".join(
        f'<a href="#{escape(item["id"])}" aria-label="{escape(item["title"])}">'
        f'{badge_image(art[item["id"]])}</a>' for item in featured
    )
    role_sources = " / ".join(
        f'<a href="{escape(source["url"], quote=True)}" rel="noreferrer">'
        f'{escape(source["label"])}</a>' for source in model.get("role_sources", [])
    )
    route = ""
    for index, stage in enumerate(model.get("route", []), 1):
        links = " / ".join(
            f'<a href="#{identifier}">{escape(records[identifier]["title"])}</a>'
            for identifier in stage.get("resources", [])
        )
        route += (
            f'<li><h3>{index}. {escape(stage["title"])}</h3>'
            f'<p>{escape(stage["task"])}</p><p><strong>Recall before moving on:</strong> '
            f'{escape(stage["recall"])}</p><p>{links}</p></li>'
        )
    selectors = "".join(
        f'<label>{label}<select name="{name}">{options(choices, placeholder)}</select></label>'
        for name, label, choices, placeholder in (
            ("category", "Skill area", CATEGORIES, "All skill areas"),
            ("provider", "Provider", providers, "All providers"),
            ("learning", "Learning cost", LEARNING_COSTS, "All costs (free first)"),
            ("credential", "Certificate / exam cost", CREDENTIAL_COSTS, "All credential costs"),
            ("type", "Resource type", TYPES, "All resource types"),
            ("access", "Access", ACCESS, "All access types"),
            ("level", "Level", {key: key.title() for key in sorted(LEVELS)}, "All levels"),
        )
    )
    return f"""<main id="main" class="fde-page studio-main">
<section class="course-hero">
<div class="course-hero-copy"><p class="eyebrow">The study shelf</p><h1>Courses</h1>
<p>Build something useful: learn to code, work with data, ship software and help customers use it.</p>
<div class="course-hero-actions"><a class="button" href="#fde-catalogue">Browse courses</a>
<a href="#fde-route">Follow the learning route</a></div>
<dl class="course-stats"><div><dt>Resources</dt><dd>{len(resources)}</dd></div>
<div><dt>Free to study</dt><dd>{free}</dd></div><div><dt>Provider cases</dt><dd>{len(providers)}</dd></div></dl></div>
<div class="course-display"><div class="course-display-top"><span>THE STUDY SET</span><a href="course-cases.html">Open course cases <span aria-hidden="true">↗</span></a></div>
<div class="course-display-pins">{display}</div><p>Original enamel-style study badges. Not issuer awards.</p></div></section>
<details class="course-scope"><summary>About these courses &amp; what free means</summary>
<div>
<p><strong>A maintained catalogue, not everything on the internet.</strong> {escape(model['scope'])}</p>
<p><strong>Free learning is not a free certification.</strong> A course completion certificate, lab badge,
job simulation, university qualification and proctored certification are different outcomes.
Cloud usage, API tokens, hardware, subscriptions, tax, retakes and prerequisite exams can cost extra.
None of these resources is a universal FDE licence or a hiring guarantee.</p>
<p>India-focused platforms are marked separately. Global online links are intended for India and
international discovery; admission, regional payments, languages, age, identity and exam-delivery rules
must be checked with the provider. Evidence cutoff: <time>{escape(model['reviewed_on'])}</time>.</p>
<p><a href="read/docs/FDE_RESEARCH.html">Read the research, exclusions and maintenance rules</a>.</p></div></details>
<section id="fde-catalogue" class="library"><div class="course-section-head"><div><h2>Browse the catalogue</h2>
<p>Free study first. Where a certificate or exam costs extra, the card says so.</p></div>
<a href="fde-resources.json" download>Download catalogue (JSON)</a></div>
<form class="filters" id="fde-filters" hidden>
<label class="search-label">Search topic, provider or skill<input type="search" name="q"
placeholder="Python, RAG, India, Kubernetes, customer..." autocomplete="off"></label>
{selectors}<button type="reset">Reset filters</button></form>
<p id="fde-results" class="results" role="status" aria-live="polite">{len(resources)} resources, free learning first.</p>
<p id="fde-empty" class="empty" hidden>No resources match. Remove a filter or try another topic.</p>
<div class="fde-grid">{''.join(card(item, art[item["id"]]) for item in resources)}</div>
<noscript><p class="notice">JavaScript is off: every resource, source link and native detail remains available.
Use your browser's Find function to search.</p></noscript></section>
<section id="fde-route" class="fde-route"><p class="eyebrow">Forward deployed engineering</p><h2>One project, eight stages</h2>
<p>Pick one resource at each stage. Carry the same small customer problem forward: find what is wrong, build a fix, ship it and check whether it helps.
When returning after a break, explain the previous stage without notes before adding anything new.</p>
<ol>{route}</ol><p class="notice">After one day, rebuild the last step without notes. After one week, explain its trade-offs.
After one month, repeat it on a different practice problem. If recall fails, revisit that stage.</p>
<p class="evidence">Role evidence: {role_sources}. This is a suggested study route, not an employer-approved syllabus.</p></section></main>"""
