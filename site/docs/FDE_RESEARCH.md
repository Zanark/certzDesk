# Forward deployed engineering: a free-first learning map

Research cutoff: **2027-01-01**. This is a maintained discovery snapshot, not a
claim that every online course, country or exam appointment has been checked.
The FDE track on the website's Courses shelf contains **82 resources across 39 provider
labels**, including **72 free-learning entries**. Provider catalogues count as
one entry, not as hundreds of individually verified courses. Exact records,
official source/cost links and caveats are in `site/data/fde-resources.json`.

The India cohort from IIT Kharagpur is listed under its full title,
**Executive Post Graduate Certification in Forward Deployed AI Engineering and
Management**. [Futurense's programme and fee page](https://www.futurense.com/iit-kharagpur/executive-pg-certification-in-forward-deployed-ai#fees)
advertises a six-month, 125-hour live cohort starting January 10, 2027, at
INR 149,000 plus INR 26,820 GST. The partner lists IIT Kharagpur as issuer
after successful completion. The exact intake and price come from this
partner page; a matching institute-domain announcement was not independently
verified. This is a paid programme certificate, not an MBA, an industry-wide
FDE licence, or a guaranteed job. Search for `IIT KGP FDE` to find it.

## The mental model

An FDE helps a customer turn an unclear problem into working, adopted software:
discover the problem, connect systems and data, build, deploy, measure and hand
over. Learn by carrying one small fictional customer workflow through those
steps, rather than treating a stack of certificates as the job.

What that model hides: employers differ. Some engagements emphasize AI, others
data platforms or enterprise integrations. Domain expertise, language,
travel, stakeholder trust and production responsibility cannot be inferred
from a course certificate. Our eight-area route is a recommendation, not a
universal FDE qualification or an employer-approved syllabus.

Official role evidence:
[OpenAI FDE responsibilities](https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/).
The role describes discovery, technical scoping, system design, full-stack
implementation, rollout, adoption and evaluation feedback. Its particular
experience requirements are not universal admission requirements.

## Choose the shelf by what you want to do

Home includes both credentials and course resources. For example, an AWS exam
can have free preparation and a paid assessment. Its prep belongs on Courses;
the professional award belongs under Certifications, not Free Certifications.
Conversely, a no-fee course completion certificate still isn't a professional
certification. Use Courses' learning-cost filter for study access and its
certificate/exam filter for any assessment charge. Read the dated evidence
before choosing either.

Course pins are visual bookmarks back to the material. The published course
IDs join to an explicit design register, never to the credential IDs accepted
by the achievement tracker. Think of inspecting a pin like reading a textbook's
cover: it helps you find the right lesson; it makes no claim that you finished it.

## Five research lenses

### 1. Coverage: what the job needs

Programming, full-stack/API integration, data quality, AI/evaluation, cloud,
delivery/reliability, customer discovery and security each receive their own
filter and route stage. The catalogue includes both foundation courses and
working references; it does not elevate advanced Kubernetes or diffusion
training into a prerequisite for every beginner.

Evidence: the role above, each record's `fde_use` and `prerequisites`, and
`site/tools/fde_resources.py:CATEGORIES`. **Confidence: high** for recorded
role/source content; **recommendation** for how it is organized into a curriculum.

### 2. Cost: separate access from achievement

Free learning does not establish a free assessed credential. The data has
independent `learning_cost` and `credential_cost` fields. An exam entry's
free preparation means its public official guides or study material, not all
premium labs or the exam. API tokens, GPUs, cloud/warehouse usage, taxes,
subscriptions, retakes and prerequisite qualifications are additional costs.

Important official-source distinctions:

- [Microsoft Learn FAQ](https://learn.microsoft.com/en-us/training/support/faq):
  training is free. [Certification FAQ](https://learn.microsoft.com/en-us/credentials/certifications/frequently-asked-questions):
  exams are country-priced; a typical USD amount is not an India checkout quote.
- [AWS digital training](https://aws.amazon.com/training/digital/):
  extensive free digital courses coexist with a paid immersive subscription.
- [Google training](https://cloud.google.com/learn/training):
  bounded monthly credits and conditional education programmes are not
  unlimited free labs or free proctored certification.
- [DeepLearning.AI membership](https://www.deeplearning.ai/membership):
  free videos and limited labs differ from Pro assignments and certificates.
- [DataTalks.Club FAQ](https://datatalks.club/courses):
  self-paced materials are free; certificates require a qualifying live cohort,
  its deadlines, project and peer-review conditions.
- [CS50 course comparison](https://cs50.harvard.edu/x/courses/):
  the free CS50 certificate differs from a paid verified certificate.
- [MIT OCW](https://ocw.mit.edu/about/):
  free materials do not award MIT credit or certification.
- [Forage](https://www.theforage.com/):
  a free simulation and completion certificate are not an internship or offer.

**Confidence: high** for those distinctions. Unknown credential fees remain
unknown in the data; no inference from the word "academy" or an enrol button.

### 3. India and international access

[NPTEL](https://nptel.ac.in/) offers free study with a separately paid optional
in-person proctored exam. Cohort dates, examination cities, assignments and
credit-transfer arrangements must be checked for the actual course.
[IIT Madras's programme](https://study.iitm.ac.in/ds/academics.html) is a paid
qualification pathway, not a free NPTEL course.
[FutureSkills Prime incentives](https://www.futureskillsprime.in/govt-of-india-incentives/)
have Indian eligibility, completion/assessment and reimbursement conditions;
conditional reimbursement is not a universally free enrolment.

Global online means a publicly presented online resource, not tested admission
or payment from every country. We did not enrol, submit identity documents,
test India checkout, confirm every language or book an exam appointment.
An Indian learner should verify those details directly before spending.

**Confidence: high** for the recorded programme conditions; **unverified** for
individual account eligibility, appointments and exact regional checkout prices.

### 4. Changes and exclusions

The research deliberately preserves confusing transitions instead of silently
normalizing them:

- [Terraform Associate](https://developer.hashicorp.com/certifications/terraform-associate)
  currently specifies version004 and Terraform1.12. Do not prepare blindly
  from an old exam code.
- [AWS ML Engineer](https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/)
  lists a current and beta transition, a January13,2027 cutoff and inconsistent
  version wording. Its record exposes that discrepancy.
- [Microsoft DevOps Engineer](https://learn.microsoft.com/en-us/credentials/certifications/devops-engineer/)
  retires February1,2027. Its announced successor and expired India-excluded
  beta discount are not presented as a verified current free opportunity.
- The AWS certification index lists Advanced Networking Specialty retirement
  on December31,2026; it is not admitted as a current January offering.
- Palantir Learn returned403; direct course/price verification was not possible.
  Infosys Springboard and Postman Academy could not be directly verified.
  Helsinki's ended2026 Python edition is not promoted as a current course.
  Anthropic's retiring broad API course is replaced by the verified specific
  Platform101, MCP, tool-use and evaluation offerings.
- Kaggle pricing/certificate details came from indexed official course content;
  the directly fetched page did not render every detail. Its notes expose this
  narrower evidence, rather than claiming an account-level verification.

**Confidence: high** for observed notices and failed access; a failed fetch does
not prove that a programme is unavailable to a learner.

### 5. Beginner synthesis and maintenance

The eight-stage route keeps the same synthetic support-workflow project.
Each step includes a concrete output and a recall check explaining the previous
step without notes. The suggested one-day, one-week and one-month revision
rhythm is a learning recommendation, not a measured guarantee.

Start with one free foundation, one full-stack path and one customer problem.
Learn a cloud only when the project needs it. Add AI when a baseline comparison
shows a benefit; document evaluation, permissions and human approval. Consider
one relevant paid certification after practical work, not every provider exam.

The downloadable JSON is the maintenance source. Recheck sources before
enrolment, monthly for exam/cohort/credit transitions and at least quarterly for
the wider catalogue. Verify both course and credential prices; update the
individual evidence date and catalogue cutoff only after checking. Remove
retired entries from current discovery while preserving the research explanation.
Do not convert a platform's advertised catalogue size into invented records.

## What remains outside this snapshot

Employer-specific private training, every university/bootcamp, regional
scholarships, all domain specializations, all CRM/iPaaS integrations and every
system-design course are not exhaustively inventoried. AWS Educate and Cisco
Networking Basics remain discovery leads with incomplete full programme terms.
The catalogue supplies verified starting points and provider discovery links,
not worldwide completeness.

## Implementation and evidence boundaries

`site/tools/fde_resources.py` validates identifiers, enums, evidence dates,
HTTPS links, duplicate identities and route references, then renders escaped
HTML. Structural validation is not independent verification of a provider's
promises. `site/fde.js` combines local filters; it neither calls provider APIs
nor records enrolment or awards. The page remains readable without JavaScript.

`site/tools/build_site.py` publishes the data and page from an explicit committed
Git snapshot. The existing credential registry, FREE eligibility and achievement
storage are not expanded by course discovery. Automated tests are evidence of
implementation behavior, not user acceptance, earned qualifications or deployment.
