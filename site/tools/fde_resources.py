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
    "certification": "Certification",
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


def card(item):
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
<p class="eyebrow">{e(item['provider'])} / {e(TYPES[item['type']])}</p>
<h3><a href="{e(item['source_url'])}" rel="noreferrer">{e(item['title'])}</a></h3>
<p class="fde-meta">{e(CATEGORIES[item['category']])} / {e(item['level'].title())}</p>
<div class="fde-costs"><span>{e(LEARNING_COSTS[item['learning_cost']])}</span>
<span>{assessment}: {e(CREDENTIAL_COSTS[item['credential_cost']])}</span></div>
<p>{e(item['description'])}</p>
<p><strong>Why an FDE would use this:</strong> {e(item['fde_use'])}</p>
<details><summary>Practice, prerequisites &amp; cost evidence</summary><dl>
<dt>Suggested portfolio exercise (our recommendation)</dt><dd>{e(item['practice'])}</dd>
<dt>Starting knowledge</dt><dd>{e(item['prerequisites'])}</dd>
<dt>Access</dt><dd>{e(ACCESS[item['access']])}. This labels the resource, not a verified exam appointment or admission.</dd>
<dt>Price and availability caveats</dt><dd>{e(item['notes'])}</dd>
<dt>Evidence checked</dt><dd><time datetime="{e(item['verified_date'])}">{e(item['verified_date'])}</time>.
Recheck the provider before enrolment; this is not a live price feed.</dd></dl>
<a href="{e(item['cost_url'])}" rel="noreferrer">Official cost / access evidence</a></details>
</article>"""


def render(model):
    resources = validate(model)
    providers = {name: name for name in sorted({r["provider"] for r in resources})}
    free = sum(item["learning_cost"] == "free" for item in resources)
    role_sources = " / ".join(
        f'<a href="{escape(source["url"], quote=True)}" rel="noreferrer">'
        f'{escape(source["label"])}</a>' for source in model.get("role_sources", [])
    )
    route = ""
    for index, stage in enumerate(model.get("route", []), 1):
        links = " / ".join(
            f'<a href="#{identifier}">{escape(next(r["title"] for r in resources if r["id"] == identifier))}</a>'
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
    return f"""<main id="main" class="fde-page">
<section class="hero"><p class="eyebrow">Forward deployed engineering / free-first learning</p>
<h1>Learn to turn a customer's problem into working software.</h1>
<p class="hero-copy">An FDE works with customers to discover the real problem, connect data and systems,
build a solution, and stay through rollout and measurable adoption. AI is one branch, not the entire job.</p>
<p class="evidence">Role evidence: {role_sources}. This study route is our synthesis, not an employer-approved syllabus.</p>
<div class="hero-actions"><a class="button" href="#fde-catalogue">Explore resources</a>
<a class="text-link" href="#fde-route">Start with the revision route</a>
<a class="text-link" href="fde-resources.json" download>Download source-backed catalogue (JSON)</a></div>
<div class="stats"><div><strong>{len(resources)}</strong><span>reviewed resources</span></div>
<div><strong>{free}</strong><span>free-learning entries, not free exams</span></div>
<div><strong>{len(providers)}</strong><span>providers</span></div></div></section>
<section class="notice" aria-label="Scope and cost boundaries">
<p><strong>A maintained catalogue, not everything on the internet.</strong> {escape(model['scope'])}</p>
<p><strong>Free learning is not a free certification.</strong> A course completion certificate, lab badge,
job simulation, university qualification and proctored certification are different outcomes.
Cloud usage, API tokens, hardware, subscriptions, tax, retakes and prerequisite exams can cost extra.
None of these resources is a universal FDE licence or a hiring guarantee.</p>
<p>India-focused platforms are marked separately. Global online links are intended for India and
international discovery; admission, regional payments, languages, age, identity and exam-delivery rules
must be checked with the provider. Evidence cutoff: <time>{escape(model['reviewed_on'])}</time>.</p>
<p><a href="read/docs/FDE_RESEARCH.html">Read the research, exclusions and maintenance rules</a>.</p></section>
<section id="fde-route" class="fde-route"><h2>A small route you can remember</h2>
<p>Pick one resource at each stage, not every course. Carry the same small customer problem forward.
When returning after a break, explain the previous stage without notes before adding anything new.</p>
<ol>{route}</ol><p class="notice">Suggested revision rhythm, not a proven learning outcome:
after one day, rebuild the last step without notes; after one week, explain its trade-offs;
after one month, repeat it on a different synthetic customer problem. If recall fails, revisit that stage.</p></section>
<section id="fde-catalogue" class="library"><h2>FDE resource catalogue</h2>
<p>All entries start in free-first order. Courses and references do not add awards to your badge cases.</p>
<form class="filters" id="fde-filters" hidden>
<label class="search-label">Search topic, provider or skill<input type="search" name="q"
placeholder="Python, RAG, India, Kubernetes, customer..." autocomplete="off"></label>
{selectors}<button type="reset">Reset filters</button></form>
<p id="fde-results" class="results" role="status" aria-live="polite">{len(resources)} resources, free learning first.</p>
<p id="fde-empty" class="empty" hidden>No resources match. Remove a filter or try another topic.</p>
<div class="fde-grid">{''.join(card(item) for item in resources)}</div>
<noscript><p class="notice">JavaScript is off: every resource, source link and native detail remains available.
Use your browser's Find function to search.</p></noscript></section></main>"""
