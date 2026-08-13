# Reports

Two kinds of record, two different authors. The split is deliberate.

```text
Reports/
├── Daily_Reports/     YYYY-MM-DD.md    written by the intern
└── Weekly_Reports/    week-NN.md       written by Claude
```

| | Daily | Weekly |
|---|---|---|
| **Author** | The intern | Claude |
| **One file per** | Working day | Working week |
| **Answers** | What happened today? | What can he do now that he couldn't on Monday? |
| **Source** | First-hand experience | Repository evidence only |

## Daily_Reports — the intern's

One file per working day, named `YYYY-MM-DD.md`.

This is the only first-hand record in the repository. Everything else — code, reviews,
progress tables — describes what was produced. This describes what it was like to produce
it: where the time actually went, what was confusing, what was abandoned.

Claude may reformat or summarize on request, but never writes an entry and never fills in
a blank one. What a day contained cannot be reconstructed from a git diff, and a
fabricated entry would corrupt the one honest record here.

**A missing day stays missing.** That is accurate information, not a gap to be patched.

### Template

```markdown
# YYYY-MM-DD

**Task:**

## What I worked on

## What I learned

## What I implemented

## Problems / blockers
<!-- Be specific: which line, which error, how long. -->

## How I solved them
<!-- Or: did not solve, moved on. Also a real answer. -->

## What remains unfinished

## What I want to remember

**Time spent:**
```

Short is fine. Three honest sentences beat a page of padding.

## Weekly_Reports — Claude's

One file per working week, named `week-01.md`, `week-02.md`, and so on. Written at the end
of each five-day cycle, following the format in [CLAUDE.md](../CLAUDE.md) §93.

This is a manager's assessment, so Claude authors it and stands behind it. It is grounded
only in evidence that exists in this repository — submitted code, review outcomes, task
statuses, the intern's own daily entries — never in impressions from conversation. Where
self-assessment and submitted evidence disagree, the report says so.

Its job is to log **improvement**, named concretely and pointed at the file that proves
it. "Improved at Python" is not a finding. "Wrote a working median function including the
even-length case, unaided, after failing the same task on Monday" is.

Weeks where nothing improved are recorded with the same directness. A record that cannot
report a bad week is not worth keeping.

## Index

### Daily

| Date | Task | Entry |
|---|---|---|
| 2026-08-12 | AI-000, AI-001 | [2026-08-12.md](Daily_Reports/2026-08-12.md) |

### Weekly

| Week | Dates | Report |
|---|---|---|
| 01 | 2026-08-12 → | *due at the end of the week* |
