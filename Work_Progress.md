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
| [AI-001](tasks/AI-001-statistics-tool/TASK.md) | Build a statistics tool in pure Python | Implementation | High | CHANGES REQUESTED | 2026-08-12 | 2026-08-12 | Python implementation, functions, lists, edge cases |

### AI-001 — detail

- **Objective:** Measure actual implementation ability — the largest open question in the
  file — by having something built under observation.
- **Deliverables:** `stats_tool.py` and `SUBMISSION.md`, both inside
  `tasks/AI-001-statistics-tool/`. Stretch: read input from a file.
- **Acceptance criteria:** See the task file. Runs; six statistics correct; mean and
  median hand-written; even-length median handled; empty and non-numeric input survive;
  one function per statistic; three verification checks; every line explainable.
- **Submitted:** 2026-08-14. `stats_tool.py`, `learning.py`, `user_numbers.txt`,
  `SUBMISSION.md`.
- **Review result:** **CHANGES REQUESTED** — [REVIEW.md](tasks/AI-001-statistics-tool/REVIEW.md).
  Five of nine criteria pass, three fail, one open pending the explain-your-code answers.
- **Verified by execution, not by reading:** all six statistics return correct values.
  Median verified on odd, even, even-unsorted and single-element inputs. The objective is
  met — implementation ability is now measured and it is real.
- **Failures, all engineering rather than Python:** the submitted program exits 1 with an
  uncaught `ValueError` because `user_numbers.txt` contains `hello`; `SUBMISSION.md`
  claims "all works"; no tests exist; the base `input()` requirement was silently replaced
  by the stretch file-reading goal.
- **The finding that matters:** the final version was never run before submission. This is
  the single most consequential habit gap found so far and is now the primary target of
  the rework.
- **Notes:** Difficulty was deliberately uncertain. It landed correctly — hard enough to
  produce real failures, not so hard that nothing was produced.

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

`AI-001` rework — five fixes, roughly 90 minutes. Then `AI-002`.

The first implementation evidence is now in the file and it changes the plan. Python
capability is confirmed, so `AI-002` does not need to re-teach syntax. What it must teach
is the layer that failed today: running your own code before shipping it, writing checks,
and reading the requirement you were actually given. `AI-002` will be built around
testing and input handling rather than around new language features.

`roadmap/ROADMAP.md` can now be committed to real phases — the prerequisite question that
was blocking it is answered.

The roadmap stayed provisional until something had been built, and that was correct. The
plan was rewritten twice on non-implementation evidence and both times the evidence was
misleading. The third read, from a submitted program, was the first reliable one.
