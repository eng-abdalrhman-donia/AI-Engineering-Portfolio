# Learning Progress

Skills ledger. This file records what has been **demonstrated**, not what has been read
or watched.

**Status values:** `Not Started` → `Introduced` → `Practiced` → `Applied` → `Comfortable` → `Strong`

**Rules for this file:**
- A status only moves on evidence. The evidence column must point at something real
  (a file, a task ID, a review).
- `Unassessed` means no evidence has been collected yet — it is not the same as
  `Not Started`, which is a positive finding.
- Nothing reaches `Comfortable` or `Strong` without an implementation plus the ability
  to explain it and solve a variation.
- Weaknesses are not deleted when they improve. The record is updated and the earlier
  finding is preserved in the history section.

---

## Current state

**As of 2026-08-14:** First implementation submitted and reviewed. Python is confirmed
working — `Applied` for syntax and functions, `Practiced` for control flow, file handling
and descriptive statistics. The open weakness is engineering discipline, not language
knowledge: shipping unrun code, no tests, and requirement substitution. See the AI-001
findings below.

*(Superseded, kept for the record)* **As of 2026-08-12:** No skills have been demonstrated
yet. `AI-000` is assigned but not yet submitted. Every row below is intentionally
`Unassessed` — filling these in from guesswork would defeat the purpose of the ledger.

**Self-reported level:** *"zero, I don't know anything"* — recorded 2026-08-12,
**subsequently disproved by the floor check the same day.** Preserved here because the
gap between the self-report and the evidence is itself a finding worth keeping.

### Floor check findings — 2026-08-12

Source: [`tasks/AI-000-baseline-assessment/floor-check.md`](tasks/AI-000-baseline-assessment/floor-check.md).
Full review: [`tasks/AI-000-baseline-assessment/REVIEW.md`](tasks/AI-000-baseline-assessment/REVIEW.md).

**Demonstrated, unaided and without lookups:**

| Evidence | What it shows |
|---|---|
| Predicted `print("5" + "2")` → `"52"` | Has genuinely written Python. This is the question that separates writing it from reading about it. |
| Predicted `print(x + y)` → `7` | Basic evaluation |
| Described a loop correctly | Control flow vocabulary present |
| Evaluated `f(3)` for `f(x) = 2x + 1` | Function notation intact |
| Computed mean of 4, 8, 6 and explained the method | Understands averaging conceptually |
| Defined a variable as "a pointer to a place in memory" | Real mental model, C/C++ flavoured. Diverges from Python's name-binding model in ways that will matter later. Noted, not yet corrected. |
| Has used a terminal to install tools | Command line is not foreign |

**Reported prior study** (weak evidence on its own, but decisive in aggregate):

- Python and C++ written previously
- Most of the DeepLearning.AI Machine Learning Specialization completed, stopping partway
  through the final section
- A data analysis course begun and abandoned

### Diagnosis

**Not a beginner. Broad theoretical exposure with near-absent implementation ability.**

These are different problems with different fixes, and conflating them is what produced
the previous stalls. Theory absorbed and never built with generates no felt competence,
which is experienced as knowing nothing, which invites more introductory theory. The loop
has run at least twice.

Stated cause of the last stall, in the intern's words: *"I'm burned with theoretical
content, I love implementing things and interact with them, not only study study like a
fool student."* Treated as a design constraint. Encoded in `CLAUDE.md` §111 and §112.

### Consequence for this ledger

Statuses below stay `Unassessed` despite the floor check. Correctly predicting what
`"5" + "2"` evaluates to is recognition, not production, and this ledger records what can
be produced. Per §59, only implementations move a status — and nothing has been built
under observation yet.

`AI-001` is the first task designed to generate that evidence.

### AI-001 findings — 2026-08-14

Source: [`tasks/AI-001-statistics-tool/stats_tool.py`](tasks/AI-001-statistics-tool/stats_tool.py).
Full review: [`tasks/AI-001-statistics-tool/REVIEW.md`](tasks/AI-001-statistics-tool/REVIEW.md).

**This is the first production evidence in the file.** The statuses below move for the
first time, and they move on execution results rather than on reading the code.

**Verified by running the code, not by inspection:**

| Check | Result |
|---|---|
| Median of `[1, 3, 2]` — odd | `2.0` correct |
| Median of `[1, 2, 3, 4]` — even | `2.5` correct |
| Median of `[10, 1, 3, 2]` — even **and unsorted** | `2.5` correct |
| Median of `[7]` — single element | `7.0` correct |
| Mean and sum of `[4, 8, 6]` | `6.0` and `18.0` correct |
| Program run as submitted | **exit code 1**, uncaught `ValueError` |
| Program run from another directory | **`FileNotFoundError`** — hardcoded relative path |

**Diagnosis revised.** The intern can implement. Seven functions, correct decomposition,
correct arithmetic on the case most likely to be silently wrong. Prior study did convert
into ability; it had simply never been exercised.

The remaining gap is **not knowledge of Python. It is engineering discipline around the
code.** All four of today's failures share one shape:

- the final version was never run before submission → `SUBMISSION.md` claims "all works"
  about a program that exits 1
- answers were never checked against known values → no tests, despite being an explicit
  acceptance criterion
- the requirement was not re-read → the stretch goal (file input) was delivered *instead
  of* the base requirement (`input()`), not in addition to it
- the time limit was ignored → 10 hours spent against a 3.5-hour budget, and the
  20-minute stuck rule was never used

This is a better problem to have than the one expected. Habits are faster to build than
a language.

**Authorship confidence: high.** The code carries the fingerprints of a person learning —
parameters accepted and then immediately overwritten, a nested `int()`/`float()` attempt
where one would do, a redundant `float()` around a division that already returns one.
Generated code does not fail in these ways. `learning.py` independently corroborates it:
Chapter 8 worked through with the intern's own examples and expected output annotated
inline.

**Verified environment** (checked directly, 2026-08-12):

| Tool | Version | Note |
|---|---|---|
| Python | 3.14.6 | working |
| pip | 26.1.2 | working |
| git | 2.55.0.windows.1 | installed; user identity not yet checked |
| numpy | 2.4.4 | installed |
| pandas | 3.0.3 | installed |
| scikit-learn | 1.9.0 | installed |
| matplotlib | — | **not installed**, assigned in AI-000 Block A |

The presence of these libraries is evidence about the machine, not about the intern. It
says nothing about whether any of them can be used, and is recorded here only so setup
time is not spent twice.

### Programming Foundations

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Python syntax & data types | Applied | `stats_tool.py` — f-strings, list comprehension, `float()` conversion, correct `if __name__` guard | None found | Raise difficulty in AI-002 |
| Control flow | Practiced | `stats_tool.py` — `for` accumulation loop, `if/else` on parity | Only simple forms used so far | Nested conditions, `while` loop |
| Functions & scope | Applied | `stats_tool.py` — 7 functions, parameters, return values, one per statistic | Accepts parameters then overwrites them (`calculate_mean`, both median helpers). Suggests parameters are treated as declarations rather than as inputs | Fix in AI-001 rework, then re-check |
| Mutability & reference semantics | Unassessed | — | Not exercised — `sorted()` used, never `.sort()` in place | Will surface with aliasing bugs |
| Modules & imports | Introduced | `import math` present | Imported and never used. `if __name__ == "__main__"` used correctly, but reason for it not yet confirmed | Own module split, later |
| Classes / OOP | Unassessed | — | — | Deferred |
| Exceptions & error handling | Introduced | `try`/`except` used inside `handle_no_number_input`; `raise ValueError` used twice | **`raise` is being used as if it handled the error.** Nothing catches it, so the program exits 1 with a traceback. Core misunderstanding, not a slip | **AI-001 rework fix 1** |
| File handling | Practiced | `read_input()` — `with open(...)`, `.read().splitlines()` | Hardcoded relative filename. `FileNotFoundError` from any other working directory | Flagged, deliberately not required in rework |
| Virtual environments & packaging | Unassessed | — | — | Later |
| Command line usage | Introduced | Program was run at some point during development | The **final** version was not run. Confirmed by the crash it shipped with | AI-001 rework — run before submitting |
| Debugging | Introduced | Solved the even-length median case unaided after being stuck | Solved by searching for the method rather than by reasoning from a worked example. No use of `print()` tracing observed | AI-002 — a deliberate debugging task |
| Testing | **Not Started** | None written, despite being acceptance criterion 7 | Confuses "features I built" with "checks I ran" — `SUBMISSION.md` §How I verified lists design decisions, not verifications | **AI-001 rework fix 3**, then AI-002 |

### Software Engineering

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Git fundamentals | Unassessed | — | Nothing committed yet — AI-001 work is all untracked | Commit AI-001 after rework |
| GitHub workflow | Unassessed | — | — | After first commits |
| Repository organization | Practiced | Files placed in the correct task folder without prompting | `numbers.txt` was named `user_numbers.txt` — task specified the name | Minor |
| Code organization | Applied | One function per statistic, `main()` separated from the maths, clean top-to-bottom read | Duplication between the two median helpers — both re-sort and recount | Noted, not required yet |
| Documentation | Introduced | `SUBMISSION.md` completed; `learning.py` well annotated with expected output | **`SUBMISSION.md` is factually wrong** — "all works" describes a program that exits 1. Design decision stated without the required reason | **AI-001 rework fix 4** |
| Requirement reading | **Weak** | Delivered the stretch goal (file input) *instead of* the base requirement (`input()`). `input()` never called | Substituted a more interesting requirement for the assigned one, silently | **AI-001 rework fix 2** |
| Logging | Not Started | — | — | Deferred |
| Reproducibility | Unassessed | — | — | AI-000 |

### Mathematics

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Linear algebra | Unassessed | — | — | Ask before planning the maths track |
| Probability | Unassessed | — | — | Ask before planning the maths track |
| Statistics | Practiced | `stats_tool.py` — mean, median, min, max, sum implemented by hand and verified correct, including the even-length median | Only descriptive statistics so far. No spread measures, no distributions | Variance and standard deviation, later |
| Calculus | Unassessed | — | — | AI-000 |
| Optimization concepts | Unassessed | — | — | Deferred |

### Data

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| NumPy | Unassessed | — | — | AI-000 |
| pandas | Unassessed | — | — | AI-000 |
| Data cleaning | Unassessed | — | — | AI-000 |
| EDA | Unassessed | — | — | AI-000 |
| Visualization | Unassessed | — | — | AI-000 |
| Feature engineering | Unassessed | — | — | Deferred |
| Data validation | Unassessed | — | — | AI-000 |

### Machine Learning

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Problem formulation | Unassessed | — | — | AI-000 |
| Supervised learning | Unassessed | — | — | AI-000 |
| Regression | Unassessed | — | — | AI-000 |
| Classification | Unassessed | — | — | AI-000 |
| Train/val/test methodology | Unassessed | — | — | AI-000 |
| Overfitting & underfitting | Unassessed | — | — | AI-000 |
| Metric selection | Unassessed | — | — | AI-000 |
| Class imbalance | Unassessed | — | — | AI-000 |
| Data leakage awareness | Unassessed | — | — | AI-000 |
| Error analysis | Unassessed | — | — | Deferred |

### Deep Learning

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Tensors | Unassessed | — | — | AI-000 |
| Forward pass | Unassessed | — | — | AI-000 |
| Loss functions | Unassessed | — | — | AI-000 |
| Gradients & backpropagation | Unassessed | — | — | AI-000 |
| Training loop | Unassessed | — | — | AI-000 |
| Regularization | Not Started | — | — | Deferred |
| TensorFlow / Keras | Unassessed | — | — | AI-000 |

### NLP & Modern AI

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Text preprocessing | Unassessed | — | — | AI-000 |
| Embeddings | Unassessed | — | — | AI-000 |
| Vector similarity | Not Started | — | — | Deferred |
| Attention / transformers | Not Started | — | — | Deferred |
| Tokenization | Not Started | — | — | Deferred |
| Pretrained models | Unassessed | — | — | AI-000 |
| Retrieval / RAG | Not Started | — | — | Deferred |

### AI Engineering & Production

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| APIs | Unassessed | — | — | AI-000 |
| Model serving | Not Started | — | — | Deferred |
| Configuration management | Not Started | — | — | Deferred |
| Basic MLOps | Not Started | — | — | Deferred |
| System design | Not Started | — | — | Deferred |

---

## Identified gaps

*Populated after AI-000 review. Gaps are not removed from this list when addressed —
they are marked resolved with a date and the evidence that resolved them.*

| # | Gap | Detected | Priority | Status | Resolved by |
|---|---|---|---|---|---|
| 1 | **Implementation ability unmeasured.** Substantial theory absorbed, nothing built under observation. The largest open question in this file. | 2026-08-12, floor check | Critical | **Resolved 2026-08-14** | `AI-001` — `stats_tool.py` runs, 7 functions, all six statistics verified correct by execution. He can implement. The finding is preserved because the *direction* of the error matters: ability was underestimated twice in a row, by the intern and then by the manager |
| 7 | **Ships without running the final version.** Submitted a program that exits 1 while reporting "all works" in writing | 2026-08-14, AI-001 | **Critical** | Open | AI-001 rework. This is the single highest-value habit to fix and outranks every technical gap in this table |
| 8 | Believes `raise` handles an error. It creates one — nothing catches it, so the program dies with a traceback | 2026-08-14, AI-001 `stats_tool.py:61,71` | High | Open | AI-001 rework fix 1 |
| 9 | No concept of a test. Described features built when asked for checks run | 2026-08-14, AI-001 `SUBMISSION.md` | High | Open | AI-001 rework fix 3, then a dedicated testing task in AI-002 |
| 10 | **Worked 10 hours against a 3.5-hour budget and never used the 20-minute stuck rule.** Sustainability risk — two prior abandonments are on record | 2026-08-14, AI-001 `SUBMISSION.md` | High | Open | Cause not yet known. Asked for the split between reading, building and being stuck before deciding the fix |
| 11 | Substituted a more interesting requirement for the assigned one, without flagging it | 2026-08-14, AI-001 | Medium | Open | AI-001 rework fix 2 |
| 2 | Theory-without-practice cycle has caused two abandonments (ML Specialization, data analysis course) | 2026-08-12, floor check Q-B | Critical | Mitigated by policy, not resolved | `CLAUDE.md` §112 — learn-then-implement ratio |
| 3 | Mathematics background beyond secondary school unknown — floor check Q11 was not answered | 2026-08-12 | Medium | Open | Ask again before the maths track is planned |
| 4 | Variable model is C/C++ flavoured ("pointer to memory") rather than Python's name-binding model | 2026-08-12, floor check Q2 | Low for now | Open | Address when aliasing or mutable-default bugs first appear |
| 5 | Mathematical notation is sloppy — wrote `4 + 8 + 6 = 18 / 3 = 6`, a chain asserting `18 = 6` | 2026-08-12, floor check Q8 | Low | Open | Correct through technical writing in submissions |
| 6 | Whether prior C++ work produced running programs or only coursework fragments | 2026-08-12 | Low | Open | Will emerge from implementation work |

---

## History

Chronological record of status changes. Earlier findings are never overwritten.

| Date | Topic | Change | Reason |
|---|---|---|---|
| 2026-08-12 | *(all)* | Ledger created, all topics `Unassessed` | Repository initialized; baseline assessment AI-000 assigned |
| 2026-08-12 | *(all)* | Self-report recorded as claim, not finding | Intern reported zero prior programming experience; original six-part diagnostic withdrawn and replaced with a guided first-programs task plus a short floor check |
| 2026-08-12 | Environment | Toolchain verified directly | Python 3.14.6, pip, git, numpy, pandas, sklearn present; matplotlib missing |
| 2026-08-12 | *(all)* | **Self-report disproved.** Level revised from "beginner" to "theory-heavy, implementation-absent" | Floor check submitted. Six of six checkable answers correct, including string concatenation; most of the DeepLearning.AI ML Specialization previously completed |
| 2026-08-12 | *(all)* | Statuses held at `Unassessed` despite the above | Floor check measures recognition, not production. Per §59, only implementations move a status. |
| 2026-08-12 | Gaps 1–6 | Six gaps opened | Derived from floor check evidence and the review in `tasks/AI-000-baseline-assessment/REVIEW.md` |
| 2026-08-14 | *(Programming Foundations)* | **First statuses moved off `Unassessed`.** Python syntax → `Applied`; Functions → `Applied`; Control flow, File handling → `Practiced`; Exceptions, Modules, Debugging, Command line → `Introduced` | `AI-001` submitted. First production evidence in the file. Statuses set from execution results, not from reading the code |
| 2026-08-14 | Statistics | `Unassessed` → `Practiced` | Mean, median, min, max, sum implemented by hand and verified correct on odd, even, even-unsorted and single-element inputs |
| 2026-08-14 | Code organization | `Unassessed` → `Applied` | Clean decomposition into one function per statistic, unprompted |
| 2026-08-14 | Testing | `Unassessed` → **`Not Started`** | A positive finding, not an absence of data. Tests were an explicit acceptance criterion and none were written |
| 2026-08-14 | Gap 1 | **Resolved** | Implementation ability measured and confirmed real. The largest open question in the file is closed |
| 2026-08-14 | Gaps 7–11 | Five gaps opened | All are engineering discipline rather than Python knowledge. Gap 7 — shipping unrun code — is the highest priority item in this file |
| 2026-08-14 | *(overall)* | Diagnosis revised: **"theory-heavy, implementation-absent" → "can implement; lacks engineering discipline"** | `AI-001` review. The §111 finding that recognition overestimates and self-report underestimates held again — a third data point, now from production rather than recognition |
