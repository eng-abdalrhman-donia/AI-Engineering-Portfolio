# Work Progress

Central task and project board.

**Task statuses:** `TODO` · `IN PROGRESS` · `BLOCKED` · `REVIEW` · `CHANGES REQUESTED` · `DONE` · `CANCELLED`

**Project statuses:** `IDEA` · `PLANNED` · `IN PROGRESS` · `REVIEW` · `CHANGES REQUESTED` · `COMPLETED` · `PORTFOLIO READY` · `ARCHIVED`

A task is only `DONE` when its acceptance criteria have been checked against submitted
evidence and the review recorded an `ACCEPTED` outcome.

---

## Active tasks

| ID | Title | Type | Priority | Status | Assigned | Due | Skill area |
|---|---|---|---|---|---|---|---|
| — | *No active task. AI-002 to be assigned.* | — | — | — | — | — | — |

---

## Task history — 2026-08-12

AI-000 was rewritten twice in one day. Both revisions are recorded because the sequence is
the most instructive thing in the file so far.

**Version 1 — six-part diagnostic.** Python, pandas, debugging and ML reasoning.
Withdrawn before assignment when the intern reported no prior programming experience.
Preserved unmodified in `roadmap/assessments/deferred/`, reserved for reuse as a
progress checkpoint once Python fundamentals and basic pandas are in place.

**Version 2 — guided first programs.** `print()` → variables → types → `input()` →
conditionals, plus a short floor check. Built on the self-report, before any evidence had
been collected.

**Outcome — the floor check disproved the self-report.** Six of six checkable answers
were correct, including predicting that `"5" + "2"` yields `"52"`, and most of the
DeepLearning.AI ML Specialization had already been completed. Version 2 would have spent
day one on material the intern had just demonstrated — the precise pattern behind two
previous abandonments.

Blocks A, C and D of version 2 were cancelled and replaced by `AI-001`. The floor check
itself was accepted.

**Manager error, recorded:** the level was revised downward on self-report alone, before
evidence. The corrective rule is in `CLAUDE.md` §111 — for this intern, conceptual
questions overestimate ability, self-report underestimates it, and only implementations
settle it.

---

## Completed tasks

| ID | Title | Status | Assigned | Completed | Review | Evidence |
|---|---|---|---|---|---|---|
| [AI-000](tasks/AI-000-baseline-assessment/TASK.md) | Baseline assessment and environment check | PARTIALLY ACCEPTED | 2026-08-12 | 2026-08-12 | [REVIEW.md](tasks/AI-000-baseline-assessment/REVIEW.md) | [floor-check.md](tasks/AI-000-baseline-assessment/floor-check.md) |
| [AI-001](tasks/AI-001-statistics-tool/TASK.md) | Build a statistics tool in pure Python | **ACCEPTED** | 2026-08-12 | 2026-08-15 | [REVIEW.md](tasks/AI-001-statistics-tool/REVIEW.md) | [stats_tool.py](tasks/AI-001-statistics-tool/stats_tool.py) · [test_stats.py](tasks/AI-001-statistics-tool/test_stats.py) · [SUBMISSION.md](tasks/AI-001-statistics-tool/SUBMISSION.md) |

**AI-000.** Floor check accepted; remaining blocks cancelled by manager decision rather
than by any shortfall in the submission. No rework required.

### AI-001 — closing record

- **Objective:** Measure actual implementation ability — the largest open question in the
  file — by having something built under observation. **Met.**
- **Outcome:** ACCEPTED 2026-08-15 after three rework rounds. All nine acceptance criteria
  verified by execution: 8 program runs and 4 tests, all correct, all exit code 0.
- **Time:** 8.5 hours across four days — 2h learning first, 2h building, 2h learning while
  building, 2.5h debugging. Roughly 2h/day, inside the 4h/day budget.
- **First submission failed on:** an uncaught `ValueError` that exited 1; no tests; the
  base `input()` requirement replaced by the stretch goal; `SUBMISSION.md` claiming "all
  works" about a program that crashed.
- **Root cause, established by asking rather than inferring:** he believed a traceback
  ending in his own message was correct output. A knowledge gap, not a discipline failure.
  The manager's first diagnosis was wrong and was withdrawn the same day — see Gap 7 in
  `Learning_Progress.md`.
- **Behaviours worth carrying forward:** restored the handler functions after being told
  it was optional; found the `['']` empty-input bug unaided; correctly pushed back when
  handed a decision that was the manager's to make; took the optional simplification after
  being shown evidence he was wrong.
- **Cost:** three rework rounds on a Level 2 task, with the same items raised more than
  once. Addressed in AI-002 by requiring a self-check against the criteria before
  resubmitting.

---

---

## Projects

*No projects opened yet. The first project will be assigned once the baseline assessment
establishes which prerequisites are actually in place.*

| Project | Status | Started | Readiness level | Skills demonstrated |
|---|---|---|---|---|
| — | — | — | — | — |

---

## Blocked / carried over

*Nothing blocked.*

---

## Next planned step

1. **Commit AI-001.** Nothing is committed yet — this is the first real code in the
   repository and Git is part of the training. Suggested message and split given to the
   intern 2026-08-15.
2. **Assign AI-002** — reading a real data file, `try`/`except` around file access, and
   tests written *before* the code rather than after. Difficulty Level 2→3: the
   requirement is stated, the approach is his.
3. **Commit `roadmap/ROADMAP.md` to real phases.** The prerequisite question that was
   blocking it is now answered.

The roadmap stayed provisional until something had been built, and that was correct. The
plan was rewritten twice on non-implementation evidence and both times the evidence was
misleading. The third read, from a submitted program, was the first reliable one.

**What AI-001 changes about the plan.** Python capability is confirmed, so AI-002 does not
re-teach syntax. The layer that actually failed was engineering practice — running the
program before shipping it, checking answers rather than eyeballing them, and reading the
requirement given rather than the one imagined. AI-002 targets that layer, using new
material (files, real data) only as the vehicle.

**Weekly report** is due after 2026-08-18 — the first five-day cycle is not complete yet.
