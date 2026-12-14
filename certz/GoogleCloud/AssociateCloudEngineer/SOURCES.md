# Associate Cloud Engineer — sources and claim boundaries

[Entry](README.md) · [Roadmap](ROADMAP.md)

**Read/research date: 2026-12-12.** Official pages were read for their content, not merely
checked for an HTTP success code. This register distinguishes provider claims from
author teaching. Future dates/availability must be reconfirmed before use.

| ID | Primary source | Inspected evidence / use |
|---|---|---|
| C | [Official credential page](https://cloud.google.com/learn/certification/cloud-engineer) | Exact credential title, advertised route, prerequisites/recommended background and published exam fee. |
| B | [Official exam blueprint](https://services.google.com/fh/files/misc/associate_cloud_engineer_exam_guide_english.pdf) | Domain/task groups mapped to all numbered learning stages; detailed skill/consideration bullets are linked, not reproduced wholesale. |
| F | [Published fee source](https://cloud.google.com/learn/certification/cloud-engineer) | USD 125.00; one standard exam attempt. Official page lists dollars plus applicable tax. No India-local checkout amount was verified; no INR conversion is made here. |
| R | [Renewal policy](https://support.google.com/cloud-certification/answer/9907853) | Validity, eligibility and recertification/maintenance options; credential page controls any explicit route-specific renewal fee. |
| W | [Standing benefit / renewal eligibility](https://support.google.com/cloud-certification/answer/9907853) | Conditional discount/organizational benefit evidence; not proof this reader qualifies. |
| A | [Architecture framework](https://cloud.google.com/architecture/framework) | Cross-cutting decision questions and stage review; not a substitute for exam scope. |
| T1 | [Google IAM roles, principals and policy](https://cloud.google.com/iam/docs/overview) | Public technical overview read; focused follow-up for stages 1, 4. Blueprint remains the scope authority. |
| T2 | [Cloud Run execution model and constraints](https://cloud.google.com/run/docs/overview/what-is-cloud-run) | Public technical overview read; focused follow-up for stages 2. Blueprint remains the scope authority. |
| T3 | [Google VPC resource and networking model](https://cloud.google.com/vpc/docs/overview) | Public technical overview read; focused follow-up for stages 2, 3. Blueprint remains the scope authority. |
| T4 | [BigQuery data and analytics capabilities](https://cloud.google.com/bigquery/docs/introduction) | Public technical overview read; focused follow-up for stages 2. Blueprint remains the scope authority. |
| T5 | [SRE service-level objective reasoning](https://sre.google/sre-book/service-level-objectives/) | Public technical overview read; focused follow-up for stages 3. Blueprint remains the scope authority. |

## Price audit

**Published initial fee:** USD 125.00, scope one standard exam attempt.
 Official page lists dollars plus applicable tax. No India-local checkout amount was verified; no INR conversion is made here.

**Mandatory versus optional:** The official page says prerequisites: none. No compulsory training, membership or prerequisite certification purchase was identified. Optional learning-platform labs/courses, repeat attempts and later renewal can cost extra.
The standard initial fee is not an estimate of all lifetime costs. A failed attempt
can require another fee, and later renewal/maintenance is separate.

**Waiver audit:** The official renewal FAQ describes a 50% renewal discount code issued after initial certification. It also mentions professional-affiliation/partner organizational perks such as 100% exam discounts; entitlement is conditional and was not verified for this reader. No current generally available public full initial-exam waiver was verified in the official credential and renewal pages inspected. Employer, student, event and partner schemes are not an entitlement; verify eligibility, exam, region, expiry and checkout before relying on one.

**Renewal:** Valid for three years. The page offers a $75 plus tax shorter renewal exam or the standard exam. Associate eligibility begins 180 days before the inactive date; verify current route availability and voucher terms. The central policy also lists continuing-education renewal: a 365-day pre-inactive window and one year added to the existing inactive date, subject to the account showing an eligible Renew path. Activities must be completed within that window and cannot be reused across renewal paths. Google Skills content may require payment; partner-platform content is no-cost only for eligible partner users. No fixed continuing-education total or this reader's eligibility was verified, so it is not described as an unconditional free renewal.

Free-first describes the public reading and fictional local exercises. It does not
classify the paid assessment/issued professional credential as always-free. A paid
subscription's included benefit is not a free initial credential either.

## Blueprint/version and availability audit

The route maps **Associate Cloud Engineer exam** to 4 domains and
12 task groups. Domain weights sum to
100%. The linked guide is live, not a frozen
historical edition; no unprinted effective date is invented. Google weights marked
approximately in the official guide remain approximate. Totals reflect published
rounding and are not silently rescaled.

## Teaching, verification and remaining limitations

- The causal explanations, fictional worked case, retries, pacing and readiness gates are
  original author teaching proposals informed by the official scope; they are not provider exam questions.
- Task-level coverage is explicit. Detailed official consideration bullets should be expanded
  into the learner's own evidence checklist; this is not a full textbook or proof that
  every subordinate bullet has a separately executed lab.
- No live resource, paid lab, learning-platform enrollment, account, voucher claim, eligibility
  check, checkout, tax invoice, exam booking, cloud model training or cloud recovery exercise ran.
- The original author repair added prerequisite recovery and supplied cumulative
  fixtures after critic and simulated topic-naive findings. Its pending-review
  wording was a repair-stage snapshot, not current release status; see the
  [release review record](../../../site/docs/REVIEW.md). This specificity audit does not
  rerun those independent reviews or establish human comprehension or mastery.
- Public waiver research was limited to the primary pages listed. Private employer/partner
  benefits, account-only offers and all current event/student campaigns were not audited.
- The source-access repairs and scope-wide evidence limits are recorded in the provider hub.
  Recheck source content and update examples, answers, prices and manifests together after changes.

## Repair-iteration evidence boundary

**Focused repair readings, 2026-12-12:**

- [Cloud Run to Cloud SQL PostgreSQL](https://cloud.google.com/sql/docs/postgres/connect-run):
  private IP requires a working VPC egress/network path; PostgreSQL uses port 5432.
- [Direct VPC egress](https://cloud.google.com/run/docs/configuring/vpc-direct-vpc):
  no Serverless VPC Access connector is required for this selected egress method;
  subnet capacity, startup connectivity and connection resets still matter.
- [Cloud SQL connectors](https://cloud.google.com/sql/docs/postgres/connect-connectors):
  encryption/IAM authorization and supported automatic IAM database authentication;
  a language connector does not create an absent private network path.
- [PostgreSQL IAM authentication](https://cloud.google.com/sql/docs/postgres/iam-authentication):
  instance login permission is distinct from SQL privileges. Runtime identity,
  database-user provisioning and narrow grants are separate design requirements.

These pages were read for the completed paper design, not just status codes.
No sample deployment or account operation in those pages was executed.

The route-local prerequisite recovery and cumulative mechanism fixture supply original
fictional inputs, intermediate states, expected outputs, rejected alternatives and a
changed-condition answer. They are teaching artifacts, not deployed-system evidence.
The ACE authorization and request-path fixtures are fictional local checks;
they do not establish actual Google Cloud provisioning or operational competence.
