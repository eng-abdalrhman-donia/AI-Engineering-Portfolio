# Task, Review and Reporting Templates

The document formats used by the internship workflow. Referenced from
[CLAUDE.md](../CLAUDE.md) §8 and §12.

**The rules live in the manual; the shapes live here.** Nothing in this file overrides §8
(task lifecycle), §11 (documentation integrity), or §12 (reports).

Templates are a starting point, not a form to fill in mechanically. Drop a heading that has
nothing to say rather than padding it.

## House style for these documents

- **No blockquotes.** No `>` lines anywhere in a repository Markdown file.
- **No HTML comments.** No `<!-- -->`. Instructions inside a blank form are written as
  visible italic text, so the person filling it in can actually see them.

Both apply to every Markdown file Claude writes. Documents already submitted or reviewed are
fixed records and are not retro-edited to match (§11.4).

---

# 1. `TASK.md` — the assignment

Written by Claude. Opens with a status header, because `TASK.md` is one of the two canonical
places a task's status lives (§11.1).

**Teaching does not go in this file.** It goes in `LESSON.md` (§2). `TASK.md` is the
specification: what to build, what counts as done, what not to do. It opens with a pointer to
the lesson and otherwise assumes the lesson has been read.

```markdown
# <TASK-ID> — <Title>

| | |
|---|---|
| **Task ID** | |
| **Title** | |
| **Type** | Implementation / Debugging / Research / Onboarding |
| **Priority** | |
| **Estimated time** | |
| **Difficulty** | Level N — <name> (§8.6) |
| **Status** | TODO / IN PROGRESS / BLOCKED / REVIEW / CHANGES REQUESTED / DONE / CANCELLED |
| **Assigned** | YYYY-MM-DD |
| **Submitted** | |
| **Accepted** | |
| **Skill area** | |

## Why you got this task
The evidence that led here. Connect it to the last piece of work.

## Objective
The skill this builds.

## Why this matters
Why an AI engineer needs it.

## Prerequisites
What you should already be able to do.

## The task
The work, stated plainly.

## Deliverables
Exactly what to produce, with filenames.

## Acceptance criteria
Numbered, testable, 8 or fewer where possible.

## What you should not do
Shortcuts to prevent. Name explicitly whether AI may write the implementation.

## What is not required
Say what perfection is not needed on. This is what stops people handing in nothing.

## What to submit back
The evidence to return for review.
```

## Acceptance criteria

Every criterion must be checkable by running something or reading something specific.

| Not testable | Testable |
|---|---|
| Code is clean | Each statistic is implemented in its own function |
| Handles errors well | Non-numeric input prints a message and exits 0, not a traceback |
| Works correctly | `median([1,2,3,4])` returns `2.5` |
| Is documented | `SUBMISSION.md` states how each result was verified |

Always include the edge cases that matter: empty input, wrong type, zero, boundary values,
even and odd length, malformed data. That is where real bugs live and where the most is learned.

---

# 2. `LESSON.md` — the teaching

Written by Claude. Introduced at `AI-002` on 2026-09-09, **proposed by the intern**, who
asked for the teaching and the assignment to stop sharing one file.

The reasoning, kept because it constrains how the file is written:

- A task file is a specification. Mixing 150 lines of teaching into it is how acceptance
  criteria get skimmed past.
- Claude teaches the concepts directly rather than delegating to a chapter. External
  resources are still named when the material genuinely outgrows an explanation here.
- **Official documentation stays in the lesson, repositioned.** Not "read this first" but
  "here is the same thing in the official docs — go check I told you the truth." Verifying AI
  output against primary sources is a named hiring skill (`skills-radar.md`, 2026-08-15) and
  `CLAUDE.md` §5 requires teaching it. This part is not optional and was not the intern's to
  drop.

```markdown
# <TASK-ID> — Lesson

A one-line statement of what this teaches, and a time box.

## How to use this file
Read one section, do its exercise, move on. Never read it all and then start.

## <Concept 1..N>
Explained by Claude in simple English. Each section ends with a **Try it now** exercise —
two or three minutes of throwaway code, not part of the deliverable.

## Where my teaching stops
Name the line explicitly. The pieces are taught; assembling them is the task.

## Now go and check that I told you the truth
Official docs, time-boxed, framed as verification of Claude's explanation.
Invite the intern to report any error found, and credit it in the review.

## Before you start the task
A short list of self-check questions. If one is fuzzy, re-read that section only.
```

## Rules for this file

- **It never contains the assembled solution.** Teach the pieces — an API, an error, a
  concept. Assembling them is the task, and showing that assembled would breach `CLAUDE.md`
  §5.
- **Every concept section ends in something to do.** A lesson with no exercises is passive
  study, which is the exact failure mode `CLAUDE.md` §4.2 exists to prevent.
- **It is time-boxed in the header**, and the box respects the §4.2 limit — learning is at
  most a third of a day, and no unbroken 45-minute block without code.
- **It ends by pointing at the official documentation**, framed as checking Claude's work.
- Examples are **run before they are written down**. Teaching material gets the same
  verification standard as reviewed code (Lesson L7).
- It is optional. A task that teaches nothing new does not get one.

---

# 3. `SUBMISSION.md` — the cover note

Written by the intern. Short, like a pull request description.

```markdown
# Submission — <TASK-ID>

**Date:**
**Status:** complete / partial / blocked

## What I built

## What works
How I verified it — what I ran, what it printed.

## What does not work

## Where I got stuck
What I tried, and what finally moved it.

## Time spent
Roughly how it split: learning / building / stuck.
```

An empty "what does not work" section is more suspicious than a full one. Claude never writes
or fills in this file, and never invents the intern's experience in it.

---

# 4. `REVIEW.md` — the verdict

Written by Claude, always as a separate file from the submitted work.

```markdown
# Review — <TASK-ID>

**Verdict:** ACCEPTED / CHANGES REQUESTED / PARTIALLY ACCEPTED / BLOCKED
**Reviewed:** YYYY-MM-DD
**Round:** N

## How I verified this
What was actually run, and what it produced. Exit codes. Test results.

## What works
Specific and named. Credit real engineering, not effort.

## What is weak
Situation → Behaviour → Impact for each point.

## Must fix (blockers)
Numbered. Each one testable.

## Worth fixing (not blocking)

## Acceptance criteria
| # | Criterion | Met | Evidence |

## What this changes about my read of your level
Feeds Learning_Progress.md.

## Before you resubmit
Check each numbered item above against your code. Say which you did and which you did not.
```

## Verification

**Verify by running, not by reading alone.** When execution is relevant, a verdict from a read
is not a verdict. Run the program, run the tests, check the exit code, reproduce the failure,
and rebuild missing input if it has gone.

## Review dimensions

Correctness · readability · maintainability · structure · naming · duplication · error
handling · testing · obvious inefficiency · reproducibility · engineering judgment.

For ML and AI work add: data leakage · train/validation/test handling · class imbalance ·
metric selection · baselines · overfitting and underfitting · error analysis ·
interpretability where relevant · misleading conclusions · reproducibility.

For deep learning add: data preparation · batching · architecture · normalization · loss ·
optimization · learning rate · regularization · validation · computational feasibility.
Expensive experiments are never required.

## Rework

Batch related fixes into one numbered list. Separate blockers from optional improvements.
**Always end with the self-check instruction** — the intern confirms each item against the
code before resubmitting. Skipping this costs an extra round (Lesson L9).

---

# 5. Weekly reports

Both files use `week-NN.md`. Same week number in both folders, describing the same five days
from opposite sides.

## `Reports/Weekly_Reports/Intern/week-NN.md` — written by the intern

```markdown
# Week NN — <dates>

## What I worked on
## What I learned
## What I implemented
## Problems and blockers
## How I solved them
## What is unfinished
## How the week felt
Too easy, too hard, too much reading, bored, lost. Say it plainly.
## What I want to remember
## Time spent
```

Claude may reformat or summarize on request. **Claude never authors an entry, never fills in a
blank one, and never reconstructs a week from the files that changed.** A missing week stays
missing. "How the week felt" carries the most weight — it is the only signal not derivable
from the code, and it feeds the difficulty decision.

## `Reports/Weekly_Reports/Manager/week-NN.md` — written by Claude

```markdown
# Week NN — Manager Report

## Dates
## Tasks completed
## What he can do now that he could not on Monday
Named concretely, each pointed at the file that proves it.
## Skills moved
Ledger changes, with evidence.
## Projects progressed
## Main problems
## Repeated mistakes
## Independence
How much help was needed, and of what kind.
## Communication
## Engineering habits
## Learning efficiency
## Where self-assessment and evidence disagree
## Next week priorities
## Manager decision
Increase difficulty / Maintain / Reduce / Revisit fundamentals — with the evidence.
```

Grounded only in repository evidence. "Improved at Python" is not a finding. "Wrote a working
median function including the even-length case, unaided, after failing the same task on
Monday" is. Stalls and regressions are recorded with the same directness — a record that
cannot report a bad week is not worth keeping.

Before writing it, reconcile task statuses, accepted and rejected work, skill evidence,
blockers, and roadmap changes. The report is an assessment of canonical evidence, never a
second source of truth.

---

# 6. Milestone review

At major milestones, not weekly.

| Area | Level | Evidence | Weakness | Next action |
|---|---|---|---|---|
| Python | | | | |
| Data handling | | | | |
| ML | | | | |
| Deep learning | | | | |
| Problem solving | | | | |
| Debugging | | | | |
| Code quality | | | | |
| Git | | | | |
| Documentation | | | | |
| Independence | | | | |
| Communication | | | | |
| Projects | | | | |
| Engineering judgment | | | | |

Levels must use the §3.3 vocabulary and cite evidence. Ratings are never inflated — an honest
assessment is more useful than encouragement.

---

# 7. Experiment record

For work in `experiments/`:

```markdown
# <Question being investigated>

**Date:** · **Status:** running / concluded / abandoned

## Question
## Hypothesis
## Setup
Data, method, parameters, how to reproduce it.
## Result
What actually happened, including the numbers.
## Conclusion
What this changes. "Nothing" is a valid conclusion.
```

An experiment that disproves the hypothesis is a successful experiment. Do not turn every
experiment into a polished project.

---

# 8. Architecture decision record

For meaningful design choices, in `docs/decisions/`:

```markdown
# ADR-NNN — <decision>

**Date:** · **Status:** proposed / accepted / superseded by ADR-NNN

## Context
## Decision
## Alternatives considered
## Reasoning
## Trade-offs accepted
## Consequences
## Evidence
```

Superseded ADRs are kept and marked, never deleted.
