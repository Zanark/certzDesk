# Exact credential artwork

Artwork illustrates a specific credential, never proves earning or issuer
verification. No invented study badges or substitute company logos are used.

## Offline interface

`data/badge-artwork.json` uses `schema_version: 2`. Its `badges` mapping is keyed
by **stable catalogue credential ID**, never by guide directory. Credentials
sharing a guide remain independent records and may have different artwork.

Each record contains:

- `status`: `verified` (exact record/source binding and documented local display basis),
  `unresolved` (identity, image, silhouette or reuse permission incomplete), or
  `no-badge` (affirmative issuer evidence that no badge exists).
- `kind`: `issuer-art`, `user-supplied`, or `unavailable`.
- `asset`: flat local `site/badges/<filename>.svg|png|webp`, or `null` for unavailable
  artwork. No remote runtime images, nested paths or generated replacements.
- `source_url`: public credential/template source, not an individual's award.
- `label`: accessible identity, provenance and limitation description.

`verified` is **artwork review**, not an earned credential or a legal opinion.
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
circle, rounded-square cutout, rotation, added metal border or opaque backing.
Internal white regions remain opaque. SVG artwork stays byte-identical.

For the explicitly supplied AZ-400 and AZ-900 raster references, only edge-connected
near-white/transparent background was removed and the alpha bounds cropped.
No dilation, extra cutline or internal-white removal was applied. This is
user-supplied reference art, not independently licensed issuer art.
The earlier AZ-900 cutline derivative was rejected. The newly supplied original
`copilot-image-db04dc.png` is now used to rebuild the real silhouette.
The supplied AWS cloud/orange reference stays byte-identical, including native
alpha and internal whites; it is not labelled as an independently official download.

Unavailable sticker stages say only **Artwork unavailable**, with the reason in
the title/existing inspector. They have neither an image nor a made-up recess. Users may
still record that credential locally; collection storage IDs, Web Locks and
memory-only tutorial isolation are unchanged.

## Coverage and limits — 2026-12-13

- 160 stable credential IDs: 154 reviewed entries and six excluded research IDs.
- Ten existing issuer programme images retain their documented narrow display
  scope: eight Linux Foundation/CNCF credential marks, MongoDB Associate Developer
  and unversioned FinOps Practitioner. These are not all current award designs;
  FinOps's image does not establish its 2026 edition.
- Two supplied references, AZ-400 and AZ-900: 12 credential images in the bounded
  runtime subset, with 148 unavailable records. Source identity and reuse are
  separate dispositions; no unsupported
  assertion that an unresolved credential has no badge.
- 18 provider images: seven previously reviewed identities (GitHub, Google,
  Hugging Face, Linux Foundation/CNCF, MongoDB, OpenAI and Redis), the explicit
  supplied AWS reference, and ten unchanged Simple Icons contributor marks:
  Anthropic, Cisco, CompTIA, Databricks, HashiCorp, ISC2, Neo4j, NVIDIA, Red Hat
  and Snowflake. These are company marks, not credential badge substitutes.
- Simple Icons SVG contributions are CC0-1.0, with immutable source/hash
  attribution in `provenance.json`. CC0 does not license trademarks or clear
  third-party rights. They are used non-prominently for independent educational
  company identification, with no issuer-download, affiliation or earning claim.
  Eight remaining company-mark cases retain plain company names. Three have
  separately recorded upstream candidates; identity review and brand scope
  remain open, not falsely labelled missing imagery or invented permission.
- `credential-dispositions.json` records completed source investigations for all
  160 IDs, not 160 resolved images or licences. Integration inspected 112 original
  candidate image files: 92 initial files, six historical Microsoft originals and
  twelve public GROUP badge designs, plus one direct issuer-bound Databricks ML
  image and the stronger Coursera IT Automation v1 original. These are file
  counts, not unique credentials; supplied references are separately qualified.
  Five current Microsoft tier images were rejected; three Hugging Face originals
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
  No typed AWS substitute is displayed. Historical rejected-marker research in
  provenance is explicitly archival, not current artwork or permission approval.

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
python tools\prepare_badges.py --check
python -m unittest discover -s tests -p test_badges.py
```

Validation is offline and checks exact-ID coverage, safe local files, hashes and
documented reuse scope. It does not contact issuers, certify achievements,
purchase assets or establish missing permissions.
