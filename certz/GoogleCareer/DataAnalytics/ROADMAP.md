# Ask, clean, analyze, explain

<!-- certzdesk:roadmap-flow:start -->
## Visual roadmap

**Check award, cost and eligibility first:** [Open this credential's overview](README.md).
Free learning is not automatically a free award; entry and booking holds still apply.

Follow the arrows from top to bottom. This is the guide's **reading order**,
not an issuer prerequisite graph or proof of exam readiness. Use the numbered
section links below; some viewers disable diagram clicks. Each box is one
distinct lesson in this credential's guide.
Close the notes after each section, recall one idea, compare and repair.
If the diagram is unavailable, the numbered links below are the same route.

```mermaid
---
config:
  theme: neutral
---
flowchart TD
    accTitle: Roadmap reading order and revision loop
    accDescr: Read consecutive section boxes from top to bottom. After the final section, retry if recall is difficult or choose your next learning gap.
    START(["Start here"])
    R01["Local prerequisite and refresher"]
    R02["Actual course-to-outcome map"]
    R03["Starter fixture: a fictional support batch"]
    R04["Worked example with intermediate results"]
    R05["Changed-condition retry"]
    R06["Cumulative mixed-stage exercise"]
    R07["Days 1/7/30 and readiness"]
    RECALL{"Can you explain it<br/>without notes?"}
    REPAIR["Choose the section you missed<br/>Recall, compare, repair and retry"]
    NEXT(["Choose the next real learning gap"])
    START --> R01
    R01 --> R02
    R02 --> R03
    R03 --> R04
    R04 --> R05
    R05 --> R06
    R06 --> R07
    R07 --> RECALL
    RECALL -->|"Not yet"| REPAIR
    REPAIR -. "Retry after targeted repair" .-> RECALL
    RECALL -->|"Yes: keep revising"| NEXT
    click R01 "#local-prerequisite-and-refresher"
    click R02 "#actual-course-to-outcome-map"
    click R03 "#starter-fixture-a-fictional-support-batch"
    click R04 "#worked-example-with-intermediate-results"
    click R05 "#changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#days-1730-and-readiness"
```

**Text route and direct section links:**

1. [Local prerequisite and refresher](#local-prerequisite-and-refresher)
2. [Actual course-to-outcome map](#actual-course-to-outcome-map)
3. [Starter fixture: a fictional support batch](#starter-fixture-a-fictional-support-batch)
4. [Worked example with intermediate results](#worked-example-with-intermediate-results)
5. [Changed-condition retry](#changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Days 1/7/30 and readiness](#days-1730-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local prerequisite and refresher

A **row** is one observation; a **column** records an attribute. A **key** identifies a record; a **duplicate** repeats the same observation. **Missing** means not observed/available; it is not automatically zero. A **population** is the group of interest; a **sample** is the observed subset.

The **mean** is sum divided by count; the **median** is the middle ordered value (average the middle pair for an even count). A **denominator** defines who is counted in a rate. **Bias** is a systematic distortion; missingness can be biased if hard cases are less likely to be recorded. **SQL** expresses operations on tables; **Python** is a programming language for repeatable data work. A **dashboard** displays selected metrics; it does not make the underlying data correct.

Returning reader: average 10, 20 and a missing value. Expected: observed mean 15 over two recorded values, with one missing; not 10 over three values. State what the mean describes.

## Actual course-to-outcome map

Source: [nine displayed courses](https://www.coursera.org/professional-certificates/google-data-analytics), 2026-12-13. Course-level mapping, original evidence checks.

| Course | Outcome to learn | Local evidence |
|---|---|---|
| 1. [Foundations: Data, Data, Everywhere](https://www.coursera.org/learn/foundations-data) | Analyst workflow, data-informed questions and ethics | Define who uses the ticket-time metric and for what decision |
| 2. [Ask Questions to Make Data-Driven Decisions](https://www.coursera.org/learn/ask-questions-make-decisions) | Clear questions, stakeholders and structured thinking | Write “mean observed resolution minutes by region for this supplied batch” |
| 3. [Prepare Data for Exploration](https://www.coursera.org/learn/data-preparation) | Data collection, structure, access and quality | Define key, unit, missingness and authorized purpose |
| 4. [Process Data from Dirty to Clean](https://www.coursera.org/learn/process-data) | Cleaning, validation and documented transformations | Deduplicate T3 without turning missing T4 into zero |
| 5. [Analyze Data to Answer Questions](https://www.coursera.org/learn/analyze-data) | Spreadsheet/SQL calculations and structured analysis | Compute complete-case mean and regional denominators |
| 6. [Share Data Through the Art of Visualization](https://www.coursera.org/learn/visualize-data) | Match charts and narrative to the question | Present values with missingness, scope and uncertainty |
| 7. [Introduction to Data Analysis Using Python](https://www.coursera.org/learn/introduction-to-data-analysis-using-python) | Repeatable analysis with Python | Describe a reproducible load/validate/group/aggregate sequence |
| 8. [Google Data Analytics Capstone: Complete a Case Study](https://www.coursera.org/learn/google-data-analytics-capstone) | Integrate the workflow into a defensible case study | Produce the cumulative decision note |
| 9. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional applications, skills, resume and interview practice | Explain your own analysis without claiming simulated data is customer work |

## Starter fixture: a fictional support batch

```csv
ticket_id,region,resolution_minutes
T1,A,10
T2,A,20
T3,B,30
T3,B,30
T4,B,
T5,A,60
```

Rules: IDs identify tickets, exact repeated rows are ingestion duplicates, all observed durations are minutes, blank means unknown. The service owner asks whether the batch supports a claim that **every region's mean resolution is at most 40 minutes**. You may analyze this sanitized fictional batch, not change service targets or publish customer records. A complete-case metric is acceptable as a description only if denominators/missingness are explicit; missing data prevents an unconditional regional promise.

## Worked example with intermediate results

1. **Validate and deduplicate:** six raw rows become five unique tickets. Repeated T3 is one ticket, not two independent observations.
2. **Expose missingness:** four durations are present; T4 is missing. Intermediate table: `A:3 complete/3 total; B:1 complete/2 total`.
3. **Calculate:** complete observed values are 10,20,30,60; sum 120; observed mean **30 minutes**; median **25 minutes**. Region A mean = 90/3 = **30**; region B observed mean = 30/1 = **30**.
4. **Interpret carefully:** the recorded values meet the threshold, but B has 50% missingness. “Every region meets the target” is not established for all tickets. Missing slow cases could reverse the decision.
5. **Report:** “Observed complete-case means are 30 in both regions; one of two B tickets lacks duration. Obtain T4's actual value before a full-batch target claim.” Do not silently drop B or impute zero.

An uncleaned mean would count T3 twice: 150/5 = 30, accidentally the same number. That numerical coincidence does not validate the pipeline; counts and denominators would still be wrong.

## Changed-condition retry

**New verified fixture evidence:** T4's reconciled duration is **100 minutes**. All other rows, units, threshold and permissions remain.

**Try before reading:** what does the overall mean describe, and which regions meet the explicit per-region threshold?

**Explained answer:** total sum 220 over five unique tickets gives overall mean **44**, a descriptive batch statistic with no aggregate target specified. A remains 30 and meets the explicit per-region threshold of at most **40 minutes**; B is (30+100)/2 = **65** and fails that threshold. Therefore the claim that every region meets the threshold is false. Correct the earlier incomplete conclusion with provenance; do not rewrite history as if T4 was always known.

## Cumulative mixed-stage exercise

Use the reconciled batch. Supply a data dictionary, cleaning log, SQL-like aggregation, one chart specification and a two-paragraph recommendation. Explain why an overall mean cannot allocate regional resources by itself.

**Expected answer:** key=ticket_id; duration unit=minutes; one duplicate removed; T4 corrected from a verified source. Group unique rows by region and compute sum/count: A=90/3, B=130/2. A simple two-bar regional chart with denominators communicates the contrast; a target line at 40 is useful. Overall 44 does not mean every region is 44. Request more representative data and context before claiming a permanent staffing cause; this tiny batch demonstrates arithmetic, not causality or a population estimate.

**Extra boundary:** if T3's duplicate instead had duration 35, do not arbitrarily keep the last row. Quarantine the conflicting identity and reconcile source authority before publishing a final metric.

## Days 1/7/30 and readiness

- **Day 1:** rebuild deduplication and missingness tables, then compute observed mean/median without the solution.
- **Day 7:** solve the T4=100 retry and explain why “overall” and “each region” are different claims.
- **Day 30:** rebuild the cumulative note and handle the conflicting T3 value without inventing a tie-breaker.
- **Question:** Is missing equal to zero? **Answer:** no; zero is a measured value and changes the denominator and sum.
- **Question:** Does unchanged mean after deduplication prove duplicate rows are harmless? **Answer:** no; the equal result is accidental, while record counts remain wrong.

Proceed when you can reproduce the metric from raw rows and state the unit, key, denominator, missingness and limits. Keep first attempt and corrections. No local arithmetic check proves Coursera completion, job readiness or safe access to real data.
