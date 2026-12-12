"""Shared reading-order flowcharts for Markdown and the static reader."""

import html
import math
import re
from pathlib import PurePosixPath
from urllib.parse import urlsplit


START = "<!-- certzdesk:roadmap-flow:start -->"
END = "<!-- certzdesk:roadmap-flow:end -->"
DATA_PATH = "data/learning-flow.json"
ANCHOR = "visual-roadmap"


def strip_managed(source):
    if START not in source and END not in source:
        return source
    if source.count(START) != 1 or source.count(END) != 1:
        raise ValueError("Roadmap must have exactly one paired flowchart marker")
    start, end = source.index(START), source.index(END)
    if end < start:
        raise ValueError("Roadmap flowchart markers are reversed")
    return source[:start] + source[end + len(END):].lstrip("\r\n")


def sections(headings):
    result = []
    for tag, identifier, title in headings:
        if tag == "h2":
            result.append({"id": identifier, "title": title, "topics": []})
        elif tag == "h3" and result:
            result[-1]["topics"].append({"id": identifier, "title": title})
    if not result:
        raise ValueError("A roadmap flow requires at least one level-two section")
    if any(h[1] in (ANCHOR, "visual-roadmap-title") for h in headings):
        raise ValueError(f"Reserved generated roadmap anchor: {ANCHOR}")
    return result


def groups(items):
    size = max(1, math.ceil(len(items) / 10))
    return [items[i:i + size] for i in range(0, len(items), size)]


def mermaid_label(value):
    for char, replacement in (("&", "#amp;"), ('"', "#quot;"),
                              ("<", "#lt;"), (">", "#gt;")):
        value = value.replace(char, replacement)
    return value.replace("\n", " ")


def markdown_block(items, excluded_reasons=()):
    lines = [
        START, "## Visual roadmap", "",
        "**Check award, cost and eligibility first:** [Open this credential's overview](README.md).",
        "Free learning is not automatically a free award; entry and booking holds still apply.",
        "",
    ]
    if excluded_reasons:
        lines += ["**Excluded research - outside the reviewed catalogue.** "
                  + " ".join(excluded_reasons), ""]
    lines += [
        "Follow the arrows from top to bottom. This is the guide's **reading order**,",
        "not an issuer prerequisite graph or proof of exam readiness. Use the numbered",
        "section links below; some viewers disable diagram clicks. Grouped headings",
        "continue in the displayed order.",
        "Close the notes after each section, recall one idea, compare and repair.",
        "If the diagram is unavailable, the numbered links below are the same route.",
        "", "```mermaid", "---", "config:", "  theme: neutral", "---",
        "flowchart TD",
        "    accTitle: Roadmap reading order and revision loop",
        "    accDescr: Read consecutive section boxes from top to bottom. "
        "After the final section, retry if recall is difficult or choose your next learning gap.",
        '    START(["Start here"])',
    ]
    for i, group in enumerate(groups(items), 1):
        label = "<br/>".join(mermaid_label(s["title"]) for s in group)
        lines += [f'    R{i:02d}["{label}"]']
    count = len(groups(items))
    lines += [
        '    RECALL{"Can you explain it<br/>without notes?"}',
        '    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]',
        '    NEXT(["Choose the next real learning gap"])',
        "    START --> R01",
    ]
    lines += [f"    R{i:02d} --> R{i + 1:02d}" for i in range(1, count)]
    lines += [
        f"    R{count:02d} --> RECALL",
        '    RECALL -->|"Not yet"| REPAIR',
        '    REPAIR -. "Retry after targeted repair" .-> RECALL',
        '    RECALL -->|"Yes: keep revising"| NEXT',
    ]
    lines += [f'    click R{i:02d} "#{group[0]["id"]}"'
              for i, group in enumerate(groups(items), 1)]
    lines += ["```", "", "**Text route and direct section links:**", ""]
    lines += [f'{i}. [{s["title"]}](#{s["id"]})'
              for i, s in enumerate(items, 1)]
    lines += [
        "", "After a break: reconstruct the last example before moving on.",
        "A missed explanation means revisit that section, not restart every credential.",
        END, "",
    ]
    return "\n".join(lines)


def update_source(source, headings, excluded_reasons=()):
    clean = strip_managed(source)
    heading = re.search(r"^## .+$", clean, re.MULTILINE)
    if not heading:
        raise ValueError("A roadmap flow requires a level-two section")
    return (clean[:heading.start()].rstrip() + "\n\n"
            + markdown_block(sections(headings), excluded_reasons)
            + "\n" + clean[heading.start():])


def route_html(items, overview_url, architect_url):
    escape = html.escape
    nodes = []
    offset = 0
    for group in groups(items):
        links = "".join(
            f'<li value="{offset + i}"><a href="#{escape(s["id"], quote=True)}">'
            f'{escape(s["title"])}</a></li>'
            for i, s in enumerate(group, 1)
        )
        topics = [t for s in group for t in s["topics"]]
        detail = ""
        if topics:
            detail = (
                f'<details class="flow-topics"><summary>Topics inside these steps '
                f'({len(topics)})</summary><ul>'
                + "".join(f'<li><a href="#{escape(t["id"], quote=True)}">'
                          f'{escape(t["title"])}</a></li>' for t in topics)
                + "</ul></details>"
            )
        nodes.append(f'<li class="flow-node"><ol start="{offset + 1}">{links}</ol>{detail}</li>')
        offset += len(group)
    return f"""<section class="roadmap-flow" id="{ANCHOR}" aria-labelledby="visual-roadmap-title">
<div class="flow-toolbar"><p class="eyebrow">Start · follow · recall · retry</p><button type="button" data-trace-route hidden>Trace the route ↓</button></div>
<h2 id="visual-roadmap-title">Your roadmap, as a flowchart</h2>
<p class="flow-hint">Start at the top. Tap a step to open its lesson.</p>
<details class="flow-legend"><summary>How to read this map</summary><p>Follow the arrows top to bottom. Each linked box jumps to the real section below.
Numbering is <strong>guide reading order, not exam prerequisites</strong>.
Open a box's topic list for the smaller lessons inside it.</p></details>
<p class="flow-memory"><strong>After every section:</strong> close the notes, recall one idea,
compare and repair. Returning after a break? Rebuild the last example first.</p>
<div class="flow-start"><strong>Start here</strong><br>
<a href="{escape(overview_url, quote=True)}">Check this credential's overview and entry conditions</a></div>
<ol class="flow-sequence" aria-label="Roadmap section reading order">{''.join(nodes)}</ol>
<div class="flow-decision" id="flow-recall"><strong>Can you explain the ideas without notes?</strong>
<span>This is a self-check, not an exam-readiness assessment.</span></div>
<div class="flow-outcomes">
<div class="flow-retry"><strong>Not yet · loop back</strong>
<a href="#{ANCHOR}">Choose the section you missed</a>
<span>Use its box above, repair that particular concept and retry a smaller example.
You do not need to restart every section.</span></div>
<div><strong>Yes · choose what comes next</strong>
<a href="{escape(architect_url, quote=True)}">Return to the architect learning flow</a>
<span>Choose an unmet need; another paid exam is not compulsory. Keep revising.</span></div>
</div></section>"""


def global_html(model, resolve):
    def text(value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Learning flow text must be a nonempty string")
        return html.escape(value)

    def links(values):
        if not isinstance(values, list) or not values:
            raise ValueError("Learning flow nodes need at least one source link")
        result = []
        for value in values:
            label = text(value["label"])
            target = value["target"]
            if not isinstance(target, str):
                raise ValueError("Learning flow targets must be published repository documents")
            parsed = urlsplit(target)
            path = PurePosixPath(parsed.path)
            if (parsed.scheme or parsed.netloc or parsed.query or not parsed.path
                    or "\\" in target or path.is_absolute() or str(path) != parsed.path
                    or any(p.startswith(".") for p in path.parts)):
                raise ValueError("Learning flow targets must be published repository documents")
            url = resolve(target)
            if url is None:
                raise ValueError(f"Unpublished learning flow destination: {target}")
            result.append(f'<li><a href="{html.escape(url, quote=True)}">{label}</a></li>')
        return '<ol class="flow-links">' + "".join(result) + "</ol>"

    stages = model["stages"]
    if not isinstance(stages, list) or not 1 <= len(stages) <= 10:
        raise ValueError("The architect overview needs between one and ten stages")
    nodes, identifiers = [], set()
    for stage in stages:
        identifier = stage["id"]
        if (not isinstance(identifier, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", identifier)
                or identifier in identifiers):
            raise ValueError("Learning flow stage IDs must be unique lowercase kebab-case")
        identifiers.add(identifier)
        choices = ""
        if "choices" in stage:
            if not isinstance(stage["choices"], list) or not stage["choices"]:
                raise ValueError("A learning flow fork needs choices")
            choices = '<div class="flow-choices" aria-label="Choose one alternative">' + "".join(
                f'<div><h4>{text(choice["title"])}</h4>'
                f'<p>{text(choice["description"])}</p>{links(choice["links"])}</div>'
                for choice in stage["choices"]
            ) + '</div><p class="flow-rejoin">Choose one branch; all branches rejoin at the next box.</p>'
        nodes.append(
            f'<li class="flow-node" id="flow-{identifier}"><h3>{text(stage["title"])}</h3>'
            f'<p>{text(stage["description"])}</p>{links(stage["links"])}{choices}</li>'
        )
    return f"""<section class="roadmap-flow architect-flow" aria-label="Architect learning flowchart">
<div class="flow-toolbar"><h3>{text(model["title"])}</h3><button type="button" data-trace-route hidden>Trace the route ↓</button></div><p>{text(model["intro"])}</p>
<details class="flow-legend"><summary>Reading order, choices & revision</summary><p>Arrows mean suggested learning order.
The cloud fork means choose one, not complete every branch. At any checkpoint,
follow the revision loop: recall, compare, repair, retry.</p></details>
<ol class="flow-sequence" aria-label="Architect learning stages">{''.join(nodes)}</ol>
<div class="flow-decision" id="flow-recall"><strong>Can you explain your design and its limits?</strong>
<span>Learning self-check only; no exam or job qualification is established.</span></div>
<div class="flow-outcomes"><div class="flow-retry"><strong>Not yet · revise the missing concept</strong>
<a href="#the-route-in-one-picture">Return to the flow and pick the box you need</a></div>
<div><strong>Yes · keep building</strong><p>A credential is optional. Recheck the final gap-and-cost box before paying.</p></div></div>
</section>"""
