# Evaluate the decision, not just the model score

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
    R01["Local prerequisite capsule"]
    R02["Actual current course-to-outcome map"]
    R03["Starter fixture: fictional evaluation counts"]
    R04["Worked example"]
    R05["Changed-condition retry"]
    R06["Cumulative mixed-stage exercise"]
    R07["Revision and explained questions"]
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
    click R01 "#local-prerequisite-capsule"
    click R02 "#actual-current-course-to-outcome-map"
    click R03 "#starter-fixture-fictional-evaluation-counts"
    click R04 "#worked-example"
    click R05 "#changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#revision-and-explained-questions"
```

**Text route and direct section links:**

1. [Local prerequisite capsule](#local-prerequisite-capsule)
2. [Actual current course-to-outcome map](#actual-current-course-to-outcome-map)
3. [Starter fixture: fictional evaluation counts](#starter-fixture-fictional-evaluation-counts)
4. [Worked example](#worked-example)
5. [Changed-condition retry](#changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Revision and explained questions](#revision-and-explained-questions)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local prerequisite capsule

An **observation** is one example; a **feature** is an input available when predicting; a **label** is the outcome to predict. **Training** fits a model; **validation** helps choose it; **test** data estimates performance after choices are fixed. **Leakage** occurs when future/held-out information enters training or selection, making performance look better than deployment can reproduce.

**Regression** estimates a numerical outcome or a relationship; **classification** predicts a category. **Correlation** is association, not proof of cause. A **baseline** is a simple reference to beat. A **confidence interval** expresses uncertainty under specified assumptions, not a guarantee about an individual.

For a “needs review” classifier: **TP** = true positive (correct alert), **FN** = false negative (missed positive), **FP** = false positive (unneeded alert), **TN** = true negative. **Accuracy**=(TP+TN)/all; **recall**=TP/(TP+FN); **precision**=TP/(TP+FP). A **subgroup** is a relevant slice of the data. A good overall score can hide failure on one subgroup.

Returning reader: if a model flags nobody, it can have high accuracy when positives are rare, but recall is zero whenever positives exist. Explain why that is unsuitable for detecting important missed cases.

## Actual current course-to-outcome map

Source: [seven displayed courses](https://www.coursera.org/professional-certificates/google-advanced-data-analytics), 2026-12-13. No historical Python-course insertion.

| Course | Learning outcome | Evidence |
|---|---|---|
| 1. [Foundations of Data Science](https://www.coursera.org/learn/foundations-of-data-science) | Roles, privacy/ethics, decision making and PACE (Plan, Analyze, Construct, Execute) | State review objective, permitted use, owner and deployment gates |
| 2. [Go Beyond the Numbers: Translate Data into Insights](https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight) | Explore/communicate data and patterns | Explain label prevalence and subgroup differences before choosing a chart |
| 3. [The Power of Statistics](https://www.coursera.org/learn/the-power-of-statistics) | Sampling, probability, uncertainty and hypothesis reasoning | Distinguish a toy result from representative evidence |
| 4. [Regression Analysis: Simplify Complex Data Relationships](https://www.coursera.org/learn/regression-analysis-simplify-complex-data-relationships) | Fit/interpret regression relationships and assumptions | Explain why association alone cannot justify an intervention |
| 5. [The Nuts and Bolts of Machine Learning](https://www.coursera.org/learn/the-nuts-and-bolts-of-machine-learning) | Prepare data, build/evaluate supervised and unsupervised models in Python, select metrics | Compute confusion-matrix metrics and reject the unsafe aggregate conclusion |
| 6. [Google Advanced Data Analytics Capstone](https://www.coursera.org/learn/google-advanced-data-analytics-capstone) | Integrate analysis/modeling and communicate decisions | Produce a model decision card and changed-case comparison |
| 7. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional skills/resume/application/interview work | Explain limitations without claiming toy evaluation is deployment experience |

Python is used by current outcomes, but this map is not a full prerequisite programming course. If variables/functions/lists are missing, use the [local automation capsule](../ITAutomationPython/ROADMAP.md) and practise simple table arithmetic before modelling.

## Starter fixture: fictional evaluation counts

Two equally sized subgroups in a synthetic held-out set:

```csv
model,group,TP,FN,FP,TN
candidate,A,8,0,1,1
candidate,B,0,2,0,8
```

Rules fixed **before evaluation**: each subgroup must have recall **at least 80%**, total false positives must be **at most 2**, and the service owner authorizes any deployment after representative validation. This author may analyze supplied counts only. Counts are not training data and are too small to establish population fairness or real safety.

## Worked example

1. Sum counts: A=10 examples, B=10; total TP=8,FN=2,FP=1,TN=9.
2. Overall accuracy = (8+9)/20 = **85%**; precision = 8/9 ≈ **88.9%**; recall = 8/10 = **80%**.
3. **Intermediate subgroup table:** A recall=8/8=**100%**; B recall=0/2=**0%**. A accuracy=90%, B accuracy=80%.
4. False-positive budget passes (1≤2), but subgroup recall fails. Expected decision: **do not deploy under this contract**, even though overall recall meets 80%.
5. Compare a trivial all-negative baseline: ten actual positives, ten actual negatives; accuracy=10/20=50%, recall=0%. Beating that baseline does not override the subgroup gate.

Why? An overall 80% recall does not mean 80% of B's important cases are caught. Selecting a metric after seeing scores would also weaken the test's credibility.

## Changed-condition retry

**New candidate results only:** retain A unchanged; B becomes `TP=2,FN=0,FP=2,TN=6`. Keep the same subgroup recall and false-positive gates, dataset size and deployment authority.

**Try:** should the new candidate pass because it fixes B?

**Explained answer:** A and B recall now both 100%; total accuracy remains (10+7)/20=**85%**. Total FP=**3**, exceeding the fixed budget of 2. Precision=10/13≈**76.9%**. Do not deploy under the unchanged contract. This shows why equal accuracy can conceal very different operational effects. Seek a genuinely improved candidate or an explicitly approved business-policy change; do not silently loosen the budget.

## Cumulative mixed-stage exercise

Write a PACE project card: question, data scope, label definition, split policy, cleaning/feature availability, baseline, model comparison, subgroup results, operational burden and uncertainty. Would adding a “resolved_after_review” feature be legitimate if it is only known after the model's decision?

**Expected answer:** no; that is outcome-time leakage. Exclude it from prediction-time inputs. Keep training/validation/test roles separate; do not repeatedly tune on this held-out fixture and still call it untouched. Both supplied candidates fail at least one original gate. Record exact matrices rather than one aggregate score. Request more representative cases and uncertainty analysis, especially B's two positives. Two successes cannot establish stable 100% population recall.

## Revision and explained questions

- **Day 1:** recreate all four counts/metric definitions and compute original A/B recall.
- **Day 7:** solve the changed candidate blind and explain the unchanged accuracy but changed harm/burden.
- **Day 30:** reproduce the project card with a new leakage example; distinguish model selection from authorization.
- **Question:** Can overall 85% accuracy justify a subgroup launch? **Answer:** no; subgroup evidence and the actual decision rule are required.
- **Question:** Does a high correlation establish a useful intervention? **Answer:** no; confounding, temporal order and causal evidence matter.

Retain first calculation, correction and rationale. Readiness means defending the metric/decision chain on unfamiliar supplied counts, not merely memorizing formulas. This is not passing Coursera coursework, independent model validation or deployment permission.
