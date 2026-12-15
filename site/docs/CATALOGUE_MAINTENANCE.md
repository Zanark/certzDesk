# Maintain the catalogue without publishing unfinished research

[Catalogue](../../certz/catalogue/README.md) | [Pricing rules](PRICING.md) | [Coverage](COVERAGE.md)

The provider folders contain the teaching. Their `catalogue.json` files carry
structured identity, status, fee, waiver, prerequisite, and renewal evidence.
The new-only 2027 batch keeps its seven records in
[`certz/2027/catalogue.json`](../../certz/2027/catalogue.json), not duplicated into provider
manifests. Provider hubs link that supplement. Keep one canonical record per
credential ID; moving it later must remove the old record in the same change.
The [frozen FX snapshot](../data/fx-reference.json) supplies the dated INR
conversion. Neither a manifest nor a passing script proves its claims true.

## Release a coherent reviewed batch

1. Finish each credential's README, ROADMAP, and SOURCES. Verify official
   availability, syllabus, fees, mandatory extras, and waiver conditions.
2. Obtain separate critic and topic-naive reviews. Repair blocking findings
   and re-review the changed teaching, costs, answers, and affected navigation.
3. Add only cleared provider manifest paths to
   [the release list](../data/catalogue-release.json). Keep already published
   routes; do not silently drop the original Azure collection when generating
   the first expanded table.
4. Generate the table, check its reader-visible meaning, and update the
   [catalogue README's](../../certz/catalogue/README.md) introductory counts/provider navigation
   to match the actual batch. The root README is an image-first project showcase.
5. Commit a coherent public-safe milestone and push using the approved manual
   credential runner and verified Zanark identity. Verify the exact remote ref.

The release list is an editorial control, not authentication or proof that
review happened. Record the actual review in the review receipt. A manifest
being present on disk must not automatically put unfinished content in the
published README.

### Concurrent work needs an exact release snapshot

An already-admitted provider manifest can be edited by an in-flight author.
The release-list filename alone does not pin its contents. Stage only the
cleared paths, export that exact index into a separate candidate directory
with `git checkout-index`, and run catalogue generation there when the working
tree also contains unfinished additions. Stage the resulting generated README,
then audit the actual staged blobs and local targets. Never solve this by
reverting another author's draft or indiscriminately staging a whole worktree.

The static website likewise consumes an explicit committed ref and an approved
public input/asset allowlist; it does not browse arbitrary local Markdown.
The selected ref must contain its site assets. Qualify an isolated committed
candidate before publication, preserve the frozen2027 bytes, and verify the
actual Pages run/live source after pushing. See the [website guide](../README.md).

## Keep a partial guide without claiming coverage clearance

A provider can have both cleared routes and useful but incomplete research.
In that case, retain the partial guide's trio and metadata, visibly explain
the evidence gap in its hub and [research-gap register](RESEARCH_GAPS.md),
and add an explicit `deferred_credentials` item to the release list:

```json
{"id": "the-exact-manifest-id", "reason": "The specific unresolved coverage evidence"}
```

The field is an optional list of such objects. The builder validates every
entry, including deferred ones, but omits those IDs from the generated
credential table and its count. Duplicate, unknown, or malformed deferrals
fail explicitly; a stale deferral cannot silently hide an unrelated entry.
Credential availability and documentary coverage are different: do not change
an active exam's status to pretend the teaching review passed or the exam
retired. The filter is not a privacy boundary: the partial files are public
when deliberately included in a release.

Show deferred guides and their fee/INR limits separately in the catalogue README.
Remove a deferral only after the missing evidence, repaired teaching, both
reviewer roles, and the final rendered scope are checked. Do not equate
removing a deferral with exhaustive exam training or learner testing.

## Local commands

Run from the repository root with Python's standard library:

```powershell
python -m unittest discover -s site\tests -p test_catalog.py
python site\tools\build_catalog.py
python site\tools\build_catalog.py --check
git --no-pager diff --check
```

The foundation README table was maintained manually until the first reviewed
Azure manifest release. The published table is now generated from the explicit
release list. With an empty list, the builder deliberately fails instead of
inventing an empty or successful-looking catalogue.

Generation replaces only the `CATALOGUE:START` / `CATALOGUE:END` region in the
`certz/catalogue/README.md`, never the front README. `--check` does not write:
it fails if the generated table differs.
Malformed manifests, duplicate IDs, missing credential files, unsupported
currencies, and inconsistent zero/paid amounts must fail explicitly.

## What the checks do not prove

Decimal arithmetic and the frozen rate can make a conversion reproducible.
They cannot establish a provider's Indian checkout fee or a learner's waiver
eligibility. Review the rendered rows: the INR column converts the **listed
fee only**; additional mandatory costs, prerequisites, and renewal appear
separately and may change the actual path budget.

The focused regression suite checks conversion rounding, zero fees, invalid
amounts, missing prices, preservation of mandatory cost fields, and exclusion
of an unfinished, unreleased manifest. It also checks selective deferral,
validation of deferred entries, and rejection of stale/duplicate/malformed
deferrals. It is not a live payment or scholarship
test. The earlier no-Project exception was superseded by the owner's explicit
December 13 request. [Numbered workstreams](../../TODO/00_INDEX.todo) now mirror
repository issues and [Project21](https://github.com/users/Zanark/projects/21);
see the [tracking contract](GITHUB_TRACKING.md).
