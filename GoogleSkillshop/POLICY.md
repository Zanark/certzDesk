# Skillshop award, cost and renewal evidence

Checked **2026-12-13**, without login, enrollment, purchase or assessment attempt.

## Primary sources actually read

| ID | Official page | What it establishes |
|---|---|---|
| P1 | [Certification policy](https://support.google.com/skillshop/answer/14744470?hl=en) | Passing associated assessment(s), not merely reading lessons, earns the downloadable certification in My Activities. |
| P2 | [Professional versus foundational](https://support.google.com/skillshop/answer/14746215?hl=en) | Foundational certifications remain free of charge; Professional Display/Search/Video are a distinct, virtually proctored, limited-audience programme. The article's availability update is **January 2024**, not a new 2026 launch announcement. Future Professional fees are mentioned without an amount. |
| P3 | [Digital badges](https://support.google.com/skillshop/answer/14739507?hl=en) | No digital-badge fee; normally one-year validity unless certificate states otherwise. Recertification eligibility starts 30 days before expiration; do not retake early. Badge becomes expired when certification does. |
| P4 | [Ads certification policy](https://support.google.com/google-ads/answer/9702955?hl=en) | Google Account/Skillshop assessment access; recommended hands-on experience; 80% pass, 75 minutes, one-day failure wait, no pausing. Leaving/browser shutdown expires the timer. One-year Ads renewal by passing the product assessment again. |
| P5 | [Platform separation](https://support.google.com/skillshop/answer/14779996?hl=en) | Since 31 May 2024, Ads/GMP/Analytics/Ad Manager/AdMob/Authorized Buyers and Other Topics use separate platforms. Old links/awards do not prove present availability. |
| P6 | [Public certification hub](https://skillshop.docebosaas.com/pages/17/certifications) | Current public cards, including duplicate older versions, restricted Professional cards and Conversion Optimization's December 2026 availability label. |

Each credential SOURCES page links its public overview and observed JSON metadata endpoint. Those responses have `price: 0`; the public catalogue also has `item_price: "0"`. Price fields **alone** are not issuance evidence: P1 proves the certification mechanism and P3 explicitly rules out a separate badge charge. P2 additionally establishes the standing-free foundational Ads policy. We found no mandatory paid training, membership, prerequisite award or issuance fee for the fourteen included public routes. Free public assessment/issuance is distinct from the commercial products these exams discuss.

## Interpretation and limitations

- **Zero/always-free** means the inspected current public assessment and issued credential have no mandatory fee, not an irrevocable promise that Google can never change policy. No promotion or waiver is needed. No current additional public waiver was verified or needed.
- Currency **USD** on zero-valued manifest records is a machine-readable zero-cost representation, **not a quoted foreign-currency retail price**. Zero does not require currency conversion. No paid India checkout or tax treatment was tested; no mandatory fee was identified on which to assess tax.
- Product subscriptions, ad budgets, optional consulting/training and hands-on access are **not** certificate fees. No campaign, account activation, paid lab or commercial access is part of these guides. The enterprise exams' experience recommendation is not waived by free assessment access.
- Ads policy P4 supplies Ads-wide 80%/75-minute/one-day terms. Follow the actual assessment's displayed instructions if changed; do not interpret a public metadata `max_attempt` field as a lifetime retake limit.
- Current 2026 DV360/SA360/CM360 descriptions explicitly state **50 multiple-choice questions, 75 minutes**. **Their pass percentage and failed-attempt waiting period were not publicly verified here.** Analytics and Conversion Optimization pass score, precise time/question counts and failure-retake rules are likewise unverified. Do not copy Ads rules onto them.
- P3's default one-year validity and 30-day recertification window apply unless the issued certificate says otherwise. Do not confuse failed-assessment retry with early renewal while already certified.
- Renewal of the presently free routes has no separately identified charge; public current zero assessment pricing supports that, but **future renewal availability/fees are not guaranteed**. In particular, Conversion Optimization's label gives availability only through December 2026; no post-retirement renewal or successor promise was verified.
- Requirements checked: registration/account for assessment; no mandatory prior credential publicly stated on included overviews. Workplace experience is recommended for Ads and expressly strongly recommended for GMP. Google account age/region/legal eligibility and current delivery-language restrictions were not individually tested.
- Issued badges are initially private under P3; sharing a badge is optional. None was claimed. A company Partner badge is a separate programme: only Search/Display/Video/Shopping/Apps currently count in the inspected Ads policy, not all nine Ads awards.

## Access failures retained

- `https://skillshop.withgoogle.com/googleads/`, `/googleanalytics/`, `/googlemarketingplatform/`: direct reads returned **404** despite search-index results retaining the Ads landing page. No snippet was treated as verification.
- Guessed/legacy Skillshop help IDs `14740849`, `6373381`, `7523436`, `14740133`: **404**. The verified P1–P5 URLs above replace those failed discovery attempts, not the failed contents.
- Raw Docebo HTML: JavaScript loader, not a syllabus. The browser independently rendered public overviews and exposed the public metadata used here.
- Home's Ad Manager/AdMob/Authorized Buyers page routes all redirected to the generic sign-in/public catalogue. This does **not** establish those products have no awards.
- Ad Manager courses **12307, 9559, 8408, 14015**: public metadata requests returned **403 Forbidden**. No alternative access was attempted after those denials. Public Ad Manager Help describes courses, not sufficient verified individual award conditions.
- Android Enterprise's external academy information host failed with a transport/DNS/TLS-level error. Its Skillshop public category returned no results. Eligibility, current public award list and fees remain unverified.
- Other Topics [benefits link 12845363](https://support.google.com/skillshop/answer/12845363?hl=en) returned 404. [Other Topics policy](https://support.google.com/skillshop/answer/6373437?hl=en) does confirm assessment/printable-award mechanics, but the Ads/GMP/GA no-badge-fee and one-year rules must **not** be silently transferred to Advanced Omnichannel or other ExceedLMS awards. Free course access from [7043087](https://support.google.com/skillshop/answer/7043087?hl=en) alone is insufficient to classify their assessment plus issuance as free.

No exhaustive worldwide Skillshop completeness, account-only inventory, detailed internal exam blueprint, live exam availability or independent review claim follows from this audit.
