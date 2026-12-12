# Offline credential artwork

These are **programme illustrations and study-directory markers**, never earned
credentials. This library does not issue certifications, verify anyone's
achievements, or imply issuer sponsorship.

## Interface

`data/badge-artwork.json` has two required keys and an optional additive
`providers` mapping:

```json
{
  "schema_version": 1,
  "badges": {
    "Azure/AZ900": {
      "asset": "site/badges/azure-az900-sticker.png",
      "kind": "user-supplied",
      "source_url": "",
      "label": "User-supplied AZ-900 sticker (illustration; not an earned credential)"
    },
    "providers": {
      "GitHub": {
        "asset": "site/badges/provider-github.svg",
        "kind": "provider-identity",
        "source_url": "https://github.com/",
        "label": "Official GitHub logo; independent teaching material, no endorsement."
      }
    }
  }
}
```

Keys are case-sensitive, forward-slash repository-relative **credential directory
paths**, without `/README.md`. Values have exactly four fields:

- `asset`: a flat, local `site/badges/<filename>` SVG/PNG path. No remote runtime
  dependency or embedded remote fonts/images.
- `kind`: `issuer-art`, `user-supplied`, or `original-marker`. Never call a marker
  an official badge. A real issuer illustration is still **not proof of earning**.
- `source_url`: the relevant first-party programme page, not an individual
  learner's award. For original markers it supports the credential's identity,
  **not** the marker design or permission to copy an issuer logo. The local
  user-supplied image has no verified public source, so its URL is intentionally
  empty, rather than fabricated or a private filesystem path.
- `label`: accessible provenance/disclaimer text, including excluded-research and
  shared historical/current directory qualifications where applicable.

`providers` uses exact display-case keys, not directory paths. Its entries have
the same four fields, with **kind exactly `provider-identity`**. Google includes
all Google roadmap lanes; `Linux Foundation / CNCF` is one exact display key.
An identity logo is neither a credential illustration nor proof of earning.
Missing identities require ordinary provider-name typography, explicitly not an
invented company logo; there is no fallback-logo asset masquerading as official.

A renderer can copy the flat files to `assets/badges/<filename>` without changing
the registry. **Issuer-art images must link directly to their `source_url`** under
the permission described below; a surrounding roadmap link is not a substitute.
Keep the label/disclosure visible or otherwise accessible. Preserve artwork aspect
ratio and clear space. Registry presence does not admit a research guide.

## Verified coverage — December 13, 2026

- **154 admitted records / 152 distinct admitted credential directories.**
- **Six additional excluded research directories**, individually marked and
  included only for complete artwork coverage: Confluent Developer/Administrator,
  OCI Data Science Professional, Associate Google Workspace Administrator,
  Google Cloud Engineering Certificate, and Advanced Omnichannel.
- **158 credential entries and 165 local image files** across 30 directory
  families, including seven separate provider identity assets.
- **Ten verified issuer-art images**: CKA, CKAD, CKS, KCNA, KCSA, KCA, OTCA,
  CNPE, MongoDB Associate Developer and unversioned FinOps Practitioner.
  This is **10/152 admitted directories (6.6%)**, not 158 official badges.
  FinOps is authentic undated programme art, **not a verified 2026 issue design**.
- **One user-supplied AZ-900 illustration**, not counted as independently verified
  issuer art.
- **147 original geometric enamel/sticker emblems**: 141 admitted directories
  and six research directories. Faces explicitly say `STUDY` (or `RESEARCH`)
  and `NOT ISSUED`; accessible descriptions retain
  `ORIGINAL MARKER · NOT AN ISSUED AWARD`.
- Azure/AZ204 and Azure/AI102 each deliberately have one marker covering their
  historical/current successor records, not a misleading single official award.
- **Seven verified provider identities / 26 cases (26.9%)**: GitHub, Google,
  Hugging Face, Linux Foundation / CNCF, MongoDB, OpenAI and Redis. These do not
  inflate credential-art coverage.

### Original enamel designs — not issuer awards

The original-only `enamel-v1` iteration replaces miniature document/cover layouts.
It uses transparent die-cut contours, a narrow cream cutline, metallic rims,
two-tone enamel, restrained highlights and original generic line motifs.
Provider profiles have distinct combinations of silhouette, material and palette:
for example cobalt/ice kites, copper/teal orbital seals, graphite/lilac tickets,
forest/brass octagons, pearl/jade petals and ochre scalloped flowers.
These are newly drawn study emblems, not traced logos or recreated official badge
trade dress. No copyrighted characters, issuer logos, award laurels, achievement
checkmarks or invented certification titles are incorporated.

The face contains only one/two bold short lines plus its study/not-issued status:

- **14 directories** use exact catalogue `exam` fields. Shared historical/current
  Azure paths display **both** `AZ-204 / AI-200` or `AI-102 / AI-103`, never silently
  relabel just the successor or assert the two credentials are equivalent.
- **133 directories** use explicitly reviewed descriptive aliases derived from
  catalogue names and roadmap identities, such as `CLOUD / ENG`, `AI / FLUENCY`,
  `AGENTS / COURSE` or `TERRA / 004`. These are **not invented official exam codes**.
  The full authoritative titles remain in registry labels and accessible SVG
  titles, not paragraphs on the pin face.
- Face labels have at most seven characters per line. Lettering is bounded so
  platform font metrics cannot overflow; main font size is at least 40 source
  units on a 256-square canvas. At **132px**, this is at least 20.6px main type;
  the explicit 17-unit study/not-issued caption is approximately 8.8px.
- Missing aliases and overlong codes fail closed instead of wrapping/truncating
  an arbitrary directory name into another tiny document.

Eight representative designs were rendered and actually inspected at **132×132
device pixels, DPR1**, on both dark and light backgrounds before bulk expansion.
This caught overflowing word labels and cramped pointed-top captions; width and
clearance corrections were applied. All 147 originals were subsequently rendered
at 132px and visually reviewed, plus all 24 profile representatives on a light
background. Every text-ink bounding rectangle fits inside its enamel contour and
every image has transparent canvas corners. Local browser/contact-sheet checks are development
validation only, not a Playwright/Edge dependency for CI or the published site.
The ten issuer images, supplied sticker and seven provider identities
(**18 files**) remain byte-identical across this original-only iteration.

### Official images and permission boundary

The eight original SVG byte streams come from the **official CNCF artwork
repository**, pinned at
[`2ccc6e6ad8d78c6c7bd10cd49dc64565c5d31995`](https://github.com/cncf/artwork/tree/2ccc6e6ad8d78c6c7bd10cd49dc64565c5d31995).
`provenance.json` records exact download URLs, hashes and source pages.

The [repository's policy](https://github.com/cncf/artwork/blob/2ccc6e6ad8d78c6c7bd10cd49dc64565c5d31995/LICENSE.md)
points to the [Linux Foundation trademark policy](https://www.linuxfoundation.org/legal/trademark-usage).
That policy permits official, unmodified logos **as links to the applicable project
or a relevant Linux Foundation page**, with non-misleading representation. This is
the narrow basis used here, **not an unrestricted redistribution licence**.
Do not crop, recolour, add cutlines to, overlay or distort these issuer assets.
Relevant marks belong to The Linux Foundation and the Cloud Native Computing
Foundation. This site is not sponsored, endorsed or certified by them.
The policy document's CC-BY licence must not be confused with an artwork licence.

MongoDB's exact badge comes from its own authorised Credly organisation template.
Its [trademark standards](https://www.mongodb.com/legal/trademark-usage-guidelines)
permit unchanged accurate identification of MongoDB products/services with
attribution and no endorsement. That narrow programme-identification use is
recorded separately; it never certifies this website or its reader.

FinOps's unversioned badge comes from The Linux Foundation's exact organisation
template, not an individual's award. The
[LF Projects policy](https://lfprojects.org/policies/trademark-policy/) lists
FinOps marks and permits official unchanged logo hyperlinks to the project home
page. The image therefore links directly to `https://www.finops.org/`.
Its undated design does not establish current annual artwork, exam availability,
prices or eligibility; the existing unverified catalogue status is untouched.

### Provider identities and renderer obligations

Every asset below has **kind `provider-identity`** and the registry path shown.
The renderer copies only these referenced, approved local assets.

| Exact provider key | Asset |
| --- | --- |
| `GitHub` | `site/badges/provider-github.svg` |
| `Google` | `site/badges/provider-google.png` |
| `Hugging Face` | `site/badges/provider-hugging-face.svg` |
| `Linux Foundation / CNCF` | `site/badges/provider-cncf.svg` |
| `MongoDB` | `site/badges/provider-mongodb.png` |
| `OpenAI` | `site/badges/provider-openai.svg` |
| `Redis` | `site/badges/provider-redis.svg` |

Use the exact source hyperlinks, contained/full aspect ratio and clear white
background; no recolouring, cropping, skew, overlay or cutline treatment.
Retain all label/disclaimer/attribution text visibly in an accessible disclosure.

- Google: narrow **classroom teaching material**, not marketing/business, exception;
  unchanged full-colour logo on white/black with at least **one G-width clear space
  on every side**. The integrating renderer reserves at least 25% of image width
  per side on desktop and 31.6% on mobile. Reassess permission if the site becomes
  commercial/promotional. Corporate identity permission does not license Google
  certification badges.
- GitHub and CNCF: official unchanged logo **hyperlinks** to their respective home
  pages; preserve supplied clear space, no endorsement or conformance claim.
- Hugging Face: official brand page publishes its assets for use in projects;
  the clean dataset source is retained, never its signed CDN redirect.
- MongoDB: preserve the registered notice and attribution to MongoDB, Inc.
- OpenAI: official header wordmark, not Blossom as primary branding; less prominent
  than this site's identity, service identification only, acknowledge ownership.
- Redis: current red official header wordmark, informational use under its
  trademark policy. On each page retain: **Redis is a registered trademark of
  Redis Ltd. Any rights therein are reserved to Redis Ltd.**

Per-asset provenance includes exact download/member URLs, hashes, transformations
(including unchanged inline SVG extraction where applicable), owners and scoped
conditions. No provider logo was repurposed as a credential badge.

### AZ-900 sticker

The user supplied a 400×240 PNG and explicitly requested transparent sticker
treatment. It was processed **locally**, never uploaded:

1. Flood-fill **only edge-connected near-white/transparent pixels** to transparent.
2. Preserve enclosed white face/banner/star regions; no global white removal.
3. Tight-crop the foreground; add a four-pixel white cutline and two-pixel clear
   margin. Output: **237×245 RGBA PNG**, with transparent corners.

The source hash and processing description are recorded without a private source
path. User authorization covers this local transformation; it is not represented
as independent authentication or a blanket Microsoft trademark licence. No
personal achievement, certificate or verification metadata was added.

## Research and limitations

`provenance.json` contains **provider-specific findings for every directory family**,
first-party references, the five exact IBM/Cisco authorised Credly template image
URLs inspected but not copied, and Snowflake's first-party exposed image candidate.
Research distinguishes authentic image discovery from permission to redistribute.
`source-review.json` records actual first-party artwork discovery for ten priority
families. `rights-review.json` records a distinct logo/art decision, attempted
sources and remaining restrictions for **all 26 admitted display-case brands**.
No full terms bodies, private source paths, accounts or signed URLs are retained.

Important findings:

- IBM SkillsBuild and Cisco: exact official Credly **organisation template pages**
  expose matching artwork. Public availability alone did not establish general
  library redistribution permission; local originals are used instead.
- AWS, Google Cloud/Education/Skillshop, Oracle, CompTIA, ISC2 and Confluent:
  certification/logo policies describe earned/authorized use or explicit
  restrictions. No claim that a public image URL overrides those restrictions.
- GitHub: current official guidance says new Credly issuance ended July 1, 2025.
  Legacy images were not assumed to be the current five award designs.
- Databricks/IAPP/OpenAI Academy: official material identifies Accredible-related
  credentials. Unverified third-party Credly claims were not substituted.
- Google Career/Skills, Redis, Hugging Face and Anthropic: course completion and
  professional certification are different. No named certificate, template
  facsimile or unrelated professional award is used as generic programme art.
- Neo4j/Redis: similarly named badges by different issuers were rejected.
- NVIDIA and Red Hat: full logo policies require written authorisation, not
  simply public availability. Oracle also explicitly prohibits redistribution
  of website materials. Databricks's full terms allow personal/internal
  downloads, not public redistribution; its real GenAI badge URL is recorded,
  not copied.
- Microsoft: full Learn terms explicitly restrict copying logos/graphics/images.
  Generic fundamentals/associate/expert images are not exam-specific. Architecture
  icons have a distinct documentation/training grant, not permission to copy
  arbitrary certification art.
- IBM: full policy excludes logos from text-only fair use and requires
  permission/licence. AWS's full trademark policy similarly limits its fair-use
  clause to text; customer/partner logo entitlement was not established.
- HashiCorp: the full policy fetch was rate-limited (429); indexed project-logo
  guidance is not portrayed as full-text review or a certification-art grant.
- Snowflake, CSA, IAPP, ISACA and TOGAF: specific exact-art/corporate identity reuse
  permission remained unverified. Their ledgers distinguish that uncertainty
  from explicit prohibitions; missing art is not evidence that no artwork exists.

This is not a finding that other issuers lack artwork or that every educational
use is forbidden. Some policy evidence is from indexed first-party search results,
not full legal review. Permission for this public library was simply not established
for those graphics. Follow-up review improved coverage by two real badge images
and seven identities, **not a substantial across-issuer certification-art solution**.
Broader coverage still needs appropriate issuer permissions; it must not be
manufactured from HTTP200 responses or mismatched awards.
The ledger preserves candidates and boundaries for later
review instead of pretending markers are official. No learner accounts,
credentials, personal awards, copyrighted character/Pokemon artwork, downloaded
private material or remote runtime asset requests are involved.

## Maintenance and tests

**CI dependency:** `Pillow==12.2.0` is the validated additional package.
Both `prepare_badges.py --check` and `test_badges.py` import Pillow for raster
inspection/sticker tests; a Markdown-only site environment is **not sufficient**.
Validated with **Python 3.13.14 and Pillow 12.2.0**, with 15 focused tests passing.
Pillow 12.2.0 declares Python `>=3.10`; earlier Python/Pillow combinations were
not tested, so no lower supported Pillow version is asserted. Everything else
uses the standard library. Static published pages need no Pillow or Python.
No shared dependency manifest was edited by this asset package.

```powershell
python tools\prepare_badges.py --check
python -m unittest discover -s tests -p test_badges.py
```

Offline regeneration of markers and the registry:

```powershell
python tools\prepare_badges.py
```

After deliberately changing/reviewing original designs, regenerate them and
refresh **only original-marker** provenance hashes:

```powershell
python tools\prepare_badges.py --refresh-originals
```

This refuses to rebaseline changed issuer, supplied or provider assets, and cannot
be combined with `--fetch-issuer`, `--az900-input` or `--check`. Their preservation
is intentional, not inferred from a green image-format check. Original provenance
records include their profile, shape, motif, face lines and label-source basis.
Preserve checked-out asset bytes; newline normalization of hash-verified SVGs is
not harmless. The repository owner maintains the root checkout attributes.

Explicit maintenance-only fetch: `--fetch-issuer` retrieves only the eight fixed
revision SVGs, at most **2 MiB per file**, with a 30-second per-request timeout,
content-type and SVG validation. No scraping/download loop over all issuers.
`--az900-input "<local-image.png>"` optionally regenerates the supplied sticker;
the original input is not required for checks or site use. Neither option is
permitted with `--check`.

Changing the release inventory, artwork, source or permission decision requires
reviewing/updating the provenance records and SHA-256 hashes, not merely
regenerating files. `approved_badges` and `approved_providers` in the provenance
ledger are the reviewed deterministic additions consumed by the offline generator;
it never auto-discovers or approves new issuers. `--check` requires exactly the
union of badge and provider references on disk and in the hash ledger.
Tests check exact admitted/excluded coverage, short non-document faces, shared successor
directories, all local image bytes/provenance, SVG safety and transparent sticker
geometry/internal whites. **No build, CSS, JS, catalogue or teaching-document edits
are part of this asset package.**

## Public-safety audit

The final owned package was checked for absolute machine/user/temp paths,
UNC/filesystem URLs, private/local/internal hosts, IP endpoints, signed/authenticated
URLs and common secret/private-key patterns: **no findings**. Only clean public
programme/template/policy URLs are persisted. Research notes summarise decisions,
not copied terms bodies. The supplied-image input is only a CLI parameter;
provenance says user supplied and records hashes/processing, never its private path.
All five PNGs were decoded and metadata inspected: no personal text/EXIF/location
metadata; the supplied sticker has no metadata at all. SVGs are parsed and checked
for embedded/active/external content. Dummy reserved-domain credential strings in
negative tests are deliberate rejection fixtures, not real credentials.
