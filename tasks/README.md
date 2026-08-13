# Tasks

One folder per assigned task. Each folder holds the whole story of that piece of work —
what was asked, what was built, and what the review concluded.

```text
<TASK-ID>-<short-slug>/
├── TASK.md          the assignment      (Claude)
├── SUBMISSION.md    cover note          (intern)
├── <the work>       code, notes, data   (intern)
└── REVIEW.md        the verdict         (Claude)
```

IDs are assigned in order, so this listing is also the chronological record. Read it top
to bottom and the work gets harder.

Folders are never moved once created. Status lives in each `TASK.md` header and in
[Work_Progress.md](../Work_Progress.md), which is the single source of truth for it.

`REVIEW.md` stays a separate file from the submitted work, and the submitted work is not
edited after the fact. What was handed in on the day stays as it was — otherwise it stops
being evidence of anything.

Full convention: [CLAUDE.md](../CLAUDE.md) §113.

## Index

| Task | Title | Status | Review |
|---|---|---|---|
| [AI-000](AI-000-baseline-assessment/) | Baseline assessment and environment check | PARTIALLY ACCEPTED | [REVIEW.md](AI-000-baseline-assessment/REVIEW.md) |
| [AI-001](AI-001-statistics-tool/) | Build a statistics tool in pure Python | IN PROGRESS | — |
