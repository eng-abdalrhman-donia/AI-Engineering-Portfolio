# Week 01 — Manager Report

| | |
|---|---|
| **Dates covered** | 2026-08-12 → 2026-08-18 |
| **Days with recorded work** | 4 (12–15 August) |
| **Written** | 2026-09-09 — late. See "A note on this report" at the end. |
| **Author** | Claude (manager) |

Grounded only in repository evidence: submitted code, review outcomes, task statuses, and Git
history. Nothing here comes from conversation.

---

## Tasks completed

| Task | Verdict | Assigned | Closed | Rounds |
|---|---|---|---|---|
| [AI-000](../../../tasks/AI-000-baseline-assessment/) — baseline assessment | **PARTIALLY ACCEPTED** | 2026-08-12 | 2026-08-12 | 1 |
| [AI-001](../../../tasks/AI-001-statistics-tool/) — statistics tool in pure Python | **ACCEPTED** | 2026-08-12 | 2026-08-15 | 3 rework rounds |

AI-000's floor check was accepted with no changes requested. Its remaining blocks were
cancelled by my decision, not by any shortfall in his work — they were pitched at a level the
floor check had just disproved.

AI-001 was accepted on 2026-08-15 with all nine acceptance criteria verified by execution:
8 program runs at exit 0, and 4 of 4 tests passing.

---

## What he can do now that he could not do on Monday

Each item names the evidence.

1. **Write a working multi-function Python program.** `stats_tool.py` — seven functions, one
   job each, `main()` separated from the arithmetic, verified on 8 inputs with exit 0
   throughout. On Monday, implementation ability was completely unmeasured. It was the largest
   open question in his file.
2. **Get the even-length median right, including unsorted input.** Verified: `[10, 1, 3, 2]`
   returns `2.5`. This is the case most likely to be silently wrong, and it was correct.
3. **Write and run a test file.** `test_stats.py` — 4 checks, all passing, using a `check()`
   harness he wrote himself, with the concept explained correctly in his own words in the file
   header. On Thursday he wrote in `SUBMISSION.md`: *"I have no idea about writing
   test_stats.py."* Two days later it existed and passed.
4. **Handle bad input without crashing.** `stats_tool.py:62-70` — `try` / `float()` /
   `except ValueError`, returning a flag the caller checks. On Thursday he believed a traceback
   ending in his own message was correct output. He now also knows what an exit code is and why
   `1` means failure to the wider system.
5. **Debug something unaided.** He worked out on his own that pressing Enter yields `['']` and
   not `[]`, so his empty check was passing when it should not have. He diagnosed it by
   reasoning about the data, fixed it at `stats_tool.py:57`, and reported it without being
   asked. First independent debugging in the file.
6. **Let a test catch a bug he had read past twice.** His own test 4 exposed handlers returning
   `True` on one path and implicit `None` on another. Fixed at `stats_tool.py:60,70`.
7. **Commit and push work to GitHub.** Five commits between 2026-08-12 and 2026-08-15, all
   pushed to `origin/main`, with a `.gitignore` in place from the first commit.

## Skills moved this week

From [Learning_Progress.md](../../../Learning_Progress.md), where each row carries its evidence.

| Skill | Movement |
|---|---|
| Python syntax and data types | `Unassessed` → **`Applied`** |
| Functions and scope | `Unassessed` → **`Applied`** |
| Code organization | `Unassessed` → **`Applied`** |
| Testing | `Unassessed` → `Not Started` → **`Practiced`**, inside one week |
| Debugging | `Unassessed` → **`Practiced`** |
| Exceptions and error handling | `Unassessed` → **`Practiced`** |
| Control flow, file handling, modules, command line | `Unassessed` → **`Practiced`** |
| Statistics (descriptive) | `Unassessed` → **`Practiced`** |
| Documentation, requirement reading | `Unassessed` → **`Practiced`** |
| Giving and taking review | new row → **`Practiced`** |
| Git fundamentals | `Unassessed` → **`Practiced`** (assessed 2026-09-09 from history) |
| GitHub workflow | `Unassessed` → **`Introduced`** (assessed 2026-09-09 from history) |

Testing is the most significant movement in the file. It went from a declared "no idea" to a
working suite inside a single session.

## Projects progressed

None. No project has been opened yet, which is correct at this stage.

---

## Main problems

1. **Three rework rounds on a Level 2 task**, with the same items raised more than once. The
   cause is process, not capability: the review list was not read back against the code before
   resubmitting. This is the most expensive habit of the week.
2. **8.5 hours against a 3.5-hour budget.** Spread across four days that is roughly 2h/day,
   which is *inside* the daily limit, so it is not the sustainability red flag it first looked
   like. It is a scoping error on the task, and that part is mine.
3. **The 20-minute rule was never used.** He was stuck on the even-length median and did not
   message. He solved it, but the rule exists so that he does not have to.
4. **Tests passed while the program was visibly broken.** The prompt sat on a commented-out
   line, so a real user saw a blank screen while the suite reported green. Green tests were
   read as "finished".
5. **An unmeasured performance claim** in `SUBMISSION.md` — *"much better execution speed"* —
   about a version that was never built, on an input of six numbers.
6. **The weekly intern report was not written.** It is still the unfilled template.

## Repeated mistakes

One, inside the week: not checking the full requested-changes list before resubmitting, in
rounds 2 and 3. Everything else was raised once and then actioned.

## Independence

Level 2 task, and it needed three rework rounds — more than this level should take.

Against that, four things happened without prompting:

- restored the handler functions after being told the work was optional,
- found the `['']` bug unaided,
- took an optional simplification after being shown evidence he was wrong,
- **refused a decision that was mine to make.** Told to "delete or wire up `read_txt_data()`,
  your choice", he answered that this was the manager's decision and not his. He was right,
  and I was wrong to offer it.

Net: capability is ahead of process discipline.

## Communication

`SUBMISSION.md` improved measurably across the three rounds — design decisions with reasons, a
specific "where I got stuck", and an honest "what does not work" that included admitting he
could not write the test file. Declaring a missing deliverable instead of hiding it is exactly
the behaviour I want, and it should be said plainly.

Still weak: the "How I verified it" section was never filled in with the four test results.
Carried into AI-002's documentation standard.

## Engineering habits

| Habit | State at end of week |
|---|---|
| Runs the program before submitting | Established — after failing at it twice |
| Writes tests | Established, but written after the code, so they confirm rather than drive |
| Reads the requirement back against the work | **Not established.** Main target for AI-002 |
| Commits work | Established — 5 commits, all pushed |
| Commit hygiene | Weak. Commits bundle unrelated files: `8868d51` mixes his `stats_tool.py` with my `REVIEW.md` and both progress ledgers. Two documentation-only commits are typed `feat:` when they are `docs:`. Commit *messages* were suggested by me on 2026-08-15, so their wording is not independent evidence of skill. |
| Branching | Not used. All work on `main`. Acceptable at this scale, not yet assessed. |

## Learning efficiency

Good. Two hours of study before building, then two hours of study *while* building, is exactly
the pattern the manual asks for. No time was lost to passive tutorial watching, and every
learning block produced a runnable artifact the same day.

## Where self-assessment and evidence disagree

**His self-report understated him again, and this is now a pattern with three data points.**
He described his level as *"zero, I don't know anything"* on 2026-08-12. The floor check
disproved it the same day. AI-001 disproved it a second time, from production rather than
recognition.

There is also a live disagreement I have **not** resolved. On 2026-08-15 he reported that
*"I almost forgot everything I studied before."* That is recorded as Gap 15 and is explicitly
not being taken at face value, because the same class of self-report has already measured
false twice. It gets re-measured with a build task when Phase 2 opens, and the pace moves in
whichever direction the evidence points.

**I have no data on how the week felt**, because the intern report is blank. That is the one
input I cannot derive from the code, and its absence makes the difficulty decision below less
confident than it should be.

## Manager errors this week

Recorded here because a record that only reports his mistakes is not worth keeping.

1. **Diagnosed a habit from an artifact without asking.** I read a crashing program plus an
   "all works" claim as *ships without checking*. It was a knowledge gap — he had run it and
   believed the traceback was correct output. Gap 7 was opened and withdrawn the same day. It
   was the second instance of the same error class in four days.
2. **Handed him a decision that was mine.** See Independence above.
3. **Scoped AI-001 at 3.5 hours when the work took 8.5.**

All three are now standing lessons in `CLAUDE.md` §14 (L1, L5, L8).

---

## Next week priorities

1. **AI-002** — reading a real data file, `try`/`except` around file access, and tests written
   *before* the code. Difficulty Level 2→3: the requirement is stated, the approach is his.
2. **Self-check against the acceptance criteria before resubmitting.** Now a required closing
   step in every rework request I issue.
3. **Use the 20-minute rule at least once.** Being stuck and saying so is the target behaviour.
4. **Fill in the weekly intern report.** Without it I am assessing half the picture.
5. **One concern per commit**, with correct commit types.

## Manager decision

> **Maintain difficulty. Increase independence within it.**

The evidence supports raising independence but not raising difficulty. Capability is proven —
he can implement, test and debug. What is not yet proven is closing the loop on his own: three
rework rounds on a Level 2 task means the process discipline has not been demonstrated cleanly
even once. Raising difficulty now would confound the two and I would not be able to tell which
one failed.

So AI-002 holds the same technical level while moving from "here is how" to "here is the
requirement, the approach is yours". If AI-002 comes back accepted in one round, difficulty
increases after it.

---

## A note on this report

This report was written on **2026-09-09**, three weeks after the week it covers, during the
`CLAUDE.md` refactor. It should have been written on 2026-08-18.

Everything above is traceable to files that existed before that date — reviews, submitted code,
the progress ledgers, and Git history. Nothing was reconstructed from memory. But a report
written three weeks late is a worse report than one written on the day, and that delay is my
failure, not his.

The Git assessment is the one part made on 2026-09-09 rather than during the week, because the
commit history had never been assessed at all.
