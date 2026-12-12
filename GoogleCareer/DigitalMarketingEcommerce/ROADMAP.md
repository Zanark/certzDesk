# Measure value without confusing clicks, sales and permission

## Local prerequisite and refresher

A **channel** is a route to reach people, such as search or email. A **funnel** describes steps toward a desired outcome, not a promise everyone will buy. **SEO** (search engine optimization) improves discoverability; an ad buys placement/traffic under a platform's rules.

A **conversion** is a defined desired event. **Conversion rate** needs a denominator: orders/clicks differs from orders/visitors. **Attribution** assigns credit under a chosen rule; it does not prove a channel caused the sale. **ROAS** (return on ad spend) usually means attributed revenue divided by ad spend, not profit. **Refund-adjusted revenue** subtracts refunds under a declared rule. **Consent** is permission for a specified use/contact; a past transaction does not automatically authorize marketing email.

Returning reader: revenue 200 and spend 100 yields ROAS 2, not profit 100 unless all other costs are known. Units and definitions matter.

## Actual course-to-outcome map

[Eight displayed courses](https://www.coursera.org/professional-certificates/google-digital-marketing-ecommerce), 2026-12-13. Course-level map; local tasks are original.

| Course | Learning outcome | Local evidence |
|---|---|---|
| 1. [Foundations of Digital Marketing and E-commerce](https://www.coursera.org/learn/foundations-of-digital-marketing-and-e-commerce) | Customer journey, marketing/e-commerce roles and strategy | Define objective, audience, channel and conversion |
| 2. [Attract and Engage Customers with Digital Marketing](https://www.coursera.org/learn/attract-and-engage-customers) | Search/content acquisition and engagement | Propose a search-message test without buying traffic |
| 3. [From Likes to Leads: Interact with Customers Online](https://www.coursera.org/learn/from-likes-to-leads) | Social engagement and customer relationships | Separate engagement counts from orders |
| 4. [Think Outside the Inbox: Email Marketing](https://www.coursera.org/learn/think-outside-the-inbox) | Email planning, segments and measurement | Require approved consent scope before any proposed outreach |
| 5. [Assess for Success: Marketing Analytics and Measurement](https://www.coursera.org/learn/assess-for-success) | Performance measurement and communication | Compute conversion rate and gross/refund-adjusted ratios |
| 6. [Make the Sale: Build, Launch, and Manage E-commerce Stores](https://www.coursera.org/learn/make-the-sale) | Store/customer purchase experience and operations | Specify an order/refund data contract, not a live store |
| 7. [Satisfaction Guaranteed: Develop Customer Loyalty Online](https://www.coursera.org/learn/satisfaction-guaranteed) | Retention and customer experience | Interpret refunds and propose a non-intrusive improvement |
| 8. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional applications, resume, skills and interviews | Describe the fictional measurement exercise without claiming live campaign results |

## Starter fixture: fictional campaign worksheet

```csv
channel,spend_credits,clicks,orders,attributed_revenue_credits,refunds_credits,consent_evidence
search,120,40,4,200,20,not_applicable_to_this_paper_ad_analysis
email,40,20,4,160,0,not_supplied
```

Contract: all numbers are fictional and use credits, not prices/currency conversions. Orders are unique within each channel for this worksheet; cross-channel deduplication and attribution have already been supplied by the fictional owner for this batch only. Conversion=orders/clicks. Refund-adjusted ratio=(attributed revenue−refunds)/spend. Minimum economic gate is **1.2** on that ratio, but it does not establish profit. A valid contact entitlement is additionally required for email. Analyst can recommend, not spend, contact or change consent. No real customer data or campaign execution is authorized.

## Worked example and intermediate outcomes

1. **Set definitions:** report clicks and orders separately. Neither a like nor a click is automatically a purchase.
2. **Calculate conversion:** search=4/40=**10%**; email=4/20=**20%**. Do not say email generated more orders; both have four.
3. **Compute economics:** search gross ROAS=200/120≈**1.67**; refund-adjusted=(200−20)/120=**1.5**. Email gross/refund-adjusted=160/40=**4**.
4. **Intermediate decision table:** search passes the worksheet's economic gate; email passes economically but has **unverified contact permission**. Therefore email expansion is **not authorized**, despite the higher observed ratio.
5. **Communicate limits:** the ratios omit product/service costs and do not estimate causal lift. Ask the owner for a compliant consent source and a defined, approved experiment; do not upload contacts to a marketing tool to “check” eligibility.

An evidence gap is not a zero or an implicit yes. It must remain visible alongside the attractive metric.

## Changed-condition retry

**New verified batch update only:** email refunds become **140 credits**. All other values, economic threshold, permission gap and analysis-only authority remain.

**Try:** Does email still look like the strongest channel?

**Explained answer:** email gross ROAS remains 4, but refund-adjusted ratio=(160−140)/40=**0.5**, below 1.2. Search remains 1.5. Email now fails the economic gate **and** still lacks consent evidence. Do not erase refunds or call gross revenue profit. Investigate the fictional customer-experience/refund cause before proposing retention activity.

## Cumulative mixed-stage exercise

Use the changed batch. Write a channel plan with audience hypothesis, conversion definition, measurement table, refund treatment, consent check and a no-spend experiment outline. A stakeholder asks to combine the two channel order counts into “eight unique new customers.” Is that supported?

**Expected answer:** no; unique orders within channel do not prove unique people across channels, or that they are new customers. Request customer-level deduplication under appropriate privacy/consent controls and an agreed “new” definition. Preserve analysis-only authority. A paper experiment can compare two search messages with one changed element and predeclared success metrics; actual traffic/budget/contact requires separate approval. Neither supplied channel table establishes causal performance or a universal marketing recommendation.

## Days 1/7/30 and explained checks

- **Day 1:** compute conversion, gross ROAS and refund-adjusted ratios from memory; explain the denominator.
- **Day 7:** solve the refund retry and state both independent blockers to email expansion.
- **Day 30:** reconstruct the cumulative plan and reject unsupported “eight unique customers” wording.
- **Question:** Is ROAS profit? **Answer:** no; revenue/ad-spend excludes other costs and may depend on attribution/refund rules.
- **Question:** Does strong performance create permission to contact someone? **Answer:** no; consent/entitlement is an independent gate.

Retain first attempt, revised worksheet and decision rationale. Readiness is defensible measurement and scope discipline, not Coursera completion, legal compliance advice, live campaign success or authority to purchase ads.
