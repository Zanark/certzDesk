# Conversion optimization: improve the journey, not a misleading average

## 0. Local prerequisite capsule

**User experience (UX)** is how people accomplish a task, not just how a page looks. **Conversion rate optimization (CRO)** tests improvements against a defined outcome. A **funnel** tracks steps such as landing→cart→checkout→purchase. A **bottleneck** is a step limiting completion; high traffic does not identify its cause.

A **median** is the middle observation; **p95** is a threshold at or below which 95% of observations fall. Tail latency matters even when averages improve. An **A/B test** compares alternatives under a controlled assignment; **personalization** changes experience for a group/person using permitted inputs. Do not equate intrusive data collection with helpful personalization.

Returning reader: define purchase/session and purchase/checkout separately. No production page, analytics account or experiment is changed.

## 1. Official objectives and module map

Current course 8855 lists user experience beyond the click, cross-team user focus, CRO value/components, fast mobile experience, seamless journeys and personalization. Public description still uses the Drive Growth with Mobile name.

| Stage | Actual optional public modules |
|---|---|
| A: Business/user alignment | Invest in Mobile Experience for Growth; Develop a User-Focused Organization |
| B: Diagnose and prioritize | Prioritize Conversion Rate Optimization; Focus on Mobile Speed |
| C: Design and evaluate | Deliver a Seamless Mobile User Journey; Offer a Personalized Mobile Experience |
| Required award section | Disclaimer; Conversion Optimization Certification Exam |

The title's December 2026 limit is part of the current identity. [Release recheck](SOURCES.md#release-time-availability-recheck) on **2026-12-13 at 01:03 IST** still found published/zero-priced/self-enrollment metadata and the exam activity. This is advertised availability, not verified account-level exam delivery. No promise of a replacement or post-retirement renewal.

## 2. Worked mobile journey

Fictional **Birch Tickets** accepts completed paid ticket orders. A paper experiment must preserve ticket prices, accessibility and privacy. New and returning mobile visitors are reported separately.

| Cohort / variant | Sessions | Checkouts started | Paid orders |
|---|---:|---:|---:|
| New / A | 1,000 | 200 | 80 |
| New / B | 1,000 | 250 | 75 |
| Returning / A | 500 | 200 | 100 |
| Returning / B | 500 | 250 | 125 |

**A:** agreed outcome is paid orders per session; checkout starts are diagnostic, not success.

**B intermediate outputs:** New A **8%**, New B **7.5%**. Returning A **20%**, Returning B **25%**. Aggregate A **180/1,500 = 12%**, B **200/1,500 = 13.33%**. B's overall point estimate is higher, but the new-visitor subgroup is lower. The aggregate cannot justify claiming B improves every subgroup.

**C annotated decision:** investigate why new visitors start more checkouts but complete fewer. Possible hypotheses include confusing requirements or performance on entry-level devices; these are **hypotheses**, not established causes. Coordinate design, engineering and marketing around one outcome definition. Report uncertainty before deciding whether any result is robust.

Performance sample for a separate mobile diagnostic: sorted completion times **1, 1, 1, 1, 1, 1, 1, 1, 1, 10 seconds**. Median **1 second**; nearest-rank p95 uses rank `ceil(0.95×10)=10`, so **10 seconds**. A fast median hides one very poor experience; this small sample does not estimate a stable production p95.

## 3. Changed-condition retry

**New permission fact:** B's personalization uses a location field whose advertising/personalization permission is denied. Business goal and privacy requirement are unchanged. Expected answer: **do not deploy that personalization**, even if aggregate conversion is higher. Propose a permitted contextual or non-personalized alternative and a controlled retest. A favorable average does not create data-use authority.

## 4. Cumulative questions and explained answers

1. Is increasing checkout starts always good? **Not if paid completion deteriorates or users face confusion.**
2. May returning-user gains justify saying “all users improved”? **No. New-user results differ, and uncertainty remains.**
3. Does median one second establish consistently fast mobile UX? **No. Tail performance is poor in the supplied sample.**
4. Does this exam's title mean Google Optimize still exists? **No. The product sunset and this separately listed exam are distinct facts.**
5. Can a December 2026 course listing guarantee next-year renewal? **No. The post-limit path was not verified.**

## 5. Revision and handoff

**Day 1:** compute subgroup and aggregate rates. **Day 7:** rebuild p95 and the permission retry. **Day 30:** if the exam is no longer available, retain the transferable UX/experiment exercise **without claiming an active credential route**.

Readiness evidence: journey map, subgroup analysis, speed-distribution explanation, rights/permission constraints and explicit availability check. Optional [Analytics](../GoogleAnalytics/README.md) for scopes and [Creative](../AdsCreative/README.md) for controlled message experiments. No actual user testing, deployment or exam readiness claimed.
