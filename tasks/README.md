# Tasks

One folder per assigned task. Each folder holds the whole story of that piece of work —
what was asked, what was built, and what the review concluded.

```text
<TASK-ID>-<short-slug>/
├── TASK.md          the assignment      (Claude)
├── LESSON.md        the teaching        (Claude, when there is something new to teach)
├── SUBMISSION.md    cover note          (intern)
├── <the work>       code, notes, data   (intern)
└── REVIEW.md        the verdict         (Claude)
```

`LESSON.md` was added at `AI-002` on 2026-09-09. Before that, teaching and assignment shared
one file. Earlier task folders are left as they were.

IDs are assigned in order, so this listing is also the chronological record. Read it top
to bottom and the work gets harder.

Folders are never moved once created. Status lives in each `TASK.md` header and in
[Work_Progress.md](../Work_Progress.md), which is the single source of truth for it.

`REVIEW.md` stays a separate file from the submitted work, and the submitted work is not
edited after the fact. What was handed in on the day stays as it was — otherwise it stops
being evidence of anything.

Full convention: [docs/REPOSITORY_STRUCTURE.md](../docs/REPOSITORY_STRUCTURE.md).

Task documents written before 2026-09-09 cite `CLAUDE.md` section numbers from the older
numbering (§71, §115, §118.9 and similar). Those documents are fixed records of what was
written on the day and are not edited after the fact, so the numbers were left as they were.
The current manual is renumbered §1–§15.

## Index

| Task | Title | Status | Verdict | Review |
|---|---|---|---|---|
| [AI-000](AI-000-baseline-assessment/) | Baseline assessment and environment check | DONE | PARTIALLY ACCEPTED | [REVIEW.md](AI-000-baseline-assessment/REVIEW.md) |
| [AI-001](AI-001-statistics-tool/) | Build a statistics tool in pure Python | DONE | ACCEPTED | [REVIEW.md](AI-001-statistics-tool/REVIEW.md) |
| [AI-002](AI-002-csv-report/) | Read a real CSV data file and report on it | **TODO** | — | — |

Status uses the task vocabulary; verdict is the review outcome. Both are defined in
[CLAUDE.md](../CLAUDE.md) §11.1, and [Work_Progress.md](../Work_Progress.md) is authoritative
for them.
