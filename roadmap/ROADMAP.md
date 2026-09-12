# Roadmap

**Status: COMMITTED — 2026-09-09.** Phases are real, Phase 0 is sliced into tasks, and the
current position is recorded below.

*(Superseded 2026-09-09)* **Status: PROVISIONAL — phases drafted, not yet committed.** The
condition blocking the file — first implementation evidence — was met by `AI-001` on
2026-08-15.

*(Superseded 2026-09-09)* **Status: NOT YET WRITTEN — awaiting baseline assessment evidence.**

---

## Current position

| | |
|---|---|
| **Phase** | **0 — Can I build anything?** |
| **Entered** | 2026-08-12 |
| **Progress** | 1 of 3 programs complete (`AI-001` accepted 2026-08-15) |
| **Active task** | [`AI-002`](../tasks/AI-002-csv-report/TASK.md) — assigned 2026-09-09 |
| **Exit condition** | Three working programs built unaided, each explainable line by line |
| **Blocking Phase 1** | Nothing. Phase 0 is on track. |

## Phase 0, sliced

Per `CLAUDE.md` §4.3 a phase is never assigned as a topic list. These are the actual tasks.

| Task | Focus | New skill it forces | Status |
|---|---|---|---|
| `AI-001` | Statistics tool, pure Python | Functions, lists, edge cases, first tests | **ACCEPTED** 2026-08-15 |
| `AI-002` | Read a messy CSV, report on a column | File I/O, `sys.argv`, bad-row handling, **tests written first** | **TODO** — assigned 2026-09-09 |
| `AI-003` | Debug a program he did not write | Reading unfamiliar code, reproducing a fault, isolating a cause | Planned. Material reserved: [`assessments/deferred/buggy_grades.py`](assessments/deferred/buggy_grades.py) |

`AI-003` is the Phase 0 exit task. It is the only one of the three where the code is not
his, which is why it is last — debugging someone else's work is a different skill from
debugging your own, and it needs the first two in place.

**Difficulty is not fixed in advance.** The week 01 decision was *maintain difficulty,
increase independence*. `AI-003` moves to Level 3 only if `AI-002` is accepted in one round
— see [Reports/Weekly_Reports/Manager/week-01.md](../Reports/Weekly_Reports/Manager/week-01.md).

---

## Why this file was left empty at the start

Writing a phased curriculum before knowing the starting point would produce a plan built
on assumption. The most likely failure modes are both expensive:

- assigning work that depends on prerequisites that are not actually in place, which
  produces weeks of copying code without understanding it, or
- assigning fundamentals that are already solid, which wastes time and destroys momentum.

So the roadmap was built *after* the baseline, from what the submissions actually
demonstrate. Both `AI-000` and `AI-001` are now reviewed.

The roadmap is a living plan. It changes when performance shows it should, and each
change is recorded rather than silently applied.

## What is known so far

The floor check (2026-08-12) established that the intern is **not** a beginner. The
profile is substantial theoretical exposure — most of the DeepLearning.AI ML
Specialization, prior Python and C++.

**Updated 2026-08-15 by `AI-001`.** Implementation ability is no longer unmeasured. The
intern can implement: seven working functions, correct decomposition, correct arithmetic on
the even-length median, plus a test suite and an unaided debugging find. What was missing was
engineering discipline around the code — running it before shipping, checking answers, reading
the requirement given — not Python knowledge. Evidence in
[Learning_Progress.md](../Learning_Progress.md) and
[tasks/AI-001-statistics-tool/REVIEW.md](../tasks/AI-001-statistics-tool/REVIEW.md).

The roadmap still cannot be a topic sequence. The topics have largely been covered and it did
not work. It has to be a sequence of things built.

*(Superseded 2026-08-15)* "…with implementation ability that is as yet completely unmeasured.
That second half is the constraint on this file."

## The phases

Committed 2026-09-09. Entry and exit conditions are **demonstrable capability**, never
topics covered and never elapsed weeks.

| Phase | Entry condition | Focus | Exit condition |
|---|---|---|---|
| **0 — Can I build anything?** | Now (entered 2026-08-12) | Small complete programs in pure Python. Functions, lists, dicts, files, errors. | Three working programs built unaided, each explainable line by line |
| **1 — Can I handle data?** | Phase 0 exit | NumPy, pandas and **SQL**, introduced by needing them — after the pure-Python version has been written by hand | A messy real dataset cleaned and queried, with cleaning decisions justified |
| **2 — Can I learn ML properly by building it?** | Phase 1 exit | Linear and logistic regression implemented from scratch, then with scikit-learn. Evaluation done properly. | Working models the intern can explain, with honest evaluation — not re-watched lectures |
| **3 — Can I finish something?** | Phase 2 exit | One complete project end to end: problem, data, model, evaluation, error analysis, documentation | A project another engineer would take seriously |
| **4+** | Not planned yet | Deep learning, NLP, LLM systems | — |

Only Phase 0 is sliced into tasks. **Phase 1 gets sliced when Phase 0's exit condition is
met, not before** — slicing a phase whose entry evidence does not yet exist is how the two
previous plans went wrong.

**SQL enters at Phase 1**, sequenced after pandas. It comes from the 2026-08-15 skills scan,
practised for $0 with SQLite. Gap 16 records the intern's self-report of *"a little bit"* —
not planned around, probed with a small query task when Phase 1 reaches it.

### Phase 2 was re-scoped on 2026-08-15

It used to read *"Can I rebuild what I already studied?"* — premised on the ML
Specialization surviving as recognition that only needed building. The intern then reported:
*"I almost forgot everything I studied before."* That is Gap 15, and it invalidates the
premise, so the phase is now *learn it properly by building it*.

**The method does not change** — `CLAUDE.md` §4.2 and §4.3 already forbid re-watching
lectures. Only the pacing changes: smaller slices, and no assumed prerequisites in task
headers.

**And the self-report is not taken at face value.** The same class of statement measured
false on 2026-08-12 and again on 2026-08-14. It gets re-measured with a build task when
Phase 2 opens, and the pace moves in whichever direction the evidence points — including
faster.

Phase 2 remains the point of the whole sequence. The theory was absorbed and never built,
and building it is what converts it into ability.

**Phase 2 will not be assigned as "finish the ML Specialization."** Per `CLAUDE.md` §4.3,
the material is cut into daily slices — specific videos or sections, each attached to a
task with something to build and its own acceptance criteria. The full decomposition gets
written into this file before Phase 2 starts, so the whole path is visible rather than
being fed out one instruction at a time.

Mathematics is not a separate phase. It is introduced where it is needed and not before —
a gradient when something is being optimised, a matrix shape when data is being fed to a
model. The floor check question about mathematical background went unanswered, so the
starting point is genuinely unknown and will be probed when Phase 2 makes it matter.

## How this file changes

Phases move when the exit condition is demonstrated, not when a number of weeks has
passed. The revision log below records every change and the evidence behind it.

| Date | Change | Evidence |
|---|---|---|
| 2026-08-12 | File created, empty pending assessment | Repository initialized |
| 2026-08-12 | Provisional five-phase shape added; entry point set to "measure implementation ability" rather than "programming foundations" | Floor check disproved the beginner self-report |
| 2026-09-09 | Status changed from *not yet written* to *provisional*; the "implementation ability unmeasured" premise marked superseded | `AI-001` accepted 2026-08-15 — implementation ability measured and confirmed. Recorded during the `CLAUDE.md` refactor consistency check; no change to the phases themselves |
| 2026-09-09 | **Status PROVISIONAL → COMMITTED.** Current position section added; Phase 0 sliced into `AI-001` / `AI-002` / `AI-003` with `AI-003` named as the exit task | `AI-001` accepted with implementation, tests and an unaided debugging find. The blocking condition for this file was met three weeks earlier and the commitment was overdue |
| 2026-09-09 | Phase 2 title changed from *Can I rebuild what I already studied?* to *Can I learn ML properly by building it?*; re-scoping written into the file | Gap 15 — intern reported the prior ML study has decayed. The re-scope was decided 2026-08-15 but had never been written into the roadmap itself. Documentation drift, corrected |
| 2026-09-09 | SQL written into Phase 1, sequenced after pandas | 2026-08-15 skills scan. It was added to `docs/SKILL_MAP.md` on the day but never given a phase position here |
| 2026-09-09 | No change from the 2026-09-09 skills scan | Scan found nothing that passes the §9.3 filter. CI/CD noted at 33.9% of postings but fails on prerequisites — nothing exists yet to integrate or deploy. Held on the watch list. See [skills-radar.md](skills-radar.md) |

## Assessment records

| Assessment | Date | Record | Outcome |
|---|---|---|---|
| Floor check | 2026-08-12 | [tasks/AI-000-baseline-assessment/](../tasks/AI-000-baseline-assessment/) | Submitted and reviewed — self-reported beginner level disproved |
| Checkpoint (deferred) | — | [assessments/deferred/](assessments/deferred/) | Reserved — reuse once Python fundamentals and basic pandas are in place |

Submitted assessments live in their task folder rather than here, per [docs/REPOSITORY_STRUCTURE.md](../docs/REPOSITORY_STRUCTURE.md).
This directory holds only material that has not been assigned yet.
