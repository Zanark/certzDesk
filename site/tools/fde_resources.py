"""Validate and render the evidence-dated study catalogues."""

from datetime import date
from html import escape
import re
from urllib.parse import urlsplit


DATA_PATH = "site/data/fde-resources.json"
MBA_PATH = "site/data/mba-resources.json"
AI_PATH = "site/data/ai-development-resources.json"
CATALOGUES = {"fde": DATA_PATH, "mba": MBA_PATH, "ai": AI_PATH}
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
MBA_CATEGORIES = {
    "strategy": "Strategy & economics", "finance": "Finance & accounting",
    "people": "Leadership & change", "go-to-market": "Marketing & revenue",
    "product": "Product & innovation", "operations": "Operations & programme delivery",
    "decisions": "Analytics & decision-making", "governance": "Ethics & governance",
}
AI_CATEGORIES = {
    "coding-tools": "AI-assisted coding",
    "review-testing": "Code review & testing",
    "retrieval": "Search & retrieval",
    "agent-flows": "Agents & workflow automation",
    "model-runtime": "Local models, audio & vision",
    "ai-delivery": "AI evaluation, operations & adoption",
}
TRACK_CATEGORIES = {"fde": CATEGORIES, "mba": MBA_CATEGORIES, "ai": AI_CATEGORIES}
ALL_CATEGORIES = CATEGORIES | MBA_CATEGORIES | AI_CATEGORIES
TRACKS = {"fde": "Forward deployed engineering", "mba": "Executive MBA-style", "ai": "AI development"}
AWARDS = {
    "completion-certificate": "Course completion certificate",
    "digital-badge": "Provider digital badge",
    "vendor-certificate": "Provider certification",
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
LEVELS = ("beginner", "intermediate", "advanced", "mixed")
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


def validate(model, track="fde"):
    if track not in TRACK_CATEGORIES:
        raise ValueError(f"Unknown course track: {track}")
    categories = TRACK_CATEGORIES[track]
    fields = TEXT_FIELDS
    if track != "fde":
        fields = (fields - {"fde_use"}) | {"tech_use", "study_time"}
        fields |= {"award", "requirements"} if track == "mba" else {"tools"}
    if model.get("schema_version") != 1:
        raise ValueError("Unsupported study catalogue schema")
    cutoff = date.fromisoformat(model["reviewed_on"])
    if cutoff > date.today():
        raise ValueError("Course evidence cutoff cannot be in the future")
    if not isinstance(model.get("scope"), str) or not model["scope"].strip():
        raise ValueError("Course catalogue needs an explicit scope")
    resources = model.get("resources")
    if not isinstance(resources, list) or not resources:
        raise ValueError("Course catalogue must contain reviewed resources")
    seen, titles = set(), set()
    for item in resources:
        if not isinstance(item, dict) or any(
            not isinstance(item.get(key), str) or not item[key].strip()
            for key in fields
        ):
            raise ValueError("Every course needs complete text and evidence fields")
        identifier = item["id"]
        identity = (item["provider"].casefold(), item["title"].casefold())
        if (not re.fullmatch(track + r"-[a-z0-9]+(?:-[a-z0-9]+)*", identifier)
                or identifier in seen or identity in titles):
            raise ValueError(f"Duplicate or invalid course: {identifier}")
        seen.add(identifier)
        titles.add(identity)
        for field, choices in (
            ("category", categories), ("type", TYPES), ("learning_cost", LEARNING_COSTS),
            ("credential_cost", CREDENTIAL_COSTS), ("access", ACCESS), ("level", LEVELS),
        ):
            if item[field] not in choices:
                raise ValueError(f"Unknown course {field}: {item[field]}")
        for field in ("source_url", "cost_url"):
            public_url(item[field])
        if date.fromisoformat(item["verified_date"]) > cutoff:
            raise ValueError(f"Resource evidence exceeds catalogue cutoff: {identifier}")
        if item["type"] == "certification" and item["credential_cost"] == "none":
            raise ValueError(f"Certification needs explicit assessment cost: {identifier}")
        if track == "mba" and (item["learning_cost"] != "free" or item["credential_cost"] != "free"
                               or item["award"] not in AWARDS or item["type"] != "course"):
            raise ValueError(f"MBA courses need free study and a verified free award: {identifier}")
        if track == "ai":
            if (item["type"] not in {"course", "path"} or item["learning_cost"] != "free"
                    or "price_label" in item):
                raise ValueError(f"AI development needs a free course or learning path: {identifier}")
            if item["credential_cost"] == "free":
                if (item.get("award") not in {"completion-certificate", "digital-badge"}
                        or not isinstance(item.get("requirements"), str) or not item["requirements"].strip()):
                    raise ValueError(f"Free AI course award needs a type and requirements: {identifier}")
            elif "award" in item or "requirements" in item:
                raise ValueError(f"Cannot advertise a free AI course award: {identifier}")
        aliases = item.get("aliases", [])
        if not isinstance(aliases, list) or any(not isinstance(alias, str) or not alias.strip() for alias in aliases):
            raise ValueError(f"Invalid course aliases: {identifier}")
        if "price_label" in item and (not isinstance(item["price_label"], str) or not item["price_label"].strip()):
            raise ValueError(f"Invalid published course price: {identifier}")
    for source in model.get("role_sources", []):
        public_url(source["url"])
        if not source.get("label"):
            raise ValueError("Course references need labels")
    if track == "ai" and not model.get("route"):
        raise ValueError("AI development needs a project route")
    for stage in model.get("route", []):
        if not stage.get("title") or not stage.get("task") or not stage.get("recall"):
            raise ValueError("Each course route stage needs practice and revision")
        if track == "ai" and not stage.get("resources"):
            raise ValueError("Each AI project stage needs a course")
        if stage["category"] not in categories:
            raise ValueError("Course route refers to an unknown category")
        if any(identifier not in seen for identifier in stage.get("resources", [])):
            raise ValueError("Course route refers to an absent resource")
    return sorted(resources, key=lambda item: (
        list(LEARNING_COSTS).index(item["learning_cost"]),
        list(categories).index(item["category"]),
        LEVELS.index(item["level"]) if track == "ai" else 0,
        item["provider"].casefold(), item["title"].casefold(),
    ))


def prepare_catalogues(models):
    """Keep shared providers, but reject a second card for the same course."""
    tracks = {}
    titles, sources = set(), set()
    for track, model in models.items():
        rows = validate(model, track)
        for item in rows:
            title = (item["provider"].casefold(), " ".join(item["title"].casefold().split()))
            source = item["source_url"].partition("#")[0].rstrip("/")
            if title in titles or source in sources:
                raise ValueError(f"Duplicate study resource: {item['id']}")
            titles.add(title)
            sources.add(source)
        tracks[track] = model, rows
    return tracks


def options(choices, placeholder):
    return '<option value="">' + escape(placeholder) + "</option>" + "".join(
        f'<option value="{escape(key, quote=True)}">{escape(value)}</option>'
        for key, value in choices.items()
    )


def badge_image(art, classes=""):
    return (f'<img class="{escape(classes)}" src="{escape(art.url)}" alt="" width="160" height="160" '
            'loading="lazy" decoding="async">')


def cost_label(item):
    if item.get("award") in AWARDS:
        window = " (live cohort only)" if item["access"] == "cohort" else ""
        return "Free " + AWARDS[item["award"]].lower() + window
    return item.get("price_label") or CREDENTIAL_COSTS[item["credential_cost"]]


def library_card(item, art):
    e = escape
    title = e(item["title"])
    url = f'courses.html#{e(item["id"])}'
    track = item["id"].partition("-")[0]
    search = " ".join((item["id"], TRACKS[track], item["title"], item["provider"], item["description"],
                       ALL_CATEGORIES[item["category"]], TYPES[item["type"]], *item.get("aliases", [])))
    return f'''<article class="credential-card course-library-card" data-course-library-card
data-search="{e(search)}" data-provider="{e(item["provider"])}" data-kind="course_resource"
data-cost="course-{e(item["learning_cost"])}" data-title="{title}" data-code="{e(art.label)}"
data-study-metal="{e(art.provider.key)}">
<div class="card-top"><span class="issuer-label">{e(item["provider"])}</span><span class="badge course-chip">{e(LEARNING_COSTS[item["learning_cost"]])}</span></div>
<a class="sticker-stage" href="{url}" aria-label="View course details: {title}">{badge_image(art, "credential-sticker")}</a>
<div class="card-identity"><span class="credential-code">{e(ALL_CATEGORIES[item["category"]])}</span>
<h3><a href="{url}">{title}</a></h3><span class="course-card-kind">{e(TYPES[item["type"]])}</span></div>
<p class="fee">Study badge<span>{e(cost_label(item))}</span></p>
<div class="card-bottom"><div class="credential-actions"><a class="explore-credential" href="{url}">Course details <span aria-hidden="true">↗</span></a>
<a class="open-route" href="{e(art.case_url)}">Open provider case <span aria-hidden="true">↗</span></a></div></div></article>'''


def card(item, art):
    e = lambda value: escape(str(value), quote=True)
    track = item["id"].partition("-")[0]
    application = item.get("tech_use", item.get("fde_use", ""))
    search = " ".join(item[key] for key in (
        "id", "title", "provider", "description", "prerequisites", "notes",
        "category", "type", "access",
    )) + " " + " ".join((application, ALL_CATEGORIES[item["category"]], TRACKS[track],
                         item.get("tools", ""), *item.get("aliases", [])))
    attributes = {
        "search": search.casefold(), "category": item["category"],
        "provider": item["provider"], "learning": item["learning_cost"],
        "credential": item["credential_cost"], "type": item["type"],
        "access": item["access"], "level": item["level"], "track": track,
    }
    attrs = " ".join(f'data-{key}="{e(value)}"' for key, value in attributes.items())
    price = cost_label(item)
    if item.get("price_label"):
        price = "Programme fee: " + price
    award = (f"<dt>How to earn it</dt><dd>{e(item['requirements'])}</dd>"
             if "requirements" in item else "")
    time = f" · {e(item['study_time'])}" if item.get("study_time") else ""
    application_label = ("How you might use it on a customer project" if track == "fde" else
                         "Where this helps in a tech role")
    tools = f'<small>{e(item["tools"])}</small>' if item.get("tools") else ""
    return f"""<article class="fde-card" id="{e(item['id'])}" data-fde-card {attrs}
data-title="{e(item['title'])}" data-code="{e(art.label)}" data-study-metal="{e(art.provider.key)}">
<header class="course-card-head">
<a class="course-sticker" href="{e(art.case_url)}" aria-label="Find the {e(item['title'])} study badge in its provider case">{badge_image(art)}</a>
<div><p class="eyebrow">{e(item['provider'])}</p>
<h3><a href="{e(item['source_url'])}" rel="noreferrer">{e(item['title'])}</a></h3>
<p class="fde-meta">{e(TYPES[item['type']])} · {e(item['level'].title())}{time}</p>
<p class="course-study-label">Study badge · not an award</p></div></header>
<div class="fde-costs"><span>{e(LEARNING_COSTS[item['learning_cost']])}{tools}</span>
<span>{e(price)}</span></div>
<p>{e(item['description'])}</p>
<details><summary>Practice, prerequisites &amp; cost evidence</summary><dl>
<dt>{application_label}</dt><dd>{e(application)}</dd>{award}
<dt>Suggested portfolio exercise (our recommendation)</dt><dd>{e(item['practice'])}</dd>
<dt>Starting knowledge</dt><dd>{e(item['prerequisites'])}</dd>
<dt>Skill area</dt><dd>{e(ALL_CATEGORIES[item['category']])}</dd>
<dt>Access</dt><dd>{e(ACCESS[item['access']])}. This labels the resource, not a verified exam appointment or admission.</dd>
<dt>Price and availability caveats</dt><dd>{e(item['notes'])}</dd>
<dt>Evidence checked</dt><dd><time datetime="{e(item['verified_date'])}">{e(item['verified_date'])}</time>.
Recheck the provider before enrolment; this is not a live price feed.</dd></dl>
<a href="{e(item['cost_url'])}" rel="noreferrer">Official cost / access evidence</a></details>
</article>"""


def learning_route(model, resources):
    records = {item["id"]: item for item in resources}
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
    return route, role_sources


def render(tracks, art):
    model, resources = tracks["fde"]
    all_resources = sorted((item for _, rows in tracks.values() for item in rows),
                           key=lambda item: list(LEARNING_COSTS).index(item["learning_cost"]))
    providers = {name: name for name in sorted({r["provider"] for r in all_resources})}
    free = sum(item["learning_cost"] == "free" for item in all_resources)
    route, role_sources = learning_route(model, resources)
    scope = "".join(f'<p>{escape(data["scope"])} Evidence cutoff: <time>{escape(data["reviewed_on"])}</time>.</p>'
                    for data, _ in tracks.values())
    category_choices = {key: label for track in tracks for key, label in TRACK_CATEGORIES[track].items()}
    track_filter = (("track", "Study track", {k: TRACKS[k] for k in tracks}, "All tracks"),) if len(tracks) > 1 else ()
    route_links = '<a class="start-route" href="#fde-route">Forward deployed engineering route <span aria-hidden="true">↗</span></a>'
    downloads = '<a href="fde-resources.json" download>FDE resources (JSON)</a>'
    mba_intro = mba_route = ai_route = ""
    if "mba" in tracks:
        mba_model, mba_resources = tracks["mba"]
        mba_intro = f'''<section class="course-track" aria-labelledby="mba-track-heading">
<div><p class="eyebrow">For experienced tech professionals</p>
<h2 id="mba-track-heading">Executive MBA-style learning</h2>
<p>{len(mba_resources)} free courses with a no-fee provider certificate or badge. Build skills in strategy, finance,
product, leadership and operations. This is not an MBA degree or programme credit.</p></div>
<div class="course-track-links"><a href="?track=mba#fde-catalogue">Browse business courses</a>
<a href="#mba-route">See the learning route</a></div></section>'''
        business, sources = learning_route(mba_model, mba_resources)
        mba_route = f'''<section id="mba-route" class="fde-route">
<p class="eyebrow">Executive MBA-style / no-fee credentials</p><h2>Make the case for a technology investment</h2>
<p>Pick one resource per stage, not every course. Use the same fictional internal product throughout:
reduce cloud spend or make new customers successful faster. Each stage adds one artifact to a final executive memo.</p>
<ol>{business}</ol>
<p class="notice">Revision: next day, recreate yesterday's artifact without notes. After one week, explain one
trade-off to a colleague. After one month, repeat the decision with a different budget or customer. If you cannot
explain a prior choice, revisit its stage before adding a new one.</p>
<p class="evidence">Curriculum references: {sources}. They inform this route; they do not accredit or endorse it.
<a href="read/docs/MBA_RESEARCH.html">Research, award types and degree costs</a>.</p></section>'''
        downloads += '<a href="mba-resources.json" download>Business courses (JSON)</a>'
    if "ai" in tracks:
        ai_model, ai_resources = tracks["ai"]
        project, _ = learning_route(ai_model, ai_resources)
        route_links += '<a class="start-route" href="#ai-route">AI development route <span aria-hidden="true">↗</span></a>'
        downloads += '<a href="ai-development-resources.json" download>AI development (JSON)</a>'
        ai_route = f'''<section id="ai-route" class="fde-route">
<p class="eyebrow">AI development / one project</p><h2>Build an assistant that knows when to stop</h2>
<p>Start with a fictional help desk. Its only policy says: "Pro customers can export a CSV file. Basic customers cannot."
The assistant should quote the policy, ask for missing details and never change a plan. A CSV is a plain text table.
Start with a simple rule so you have something to compare the AI with.</p>
<p>Pick one course per stage. Use invented tickets, not work data. You can try the decisions below on paper
with sample replies before spending anything on tools.</p>
<div class="course-track-links"><a href="?track=ai#fde-catalogue">Browse {len(ai_resources)} AI development resources</a>
<a href="read/docs/AI_DEVELOPMENT.html">Worked example, answers and course evidence</a></div>
<ol>{project}</ol>
<p class="notice">Tomorrow, replay a failed ticket without notes. Next week, change one policy and rerun the old cases.
In a month, rebuild the simplest version and explain what the AI improved. Keep the rule if it still wins.</p></section>'''
    selectors = "".join(
        f'<label>{label}<select name="{name}">{options(choices, placeholder)}</select></label>'
        for name, label, choices, placeholder in (*track_filter,
            ("category", "Skill area", category_choices, "All skill areas"),
            ("provider", "Provider", providers, "All providers"),
            ("learning", "Learning cost", LEARNING_COSTS, "All costs (free first)"),
            ("credential", "Certificate / exam cost", CREDENTIAL_COSTS, "All credential costs"),
            ("type", "Resource type", TYPES, "All resource types"),
            ("access", "Access", ACCESS, "All access types"),
            ("level", "Level", {key: key.title() for key in sorted(LEVELS)}, "All levels"),
        )
    )
    return f"""<main id="main" class="fde-page studio-main">
<section class="hero studio-hero"><div><span class="eyebrow">CERTZDESK / LIBRARY</span><h1>Courses</h1>
<p class="hero-copy">Learn to build and ship software, work with customers, and lead technology decisions.</p>
<div class="course-track-links">{route_links}</div></div>
<div class="studio-stats"><span><strong>{len(all_resources)}</strong> resources</span>
<span><strong>{free}</strong> free to study</span>
<a href="course-cases.html"><strong>{len(providers)}</strong> provider cases</a></div></section>
<section id="fde-catalogue" class="library"><div class="course-section-head"><div><h2>Browse the catalogue</h2>
<p>Free study first. Where a certificate or exam costs extra, the card says so.</p></div>
<div class="course-track-links">{downloads}</div></div>
<form class="filters" id="fde-filters" hidden>
<label class="search-label">Search topic, provider or skill<input type="search" name="q"
placeholder="Python, RAG, India, Kubernetes, customer..." autocomplete="off"></label>
{selectors}<button type="reset">Reset filters</button></form>
<p id="fde-results" class="results" role="status" aria-live="polite">{len(all_resources)} resources, free learning first.</p>
<p id="fde-empty" class="empty" hidden>No resources match. Remove a filter or try another topic.</p>
<div class="fde-grid">{''.join(card(item, art[item["id"]]) for item in all_resources)}</div>
<noscript><p class="notice">JavaScript is off: every resource, source link and native detail remains available.
Use your browser's Find function to search.</p></noscript></section>
<section id="fde-route" class="fde-route"><p class="eyebrow">Forward deployed engineering</p><h2>One project, eight stages</h2>
<p>Pick one resource at each stage. Carry the same small customer problem forward: find what is wrong, build a fix, ship it and check whether it helps.
When returning after a break, explain the previous stage without notes before adding anything new.</p>
<ol>{route}</ol><p class="notice">After one day, rebuild the last step without notes. After one week, explain its trade-offs.
After one month, repeat it on a different practice problem. If recall fails, revisit that stage.</p>
<p class="evidence">Role evidence: {role_sources}. This is a suggested study route, not an employer-approved syllabus.</p></section>
{mba_route}
{ai_route}
{mba_intro}
<details class="course-scope"><summary>About these courses &amp; what free means</summary>
<div>
<p><strong>A maintained catalogue, not everything on the internet.</strong></p>{scope}
<p><strong>Free learning is not a free certification.</strong> A course completion certificate, lab badge,
job simulation, university qualification and proctored certification are different outcomes.
Cloud usage, API tokens, hardware, subscriptions, tax, retakes and prerequisite exams can cost extra.
None of these resources is a universal FDE licence or a hiring guarantee.</p>
<p>India-focused platforms are marked separately. Global online links are intended for India and
international discovery; admission, regional payments, languages, age, identity and exam-delivery rules
must be checked with the provider.</p>
<p><a href="read/docs/FDE_RESEARCH.html">Read the research, exclusions and maintenance rules</a>.</p></div></details>
</main>"""
