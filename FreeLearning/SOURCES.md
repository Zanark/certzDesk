# Evidence and source-access summary

Research date: **2026-12-12**. Every actual credential has a local SOURCES.md with
award/fee/eligibility evidence and a precise coverage boundary. This page records
cross-provider verification method and notable failures, not an extra credential.

## Readable issuer evidence

- [Anthropic academy](https://academy.claude.com/) and its
  [current catalogue](https://academy.claude.com/courses): free courses and explicit
  completion-badge labels. All five selected course outcome pages were read.
  The [FAQ](https://academy.claude.com/help) returned an HTML shell, so its
  [publicly loaded FAQ rendering asset](https://academy.claude.com/assets/v1/faq-content-bqyieier.js)
  was read. It expressly confirms free badges with a free personal account,
  all-required-quiz issuance, unlimited retries subject to daily badge limits,
  midnight-US-Pacific reset, no expiry/required recertification, and
  PDF/LinkedIn/public verification sharing. It also distinguishes paid
  proctored partner-only Pearson/Credly exams from these free badges.
- [Hugging Face Agents introduction](https://huggingface.co/learn/agents-course/en/unit0/introduction)
  and [Unit 1 quiz/certificate instructions](https://huggingface.co/learn/agents-course/en/unit1/final-quiz):
  completely free two-level award process and saved-score requirement.
- [Hugging Face MCP introduction](https://huggingface.co/learn/mcp-course/unit0/introduction),
  [fundamentals certificate page](https://huggingface.co/learn/mcp-course/en/unit1/certificate),
  [current Unit 2](https://huggingface.co/learn/mcp-course/en/unit2/introduction) and
  [current Unit 3](https://huggingface.co/learn/mcp-course/en/unit3/introduction):
  two awards, free issuance, and practical deployment/Claude Code dependencies.
  The [Unit 3 certificate exam page](https://huggingface.co/learn/mcp-course/unit3/certificate)
  explicitly supplies an exam/quiz, not a paid integration checkout. Its own
  [Hub fallback](https://huggingface.co/spaces/mcp-course/unit_3_quiz) redirected
  to `context-course/unit_3_quiz`; [public metadata](https://huggingface.co/api/spaces/context-course/unit_3_quiz)
  reported RUNNING, and the [replacement app](https://context-course-unit-3-quiz.hf.space)
  rendered a login-required MCP Unit 3 certificate notice and warning that Submit
  publishes results. No paid integration or deployment artifact was established
  as an enforced issuance gate. Classify assessment/issuance `always_free`, keeping
  unverified all-lab runtime cost and signed-in checks separate.
- IBM SkillsBuild's issuer-controlled Credly pages for
  [AI](https://www.credly.com/org/ibm-skillsbuild/badge/artificial-intelligence-fundamentals),
  [data](https://www.credly.com/org/ibm-skillsbuild/badge/data-fundamentals) and
  [cybersecurity](https://www.credly.com/org/ibm-skillsbuild/badge/cybersecurity-fundamentals):
  Cost Free, skills, simulations/assessments and adult routes. Adult signed-in
  learning-plan content was not inspected.
- [Neo4j certification hub](https://graphacademy.neo4j.com/certifications):
  three live exam cards. The simplified Markdown omitted the fee/retake/validity
  FAQ, so the full public HTML was fetched with Invoke-WebRequest and converted
  to visible text. The actual FAQ explicitly said all exams/retakes free, 24-hour
  wait, no formal expiry, optional prerequisite courses, permitted official docs
  and certificate/unique verification URL. This is not snippet-based verification.
- [Redis University FAQ](https://redis.io/tutorials/university/): entirely free
  courses/paths, 80% quizzes/exams, current certificates and deprecated
  professional certification.
- Cisco issuer-controlled selected badges for
  [Networking Basics](https://www.credly.com/org/cisco/badge/networking-basics)
  and [data science](https://www.credly.com/org/cisco/badge/introduction-to-data-science):
  each explicitly Cost Free with 70% exam criteria.
  The [cybersecurity badge](https://www.credly.com/org/cisco/badge/introduction-to-cybersecurity)
  and [Modern AI badge](https://www.credly.com/org/cisco/badge/introduction-to-modern-ai)
  have real earning criteria but omit explicit Cost Free on the read issuer pages;
  they stay in the verification gap list despite free-learning metadata/app examples.
- [OpenAI Academy courses Help Center](https://help.openai.com/en/articles/20001270-openai-academy-courses):
  global free access, course+80% assessment, retries, Accredible awards, three
  eligible pathways and explicit non-certification disclaimer. The separate
  [OpenAI Certified app](https://help.openai.com/en/articles/20001151-openai-certified-app)
  is invite-only Enterprise/Edu; no public free professional exam is invented.

## Failed or limited reads

- Neo4j individual certification detail paths
  `/certifications/neo4j-certification`, `/certifications/gds-certification`,
  `/certifications/genai-certification`, equivalent legacy `/courses/` paths,
  a historical neo4j.com certification path and a search-suggested old query URL
  returned **404**. The current hub and full FAQ remain readable. Exact hidden
  exam objectives, registration and proctor flow were not verified.
- Guessed Hugging Face MCP `/unit1/quiz`, `/unit1/certification` and
  `/unit3/certification` returned **404**. The subsequently located official
  `/en/unit1/certificate` and `/unit3/certificate` were read successfully.
  Unit 3's embedded `mcp-course-unit-3-quiz.hf.space` returned **404**; the
  issuer-linked redirected replacement rendered its unsigned quiz landing.
  Runtime metadata listed the old domain as READY despite that observed 404.
  A running landing does not establish hidden eligibility, pass thresholds or
  successful issuance. No questions, answers or submission were accessed.
- A guessed Anthropic Claude Code `/assessment` path returned **404**; the public
  course page itself advertised one quiz/completion badge and was read. No
  hidden assessment content was reconstructed.
  A guessed `/faq` path also returned **404**; the discovered current `/help`
  page's public rendering asset supplied the actual FAQ text.
- Cisco's `/badges-certifications` and `/badges` pages returned JavaScript shells.
  A guessed legacy cisco.com digital-badges page returned **404**. A public main
  script read did not supply the global badge-fee statement, so search snippets
  of that statement were not promoted into verified source evidence.
- The SkillsBuild student credentials URL redirected to a high-school overview;
  the adult digital-credentials URL redirected to the learning catalogue.
  Neither redirect proves an adult badge's eligibility; read IBM's issuer criteria.
- NetAcad course pages and the Redis University learning-path app returned
  JavaScript shells. Metadata was read, but hidden lesson/quiz bodies were not.
- Embedded HF quiz/leaderboard services, signed-in course platforms, checkout,
  credentials and personal learner profiles were not operated.

Search results were used to discover official pages, not to verify prices or
claim assessment completion. No source was denied by a content-exclusion policy.
No authentication or technical access control was bypassed.

## Authored versus independently reviewed

The writer supplied original teaching examples, checked manifests and local
links, and disclosed access limits. No independent critic, topic-naive reviewer,
human learner, executed lab or actual issued-credential transaction is claimed.
The owning integrator must record any later separate review in its own scope.
