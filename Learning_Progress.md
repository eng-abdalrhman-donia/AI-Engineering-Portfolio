# Learning Progress

Skills ledger. This file records what has been **demonstrated**, not what has been read
or watched.

**Status values:** `Not Started` → `Introduced` → `Practiced` → `Applied` → `Comfortable` → `Strong`,
plus `Unassessed`. Defined once in [CLAUDE.md](CLAUDE.md) §3.3 — this file follows that vocabulary.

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

**As of 2026-08-15:** `AI-001` **ACCEPTED**. First real code in the repository:
[`stats_tool.py`](tasks/AI-001-statistics-tool/stats_tool.py) and
[`test_stats.py`](tasks/AI-001-statistics-tool/test_stats.py), both verified by execution.

Python is confirmed — `Applied` for syntax and functions; `Practiced` for control flow,
exceptions, file handling, modules, testing, debugging and descriptive statistics. Testing
and debugging both moved from nothing to working in a single session.

The open weakness is **process, not capability**: three rework rounds were needed because
the acceptance criteria were not read back against the code before resubmitting. Green
tests were also read as "finished" while the program was visibly broken for a real user.
Both are addressed in AI-002.

**Added 2026-09-09.** Git was assessed for the first time, from history rather than from a
task. Five commits exist and are pushed to GitHub, so `Git fundamentals` moves to
`Practiced` and `GitHub workflow` to `Introduced`. The weakness is commit hygiene, not the
tool: unrelated concerns are bundled into one commit, and the messages were suggested
rather than written. This row was three weeks stale before anyone looked.

*(Superseded)* **As of 2026-08-14:** First implementation submitted and reviewed. Python
is confirmed working — `Applied` for syntax and functions, `Practiced` for control flow,
file handling and descriptive statistics. The open weakness is engineering discipline, not
language knowledge: shipping unrun code, no tests, and requirement substitution.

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
fool student."* Treated as a design constraint. Encoded in `CLAUDE.md` §3.2 (evidence over self-report) and §4.2 (learn then implement).

### Consequence for this ledger

Statuses below stay `Unassessed` despite the floor check. Correctly predicting what
`"5" + "2"` evaluates to is recognition, not production, and this ledger records what can
be produced. Per `CLAUDE.md` §3.1, only implementations move a status — and nothing has been built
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
| Functions & scope | Applied | `stats_tool.py` — 8 functions, one job each, callers check returned flags | Round one accepted parameters then overwrote them. **Corrected 2026-08-15** — dead parameters removed and call sites updated | Raise difficulty in AI-002 |
| Mutability & reference semantics | Unassessed | — | Not exercised — `sorted()` used, never `.sort()` in place | Will surface with aliasing bugs |
| Modules & imports | Practiced | `test_stats.py:14` — `import stats_tool`, called as `stats_tool.calculate_median(...)`. Chose whole-module import over named imports and gave a reason | `if __name__ == "__main__"` used correctly, but the reason for it is still unconfirmed — worth asking | Ask why the `__main__` guard matters |
| Classes / OOP | Unassessed | — | — | Deferred |
| Exceptions & error handling | Practiced | `stats_tool.py:62-70` — `try`/`float()`/`except ValueError`, returning a flag the caller checks. 8 inputs, exit 0 throughout | Began by believing `raise` *handled* an error. **Corrected** — now understands `raise` creates it, the caller catches it, and an uncaught error exits 1. Has not met `finally`, custom exceptions, or catching across a call chain | AI-002 — `try`/`except` around file access |
| File handling | Practiced | `read_txt_data()` — `with open(...)`, `.read().splitlines()`. Deleted on manager's decision once `input()` replaced it | Hardcoded relative filename; `FileNotFoundError` from any other directory. Deliberately never fixed | **AI-002** — real data files, paths, missing-file handling |
| Virtual environments & packaging | Unassessed | — | — | Later |
| Command line usage | Practiced | Ran `stats_tool.py` and `test_stats.py` repeatedly through three rework rounds | — | — |
| Debugging | **Practiced** | **Found the `['']` bug unaided** — worked out that pressing Enter yields `['']`, not `[]`, so the empty check passed when it should not have. Diagnosed, fixed (`stats_tool.py:57`), and reported it without being asked | Found by reasoning about the data, which is the right instinct. No debugger use yet, no `print()` tracing through a call chain | AI-002 — debug code he did not write |
| Testing | **Practiced** | `test_stats.py` — 4 checks, all pass. Wrote his own `check()` harness and **explained the concept correctly in his own words** in the file header | Went from *"I know nothing about testing"* to a working suite in one session. Tests are written *after* the code, so they confirm rather than drive. Has not met `pytest`. Functions that print *and* return make output messy — shown, not yet fixed | **AI-002 — write the tests first** |

### Software Engineering

| Topic | Status | Evidence | Weaknesses | Next Action |
|---|---|---|---|---|
| Git fundamentals | **Practiced** | 5 commits 2026-08-12 → 2026-08-15, all pushed to `origin/main`. `.gitignore` in place from the first commit. Split the 2026-08-15 work into separate commits as suggested | Commits bundle unrelated concerns — `8868d51` mixes his `stats_tool.py` with the manager's `REVIEW.md` and both progress ledgers. Two docs-only commits typed `feat:` instead of `docs:`; one message names one file while changing two. Messages were suggested by the manager on 2026-08-15, so their wording is **not** independent evidence. No branch used yet | AI-002 — one concern per commit, correct type, and write the message himself |
| GitHub workflow | **Introduced** | Remote `origin` configured; local `main` is level with `origin/main`, so every commit is pushed | Push only. No branches, no pull requests, no issues. Not yet exercised beyond `git push` | Introduce a branch when AI-002 hits a rework round |
| Repository organization | Practiced | Files placed in the correct task folder without prompting | `numbers.txt` was named `user_numbers.txt` — task specified the name | Minor |
| Code organization | Applied | One function per statistic, `main()` separated from the maths, clean top-to-bottom read | Duplication between the two median helpers — both re-sort and recount | Noted, not required yet |
| Documentation | Practiced | `SUBMISSION.md` — design decisions with reasons, an honest "what does not work", a specific "where I got stuck". `learning.py` annotated with expected output. `test_stats.py` header explains testing in his own words | Round one claimed "all works" about a crashing program — **corrected**. Made an unmeasured performance claim ("much better execution speed") — corrected to *measure it or do not claim it*. "How I verified it" still not filled with the four test results | AI-002 — documentation standard raised |
| Requirement reading | Practiced | Round three completed all five requested fixes plus the one marked optional | Round one delivered the stretch goal instead of the base requirement. Three rework rounds were needed, with the same items raised more than once — the criteria list was not read back against the code before resubmitting | **AI-002 — self-check against acceptance criteria before submitting** |
| Giving and taking review | **Practiced** | Argued back correctly when handed a decision that was the manager's to make ("delete or wire up `read_txt_data()` — this is your decision, not mine"). Acted on every other point, or gave a reason instead. **2026-09-09 — second instance, and this one was a proposal rather than a pushback:** reviewed the `AI-002` task document and identified that mixing teaching into a specification made both worse. Proposed splitting it into `LESSON.md` + `TASK.md`. Accepted; now the standard for every task ([docs/TASK_SYSTEM.md](docs/TASK_SYSTEM.md) §2) | Appeared unprompted in week one and again in week five. Exactly the behaviour `CLAUDE.md` §1.3 asks for. Moving from *"that decision is not mine"* to *"here is a better design"* is a step up | Keep encouraging. Watch whether this transfers to reviewing **code** structure, not only document structure |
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
| 7 | ~~**Ships without running the final version.**~~ **Withdrawn same day — the manager was wrong.** The intern did run it. He believed a traceback ending in his own error message was correct output. The real gap is Gap 8, not a discipline failure. "All works" was an honest report of a genuine belief, not an unchecked claim | 2026-08-14, AI-001 | — | **Withdrawn 2026-08-14** | Superseded by Gap 8. Kept visible because the misdiagnosis is instructive: the manager inferred a habit from an artifact without asking, and the artifact had a second explanation |
| 8 | **Believes `raise` handles an error, and that a traceback is normal output.** `raise` creates the error; nothing catches it, so the program dies. Confirmed directly by the intern: *"I thought that this is the normal behavior"* | 2026-08-14, AI-001 `stats_tool.py:61,71` + intern's own account | Critical | **Resolved 2026-08-15** | `stats_tool.py:62-70` — handles cleanly, exit 0 on all 8 inputs. Also learned what an exit code is and why `1` means failure to the wider system |
| 9 | **No concept of a test.** Read "write 3 checks" as "handle 3 cases". Confirmed by the intern: *"I thought that you asked me to add 3 test checks"* | 2026-08-14, AI-001 `SUBMISSION.md` + intern's own account | High | **Resolved 2026-08-15** | `test_stats.py` — 4 passing checks and a correct explanation of the concept in his own words. Note the unlock: the framing that landed was *"you already test with your eyes; a test file is the same thing written down so the computer looks instead"* |
| 12 | **Returns `True` on one path and implicit `None` on another.** Worked only because `None` is falsy; any direct comparison breaks | 2026-08-15, AI-001, found by the intern's own test 4 | Medium | **Resolved 2026-08-15** | `stats_tool.py:60,70` — explicit `return False` added. Found by a test rather than by review, which is the first time that has happened |
| 13 | **Tests passed while the program was visibly broken** — the prompt was written on a commented-out line, so users saw a blank screen. Green tests were read as "finished" | 2026-08-15, AI-001 `stats_tool.py:58` | Medium | Open | Standing rule: run the program *and* the tests before submitting. Neither replaces the other |
| 14 | **Claimed a performance benefit without measuring it** — *"much better execution speed"* for comma-splitting, against a version never built, on an input of six numbers | 2026-08-15, AI-001 `SUBMISSION.md` | Medium | Open | Rule given: measure it or do not claim it. Will matter most when model accuracy claims start |
| 10 | **Worked 10 hours against a 3.5-hour budget and never used the 20-minute stuck rule.** Sustainability risk — two prior abandonments are on record | 2026-08-14, AI-001 `SUBMISSION.md` | High | Open | Cause not yet known. Asked for the split between reading, building and being stuck before deciding the fix |
| 11 | Delivered the stretch goal instead of the base requirement. **Downgraded after the intern's account** — he read "extra, only if you finish" as a challenge to attempt the harder option, not as work to do afterwards. A fair reading of wording the manager chose | 2026-08-14, AI-001 | Low | Open | AI-001 rework fix 2. Shared lesson: task wording states requirements explicitly, and the intern flags any substitution he makes |
| 2 | Theory-without-practice cycle has caused two abandonments (ML Specialization, data analysis course) | 2026-08-12, floor check Q-B | Critical | Mitigated by policy, not resolved | `CLAUDE.md` §4.2 — learn-then-implement ratio |
| 3 | Mathematics background beyond secondary school unknown — floor check Q11 was not answered | 2026-08-12 | Medium | Open | Ask again before the maths track is planned |
| 15 | **Prior ML study has decayed.** Intern reports: *"I almost forgot everything I studied before, I need to review and study over again for a lot of things."* Invalidates the roadmap's Phase 2 premise, which assumed the ML Specialization content survived as recognition and needed only to be built | 2026-08-15, intern's own account | **High** | Open | Roadmap Phase 2 re-scoped from *rebuild what you know* to *learn it properly by building it*. **Method does not change** — `CLAUDE.md` §4.2 and §4.3 already forbid re-watching lectures. Only pacing changes: smaller slices, no assumed prerequisites in task headers. **Do not accept the extent of this at face value** — per `CLAUDE.md` §3.2 the same self-report was measured false on 2026-08-12. Re-measure with a build task when Phase 2 opens, and adjust speed in whichever direction the evidence points |
| 16 | SQL — self-reported as *"a little bit"*. No evidence either way | 2026-08-15, intern's own account | Low | Open | Do not plan around it. Probe with a small query task when Phase 1 reaches SQL |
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
| 2026-08-12 | *(all)* | Statuses held at `Unassessed` despite the above | Floor check measures recognition, not production. Per `CLAUDE.md` §3.1, only implementations move a status. |
| 2026-08-12 | Gaps 1–6 | Six gaps opened | Derived from floor check evidence and the review in `tasks/AI-000-baseline-assessment/REVIEW.md` |
| 2026-08-14 | *(Programming Foundations)* | **First statuses moved off `Unassessed`.** Python syntax → `Applied`; Functions → `Applied`; Control flow, File handling → `Practiced`; Exceptions, Modules, Debugging, Command line → `Introduced` | `AI-001` submitted. First production evidence in the file. Statuses set from execution results, not from reading the code |
| 2026-08-14 | Statistics | `Unassessed` → `Practiced` | Mean, median, min, max, sum implemented by hand and verified correct on odd, even, even-unsorted and single-element inputs |
| 2026-08-14 | Code organization | `Unassessed` → `Applied` | Clean decomposition into one function per statistic, unprompted |
| 2026-08-14 | Testing | `Unassessed` → **`Not Started`** | A positive finding, not an absence of data. Tests were an explicit acceptance criterion and none were written |
| 2026-08-14 | Gap 1 | **Resolved** | Implementation ability measured and confirmed real. The largest open question in the file is closed |
| 2026-08-14 | Gaps 7–11 | Five gaps opened | All are engineering discipline rather than Python knowledge. Gap 7 — shipping unrun code — is the highest priority item in this file |
| 2026-08-14 | *(overall)* | Diagnosis revised: **"theory-heavy, implementation-absent" → "can implement; lacks engineering discipline"** | `AI-001` review. The §3.2 finding that recognition overestimates and self-report underestimates held again — a third data point, now from production rather than recognition |
| 2026-08-14 | Gap 7 | **Withdrawn hours after being opened.** Diagnosis corrected from *"ships without running"* to *"ran it, misread the output"* | The intern stated he had tested it and believed the traceback was normal. The code supports him — the message inside `raise` is what someone writes when they think that is how you report a problem. **Manager error: a habit was inferred from an artifact without asking, and the artifact had a second explanation.** Same error class as the 2026-08-12 downgrade on self-report. Recorded twice now |
| 2026-08-14 | Gaps 8, 9 | Reclassified from technical detail to **root cause**, on the intern's own account | Gap 8 absorbs the withdrawn Gap 7 and is now Critical. Gap 9 confirmed as a never-encountered concept rather than a skipped step, which changes it from a correction into a teaching task |
| 2026-08-15 | Testing | **`Not Started` → `Practiced`** | `AI-001` accepted. `test_stats.py`, 4 passing checks, own `check()` harness, concept explained correctly in his own words. Went from "I know nothing about testing" to a working suite inside one session |
| 2026-08-15 | Debugging | `Introduced` → **`Practiced`** | Found the `['']` empty-input bug unaided, diagnosed it by reasoning about the data, fixed it, and reported it without being asked. First independent debugging in the file |
| 2026-08-15 | Exceptions & error handling | `Introduced` → `Practiced` | Misunderstanding corrected. Program handles 8 inputs cleanly, exit 0 throughout. Also learned what an exit code is |
| 2026-08-15 | Modules & imports, Command line, Documentation, Requirement reading | `Introduced`/`Weak` → `Practiced` | Evidence across `test_stats.py`, three rework rounds, and a rewritten `SUBMISSION.md` |
| 2026-08-15 | *(new row)* Giving and taking review | → `Practiced` | Correctly refused a decision that belonged to the manager. Acted on every other review point or argued back with a reason |
| 2026-08-15 | Gaps 8, 9, 12 | **Resolved** | `AI-001` accepted, all nine criteria verified by execution |
| 2026-08-15 | Gaps 12–14 | Three gaps opened, two resolved same day | Gap 12 was found by the intern's own test rather than by review — the first time a test caught something a human read past |
| 2026-08-15 | *(overall)* | **`AI-001` ACCEPTED.** Diagnosis now: *can implement, can test, can debug; needs to close the loop before submitting* | Three rework rounds, all criteria met. The remaining weakness is process — reading the criteria back against the code — not capability |
| 2026-09-09 | Git fundamentals | `Unassessed` → **`Practiced`** | Assessed from Git history for the first time, during the `CLAUDE.md` refactor. Five commits exist and are pushed; the ledger had still said *nothing committed yet*, which was false from 2026-08-14 onward. Recorded late — manager failure, not his |
| 2026-09-09 | GitHub workflow | `Unassessed` → **`Introduced`** | Same assessment. `origin/main` is level with local `main`, so the work is genuinely published |
| 2026-09-09 | Giving and taking review | Evidence added; status stays `Practiced` | Second unprompted instance, and a stronger one — proposed splitting `TASK.md` into a specification plus a separate `LESSON.md`, with a correct reason. Accepted and made the standard for all future tasks. Status held rather than raised: two instances is not yet reliability across variations (§3.3), and both were about process rather than code |
