# Reports

Two accounts of the same week, written by two different people. The split is deliberate.

```text
Reports/
└── Weekly_Reports/
    ├── Intern/     week-NN.md    written by the intern
    └── Manager/    week-NN.md    written by Claude
```

| | `Intern/` | `Manager/` |
|---|---|---|
| **Author** | The intern | Claude |
| **Answers** | What was this week like? | What can he do now that he could not on Monday? |
| **Source** | First-hand experience | Repository evidence only |
| **Cadence** | End of each working week | End of each working week |

Same week number, same filename, two folders. `Intern/week-03.md` and
`Manager/week-03.md` describe the same five days from opposite sides, and reading them
together is the point.

## Why weekly and not daily

This repository used to keep one file per working day in `Reports/Daily_Reports/`. That
was removed on 2026-08-15 at the intern's request, and the reasoning was sound: **tasks
here regularly span several days.** AI-001 ran from 12 to 15 August. Daily entries across
a multi-day task mostly repeat each other, and a record that is tedious to write stops
being written.

The per-task first-hand account did not disappear with it. It lives in each task's
`SUBMISSION.md`, which is written by the intern and is tied to the work rather than to the
calendar.

## Intern/ — the intern's own account

One file per working week, named `week-01.md`, `week-02.md`, and so on.

This is the **only first-hand record in the repository.** Everything else — code, reviews,
progress tables — describes what was produced. This describes what producing it was like:
where the time actually went, what was confusing, what was abandoned and why.

Claude may reformat or summarize it on request. Claude **never** writes an entry, never
fills in a blank one, and never reconstructs a week from the files that changed. What a
week contained cannot be recovered from a git diff, and a fabricated entry would corrupt
the one honest record here.

**A missing week stays missing.** That is accurate information, not a gap to patch.

The section that matters most is **"How the week felt."** Too easy, too hard, too much
reading, bored, lost — say it plainly. It is the only input that cannot be derived from
the code, and it directly changes what gets assigned next.

Short is fine. Three honest sentences beat a page of padding.

## Manager/ — Claude's assessment

One file per working week, following the format in [docs/TASK_SYSTEM.md](../docs/TASK_SYSTEM.md).

This is a manager's assessment, so Claude authors it and stands behind it. It is grounded
only in evidence that exists in this repository — submitted code, review outcomes, task
statuses, the intern's own weekly entry — never in impressions from conversation. Where
self-assessment and submitted evidence disagree, the report says so plainly.

Its job is to log **improvement**, named concretely and pointed at the file that proves
it. "Improved at Python" is not a finding. "Wrote a working median function including the
even-length case, unaided, after failing the same task on Monday" is.

Weeks where nothing improved are recorded with the same directness. A record that cannot
report a bad week is not worth keeping.

## Index

| Week | Dates | Intern | Manager |
|---|---|---|---|
| 01 | 2026-08-12 → 2026-08-18 | [week-01.md](Weekly_Reports/Intern/week-01.md) — *template still unfilled* | [week-01.md](Weekly_Reports/Manager/week-01.md) — written late, 2026-09-09 |
