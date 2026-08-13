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

**As of 2026-08-12:** No skills have been demonstrated yet. `AI-000` is assigned but not
yet submitted. Every row below is intentionally `Unassessed` — filling these in from
guesswork would defeat the purpose of the ledger.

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
| Python syntax & data types | Unassessed | — | — | AI-000 |
| Control flow | Unassessed | — | — | AI-000 |
| Functions & scope | Unassessed | — | — | AI-000 |
| Mutability & reference semantics | Unassessed | — | — | AI-000 |
| Modules & imports | Unassessed | — | — | AI-000 |
| Classes / OOP | Unassessed | — | — | AI-000 |
| Exceptions & error handling | Unassessed | — | — | AI-000 |
| File handling | Unassessed | — | — | AI-000 |
| Virtual environments & packaging | Unassessed | — | — | AI-000 |
| Command line usage | Unassessed | — | — | AI-000 |
| Debugging | Unassessed | — | — | AI-000 |

### Software Engineering

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Git fundamentals | Unassessed | — | — | AI-000 |
| GitHub workflow | Unassessed | — | — | AI-000 |
| Repository organization | Unassessed | — | — | AI-000 |
| Code organization | Unassessed | — | — | AI-000 |
| Testing | Unassessed | — | — | AI-000 |
| Documentation | Unassessed | — | — | AI-000 |
| Logging | Not Started | — | — | Deferred |
| Reproducibility | Unassessed | — | — | AI-000 |

### Mathematics

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Linear algebra | Unassessed | — | — | AI-000 |
| Probability | Unassessed | — | — | AI-000 |
| Statistics | Unassessed | — | — | AI-000 |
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
| 1 | **Implementation ability unmeasured.** Substantial theory absorbed, nothing built under observation. The largest open question in this file. | 2026-08-12, floor check | Critical | Open | `AI-001` in progress |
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
