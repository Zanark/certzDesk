# Exact credential artwork

Real/supplied references, official shared tier illustrations and explicitly requested
original study fallbacks never prove earning or issuer verification. Provider
identity is separate from an issued badge, even where a study illustration
includes an identified provider mark.

## January 2, 2027 - Course profiles and credential boundaries

The full course review at `7fcef1c` changed 103 faces in 41 provider groups
without replacing any credentials. A follow-up changed 13 of those course
faces and five exam studies, not the separate provider case marks.
See the [two revised families](../docs/images/profiles-and-flags.jpg)
and the [course inspector gallery](../docs/images/all-course-pins.jpg).
The logo references guide recognition. The plates, short names and STUDY
labels identify learning resources, not provider-issued credentials.

**Anthropic.** The annotation on Build an MCP Server and Claude Platform 101
corrects the earlier exam-only interpretation. The two cards, Tool Use with
the Messages API and Introduction to Evals are courses. They use a local
vector interpretation of the supplied terracotta profiles, spokes, nodes
and wordmark. The outer face and the projecting nodes now form the actual
edge of the pin. The five Claude Certified exam studies use the same outline
and the original `site/course-brand/anthropic-profiles.png` print. Only the
plain terracotta outside the contour is removed. Role, level and STUDY
sit on their own plate.
The five Claude Academy **digital badge** images retain their original pixels
and records. All nine Academy links use the same hostname; it cannot tell
the course and credential inventories apart.

**Microsoft.** The [Windows design team's account of the XP flag](https://blogs.windows.com/windowsexperience/2012/02/17/redesigning-the-windows-logo/)
is the reference for the wave, pane colors and directional shading. No
logo file is loaded. The nine original course pins join the unlettered flag
to a level navy plate with two silver tabs. The provider, short subject,
individual symbol and STUDY belong to the plate. The type follows the
[Windows Segoe hierarchy](https://learn.microsoft.com/en-us/windows/apps/design/signature-experiences/typography)
using installed fonts, not an embedded or downloaded font. This is a study
illustration, not Microsoft-issued artwork. Azure credentials, Applied Skills
and the separate GitHub / Microsoft Learn course keep their existing art.

**OpenAI.** The [AI Foundations example](https://help.openai.com/en/articles/20001270-openai-academy-courses)
remains bound to its own credential. Its circular field and fine orbital
lines are visual references, not a raster to retitle. Builder Community,
the three Codex resources and AI Leadership have their own lettering, study
label and topic node. The white Blossom is OpenAI's, used to identify those
Academy resources. `site/course-brand/openai-blossom-white.svg` is the
unmodified `OpenAI-logos/SVGs/OAI_OpenAI-Blossom_White.svg` from the
[brand kit](https://assets.ctfassets.net/kftzwdyauwt9/1HZOG40P2AQ264b9J2jklX/c16adce3ceff2f2c98669a1c5e100dd9/OpenAI-logos.zip).
Preserve its full square, white fill and clear space. The [brand terms](https://openai.com/brand/)
apply. No partnership, endorsement or new credential is implied.

**University profiles.** Compare the round maroon band, gold center and
white flame of [IIT Madras](https://en.wikipedia.org/wiki/File:IIT_Madras_Logo.svg)
with the open gear, tree, book and projecting base of
[IIT Kharagpur](https://en.wikipedia.org/wiki/File:IIT_Kharagpur_Logo.svg).
These are shape references; neither source file is distributed with the
course art. The subject and STUDY replace seal inscriptions. Helsinki uses
its flame and three squares, Saylor its book and cursor, OpenLearn the
Open University's offset O and U, and the Stanford collaboration a redwood
and branching paths alongside the DeepLearning.AI rings.

**Other providers.** Each entry in `site/data/course-artwork.json` names
the provider reference and the intended visual cue. The Snowflake and
Databricks courses use the existing Simple Icons vectors described below,
not their certification images. Other original interpretations include the
Linux Foundation split square, CNCF linked corners,
Kaggle notebook and DataTalks.Club speech balloon. IBM uses ordinary text
and a striped reading terminal, not the corporate wordmark. Where a logo
isn't established, the course subject supplies the motif instead.

### Earlier academic selection

Thirteen original course pins use six silhouettes. The Harvard CS50
shield frames a subject with two books and opens a third into a nameplate.
MIT places code on an open book below three letterpress blocks. NPTEL
pairs interlocking orbits with a lecture book or a gauge. IIT Madras
used a brass lamp; IIT Kharagpur used a blue gear, circuit tree and book.
The two IIT designs and the five rectangular exam prints in the
[earlier gallery](../docs/images/academic-and-exam-pins.jpg) are historical,
superseded by the profiles above.
The Odin Project's helmets carry mountain, braces and ruby inlays.
These are independent course illustrations, not institutional seals or
certificates.

## January 2, 2027 - Provider study artwork and spacing

The selection rule is deliberately narrower than `kind: study-fallback`.
The 15 HashiCorp, The Open Group, ISC2, NVIDIA and Red Hat credential faces
have audit hashes for the matching named templates. The local evidence did
not rule out close reproductions. They remain unchanged, as do the supplied
AWS Cloud Practitioner and Solutions Architect Associate images. A matching
audit hash identifies the reference, not necessarily the selected PNG.

The 22 newly drawn PNGs cover Hugging Face (4), Neo4j (3), Redis (1),
Oracle (6) and AWS (8). Nineteen Google PNGs only move or proportionally
fit existing print. No new research entry is admitted. The separate course
generator draws six Hugging Face, six AWS and two HashiCorp pins and adjusts
the spacing on six Google and Google Cloud course faces.

### Provider symbols on original study pins

- [Hugging Face's brand page](https://huggingface.co/brand) offers its
  [standalone hugging symbol](https://huggingface.co/datasets/huggingface/brand-assets/resolve/233827f481bf0f0f413795f1f3cd1b131f77e55a/hf-logo.svg)
  for projects. The six course fronts include that complete vector. The four
  credential illustrations use its 512 x 512 transparent Edge rendering.
  Both open hands, eyes and smile stay visible, with the topic drawn below.
  This identifies Hugging Face; no certificate or endorsement is implied.
- The requested orange cloud matches the earlier high-resolution,
  user-supplied `provider-aws-user-reference.png` without the black canvas.
  The PNG studies preserve the complete painted cloud, lowercase letters and
  smile. `site/course-brand/aws-cloud.svg` follows the same outline, white
  interior, lettering and two orange smile contours for course illustrations.
  It is a local rendering of the supplied reference, not a new issuer badge
  or independently authenticated logo download. AWS retains its marks.
- `course_badges.INLINE_MARKS` pins each permitted provider and shape to
  its local identity source and SHA-256. No remote images, web fonts,
  scripts or credential images are fetched to construct the faces. The
  original case logos are unchanged.

For `provider-study-png-v2`, `generation.operation` is `redraw` or `inset`.
`source_sha256` covers the LF-normalized recipe, `identity_mark` binds any
additional raster input, and `sha256` covers the selected PNG. `previous_raster`
identifies the prior Git blob and its native atlas crop. The older
`supersedes` and `replaces` records stay intact. For an inset, use the prior
print as the input, not the adjusted output: a second pass would move the
same text twice. The Git history tests compare the actual alpha on both
sides and reject changes to protected references.

## January 2, 2027 - Azure study faces

The 19 Applied Skills now use individually rendered `azure-study-png-v2`
masters, not new crops of the previous sheet. Each has the same transparent
432 x 456 shield. The heading and curved title use Segoe UI Bold; the
spaced `STUDY` line uses Segoe UI Regular. These were visual matches to the
letter outlines in the official Expert reference, not font metadata recovered
from that SVG. The complete credential name stays outside the drawing.

`source_sha256` identifies the LF-normalized `site/tools/render_azure_study.py`
source. `sha256` identifies the final PNG. Under `supersedes`, the earlier
PNG path, Git revision, hash and sheet coordinates identify the version that
was replaced. `replaces` still holds the original shared Learn reference.
Neither artwork revision changes the credential, issuer status or saved record.
The 31 Azure certification references are unchanged.

## December 17 unique Applied Skills selection

All nineteen Microsoft Applied Skills now use distinct blue-enamel, silver-bezel
PNG study shields with topic-specific icons and short titles. They are original
illustrations, not official Microsoft badge artwork, certification tiers or
proof of earning. There are no professional certification stars.

The current 193 live entries contain 59 issuer/supplied/shared references and
134 labelled study illustrations. The full 199-ID registry includes six
excluded research illustrations: 140 study PNGs in total. There are 191 selected
assets including the 19 unchanged provider marks.

Each replacement preserves its exact ID, individual official credential link,
native crop, generated-sheet hash and historical shared-reference record.
The old Microsoft Learn Applied Skills SVG remains unchanged as historical
evidence but is no longer selected. The new artwork disposition is unresolved
because these are not issuer images; credential active/retired status and
earned records are independent and unchanged.

All nineteen transparent crops were reviewed on light/dark backgrounds,
retaining white interiors and silver bezels. Actual public phone/dark and
desktop/light checks cover every badge in library, reader and collection;
three further library profiles preserve bounded residency, motion and records.
Feature77193df passes exact Pages49878018134 and70 matching public files.
The following dated sections describe their historical source cutoffs.

## December 16 credential-coverage follow-up

### Later artwork replacement

The owner subsequently requested realistic provider-themed images instead of
SVG fallbacks. All **121** selected study/research illustrations now use
individually generated, transparent **PNG** artwork: **115 live STUDY** badges
and six still-excluded RESEARCH entries. Brand-family palettes and distinct
sculpted topics inform the originals; these are not official issuer images.
All 78 existing issuer/supplied/shared records and 19 company marks are unchanged.

Each PNG retains the exact credential ID, unresolved issuer disposition,
generated-sheet hash, native silhouette crop and original historical record.
The 18 selected generated sheets and final dark-background contact sheet were
directly inspected. Fixed-grid cuts initially clipped neighboring rows;
whole-sheet connected silhouettes corrected that before qualification.
The final PNGs total 35,203,033 bytes. Nineteen disposable generation images
totaling 44,752,471 bytes were removed after individual-image verification.
The earlier enamel derivatives below describe the preceding source cutoff,
not the currently selected study artwork.

At that cutoff the catalogue had **193 live entries: 78 issuer/supplied or explicitly
shared references and 115 labelled STUDY fallbacks**. The complete registry
retains 199 exact IDs, including six excluded research records. There are 173
selected assets, including 19 company marks.

Five newly researched Claude professional certifications have independent
guides and original STUDY derivatives. These preserve the existing enamel
geometry, with hash-bound `derived_from` provenance instead of claiming the
new files existed in a historical commit. They are not issuer artwork or proof
of earning. This closes a specific credential gap, not the incomplete Credly
inventory described below.

## December 14 issuer refresh

The 188 live entries now contain **28 named issuer/supplied references, 50 explicitly
shared Microsoft tier references and 110 labelled STUDY fallbacks**. The complete
registry also retains six excluded research records. Sixteen newly selected exact
images cover GitHub (5), Databricks (5), Snowflake (4), IAPP (1) and OpenAI (1).
There are 168 selected image assets, including 19 company marks. An artwork
reference is not an earned credential or a general redistribution licence.

The following public listing responses were recorded before discovery of
[Credly's automated-collection restriction](https://info.credly.com/website-terms-of-service).
Further automated collection stopped. Newly acquired Credly candidates remain
review-only rather than being silently published.

| Issuer badge listing | Recorded pages | Observed rows |
| --- | ---: | ---: |
| Microsoft | 2 | 57 |
| AWS | 5 | 202 |
| Google Cloud | 5 | 221 |
| Anthropic | 1 | 10 |
| OpenAI | 1 | 1 |
| IBM | 61 | 2,923 |
| IBM SkillsBuild | 3 | 131 |
| Linux Foundation | 42 | 2,000 |
| Red Hat | 13 | 587 |
| Cisco | 11 | 500 |
| CompTIA | 2 | 54 |

These are observed listing rows, **not all cleared artwork**. Linux Foundation
returned one duplicate, leaving 1,999 unique IDs. HashiCorp's supplied directory
returned 404; this is not evidence that it issues no badges. Oracle's collection
index and its one child were exhausted, including terminal empty-page probes;
the three Primavera awards do not establish OCI 2026 badge identities.

Google/AWS/Coursera research records 34 page responses across ten named listings,
including the relevant Google child collections. The technical-provider pass
records 144 root-listing responses; **69 discovered child collections remain
unfinished**, including Red Hat's explicitly supplied professional-certification
collection. Overall all-link/all-page coverage is therefore **incomplete**, not
silently inferred from the completed issuer roots. Microsoft Learn separately
returned all 76 certification cards over three pages (30 + 30 + 16).

Other explicit holds include AWS/ISC2 issuer-use restrictions, exact-edition or
title mismatches, and the ISACA AAISM SVG's HTTP 403. Generic Google programme/
product artwork was not substituted for named credential badges. Detailed page
ranges, response hashes, identity findings and holds are retained in
`credential-dispositions.json`; only registry-selected files enter the website.

## Offline interface

`site/data/badge-artwork.json` uses `schema_version: 2`. Its `badges` mapping is keyed
by **stable catalogue credential ID**, never by guide directory. Credentials
sharing a guide remain independent records and may have different artwork.

Each record contains:

- `status`: `verified` (exact record/source binding and documented local display basis),
  `unresolved` (identity, image, silhouette or reuse permission incomplete), or
  `no-badge` (affirmative issuer evidence that no badge exists).
- `kind`: `issuer-art`, `user-supplied`, `study-fallback`, or `unavailable`.
- `asset`: flat local `site/badges/<filename>.svg|png|webp`, or `null` for unavailable
  artwork. No remote runtime images or nested paths.
- `source_url`: public credential/template source, not an individual's award.
- `label`: accessible identity, provenance and limitation description.

`verified` is **reference/artwork review**, not an earned credential, unique
credential-specific design, exam-version equivalence or a legal opinion.
`study-fallback` retains `status: unresolved` and its original
`issuer_artwork_label`/`issuer_artwork_source_url`: permission to reuse our original
illustration does not resolve issuer identity or public-display rights.
The canonical fallback filename is **`asset`**, not a separate `fallback_asset`.
Both `.pin-art` and `.pin-silhouette` use that selected asset. Enumerate displayable
records by their validated kind/asset, not `status == verified`: that filter would
silently lose the unresolved study fallbacks. Live fallback pins/cards have visible
`.artwork-fallback-label` text; shared Microsoft references use `.artwork-reference-label`.
Exact named issuer images and supplied references remain separate from those shared tiers.
Applied Skills pins visibly retain each distinctive credential name, removing only
the common `Microsoft Applied Skills:` prefix. Names wrap without truncation;
study/reference disclosure remains separate from the name. Other pin exam-code captions,
stable IDs, full inspector titles and source links are unchanged.
For an immutable freeze, select every non-null `asset` from both `badges` and
`providers`, including unresolved study fallbacks and the six excluded research
records. The distinct selected paths exactly equal `provenance.json`'s `assets` keys.
Do not glob private review files or filter that allowlist by `verified`.
Official Microsoft shared references carry `shared_reference`, `reference_tier`
and their exact `credential_source_url`, with visible shared-tier labels.
`providers` is a separate mapping keyed by display provider name. Each entry
has kind `provider-identity` or explicitly qualified `user-supplied`. Its logo
links to the documented artwork source or company identification page.
If logo reuse is unresolved, the header contains an ordinary company name, not
a fabricated monogram plaque.

`provenance.json` records original/source hashes, local asset hashes, dimensions,
transformations, ownership, permission basis and the exact `credential_ids` or
`provider_names` allowed to reuse an asset. A shared folder, similar title or
publicly accessible image never grants broader reuse.

## Shape and rendering

Both the empty recess and earned pin use the **same actual artwork alpha**, with
identical centred `contain` scaling and aligned bounds. There is no generic
circle or rounded-square placeholder, rotation or newly added backing.
Internal white regions remain opaque. SVG artwork stays byte-identical.

For the explicitly supplied AZ-400 and AZ-900 raster references, only edge-connected
near-white/transparent background was removed and the alpha bounds cropped.
No dilation, extra cutline or internal-white removal was applied. This is
user-supplied reference art, not independently licensed issuer art.
The earlier AZ-900 cutline derivative was rejected. The newly supplied original
`copilot-image-db04dc.png` is now used to rebuild the real silhouette.
The supplied AWS cloud/orange reference stays byte-identical, including native
alpha and internal whites; it is not labelled as an independently official download.

The user's later instruction, “if artwork is not available for a given badge then
default it to the one you created”, explicitly supersedes the earlier no-fallback
choice. Original `enamel-v1` STUDY/RESEARCH designs are restored byte-identically
from commit `843fc628c846f03e79b17fcf5263c68954c06d2a`. They are visibly labelled
**STUDY fallback · not issuer art**; details retain the independent unresolved
issuer source/identity/rights. Shared-guide face aliases may refer to an older
edition and are not successor certification/exam-code claims. Each stable
credential ID has a separately scoped record, even when a design is reused.
Their real alpha, including the original decorative rim, defines the recess too.
Storage IDs, Web Locks, show-all browsing and memory-only demo isolation are unchanged.

## Historical source choices before the issuer-directory refresh

- **Official Microsoft Learn:** at the earlier shared-reference milestone, all fifty exact Microsoft-family credential pages returned
  HTTP200 and publish unchanged official fundamentals/associate/expert/specialty
  or Applied Skills
  SVGs. The two retired guides link to their actual named certification pages;
  no successor redirect or name equivalence is inferred. These are explicitly
  **shared tier references**, not uniquely named badges. Image and page URLs/hashes
  and scoped user-requested reference display are recorded separately from broad
  Microsoft redistribution rights, which are not established.
  The fifty records comprise31 certification references and19 Applied Skills.
  The product=Azure inventory independently maps44 awards plus five non-award exam
  rows; historical/out-of-facet records remain separate. Applied Skills pages use
  `applied-skill.svg?branch=main`; the query-free original was separately fetched
  and matched byte-for-byte before becoming the canonical local source.
  AI500's expert header is distinguished from related associate/exam cards.
  AI200/AI103 now use separate guide folders without changing stable IDs.
- **Four supplied sheets:** eleven exact current credential names matched. Nine
  native-resolution crops were reviewed; the two larger prior AZ900/AZ400 supplied
  originals were initially retained. The later Learn preference supersedes all
  Azure crops at runtime, retaining their receipts as historical supplied-reference
  evidence. AWS Cloud Practitioner and Solutions Architect Associate remain
  supplied references. The latter is only64×73 pixels; it is not upscaled into a
  supposed high-resolution source. Edge-connected near-white removal preserves
  enclosed whites; native-alpha crops retain the badge-centred component and remove
  disjoint neighboring fragments. The AI Engineer selection-contaminated source
  was rejected for the clean small third-sheet image. No old exam-only badge,
  Azure Data Engineer/Fabric successor substitution or Salesforce credential was added.
- **AWS/Google issuer organisations:** five public template-listing pages each
  yielded202 AWS and221 Google templates, without recipient/account access.
  All ten AWS and fourteen Google Cloud certifications plus five other Google
  Cloud certificate IDs have exact named source bindings. Nine Google listing
  image URLs differ from previously inspected historical templates; these new
  rasters are not visually cleared or silently equated to older artwork.
  Source visibility does not grant redistribution. Eight AWS records retain
  original fallbacks, two use the separate supplied crops; the nineteen Google
  records retain original fallbacks pending applicable display scope.

## Coverage and limits — 2026-12-13

- 194 stable credential IDs: 188 released live entries and six excluded research IDs.
  All188 guide identities are now unique. Reference-artwork review is not independent
  learner/exam-course acceptance of the newly authored Azure candidates.
- Ten existing issuer programme images retain their documented narrow display
  scope: eight Linux Foundation/CNCF credential marks, MongoDB Associate Developer
  and unversioned FinOps Practitioner. These are not all current award designs;
  FinOps's image does not establish its 2026 edition.
- Current194-ID runtime:62 references (50 official shared Microsoft references,
  ten existing scoped issuer images and two supplied AWS crops),132 explicitly
  requested study fallback records, and zero unsupported no-badge claims.
  The188 live cards/pins comprise62 references and126 study fallbacks; six excluded
  research IDs stay excluded.168 unique allowlisted assets comprise132 original
  SVGs,17 reference assets and19 provider marks. Thirty-four source-catalogued
  Microsoft records were reconciled; no uncatalogued artwork/credential was admitted.
- 19 provider images: seven previously reviewed identities (GitHub, Google,
  Hugging Face, Linux Foundation/CNCF, MongoDB, OpenAI and Redis), the explicit
  supplied AWS reference, and ten unchanged Simple Icons contributor marks:
  Anthropic, Cisco, CompTIA, Databricks, HashiCorp, ISC2, Neo4j, NVIDIA, Red Hat
  and Snowflake, plus the official Azure-A product icon. These are provider
  identities, not credential badge substitutes.
- Azure's unchanged `10018-icon-service-Azure-A.svg` is from Microsoft's official
  V25 architecture-icon archive, not the earlier third-party candidate.
  [Official icon terms](https://learn.microsoft.com/en-us/azure/architecture/icons/)
  explicitly permit copying, distributing and displaying icons in architectural
  diagrams, training materials or documentation. This Azure header identifies the
  product beside its name within independent training documentation. Do not crop,
  flip, rotate, distort or use it as our product identity. No broad Microsoft
  corporate-logo licence, certification or endorsement is implied.
- Simple Icons SVG contributions are CC0-1.0, with immutable source/hash
  attribution in `provenance.json`. CC0 does not license trademarks or clear
  third-party rights. They are used non-prominently for independent educational
  company identification, with no issuer-download, affiliation or earning claim.
  Seven remaining company-mark cases retain plain company names.
  [IBM's official policy](https://www.ibm.com/legal/copyright-trademark) limits
  logos to express written permission/licence and explicitly excludes logos from
  text-only fair use. [Oracle's official policy](https://www.oracle.com/legal/logos/)
  requires written authorization for its corporate logo/O Tag, even for partners.
  Neither authorization is available here; existing third-party candidate assets
  do not override these restrictions. Cloud Security Alliance, FinOps Foundation,
  IAPP, ISACA and The Open Group still lack a verified appropriately scoped
  corporate mark. No accounts, authorization requests or restricted downloads
  were attempted.
- `credential-dispositions.json` records completed source investigations for all
  the original160 IDs, with34 new exact Microsoft shared-reference/page dispositions,
  not194 unique badge designs or licences. Integration inspected112 original
  candidate image files: 92 initial files, six historical Microsoft originals and
  twelve public GROUP badge designs, plus one direct issuer-bound Databricks ML
  image and the stronger Coursera IT Automation v1 original. These are file
  counts, not unique credentials; supplied references are separately qualified.
  Five Microsoft tier images were rejected under the earlier unique-art choice,
  superseded by the explicit shared-tier preference above; three Hugging Face originals
  are certificates, not badge graphics.
- Historical Microsoft originals identify the actual credentials, including
  DevOps Engineer Expert; generic current Expert art is not an AZ-400 substitute.
  Seven exact issuer-page bindings separately document shared Microsoft emblems.
  Shared art is neither unique credential artwork nor proof no distinct badge exists.
- Databricks, Snowflake, Google Play and excluded Confluent designs come from public GROUP
  `badge_design.rasterized_content_url`, not certificate backgrounds or recipients.
  Stable public group/API sources and original hashes are recorded; transient
  signed raster URLs are not persisted. A direct issuer-bound Machine Learning
  Associate image was located, but visibly says Machine Learning Engineer
  Associate; no rename or title equivalence is inferred. That title discrepancy
  and IAPP AIGP's original image remain unresolved. Google Play's public metadata
  API succeeded independently without recipient/account access; a researcher's
  separate HTML403 was not retried or bypassed. IT Automation v1 source identity
  is stronger than the old Canvas mapping, but current-version/credit equivalence
  and display permission remain qualified.
- Remaining public credential candidates stay local review-only until independent display scope is
  established; identity review and rights are separate. AWS's certification agreement limits badge use to
  certified earners indicating their status; public image URLs do not grant
  this product permission. This is separate from the explicitly supplied AWS
  header reference, now installed unchanged under the user's ordinary supplied-image
  instruction without an invented general issuer licence. The current AWS
  architecture package's dark-square white wordmark is a different asset and was
  rejected as a substitute. Historical Simple Icons have official 2011 attribution,
  but their direct Commons SVG returned HTTP403; no pixels or permission inferred.
  No typed AWS substitute is displayed. Historical rejected-marker research remains
  archival; restored originals have a new explicit fallback-use record, not issuer approval.

Issuer images and provider logos link directly to their sources, retain their
aspect ratio and clear space, and do not imply sponsorship or endorsement.
The Linux Foundation trademark-link policy, MongoDB identification policy and
each provider's distinct conditions are recorded in `provenance.json`; none is
an unrestricted redistribution licence.

## Validation

Original candidates and contact sheets are local-only in Git-ignored
`site/badges/.review/`, outside `_site/` publication output. They are deliberately
not runtime assets, publishable licence evidence or private recipient awards.

```powershell
python site\tools\prepare_badges.py --check
python -m unittest discover -s tests -p test_badges.py
```

Maintenance commands are explicit and offline: `--restore-study-fallbacks` restores
only original Git blobs; `--install-supplied-sheets` reuses archived exact inputs;
`--install-microsoft-references` installs previously fetched/reviewed official
page bindings. Run them in that order when reproducing this iteration. Private
source-sheet originals are not copied into publication output.
The194-ID rehearsal freezes the admitted Azure slice plus selected assets into an
isolated Git fixture; root documentation and final publication remain parent-owned.
The three objective-source conflicts stay explicit: SQL migration guide6/page5,
Azure Monitor guide5/page6, Defender guide6/page7. The chat-app page's reference to
the retired Create an AI agent route is not made a current prerequisite.
Nine changed Google listing rasters are explicitly `not-displayed-pending-visual-and-reuse-review`
in `credential-dispositions.json`; their historical sources and original fallbacks
remain independent. None is admitted merely because a source URL changed.

Validation is offline and checks exact-ID coverage, safe local files, hashes and
documented reuse scope. It does not contact issuers, certify achievements,
purchase assets or establish missing permissions.
## Original course study artwork

The separate course set uses an authored silhouette and metal/enamel palette
per provider family, plus a short label and individually drawn topic glyph per
resource. `site/data/course-artwork.json` holds the editable designs. The site
builder generates the same SVG front for Home, Courses, and the course cases;
the case uses the provider palette for its brushed-metal reverse. These SVGs
do not belong to the issued credential artwork registry and never count as
earned records.

Each provider design links to a public visual reference. The face pairs
name lettering, provider-inspired geometry and an original topic drawing.
IIT Madras uses a circular maroon-and-gold medallion and a separately drawn
lamp rather than republishing the institute seal. IIT Kharagpur uses a blue
gear around a circuit tree and an open book. The provider imprint and subject
glyph occupy separate areas so the two drawings don't obscure each other.
Reference links document the visual source, not a general grant
of logo or seal rights. The scoped AWS and Hugging Face uses are described
above; the course artwork never represents issuer verification.

The AI development track reuses the existing provider cases when possible.
New designs include linked mint lobes for LangChain Academy, a rose-cut Q
for Qdrant and pink workflow nodes for n8n. A terminal field manual, stacked
lecture slides and a plotting grid distinguish the independent local-model,
Full Stack Deep Learning and Made With ML material. The front and back use
the same short topic label, not the full course title.

The six freeCodeCamp pins follow the supplied parenthesized flame silhouette.
The two tall curves and hollow flame are cut into the profile, not printed
inside another badge. Each subject has a colored inlay and one short word
on a separate navy plate. The plate also carries the raised clasp and stamp
on its reverse. The card carries the complete title and study-art disclosure.
The original white provider glyph remains unmodified in the case's About
panel, separate from the course illustrations. See the
[official style guide](https://design-style-guide.freecodecamp.org/),
the [supplied glyph](https://design-style-guide.freecodecamp.org/downloads/fcc_primary_small.svg)
and the [current mark guidance](https://design.freecodecamp.org/handbook/#brand).
The [source license](https://design.freecodecamp.org/license.txt) accompanies
the local copy and the build. No freeCodeCamp endorsement or issuance is implied.
