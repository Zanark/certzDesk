# certzDesk static website

## Home, certifications and courses

Home shows the released credential library alongside every course study badge.
**Certifications** shows `professional_certification` entries only; **Free
Certifications** (`free.html`) further requires standing-free assessment and
issuance and an available programme. The broader zero-fee credential list
remains reachable through Home's Cost filter.

**Courses** (`courses.html`) combines the FDE, executive MBA-style and AI development tracks.
Choose a Study track to narrow the list. Its header uses the ordinary studio
layout; the art stays on the course cards and in provider cases. The cards
share row boundaries for the badge, prices, description and disclosure.
The business introduction and cost notes follow the routes. `fde.html`
still opens the FDE track and its existing section anchors. The FDE download
stays `fde-resources.json`, and the business download is `mba-resources.json`.
`site\docs\FDE_RESEARCH.md` records research scope, official evidence, India
access caveats, pricing distinctions, exclusions and update rules.
`site\docs\MBA_RESEARCH.md` explains the route for experienced tech
professionals, types of free awards, and costs of actual degree programmes.
The business track admits only individual courses with a no-fee credential.

`courses.html?track=ai#fde-catalogue` opens the AI development selection.
`courses.html#ai-route` connects six stages through a fictional help desk,
from a testable rule to a release decision. The [worked example and sources](docs/AI_DEVELOPMENT.md)
explain which awards are conditional, which prices are unknown and which
exercises may require paid tools. The download is `ai-development-resources.json`.

The page prioritizes free learning, independently filters credential cost and
includes recall and revision in each route. Provider catalogues count
as single discovery entries. Course art is an original study illustration, not
an award issued by the provider. The read-only **Course cases** at
`course-cases.html` share the 3D viewer with Credential cases, not the achievement
registry. Each provider has an authored palette and case material. Single view
shows all of that case's pins by default; static cases work without JavaScript.

Add a reviewed resource's short badge name and unique topic drawing to
`site\data\course-artwork.json`. Each provider identity records its reference
URL, original visual motif and design direction. Validate it with the same
snapshot as all three resource catalogues. `site\tools\course_badges.py` emits local SVGs and the case
palettes; `site\badges\README.md` explains art provenance and the provider mark
boundary. Course records do not change the credential fee counts or saved awards.
`site\tools\fde_resources.py` validates and renders the data; `site\fde.js`
filters only local HTML. All records remain readable without JavaScript.

Run `python -m unittest discover -s site\tests -p test_fde.py -v`.
Optional actual-Edge browser checks use `FDE_SITE_ROOT` pointing to an exact
generated `site\_site` directory. The builder reads committed Git blobs, so
commit reviewed changes before building; do not mistake an old HEAD build for
validation of new working-tree data.

## Repository showcase and catalogue

The root `README.md` is an image-first GitHub showcase. Its editable banner
source is `docs\images\readme-banner.svg`; `readme-banner.png` is the rendered
title image. Preserve the existing Switchback emblem rather than inventing
issuer artwork. The detailed catalogue and all previous front-page reference
content live in `certz\catalogue\README.md` from the repository root.

`python site\tools\build_catalog.py` updates only that catalogue's managed
region, with paths relative to its new directory. Its public reader route is
`read/catalogue/README.html`; `read/README.html` remains the root showcase's
reader route. README screenshots are repository illustrations, not additional
public website assets; the existing Markdown sanitizer boundary is unchanged.

## Source layout and stable URLs

All credential source content is in `certz\`, including provider catalogues,
the architect path and the frozen 2027 edition. Website support is in
`site\data\`, `site\tools\`, `site\tests\` and `site\docs\`; CSS, JavaScript
and selected badge assets keep their existing locations in this directory.

Source paths are not public URLs. For example,
`certz\Azure\AZ900\ROADMAP.md` still publishes as
`read/Azure/AZ900/ROADMAP.html`, and `site\docs\PRICING.md` still publishes
as `read/docs/PRICING.html`. Downloads and frozen-report URLs likewise remain
unchanged. The builder resolves frozen HTML links in their original public
namespace, including links to the repository-root README. Neither frozen bytes
nor historical hash manifests are rewritten. Exact credential IDs, collection
storage schema and storage keys are independent of these folder names.

The current 2027 PDF download is a separate link-maintenance copy at
`certz\2027\report.pdf` (public `2027/report.pdf`). Its 14 pages are
pixel-identical to the frozen edition; only 20 repository-link annotations
changed. This is not a new research edition. With the existing report
dependencies installed, `python site\tools\repair_report_links.py --check`
verifies its text, page pixels, outline, link geometry and current destinations.
Omit `--check` to regenerate the copy without touching the original.

## Original gym-badge identity

`brand.svg` is the project's original Switchback emblem: a silver-rimmed
aqua/sapphire enamel collectible with an ascending route and a diamond
milestone. `favicon.svg` deliberately simplifies that same geometry for tiny
browser tabs. Neither file is an issuer badge, verification seal or borrowed
game asset. The certification-as-gym metaphor does not change credential types,
requirements or the browser-local, self-reported nature of achievements.

The shared shell uses the transparent 42px emblem beside the existing wordmark
inside a minimum 44px home-link target. Preserve its silhouette: do not wrap it
in a coloured app square or add CSS rotation/shadows. The linked text supplies
the accessible name, so its adjacent image has empty alt text. Both SVG URLs
include the selected source commit's first 12 hex characters to refresh cached
identity assets after a release, including at nested reader depths.

The ten sequential visual refinement rounds covered 16/24/38/64/128px on
light/dark backgrounds; the actual integrated header was separately checked
at 320/390/1440px. At 16px the simplified route survives, not every decorative
facet. This was an agent design review, not human acceptance or exhaustive
trademark clearance. The temporary reviewer was stopped after this logo step.

## Realistic study artwork

The credential registry has 140 original study/research PNGs: 134 live study
badges and six excluded research entries. These are not official issuer badge
images or proof of earning. The course catalogue has a separate artwork pipeline.

The registry retains unresolved issuer dispositions and existing genuine,
supplied and remaining shared references. For the 121 illustrations that
started as sheet crops, provenance retains the original sheet hash, crop
and previous artwork. An edited face also records its immediate predecessor.
Connected silhouettes avoid clipping or neighboring fragments when generated
grid spacing drifts. No SVG study fallback is selected; historical sources
remain available for provenance. PNGs preserve native resolution and use
lossless optimization. Reviewed generation intermediates are removed after
the individual images and their hashes are verified.

Reference quality for provider adaptations is explicit in each asset's `style_review`: a credential
sample, a related programme, a course cover and a company-brand adaptation
are not equivalent evidence. OpenAI follows the supplied blue/violet orbital
family. The supplied AWS credentials keep their hexagons; original AWS
studies use the owner's cloud reference. Where no exact
badge reference is available, the illustration remains a labelled adaptation,
not a claim to match official issuer artwork.

### Original artwork or a close reproduction?

![Eighteen university and technology course designs in the pin inspector](docs/images/course-family-pins.jpg)

*Desktop inspector captures, January 2, 2027. The terracotta profiles now
identify the four Anthropic courses as well as the separate exam studies.
The academic profiles range from a round lamp to an open gear and book.
[Compare every subject in the full gallery](docs/images/all-course-pins.jpg).*

For a custom course silhouette, `CUSTOM_DIES` in `site\tools\course_badges.py`
maps the registry shape to a renderer in `site\tools\course_pins`. The `signet`
renderer shares a title plate, not a silhouette: `SIGNS` supplies each provider's
upper contour, field, lettering and symbol. Set the inner contour in `#face`.
For curved lines, test letters at their individual positions and angles.
For a narrow upper shape, check both feet of the mirrored clasp against the
image, not just the center of the pin. Signet clasps and stamps sit lower on
the common plate. The Microsoft flag and Anthropic profile also have real
open space above their plates. `site\collection.css` seats the clasps and
stamps on the plates, including the five exam studies but not the separate
Academy credentials. No additional 3D parts are needed.

The Microsoft plate is deliberately horizontal. Change the flag curves
without rotating the name, course title or STUDY. The darker field carries
all three text lines, using local Segoe UI Variable Text and Display
semibold with Segoe UI and Arial fallbacks. Check the longest name
(`Azure Architect`) and the descenders on `Agent Basics` against the
subject icon. `#face` is the lettering boundary, not the whole flag.

Build from a matching checkout of the selected commit. The builder imports
Python renderers locally; it reads the catalogues and approved image inputs
from Git. `INLINE_MARKS` binds a provider **and shape** to a path and digest.
An older Anthropic folio, for example, must not request the later profile SVG.
The [artwork notes](badges/README.md) distinguish reference, adaptation and
issuer artwork.

![Original cloud, open-hand, graph, stacked and faceted study pins](docs/images/provider-study-faces.jpg)

*The desktop case inspector shows 35 original studies. The upper image
identifies the provider on AWS and Hugging Face pins. The bottom plate
names the subject. The two purple Terraform pins are for course resources,
not replacements for the credential artwork.*

Start with the exact ID, not the company's name. The same provider may have
an original course illustration, a study adaptation, and a supplied or
issuer-matched reference. Keep direct or uncertain copies untouched even
when the registry classifies the displayed image as a study fallback.
In particular, the HashiCorp, The Open Group, ISC2, NVIDIA and Red Hat
credential references were left alone.

![Google study artwork with more consistent label clearance](docs/images/google-study-spacing.jpg)

*These 24 admitted Google studies keep the existing designs. The blue
circle, not the white corner carrying the G, determines the title center.
The other two changed research illustrations are not part of either gallery.*

`python site\tools\render_study_pins.py <new-directory>` recreates the 46
updated provider-study PNGs from the recorded prior Git blobs.
Use `--provider Anthropic` for the five exam illustrations only. This is an
offline Windows authoring tool using Pillow, Georgia and Segoe UI fonts,
not a runtime dependency.
The course SVG and exam renderer share outline coordinates in
`site\tools\course_pins\anthropic.py`. The exam renderer applies the mask to
the supplied raster, not to a screenshot of the course. The first
`previous_raster` names the immediately preceding print. Follow the nested
record to verify the original sheet crop; its dimensions are not the size
of the newer plate. Do not chain lettering-only retouches.
Inspect the candidates before replacing a selected file. A different font
version can change the bytes. The course SVG generator instead reads its
approved local marks from the same Git snapshot as the course catalogue.
See the [source and permissions notes](badges/README.md).

### Azure study shields and freeCodeCamp course pins

![The 25 updated study faces in the actual case inspector](docs/images/study-pin-faces.jpg)

*January 2, 2027: crops from the desktop Edge inspector. The 19 Azure faces
share one outline but not one icon. Each of the six freeCodeCamp pins keeps
its own subject icon and short name below the open flame.*

For Azure, keep the full Applied Skill title in the library, reader and
collection. The short name sits on a curved white plate, separate from the
symbol. `STUDY` and an individual emblem distinguish the illustration from
Microsoft certification tiers; do not add certification stars.

To draw a candidate on Windows with Pillow and the system Segoe UI Regular
and Bold faces, run `python site\tools\render_azure_study.py <new-directory>`.
This is an offline authoring tool, **not** a build step. Review all 19 faces
at small and inspection sizes before promoting PNGs. Keep the existing asset
paths, refresh the first 12 SHA-256 digits in `asset_revision`, and update
the [artwork history and review](badges/README.md) with the selected pixels.
The website and Linux build do not need the authoring fonts.

For freeCodeCamp, `course_badges.campfire_svg` draws the two parentheses,
open flame and nameplate. Use the solid plate for the reverse stamp and
mounts too. Moving them to the center would put the clasp over a cutout.

## Metallic badge reflections

All metallic models keep the selected image unchanged. Contour-masked,
progressively inset shoulders taper up to a raised enamel face; stationary
highlight and edge-shade gradients suggest a softly domed surface. This is
CSS relief and lighting, not a curved 3D mesh or new issuer artwork. The same
static face lighting follows the case pins' alpha contours and remains
available when decorative motion is paused.

Cards use three side slices and two bevel shoulders; readers and enlarged
inspection retain nine side slices and three shoulders. Reverses have
provider-tinted satin metal and a short stamp. The reverse mirrors the
shape, not the stamp. The hardware is illustrative, not issuer artwork.

Only lifting a pin in either case builds the detailed fitting. In
`collection.js`, `makeInspectionPin` joins a pair of supports to a rolled
hinge, a tapered needle and an open catch. Each part has end faces and
perpendicular walls in the rotating badge's coordinate system. The shaft
stands 9.6% of the smaller badge dimension above the back. Only the shadow
is clipped to the metal, so the pin can bridge gaps in openwork designs.
**Side** shows the clearance underneath without requiring animation.
Returning to the case detaches the geometry; the next selection reuses it.

In Courses, ordinary links show the original image. Hover or keyboard focus
creates a lightweight turning preview when motion is enabled. The link
still opens its provider case. Front, Back and Side work with reduced motion.
Static study trays show their faces without needing an achievement.

Library relief is instantiated only while its button intersects the viewport.
During a scroll, newly visible cards keep their original image. After 150 ms
without another scroll event, only those still in view mount their previews.
Activating a waiting badge by click, Enter or Space mounts it immediately.
This delay does not apply to the initial page, readers or case inspection.
Leaving the viewport, filtering a card out or hiding the tab releases those
planes and restores the original lazy image; returning rebuilds a normal-speed
model. One shared observer controls this lifecycle. Browsers without that
observer retain original images and credential links. Cards and readers
use a raised needle and tilted catch without the inspection mesh. Keep
the preview planes and their pseudo-elements one-sided: even hidden behind
the face, a two-sided fitting made the first scroll more expensive. Separately,
the library enables backdrop blur only within 800px of the viewport, so a
large catalogue need not retain a compositor layer per distant glass card.
No new rendering library, image request or per-frame script drives the pin.

Library fronts display the original alpha image directly, without a second
whole-face mask or metallic underpaint. Only their lighting is masked, with a
quieter static highlight to preserve printed contrast. This improves rendering
clarity without inventing image detail: the supplied AWS Associate source is
still 64x73 pixels. No upscaling or replacement source is claimed.

The visible 3D pins have staggered, alpha-clipped reflections; the lifted
badge's enamel face and illustrative metal reverse share the same quiet
11-second lighting cycle. Most of that cycle is still. The lighting is a
non-interactive CSS overlay, not replacement issuer imagery or an earned-state
indicator. The static provider list, provenance labels and empty recesses
do not shimmer.

Preserve the surface wrapper's matching image/mask contain geometry when
changing pin layout. Reflections pause behind the open inspection and when
the inspected turn is paused. System reduced motion and the global decorative
pause remove them entirely, including live preference changes and reloads;
starting a reduced-motion badge turn does not opt into decorative lighting.
Hidden-tab decorative pause also stops the overlays. Only the current case
page's pins are instantiated, not the whole catalogue.

The shared shell gives `collection.css` and `collection.js` the same selected
source-commit query key. Their markup/layout contracts change together; a new
page must not reuse just one old unversioned cached member of that pair.

## NVIDIA removable graphics-card case

The original graphite dual-fan shroud, metallic brace and green grip suggest
RTX 4050 hardware without claiming to reproduce an official desktop 4050 card.
Slide its opaque cover completely left using mouse/touch or the native toolbar
button. Desktop frames the detached cover beside the tray; phones move it beyond
the stage so the badges stay readable. Cancellation restores the starting state,
and reduced motion removes the transition. Closed opaque NVIDIA trays are inert;
opening restores inspection. Other providers keep their existing mechanisms.
The decorative case never records an achievement.

## Persistent credential-reader badge

Reviewed credential overviews, roadmaps and sources show their matching badge
in the sticky left sidebar. The shared case renderer supplies the original
alpha-masked silhouette, enamel front, metal edge and illustrative reverse.
A complete turn takes 36 seconds; the existing motion controls, reduced-motion
preference and hidden-tab pause apply. No achievement is recorded by viewing it.

On screens up to 800px wide, a compact left-aligned bottom dock preserves the
article's width. Reserved page space keeps the final source note above it.
Fallback and shared-reference labels remain visible in both themes; without
JavaScript, the original static artwork and labels remain available. Generic
documents and excluded research do not receive credential models.

Library artwork and reader models are native spin buttons when JavaScript is
available. Each pointer, Enter or Space activation adds momentum to the existing
turn; the extra speed decays smoothly back to the 36-second baseline without
restarting its phase. Explicit credential and roadmap links still navigate.
Offscreen and hidden-document models pause, and reduced motion or the global
pause disables decorative spin controls. None of these interactions records
an achievement. Static artwork links remain usable without JavaScript.

The fresh-browser collection starts with the owner's self-reported AZ-900 and
AI-901, not an issuer verification or the visitor's personal record. Merely
displaying these defaults does not write storage. Existing valid, explicitly
cleared, malformed and legacy records are never silently replaced; use the
collection's optional controls to clear the starting set for your own record.
Library help contains award-type/navigation guidance and the optional tour.

![Actual desktop credential reader with a metallic badge on the left](docs/images/roadmap-metal-badge.png)

Actual Edge rendering of the Claude101 study fallback, not issuer artwork or
an earned credential. The metal reverse is a display illustration.

## Build from the repository root

The site publishes a **committed snapshot**, not the current working tree.
Run from the repository root:

```powershell
python site\tools\build_site.py --ref HEAD
python -m http.server 8000 --bind 127.0.0.1 --directory site\_site
```

Open `http://127.0.0.1:8000/`. An exact commit SHA or tag can replace `HEAD`.
The selected ref must already contain `site/data/learning-flow.json`, the website assets and the existing
`site/tools/build_catalog.py` contract. Uncommitted website changes are exercised
by the isolated fixture tests, not silently substituted into a release build.

Python dependencies are pinned in `site\tools\requirements-site.txt`.
If Python reports a missing Markdown module, install with
`python -m pip install -r site\tools\requirements-site.txt`.
Markdown renders the site; Pillow prepares/checks local artwork and runs its
image tests. There is no JavaScript package manager or runtime external asset
dependency.

## Validation

```powershell
python -m unittest discover -s site\tests -v
python site\tools\prepare_badges.py --check
python site\tools\build_roadmap_flows.py --check
```

Tests create and remove a synthetic Git fixture and an allowlisted real
committed-corpus rehearsal under `site\tests\`.
Their fixture-only commits never touch this checkout's index, branches or refs.
The same command executes actual Node search, ranking, tutorial and collection
state contracts.
CI requires Node.js (available on GitHub's Ubuntu runners); tests fail in CI if
it is absent. Browser visual/accessibility acceptance is a separate review, not
proved by generator tests.

## Credential coverage maintenance

Credential discovery and artwork selection are separate gates. The December 16
Credly follow-up adds five source-backed Claude partner examinations; it does
not make the catalogue exhaustive. See `docs\COVERAGE.md` for retained-listing
scope, unknown children and the automated-collection permission boundary.

New exact IDs must be added together to the provider manifest, individual guide
trio, artwork registry and identity dispositions. Preserve the six existing
research deferrals unless their actual closure criteria are satisfied. Generate
the managed catalogue/flows and qualify a committed candidate, not dirty sources.

Five new fallback images are **original wording derivatives** of the existing
project enamel-v1 geometry, with a hash-bound `derived_from` receipt. Older
fallbacks remain byte-identical historical restorations. Neither is issuer art;
the visible STUDY/not-issued wording and unresolved issuer-rights labels remain.

## Publication boundary

- Read only regular Git blobs at the resolved commit. Symlinks, submodules,
  ignored files, dirty edits and untracked drafts cannot become inputs.
- Admit manifests only through `site/data/catalogue-release.json`; reuse the
  selected ref's validator, release deferrals, enums and Decimal INR rules.
- Render only those credentials' README/ROADMAP/SOURCES trios, provider-level
  navigation trios, and the explicit `PUBLIC_DOCS` list in the generator.
- Show deferred guides on a separate **partial / not reviewed** shelf, excluded
  from reviewed and FREE counts and enhanced filters.
- Expose only selected public JSON reference files, local site CSS/JS, the
  explicitly listed frozen 2027 HTML/PDF and the link-maintained PDF copy.
  Frozen files are copied byte-for-byte,
  never rendered again. Their original edition styling remains intact. Its
  original relative Markdown links use directory aliases with native HTML
  redirects and ordinary fallback links to the readable site pages.
- Convert Markdown to sanitized readable HTML, with guide tabs, heading anchors
  and a TOC. Rewrite only allowlisted local destinations. Unsupported/private
  destinations and unavailable anchors lose their `href`, rather than exposing
  arbitrary repository paths. `site\_site\.site-build.json` lists omissions for review.
- Raw HTML scripts, remote images, event handlers, embeds and styles are removed
  from Markdown. The site has no tracking, account flow, fetch requests, remote
  assets, enrolment or purchasing. Official source links remain outbound links.
- Status, award-cost category, fee/subscription basis and INR remain on the card.
  Exact evidence, waivers, prerequisites, mandatory extras, renewal and artwork
  attribution remain reachable in its disclosure. FREE describes dated
  standing assessment/issuance, not guaranteed free total learning/runtime.

Generated output is `site\_site\`, with its own all-files ignore rule. The parent
also owns the repository-level ignore policy. Rebuilds remove only obsolete
paths recorded in the previous generation manifest; unrelated output files
are not recursively deleted.

## Enhancement and accessibility

The collection's default visual is an original CSS 3D physical case with separate
metal walls, a velvet bed, projected enamel pins and hinged transparent glazing.
All 26 live providers have distinct body construction and lining colours.
Authoritative static-case metadata defines each form, grid and starting angle.
Azure uses a fixed-glass 5-by-2 placard; Google a 4-by-3 gallery. Other forms
include a reinforced trunk, folio, round cabinet and shaped vitrines.
Grid capacity bounds the active scene; optional camera sliders and real badge buttons offer
keyboard alternatives to stage dragging. The always-visible Reset view button restores
orientation, position and zoom without changing the provider, tray or collection.
Decoration does not intercept pin clicks.
The scene is local DOM/CSS, not WebGL, a game asset, ray tracing or a remote model.
Static metadata also selects fixed, top-hinged, left/right book, twin-door,
sliding, lifted-canopy or orbiting-cover mechanics. Case geometry and glass
motion are independent, not a set of resized copies. Viewing glass has no
backdrop blur or filter; frosting belongs on UI accents, not over the badges.
Clear reflection gradients, rims and the very dim printed mark remain.
The mark reuses the already-cleared local provider
asset without recolouring; providers without cleared logos use their plain name.
Reduced-transparency viewing also removes reflection gradients.

Recorded-only viewing is checked by default, reads the actual earned-ID set,
and selects a provider with records when available. It never infers achievements
from tutorial/demo styling. Catalogue preview requires explicitly unchecking
the view control, resets on reload, and is not an earned collection. Preview, camera, lid and tray
actions never write achievements. Inspection links preserve fallback/shared-art
disclosures. Achievement mutations remain exclusively in the existing protected
controls. The ordinary collection records remain below the scene for access,
no-JS, unsupported 3D and forced-colour reading. Reduced motion removes transitions.
Actual optional browser coverage is `PhysicalCabinetBrowserTests`; set
`CABINET_SCREENSHOTS=.agent-context\ui-evidence\provider-cases` to capture the
real default/open/closed views and all provider bodies for visual review.
Keep generated evidence JSON private; publish only reviewed screenshots.

All credential cards and complete teaching are present without JavaScript.
The dedicated `free.html` shelf works without JavaScript too. Search (all
words), provider, credential type, cost and status filters combine with AND semantics.
Known exact exam-code aliases such as AZ900, AZ-900 and AZ 900 select the same
credential. Every matching card is always visible, with no Show more button.
The complete static shelf remains available without scripts too.
Filter state is shareable in the URL; partial guides are deliberately separate.
Credential type is always exposed beside search, not hidden under Filters.
Visible labels use each entry's actual `credential_kind`; professional certifications
are distinguished from Applied Skills, skill/digital badges, course certificates and
exam-based knowledge certificates. Nothing is reclassified by provider, price or artwork.
The default remains the complete shelf. **Explore credential** (also the title and
artwork link) opens its overview; **View recommended roadmap** opens the local visual
learning order. Cards and reader pages explain that this recommendation is not an issuer
requirement or readiness guarantee. Both links and type labels work without scripts.
Native labels, buttons, selects, details and links support keyboard/mobile use.
Theme switching includes both sun and moon icons, system preference, optional
browser-local storage and a usable storage-denied fallback. There is no motion
dependency; reduced motion is explicitly respected. Blue frosted panels and
clearer sculpted controls use CSS over owned page content, not Apple's native
Liquid Glass, physical refraction or desktop capture. Reduced transparency,
forced colors, unsupported-backdrop and print have simpler material fallbacks.
The issuer-refresh UI uses stronger static blue/aqua background blooms,
translucent 20px-frosted panels and 26px navigation/filter frosting with fine
highlight rims. Text and logos are never blurred. Case controls share the
frosted treatment while their provider hardware, opaque linings and intentional
logo contrast surfaces remain intact; no animated blur or remote asset is added.

The lighter typography uses local Calibri/Calibri Light when available, then
Candara/Segoe UI and standard sans-serif fallbacks. No remote font is loaded.
`typography.css` must load after the three existing stylesheets. The original
blue open-route/check mark in `brand.svg` is site branding, not issuer artwork;
`favicon.svg` uses the same original design. The header uses an empty-alt image
inside its already-labelled home link.

Provider logos in badge-case headers retain their original pixels and colours.
Known dark/blue marks use a light surface tinted to their case metal instead of
a universal white plaque; the red Redis mark needs no backing. Google retains
its provenance-required white background and clear-space padding. These CSS
surfaces are contrast treatments, not recoloured or substituted brand artwork.
All provider marks use the same fixed-size, symmetrically padded flex box at
each breakpoint. Images retain their aspect ratio and are contained, not
cropped. Browser regression measures their painted alpha bounds, not only
the image element: all 19 marks must be centered within one CSS pixel in
both axes, fit their backgrounds and retain matching box dimensions.
Search/type captions and field bottoms align consistently; mobile fields
stack at full width above the shared Filters/Reset row. Card padding, type
labels, overview-before-roadmap action order and glass blur tokens are shared.

Help remains a native keyboard/touch disclosure. Supporting browsers show its
content in the popover top layer, clamped to the visible viewport and repositioned
on scroll, resize and visual-viewport changes. Escape restores summary focus;
an outside click closes it. Without JavaScript/popover support the explanation
stays in document flow rather than disappearing beneath filters.

Top-level document sections use native disclosures with original anchors and
Next step links. Fragment navigation reveals its lesson; Expand all notes and
printing expose continuous content. Nothing is summarized away or treated as
demonstrated learner understanding.

## Badge artwork and local collection

`site/data/badge-artwork.json` references exact local assets and
`site/badges/provenance.json` records sources, permissions, processing and hashes.
The builder validates complete stable-credential-ID coverage and the safe
asset namespace; a shared guide never merges distinct award artwork.
SVG artwork rejects active content, external references and unsafe styles;
raster signatures are checked. Only explicitly referenced artwork is published,
not an arbitrary directory crawl. `.gitattributes` preserves exact badge bytes
across Windows newline conversion.

Invented study emblems and typographic logo substitutes have been removed from
the corrective version. Source identity and public-display permission are
separate gates. Unavailable artwork is labelled without an invented badge or
recess; an uncleared company logo leaves an ordinary provider-name heading.
Available pins and their recesses use the same actual alpha, aspect ratio and
centred bounds. Read [the complete artwork limitations](badges/README.md).

There are 154 separate credential slots across 26 provider cases, not 152
folder-derived achievements. Retired/current credentials sharing a guide retain
distinct catalogue IDs. Every page loads the complete generated
`collection-data.js` bootstrap before `collection.js`; a filtered shelf must not
invalidate records belonging to another page.

Achievements use validated schema-2 browser-local records, not accounts or
issuer verification. Export actual records before clearing browser data. Import
validates the full backup and asks for confirmation before replacing records.
Legacy ambiguous directory-ID data is retained and visibly rejected, never
silently assigned to successor credentials. Storage failures and competing-tab
changes are visible rather than success-shaped fallbacks. An exclusive Web Lock
protects fresh state validation, individual-credential delta merging or full
replacement checks, the write and its read-back verification. A success notice
comes only after that protected operation succeeds. Safe editing requires
Web Locks in a secure context (HTTPS or localhost); unsupported guarantees,
denial, timeout and storage failures are explicit, not an unsafe write fallback.
Older/noncooperating editing tabs must reload after an update.

The twelve-step nonmodal tour leaves its highlighted real control usable. It
locks achievement/import/clear mutations independently of demo rendering.
Its Azure achievement selections exist only in memory; only cleared artwork
is displayed, and unresolved artwork remains labelled. Exit, navigation and history
restoration remove preview state without changing saved achievements; initial
page lifecycle must not erase a newly started demonstration.

## Visual roadmap maintenance

The architect diagram uses committed `site/data/learning-flow.json`; every link and
anchor must be in the publication allowlist or the build fails. It shows
optional cloud alternatives, their rejoining sequence and a revision loop.
The native HTML/CSS boxes and arrows work without JavaScript, in both themes;
no Mermaid runtime, remote assets or arbitrary authored SVG are permitted.
Vertical connectors share one grid gap, are continuous and centred, and meet
the previous box and next arrow tip even when topic disclosures change height.
There is no ten-node styling limit. Decorative animation changes only arrow
opacity for two calm cycles, never node or connector position; system reduced
motion and the site's pause control stop it.

Optional isolated Edge verification after generating `site\_site`:
`python -m unittest discover -s site\tests -p test_site_ui_browser.py -v`.
This test explicitly copies the generated snapshot and substitutes local UI
assets plus the proposed header/style integration, not the final frozen build.
It covers 320/390/1280 widths, both themes, keyboard/touch help, viewport
collisions, expanded 16-node geometry, reduced motion and no-JavaScript fallback.
Set `UI_SCREENSHOTS` to a repository-relative directory to retain labelled
preview screenshots and `checks.json`. The test closes its owned Edge instance
and loopback server and removes its temporary preview.
The existing small `flowchart TD` teaching diagrams are rendered as trusted
generated inline SVG from a bounded node/edge grammar after Markdown sanitizing.
They retain accessible text relationships and disclosed Mermaid source. Unknown
syntax fails the build explicitly rather than exposing unexplained diagram code
as the beginner's first illustration. The global architect picture already has
its native equivalent, so its duplicate Mermaid source is disclosed instead.

Every credential `ROADMAP.md`, including explicitly excluded research guides,
has a managed Mermaid block and a numbered text alternative for repository
readers. On the site the managed block is replaced by the equivalent native
flow, preserving the introductory warnings before the chart. The existing
reviewed/FREE admission rules do not change. Both versions use actual H2
section order, grouping consecutive sections into at most ten boxes; the
site exposes H3 lesson links inside expandable topic lists. They describe a
reading route, not a resolved prerequisite graph or exam-readiness assessment.

After changing headings or adding released guides, regenerate and check:

```powershell
python site\tools\build_roadmap_flows.py
python site\tools\build_roadmap_flows.py --check
```

Only the paired `certzdesk:roadmap-flow` block is generated. Teaching prose,
source ledgers, prices and frozen editions are not generated by this tool.
Malformed/duplicate markers and reserved flow anchors fail explicitly.

## GitHub Pages Actions

The workflow builds/tests on main push or manual dispatch of main only.
Build has read-only contents permission; only the deploy job receives
`pages: write` and `id-token: write`. No PR deployment, secret or custom token
is used. Action revisions are pinned to the parent-supplied verified SHAs.
The parent configures Pages and performs publication/review; authoring this
workflow does not enable Pages, create a commit or deploy anything.
