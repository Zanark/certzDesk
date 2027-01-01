# Maintaining the certification guides

[Repository guide](../../README.md) | [Azure catalogue](../../certz/Azure/README.md) |
[Development story](JOURNAL.md)

For the course shelves, see [forward deployed engineering](FDE_RESEARCH.md),
[executive business study](MBA_RESEARCH.md) and [AI development](AI_DEVELOPMENT.md).
The AI guide includes a worked example, a changed policy to try later and
the distinction between free lessons, tool requirements and course awards.

The [2027 decision report](../../certz/2027/README.md) adds a separate market-research
edition and seven new credential guides without duplicating existing ones.
It supplies editable sources, a designed offline HTML/PDF report and exact
edition evidence. That report is not a replacement for the wider technical
teaching collection or the separate development-journal companion.

## Scope and reader contract

The completed foundation edition covers the five Azure folders already present:
AZ900, AZ104, AZ204, AZ400, and the corrected AI102 folder. The owner explicitly
confirmed that AI012 was a typo for AI102.

The next edition expands toward cloud and AI systems architecture across
providers. Each included credential needs its own researched learning route,
official price evidence and INR estimate, plus verified waiver conditions or
an explicit evidence gap. Highlight genuinely free issued credentials first,
without equating badges with professional certifications. Azure cost research
is deferred, not its architecture learning routes. See the
[pricing contract](PRICING.md). The provider inventory is bounded and dated,
not a claim to cover every credential worldwide.

The canonical teaching material is the Markdown roadmap collection in provider
folders, with [the common architecture route](../../certz/ARCHITECT_PATH.md) and
[coverage boundaries](COVERAGE.md). The 2027 decision report has its own PDF
and offline reader; those do not constitute a complete technical teaching-book
edition or the separate development-journal PDF companion. The owner has
explicitly deferred those broader rendered companions until a later request;
Markdown and this report do not silently satisfy them. The development story records how the documentation
was created, not the learner's certification progress.

The reader may have no prior Azure knowledge and may forget between roadmaps.
Introduce prerequisites, rebuild the minimum necessary vocabulary locally,
explain examples, change a meaningful condition for a retry, and provide
feedback. A previous document being available is not proof of retained
understanding. Keep [the revision method](../../certz/Azure/REVISION_SYSTEM.md) integrated
with every route.

## Orchestrated authoring and review loop

The executing assistant is the orchestrator. Parallel writers own disjoint
certification folders; one writer must not overwrite another's draft. Integration
owns shared navigation, common assumptions, and cross-roadmap consistency.

After an integrated draft, use two distinct reviewers:

1. **Critic:** inspect technical claims, official-source support, dated status,
   objective coverage, prerequisite order, safety, and unsupported promises.
2. **Topic-naive reviewer:** simulate starting without the subject knowledge.
   Walk the actual first action and later transitions; identify unexplained
   terms, missing steps, memory assumptions, and exercises without usable
   feedback. This is an agent simulation, not a human beginner study.

Both review every changed reader-facing deliverable. Blocking findings return
to the owning writer or integrator. Reconcile dependencies, then repeat both
reviews on the changed material and its affected navigation before advancing
the iteration. Keep actual findings and their resolution in the
[review record](REVIEW.md); this procedure alone does not establish that a
review has happened.

The session's registered workflow engine was unavailable, so direct subagent
coordination implements the loop. There is no daemon, scheduler, unattended
watcher, or claim that work continues without an active host session.

## Research and maintenance

Before revising a roadmap, read its entire current source register and the
live official credential page and study guide. Record the date/version of
the skills measured. Preserve legacy skills when useful, but prominently
separate retired exams from current learning or successor credentials.

Map every official objective bullet to an actual teaching section and a useful
resource. A domain heading with no route for its subskills is not complete
coverage. Do not copy entire official guides into the repository.

When official objectives or an exam-to-product connection cannot be verified,
retain useful teaching only as a visibly partial guide. Record its exact
[research blocker](RESEARCH_GAPS.md) and
[release-list deferral](CATALOGUE_MAINTENANCE.md), rather than counting it as
coverage-cleared. Availability, fee evidence, and teaching completeness are
separate dimensions.

When an objective, product name, lab, or retirement notice changes, update the
affected explanation, comparison, exercise, answer, source row, and hub status.
Then inspect the route from the top-level README, not only the edited file.
Do not renew a source review date merely because a link still returns HTTP 200.

## Evidence and publication

The [static website](https://zanark.github.io/certzDesk/) provides searchable
cards, a highlighted FREE shelf and native Overview/Roadmap/Sources reading.
Its [maintenance guide](../README.md) explains the committed-ref build.
JavaScript enhances filters and themes; the underlying reading pages remain
static. A local candidate is not a live deployment.

Keep authored, structurally checked, agent-reviewed, hands-on verified,
human-accepted, and published states separate. A model's beginner review cannot
prove that a real novice will understand every paragraph. A lab recipe cannot
prove the lab has run. The review record must retain those limits.

The owner authorizes frequent coherent verified commits and pushes, with
the main README kept current. Use the development manual's credential runner,
verify the Zanark account and Git author/committer identity, stage only reviewed
public-safe changes, and verify the actual remote ref after each push.
The earlier no-Project exception was superseded by the owner's explicit
request. [Numbered workstreams, issues and private Project21](GITHUB_TRACKING.md)
now track this repository; preserve their verified identities and mirror rules.

Do not create unrelated public issues, upload elsewhere, run paid labs, book exams,
or create accounts merely because documentation is ready. Private context and
social data are not inputs to public roadmap prose. Original examples use
fictional data and no exam-dump questions.
