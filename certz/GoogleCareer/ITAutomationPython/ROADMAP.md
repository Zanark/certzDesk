# Automation that is safe to run twice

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
    R01["Local prerequisite and returning-reader capsule"]
    R02["Actual course-to-outcome map"]
    R03["Starter fixture: fictional report housekeeping"]
    R04["Worked example with intermediate outputs"]
    R05["Changed-condition retry"]
    R06["Cumulative mixed-stage exercise"]
    R07["Retrieval and readiness"]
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
    click R01 "#local-prerequisite-and-returning-reader-capsule"
    click R02 "#actual-course-to-outcome-map"
    click R03 "#starter-fixture-fictional-report-housekeeping"
    click R04 "#worked-example-with-intermediate-outputs"
    click R05 "#changed-condition-retry"
    click R06 "#cumulative-mixed-stage-exercise"
    click R07 "#retrieval-and-readiness"
```

**Text route and direct section links:**

1. [Local prerequisite and returning-reader capsule](#local-prerequisite-and-returning-reader-capsule)
2. [Actual course-to-outcome map](#actual-course-to-outcome-map)
3. [Starter fixture: fictional report housekeeping](#starter-fixture-fictional-report-housekeeping)
4. [Worked example with intermediate outputs](#worked-example-with-intermediate-outputs)
5. [Changed-condition retry](#changed-condition-retry)
6. [Cumulative mixed-stage exercise](#cumulative-mixed-stage-exercise)
7. [Retrieval and readiness](#retrieval-and-readiness)

After a break: reconstruct the last example before moving on.
A missed explanation means revisit that section, not restart every credential.
<!-- certzdesk:roadmap-flow:end -->

## Local prerequisite and returning-reader capsule

A **script** is a saved sequence of instructions. A **variable** names a value; a **list** stores several values; a **dictionary** maps a key to a value. A **loop** repeats an action; a **function** gives a reusable operation a name. A **condition** chooses a branch. An **exception** reports failure; ignoring it is not recovery.

An OS **path** identifies a file. A **regular expression** is a pattern for recognizing text; it is not proof the text has permission to cause an action. **Git** records versions locally; **GitHub** is an optional remote collaboration service. A **test** compares observed behavior with an expectation. **Idempotent** means repeating the same request has the same intended effect, rather than duplicating it. A **dry run** reports proposed changes without making them. **Configuration management** reconciles machines with a declared desired state.

Returning reader: explain why “try again” can create two emails or delete the wrong record. Expected: a retry without a stable identity and side-effect policy can repeat an action; retries require more than a loop.

## Actual course-to-outcome map

Source: [seven displayed courses](https://www.coursera.org/professional-certificates/google-it-automation), 2026-12-13. These are course-level outcomes and original local checks, not a gated-lesson inventory.

| Current course | Outcome to practice | Evidence |
|---|---|---|
| 1. [Crash Course on Python](https://www.coursera.org/learn/python-crash-course) | Types, conditions, loops, functions and collections | Classify three fixture hosts without changing them |
| 2. [Using Python to Interact with the Operating System](https://www.coursera.org/learn/python-operating-system) | Files, processes, text patterns, testing and OS interaction | Parse CSV input; reject a malformed size, preserve source data |
| 3. [Introduction to Git and GitHub](https://www.coursera.org/learn/introduction-git-github) | Version history, branches, collaboration and rollback | Draw before/after versions on paper; explain what belongs outside history |
| 4. [Troubleshooting and Debugging Techniques](https://www.coursera.org/learn/troubleshooting-debugging-techniques) | Reproduce defects, isolate causes, investigate slowness/resource use | Diagnose why a second run proposes the same action |
| 5. [Configuration Management and the Cloud](https://www.coursera.org/learn/configuration-management-cloud) | Desired state, managed infrastructure and scale | Separate a proposed plan from authorized application and verification |
| 6. [Automating Real-World Tasks with Python](https://www.coursera.org/learn/automating-real-world-tasks-python) | Combine file/data processing and reports into a workflow | Produce the cumulative manifest and summary, not a live fleet change |
| 7. [Accelerate Your Job Search with AI](https://www.coursera.org/learn/accelerate-your-job-search-with-ai) | Optional skills/job search/resume/interview work | Describe the automation and its actual limits truthfully |

## Starter fixture: fictional report housekeeping

Read-only records. No actual file deletion, remote connection or Git operation is needed.

```csv
host,file_id,age_days,size_mb,owner_approved,legal_hold
alpha,R1,45,120,true,false
alpha,R2,10,40,true,false
beta,R3,50,80,false,false
gamma,R4,90,200,true,true
```

**Authority and business rules:** propose an archive only when age is **greater than 30**, owner approval is true and legal hold is false. “Archive” means preserve a recoverable copy and verify it before any separately authorized source deletion. This exercise authorizes a plan only. Use `(host,file_id)` as stable identity; never parse a filename into an executable command. A completed archive receipt suppresses the same proposal on later runs. Size must be a nonnegative number.

Initial receipt set: empty.

## Worked example with intermediate outputs

1. Read each record as data, not instructions. Convert `age_days` and `size_mb` to numbers; compare boolean values explicitly, not Python's truthiness of the string `"false"`.
2. Evaluate predicates separately:

```text
alpha/R1: age=true, approval=true, hold_clear=true  -> propose archive
alpha/R2: age=false                              -> keep
beta/R3:  age=true, approval=false               -> keep
gamma/R4: age=true, approval=true, hold_clear=false -> keep
```

3. Expected dry-run result: `proposed=[alpha/R1]; proposed_mb=120; changed=0; invalid=0`.
4. A reviewed later system would save a receipt only after an authorized archive copy passes integrity checks. With a supplied completed receipt for `alpha/R1`, the second plan should be empty.
5. Failure diagnosis: if every rerun proposes R1 again, inspect identity normalization and receipt lookup before adding sleep/retry. If a copy failed, do not mark it complete to make the dashboard green.

The order matters: a receipt written before verifying the copy can suppress a necessary retry and lose recoverability. Version control can restore code but cannot magically restore a deleted source file.

## Changed-condition retry

**Changed business rule, explicitly:** retention threshold becomes **greater than or equal to 10 days**. Legal hold, owner approval, plan-only authority and archive-verification rules are unchanged. Supply a completed receipt for `alpha/R1`.

**Question:** Which new proposal is valid?

**Explained answer:** only `alpha/R2`, 40 MB. R1 is suppressed by its receipt. R3 still lacks approval; R4 still has a legal hold. A retention change does not authorize bypassing legal controls. At exactly 10 days R2 now qualifies, which distinguishes `>=` from the old `>`.

## Cumulative mixed-stage exercise

Start again with the **original >30-day rule and empty receipts**. Add this record:

```csv
delta,R5,60,unknown,true,false
```

Design a parser → validator → planner → reviewer → hypothetical executor → verifier → receipt workflow. Write test inputs, expected outcomes and a sanitized summary for a colleague. Explain where version control helps and where it cannot undo data loss.

**Expected answer:** report R5 as invalid, not as zero MB or a guessed size. R1 remains the sole eligible valid proposal; no changes occur. A conservative workflow may block the whole batch pending correction, but must label that policy instead of silently archiving R5. Tests include 30 days (not eligible), false approval (blocked), hold true (blocked), completed receipt (suppressed), invalid size (error), and duplicate stable ID (reject or explicitly deduplicate, never double-count). Keep credentials, private paths and receipts with personal data out of public Git history.

## Retrieval and readiness

- **Day 1:** rebuild the four-row decision table without code. Define idempotence and dry run.
- **Day 7:** reproduce the changed threshold/receipt answer from scratch. Explain why the string `"false"` needs explicit parsing.
- **Day 30:** solve the cumulative malformed-record case, then introduce a failed copy and show why no completed receipt is written.
- **Question:** Is a retry always safe? **Answer:** only with controlled side effects, stable identity and a verified state transition.
- **Question:** Does Git rollback recover deleted customer data? **Answer:** not unless that exact data was independently and appropriately preserved; code history is not a backup policy.

Save first attempt, corrected table and rationale. Proceed when the same rules produce the same plan twice and every proposed side effect has an owner, evidence and recovery path. This is safe-design practice, not proof that platform labs or real fleet operations were completed.
