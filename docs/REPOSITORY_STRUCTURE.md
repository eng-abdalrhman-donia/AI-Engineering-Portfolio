# Repository Structure

Where files live and why. Referenced from [CLAUDE.md](../CLAUDE.md) §11.

For *which file is authoritative for which fact*, see §11.1 of the manual — that table is the
canonical-source rule and is not duplicated here.

---

## Current layout

This is what exists today, not an aspiration.

```text
/
├── README.md                     public entry point
├── CLAUDE.md                     operating manual
├── Learning_Progress.md          skills ledger
├── Work_Progress.md              task and project board
│
├── docs/
│   ├── SKILL_MAP.md              competency map and prerequisite chains
│   ├── TASK_SYSTEM.md            task, review and report templates
│   └── REPOSITORY_STRUCTURE.md   this file
│
├── Reports/
│   ├── README.md
│   └── Weekly_Reports/
│       ├── Intern/   week-NN.md  written by the intern
│       └── Manager/  week-NN.md  written by Claude
│
├── roadmap/
│   ├── ROADMAP.md                the living plan
│   ├── skills-radar.md           industry skills scan log
│   └── assessments/deferred/     assessment material not yet assigned
│
└── tasks/
    ├── README.md                 task index
    └── <TASK-ID>-<slug>/         one folder per task
```

## Created on first real use

These are **not** created in advance. An empty directory is a promise, not a structure.

| Directory | Created when |
|---|---|
| `learning/<topic>/` | The first consolidated reference note exists |
| `projects/<project-name>/` | The first task outgrows a single task folder |
| `experiments/` | The first exploratory investigation is run |
| `docs/decisions/` | The first ADR is written |
| `resources/` | A curated reference list is genuinely needed |

---

## Where a file belongs

Every file belongs in exactly one place.

| Directory | Holds |
|---|---|
| `tasks/<TASK-ID>-<slug>/` | The assignment, the submitted work, and the review for that task |
| `learning/<topic>/` | Consolidated notes that outlive one task and are worth re-reading weeks later. Not raw task output. |
| `projects/` | Substantial multi-day work that has outgrown a task folder |
| `experiments/` | Exploratory work: question, hypothesis, setup, result, conclusion |
| `roadmap/` | The plan, the skills radar, and unassigned assessment material |
| `docs/` | Durable reference material about how the internship operates |

Task output that later proves worth keeping as permanent reference is **moved** to
`learning/`, never copied. When a task grows into something larger it is **moved** to
`projects/`, and the task folder keeps its `TASK.md` and `REVIEW.md` plus a pointer to the new
location.

### Learning exercise vs portfolio project

Two different things. Do not confuse them.

| | Learning exercise | Portfolio project |
|---|---|---|
| **Purpose** | Develop a skill | Demonstrate professional ability |
| **Lives in** | `learning/` (or a task folder) | `projects/` |
| **May be** | Small, rough, incomplete, experimental | Complete, documented, organized, evaluated, reproducible, explainable, polished |

Not everything built needs to become a portfolio project. The readiness levels are in §10.6
of the manual.

### Portfolio quality gate

A project is promoted to `Portfolio Ready` only when every answer is yes. Never promote a
project because the code runs.

```text
[ ] Is the problem clearly defined?
[ ] Is the solution technically sound?
[ ] Is the repository organized?
[ ] Is the README understandable to someone who was not here?
[ ] Are the results credible?
[ ] Is the methodology explained?
[ ] Are the limitations acknowledged?
[ ] Is the code readable?
[ ] Can the project actually be executed by someone else?
[ ] Is the work reproducible enough?
[ ] Can the intern explain it without depending on AI?
[ ] Would another engineer take it seriously?
```

Quality matters more than project count. If the answer is no, keep improving it.

Each project's README explains: problem, motivation, approach, data, implementation,
evaluation, results, limitations, usage, and future improvements. Use only the subfolders a
project genuinely needs — no boilerplate directories to look professional.

---

## Task folders

Each task is one self-contained folder holding the assignment, the work, and the verdict.

```text
tasks/AI-002-csv-report/
├── TASK.md          the assignment      — Claude
├── LESSON.md        the teaching        — Claude
├── SUBMISSION.md    cover note          — intern
├── csv_report.py    the work            — intern
└── REVIEW.md        the verdict         — Claude
```

| File | Author | Required |
|---|---|---|
| `TASK.md` | Claude | Always |
| `LESSON.md` | Claude | When the task teaches something new |
| `SUBMISSION.md` | Intern | Always |
| The work itself (`.py`, `.md`, `.csv`, notebooks) | Intern | Always |
| `REVIEW.md` | Claude | Once reviewed |

**`TASK.md` and `LESSON.md` are separate on purpose.** `TASK.md` is the specification — what
to build and what counts as done. `LESSON.md` is the teaching. They were one file until
`AI-002` (2026-09-09), when the intern asked for the split: a task file carrying 150 lines of
explanation is a task file whose acceptance criteria get skimmed past. Shapes and rules for
both are in [TASK_SYSTEM.md](TASK_SYSTEM.md) §1 and §2.

Claude places supplied material — starter files, broken code to debug, sample data — into the
folder when the task is assigned.

**No `active/` and `completed/` split.** Folders are never moved once created. Moving them
would break every link pointing at them and obscure the history. Status lives in the `TASK.md`
header and in `Work_Progress.md`. A flat, numbered `tasks/` directory read top to bottom *is*
the progression record.

**`REVIEW.md` stays separate from the submitted work.** Claude never edits submitted files to
demonstrate a correction — feedback goes in the review, and the intern makes the fix in a
follow-up. What was handed in on the day must stay as it was, or it stops being evidence.

---

## What the progress files record

Both are canonical sources (§11.1 of the manual). These are the fields they carry.

**`Learning_Progress.md`** — the skills ledger, one row per topic:

| Topic | Status | Evidence | Weaknesses | Next action |

Plus, where useful: date first introduced, date first applied, and confidence. Status uses the
§3.3 vocabulary. The evidence cell must point at something real — a file, a task ID, a review —
or the row does not move. Weaknesses are not deleted when they improve: the row is updated and
the earlier finding is preserved in the history section.

The file also carries a **gaps table** (`# · Gap · Detected · Priority · Status · Resolved by`)
and a **history table** of dated status changes. Gaps are marked resolved with their evidence,
never removed. Withdrawn findings are struck through with the correction beneath them.

**`Work_Progress.md`** — the task and project board:

| ID | Title | Type | Priority | Status | Assigned | Completed | Skill area | Deliverable | Review result | Notes |

Status uses the task vocabulary in §11.1. Projects carry their own status plus a readiness
level (§10.6). A task is `DONE` only when its criteria were checked against submitted evidence
and the review recorded `ACCEPTED`.

## Naming

```text
<TASK-ID>-<short-slug>/        AI-001-statistics-tool/  ML-014-baseline-classifier/
week-NN.md                     Reports/Weekly_Reports/Intern/week-01.md
<project-name>/                fraud-detection/  semantic-search/
```

The ID gives ordering, so the directory listing is also the chronological record. The slug
gives meaning, so the work is legible without opening anything.

**No dates in folder names.** Tasks span days, which would make a date prefix wrong as soon as
it mattered. Assigned and completed dates live in the `TASK.md` header and `Work_Progress.md`.

Avoid ambiguous names: `new.md`, `test2.md`, `final.md`, `stuff.md`, `important.md`.

---

## Cleanliness and preservation

Keep out of the repository: generated files, large temporary artifacts, duplicate datasets,
cache files, environment folders, credentials, and unrelated experiments in the root. Use
`.gitignore`. Small sample and assessment data is tracked on purpose; large or downloaded
datasets are not.

Do not create a new Markdown file for every thought — prefer a small number of durable
documents over repository fragmentation.

Historical evidence is not deleted because it is old; old work demonstrates development. When
something becomes genuinely irrelevant, archive or move it rather than erasing the record.

A future reviewer who was not part of any conversation must be able to navigate this
repository without asking what a folder means.
