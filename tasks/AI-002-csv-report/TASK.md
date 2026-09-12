# AI-002 — Read a Real Data File and Report on It

| | |
|---|---|
| **Task ID** | AI-002 |
| **Title** | Read a real CSV data file and report on it |
| **Type** | Implementation |
| **Priority** | High |
| **Estimated time** | 5 hours across 2 days |
| **Difficulty** | Level 2→3 — requirement stated, approach is yours |
| **Status** | TODO |
| **Assigned** | 2026-09-09 |
| **Submitted** | |
| **Accepted** | |
| **Skill area** | File handling, CSV parsing, error handling, tests written first, commit hygiene |

**Read [LESSON.md](LESSON.md) first.** It teaches everything this task needs — files,
`csv.reader`, `sys.argv`, the errors you will meet, and writing tests before code. 45–60
minutes. This file is the assignment only.

---

## Why you got this task

`AI-001` answered the big question. You can implement. Seven working functions, the
even-length median correct on unsorted input, a test suite you wrote yourself, and a bug you
found unaided.

So this task does **not** raise the difficulty. It raises the independence.

Three things from your review are still open, and all three are **process, not Python**:

1. It took **three rework rounds**, and the same items came back more than once. The
   acceptance criteria were never read back against the code before resubmitting.
2. Your tests passed while the program was **visibly broken for a real user** — the prompt sat
   on a commented-out line, so people saw a blank screen. Green tests were read as "finished".
3. Your tests were written **after** the code. A test written after the code can only agree
   with what the code already does.

That third one is the target today.

Full detail: [AI-001/REVIEW.md](../AI-001-statistics-tool/REVIEW.md) and
[Reports/Weekly_Reports/Manager/week-01.md](../../Reports/Weekly_Reports/Manager/week-01.md).

## Objective

Read a real, messy data file. Handle everything that is wrong with it. And write the tests
**before** the code.

## Why this matters

**Reason 1 — this is the first step of every ML pipeline you will ever build.** Before a model
sees anything, a file gets opened, rows get parsed, and bad rows get dealt with. Real data
always has holes in it. `orders.csv` has holes in it on purpose.

**Reason 2 — you already know the statistics.** Count, sum, mean, min, max. You wrote all of
them in `AI-001`. That is deliberate. The maths is old so the **new** thing has your full
attention.

**Reason 3 — a hardcoded filename is still in your record.** `AI-001` could only find its
input file if you ran it from exactly the right folder. This time the path comes from the
command line.

## Prerequisites

You already have all of these:

- writing functions that do one job — `stats_tool.py`
- `try` / `except` — `stats_tool.py:62-70`
- writing and running a test file — `test_stats.py`
- committing and pushing — 5 commits on `main`

---

## The task

Build `csv_report.py`. It reads a CSV file and reports on the `price` column.

### 1. Take the file path from the command line

```text
python csv_report.py orders.csv
```

Not a hardcoded name. It must work from any folder.

### 2. Report on the `price` column

Print the **count**, **sum**, **mean**, **minimum** and **maximum** of the prices it could
actually read.

You already wrote these in `AI-001`. Copy those functions across or write them again — your
choice. It is not what I am grading today.

### 3. Also print how many rows you skipped

If you skipped rows, say how many. A report that quietly drops data is a report that lies.

### 4. Handle everything wrong with `orders.csv`

Open it and look at it first. It is 14 rows and it has five different problems in it. Find them
yourself — that is part of the task. But so you cannot miss one, here is what must work:

| Situation | What must happen |
|---|---|
| A row with an empty price | Skipped, counted |
| A row with a price that is not a number | Skipped, counted |
| A row with fewer fields than the header | Skipped, counted |
| A row with a comma **inside** a quoted field | **Read correctly.** Not skipped. |
| Extra spaces around a number | Read correctly |

The fourth one is the trap. Section 3 of [LESSON.md](LESSON.md) explains exactly why it is
dangerous.

### 5. Handle the file itself being wrong

| Command | What must happen |
|---|---|
| `python csv_report.py nope.csv` | Clear message, **exit 0**, no traceback |
| `python csv_report.py` (no path at all) | Clear message, **exit 0**, no traceback |
| `python csv_report.py empty.csv` | Clear message, exit 0 |
| `python csv_report.py header_only.csv` | Clear message, exit 0 |

Create `empty.csv` and `header_only.csv` yourself. They are 0 lines and 1 line. Think about
what each one means before you write the code for it.

### 6. Two decisions that are genuinely yours

Both go in `SUBMISSION.md` with a reason. There is no answer key — I want your reasoning, and I
will argue with it if it is weak.

**Decision A — how do you parse a line?** The standard library has a `csv` module. You could
also split the text yourself. Both can be made to work. Requirement: the quoted-comma rows must
come out right. Method: yours. Say which you chose and why.

**Decision B — one price is negative (`-12.00`).** Is a negative price valid data, or is it bad
data to skip? Decide. Say why. Your two answers give different totals, so your choice has to
match your output.

### 7. Check your numbers by hand

I know the right answers for `orders.csv` — I computed and verified them before assigning this.
I will check yours against mine.

There are only nine or ten numbers to add up. Do it on paper or in a calculator **before** you
trust your program. This is the habit `AI-001` was missing: the answers were eyeballed, not
checked.

---

## Deliverables

All in this folder — `tasks/AI-002-csv-report/`:

| File | What it is |
|---|---|
| `test_csv_report.py` | Your tests. **Committed before the implementation.** |
| `csv_report.py` | The tool |
| `empty.csv` | Empty file you create |
| `header_only.csv` | Header line and nothing else, you create |
| `SUBMISSION.md` | The blank form is already here. Fill it in. |

`orders.csv` is already here. It is my file — do not edit it. If you change the data to make
your program pass, the exercise is gone.

## Acceptance criteria

Eight. Every one is something I can run.

- [ ] **1.** `git log --name-only` shows a commit that adds `test_csv_report.py` and does
      **not** contain `csv_report.py`, and that commit comes **before** the first commit
      containing `csv_report.py`. This is how "tests first" gets proven.
- [ ] **2.** `python csv_report.py orders.csv` prints count, sum, mean, min and max of the
      price column, and exits 0.
- [ ] **3.** The two rows with a comma inside a quoted field (`1002`, `1008`) are read
      correctly and their prices are included.
- [ ] **4.** Rows with an empty price, a non-numeric price, or too few fields are skipped, and
      the program prints how many rows it skipped.
- [ ] **5.** A path that does not exist, and no path at all, each print a clear message and
      exit **0**. No traceback.
- [ ] **6.** `empty.csv` and `header_only.csv` each print a clear message and exit 0.
- [ ] **7.** `python test_csv_report.py` runs, every check passes, exit 0. There is at least one
      check for each of: a normal row · a missing price · a non-numeric price · a comma inside
      quotes · no valid rows at all.
- [ ] **8.** `SUBMISSION.md` has the **pasted terminal output** of criteria 2 and 7 — the real
      text, not a description of it — plus your two decisions from section 6 with reasons.

**Before you submit, read these eight lines and check each one against your code.** Say in
`SUBMISSION.md` which you did and which you did not. This step is why `AI-001` took three
rounds, and it is the single thing I most want to see change.

## What you should not do

**Do not let AI write `csv_report.py` or `test_csv_report.py`. Turn Copilot off.**

This is a core implementation skill — reading files, parsing rows, deciding what to do with bad
data. It is the foundation of every data pipeline you will build. If an AI writes it, you get a
working file today and you learn nothing. The reason is skill acquisition, not punishment.

You can ask me anything. "How do I check if a file exists?" "Why is my count one too high?" I
will answer, and I will not hand you the file.

Also:

- **Do not use pandas.** `pandas.read_csv()` finishes this in one line and teaches you nothing.
  The standard library `csv` module is allowed — it is not the same thing, it still leaves you
  every decision that matters.
- **Do not edit `orders.csv`.**
- **Do not write the implementation first and the tests after.** The commit order is a
  criterion, and I will check it.
- **Do not claim anything you did not measure.** Last time `SUBMISSION.md` said one approach had
  "much better execution speed" against a version that was never built. Measure it or do not say
  it.
- **Do not add features.** No extra columns, no sorting, no output files.
- **Do not work more than 4 hours in a day.**

## What is not required

- Pretty output. A plain list of numbers is fine.
- Handling every possible broken CSV in the world. Handle the ones listed above.
- `pytest`. Your own `check()` harness from `test_stats.py` is good enough and it is yours.
- Perfect commit messages. One concern per commit, correct type — that is enough.
- Type hints, classes, or a config file. None of that is wanted here.

## On time, and on being stuck

`AI-001` was scoped at 3.5 hours and took 8.5. **That was my error, not yours.** So this one is
scoped at 5 hours across 2 days, and that is a target, not a limit.

Rough shape:

| Day | Work |
|---|---|
| **Day 1** | [LESSON.md](LESSON.md) with its exercises (1h) · decide your function names · write `test_csv_report.py` · watch it fail · commit it |
| **Day 2** | Write `csv_report.py` until the tests pass · edge cases · check numbers by hand · `SUBMISSION.md` |

If it takes longer, that is information, not failure. Report the real split of
learning / building / stuck in `SUBMISSION.md`.

**The 20-minute rule.** Stuck for 20 minutes with no forward movement — message me. You did not
use this once during `AI-001`. You were stuck on the even-length median and pushed through
alone. You solved it, but the rule exists so that you do not have to.

Using it once this task is a target I am naming out loud. It is not a weakness. It is the
behaviour I want to see.

When you message me, send: what you were trying to do · what you wrote · what happened instead ·
what you already tried.

I will ask "what did you expect to happen?" first. That is not stalling — your answer tells me
whether this is a missing fact, a wrong idea about how Python works, or a typo, and those need
three different answers from me.

## On Git

Five commits exist and all are pushed. Good. Two things to fix this time:

- **One concern per commit.** `8868d51` mixed your `stats_tool.py` with my `REVIEW.md` and both
  progress ledgers. Those are three unrelated things.
- **Write the messages yourself.** I suggested the wording last time, so they are not evidence
  of anything yet. Use `feat:` for code, `docs:` for documentation. Two of your commits say
  `feat:` for documentation-only changes.

Minimum three commits here: tests, then implementation, then submission.

## Also

Your **week 01 report** is still the blank template:
[Reports/Weekly_Reports/Intern/week-01.md](../../Reports/Weekly_Reports/Intern/week-01.md).

I will not write it for you — that rule is in `CLAUDE.md` §12, and a report I invented would be
worthless. The section that matters most is **how the week felt**. It is the only signal I
cannot get from your code, and without it I am guessing at whether the difficulty is right.

There is also a three-week gap in this repository — nothing recorded between 2026-08-16 and
2026-09-08. I am not assuming anything about it, and part of it is mine: your week 01 report was
three weeks overdue on my side too. Just tell me what happened, plainly. It changes how I pace
the next few tasks.
