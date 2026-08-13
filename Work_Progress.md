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
| [AI-001](tasks/AI-001-statistics-tool/TASK.md) | Build a statistics tool in pure Python | Implementation | High | IN PROGRESS | 2026-08-12 | 2026-08-12 | Python implementation, functions, lists, edge cases |

### AI-001 — detail

- **Objective:** Measure actual implementation ability — the largest open question in the
  file — by having something built under observation.
- **Deliverables:** `stats_tool.py` and `SUBMISSION.md`, both inside
  `tasks/AI-001-statistics-tool/`. Stretch: read input from a file.
- **Acceptance criteria:** See the task file. Runs; six statistics correct; mean and
  median hand-written; even-length median handled; empty and non-numeric input survive;
  one function per statistic; three verification checks; every line explainable.
- **Review result:** *pending submission*
- **Notes:** Difficulty deliberately uncertain. Finishing in 40 minutes and getting stuck
  for 2 hours are both successful outcomes — the only failure available is not finding out.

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

Floor check accepted; remaining blocks cancelled by manager decision rather than by any
shortfall in the submission. No rework required.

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

Review `AI-001` → this is the first implementation evidence in the file, so it determines
the difficulty of everything that follows → then commit real phases to
`roadmap/ROADMAP.md`.

The roadmap stays provisional until something has been built. Today already demonstrated
why: the plan was rewritten twice on non-implementation evidence, and both times the
evidence was misleading.
