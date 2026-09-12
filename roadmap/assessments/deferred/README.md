# Deferred assessment material

These files were written on 2026-08-12 as a baseline assessment, before the intern
reported having no prior programming experience. They assume working Python, some pandas,
and some ML vocabulary, so they were withdrawn from day one rather than used.

They are kept, not deleted. They are a well-calibrated checkpoint for later, and reusing
them means the checkpoint measures growth against a fixed instrument rather than against a
moving one.

| File | What it tests |
|---|---|
| `checkpoint-assessment.md` | Full six-part assessment: environment, concepts, two coding tasks, debugging, data cleaning |
| `buggy_grades.py` | Runs without crashing, produces wrong output. Four defects: mutable default argument, off-by-one in an accumulator, list mutation during iteration, and a latent `ZeroDivisionError`. Also mutates caller-owned data as a side effect. |
| `messy_orders.csv` | 43 rows, 40 unique order IDs. Contains exact duplicate rows, one conflicting duplicate ID, currency-formatted prices, three different date formats, 13 spelling variants of 3 cities, blank values, a negative quantity, and an impossible age. |

**Do not read these files before being assigned them.** Their diagnostic value depends on
being seen cold.

## When to use

Reassess with this once these are all in place:

- Python fundamentals: functions, dicts, lists, file I/O, exceptions
- Basic pandas: load, filter, group, aggregate
- Introductory ML vocabulary: train/test split, overfitting, precision/recall

Expected timing: end of Phase 1 in [ROADMAP.md](../../ROADMAP.md). Revisit the decision
when the roadmap says so, not on a calendar date.

## Why this is kept rather than deleted

Reviewed 2026-08-12 and retained deliberately. Three reasons:

**It measures the exact thing that is missing.** The baseline diagnosis is theory-heavy,
implementation-absent. This assessment tests implementation, debugging and data handling —
not vocabulary. It is aimed squarely at the open question.

**A fixed instrument measures growth; a new one measures nothing.** Sitting this same
assessment in a few months gives a direct before-and-after against material written before
anyone knew how it would go. Writing a fresh checkpoint later would make the comparison
meaningless, because the difficulty would have moved along with the ability.

**`buggy_grades.py` is not easy to replace.** It contains four defects of different kinds,
it runs without crashing, and its four reported symptoms each map to a real planted cause —
including one crash that genuinely cannot be reproduced from the sample data and must be
found by reasoning. Debugging is a core skill under `CLAUDE.md` §10.1 and there is no other
debugging material in this repository.

The cost of keeping it is four unopened files. The cost of deleting it is losing a
calibrated measurement of the single most important open question in the file.
