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
| [AI-002](tasks/AI-002-csv-report/TASK.md) | Read a real CSV data file and report on it | Implementation | High | **TODO** | 2026-09-09 | 2026-09-10 | File handling, CSV parsing, error handling, tests-first, commit hygiene |

**AI-002 in one line.** Same technical level as AI-001, more independence: read a supplied
messy CSV, handle five kinds of bad row, and write the tests *before* the code — with the
commit order as the proof.

Scoped at 5 hours across 2 days. AI-001 was scoped at 3.5 and took 8.5; that was a manager
scoping error, so this estimate is deliberately larger and is a target, not a limit.

**Document convention changed here, on the intern's proposal.** Teaching and assignment are
now separate files: `LESSON.md` teaches, `TASK.md` specifies. Applies to every task from
`AI-002` onward; earlier task folders are left as they are. Shapes and rules in
[docs/TASK_SYSTEM.md](docs/TASK_SYSTEM.md) §1–§2, folder layout in
[docs/REPOSITORY_STRUCTURE.md](docs/REPOSITORY_STRUCTURE.md).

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
evidence. The corrective rule is in `CLAUDE.md` §3.2 — for this intern, conceptual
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

1. ~~**Commit AI-001.**~~ **Done.** Committed and pushed on 2026-08-14 and 2026-08-15
   (`8868d51`, `a6e3d8c`), following the split suggested on 2026-08-15. Five commits now
   exist on `main`, all pushed to `origin`. Assessed 2026-09-09 — see the Git rows in
   `Learning_Progress.md`.
2. ~~**Assign AI-002.**~~ **Done 2026-09-09.** Assigned as
   [AI-002 — Read a real CSV data file and report on it](tasks/AI-002-csv-report/TASK.md).
   Supplied data (`orders.csv`) placed in the task folder and its expected answers verified
   by execution before assignment.
3. ~~**Commit `roadmap/ROADMAP.md` to real phases.**~~ **Done 2026-09-09.** Status moved
   from PROVISIONAL to COMMITTED, Phase 0 sliced into named tasks, current position
   recorded. See [roadmap/ROADMAP.md](roadmap/ROADMAP.md).
4. **Review AI-002 when submitted.** Verify by running, per Lesson L7. The one thing to
   watch: criterion 1 is checked with `git log --name-only`, not by reading the files.
5. **Decide difficulty after AI-002.** The week 01 decision was *maintain difficulty,
   increase independence*. If AI-002 comes back accepted in one round, difficulty rises to
   Level 3 for AI-003.

The roadmap stayed provisional until something had been built, and that was correct. The
plan was rewritten twice on non-implementation evidence and both times the evidence was
misleading. The third read, from a submitted program, was the first reliable one.

**What AI-001 changes about the plan.** Python capability is confirmed, so AI-002 does not
re-teach syntax. The layer that actually failed was engineering practice — running the
program before shipping it, checking answers rather than eyeballing them, and reading the
requirement given rather than the one imagined. AI-002 targets that layer, using new
material (files, real data) only as the vehicle.

**Activity gap, 2026-08-16 → 2026-09-08.** Three weeks with no commits, no submissions and
no assigned task. Recorded as fact, not as a diagnosis — the cause has been asked for in
`AI-002` and nothing is assumed until the intern answers (Lesson L1). Part of it is a
manager failure: no task was assigned during that window and the week 01 report was three
weeks late. Relevant because two prior abandonments are on record (Gap 2), so this is
watched rather than ignored. Weeks 02, 03 and 04 have no reports and, per `CLAUDE.md` §12,
stay missing rather than being reconstructed.

**Weekly reports.** The manager report for week 01 was written on 2026-09-09
([Reports/Weekly_Reports/Manager/week-01.md](Reports/Weekly_Reports/Manager/week-01.md)) —
three weeks late, which is a manager failure and is recorded as such inside it. The intern
report for week 01 is **still the unfilled template**. Per `CLAUDE.md` §12 it stays missing
until the intern writes it; Claude never fills it in.
