# AI-001 — Build a Statistics Tool

| | |
|---|---|
| **Task ID** | AI-001 |
| **Title** | Build a statistics tool in pure Python |
| **Type** | Implementation |
| **Priority** | High |
| **Estimated time** | 3.5 hours |
| **Difficulty** | Level 2 — Partly guided |
| **Status** | DONE |
| **Assigned** | 2026-08-12 |
| **Submitted** | 2026-08-14 |
| **Accepted** | 2026-08-15 |
| **Skill area** | Python, functions, lists, edge cases |

---

## Why you got this task

Your floor check showed that you are not a beginner.

You knew that `"5" + "2"` gives `"52"`. You solved `f(3)` with no help. You finished most
of Andrew Ng's ML Specialization. So today will not be about `print()`.

You have a lot of theory in your head. But you have built almost nothing with it. That is
a different problem. It needs a different fix.

Full details: [AI-000/REVIEW.md](../AI-000-baseline-assessment/REVIEW.md)

## Objective

Find out what you can really build.

In question 8 you told me the average is the sum divided by the count. You were right.

Today you find out if you can make a computer do it.

## Why this matters

**Reason 1.** Every number you will ever compute in AI is this same thing. Mean squared
error. Accuracy. Feature scaling. You add things up. You divide by a count. You deal with
the data that is not what you expected.

Later, NumPy and pandas will do this for you. Write it by hand once. Then when a library
gives you a wrong number, you will know.

**Reason 2, the real one.** I do not know what you can build. You do not know either. This
is the biggest open question in your file. Nothing can be planned well until we answer it.

So today has no "right" speed:

- If it takes you 40 minutes, that is great news. Tomorrow gets harder.
- If you get stuck on the median for 2 hours, that is also great news. Now we know what to
  fix.

**Both are a good day.** The only bad day is not finding out.

## What you need to learn

Two things only. You have probably seen both before:

- **functions** — `def`, parameters, `return`
- **lists** — make one, add to it, get an item, get the length, sort it

## Free resource

**Python for Everybody** — free, no signup.

- [Chapter 4 — Functions](https://www.py4e.com/html3/04-functions)
- [Chapter 8 — Lists](https://www.py4e.com/html3/08-lists)

**Read for 30 minutes maximum. Skim both.**

Keep them open next to you while you build. They are a reference, not homework.

If you have been reading for 45 minutes, stop. Start writing code. Go back to the chapter
when you hit a real problem.

Build → hit a wall → read just enough → keep building. That is our cycle now.

## The task

Build `stats_tool.py`. It takes some numbers and tells you things about them.

### What it must do

**1. Ask the user for numbers.**

You choose how:
- one number per line, until they type `done`, or
- one line with commas, like `4, 8, 6`

Pick one. Write down why you picked it.

**2. Show all six of these:**

count, sum, mean, median, minimum, maximum

**3. Give each one its own function.**

Not one big block of code. A function that finds the mean should do that one thing.

**4. Handle these three problems:**

- the user types no numbers at all
- the user types something that is not a number, like `hello`
- the list has an **even** number of values

That last one is the hard part. Think about it carefully. It is the thing most likely to
be quietly wrong.

**5. Check that it works.**

Write at least 3 checks. Use numbers where you already know the answer. See if your program
agrees.

### Rules

| | |
|---|---|
| **You can use** | `sum()` `len()` `sorted()` `min()` `max()` `input()` `float()` `int()` |
| **You cannot use** | the `statistics` module, NumPy, pandas |

Why the ban? `statistics.median()` would finish this in 5 minutes and teach you nothing.

### Extra (only if you finish and still have energy)

Make it read the numbers from a text file instead of from typing.

This is the first step to every data pipeline you will build later.

## What to hand in

Put these in this folder — `tasks/AI-001-statistics-tool/`:

1. `stats_tool.py`
2. `SUBMISSION.md` — the empty form is already here. Fill it in.
3. `numbers.txt` — only if you did the extra part

Also write your week in
[Reports/Weekly_Reports/Intern/week-01.md](../../Reports/Weekly_Reports/Intern/week-01.md).

> *Updated 2026-08-15: this task originally asked for a daily report. Daily reports were
> replaced by weekly ones because tasks here span several days. See CLAUDE.md §115.*

## Acceptance criteria

- [ ] `stats_tool.py` runs and does not crash
- [ ] All six numbers are shown
- [ ] You wrote the mean and median yourself. No library did it.
- [ ] The even-length median is correct
- [ ] Bad input does not crash it — no numbers at all, and things like `hello`
- [ ] Each statistic has its own function
- [ ] At least 3 checks exist and pass
- [ ] `SUBMISSION.md` is filled in, including what does **not** work
- [ ] You can explain any line when I ask

That last one is real. I will pick 2 or 3 lines and ask you why they are there.

Getting every answer right is **not** on this list. Doing the work honestly is.

## What not to do

**Do not let AI write this code. Turn Copilot off.**

You can ask me questions. "How do I read input in a loop?" "Why is my median wrong?" I
will answer.

I will not write the file for you. Not today, and not for a while.

This is not a rule for fun. You already have the theory. What you are missing is the
feeling of building something, seeing it break, and fixing it. That is the only thing that
makes you able to do this work. If an AI does that step, you get a working file today and
you stay exactly where you are.

Also:

- Do not search for "python median function". You know what a median is. Work it out.
- Do not add extra features. Six numbers. No more.
- Do not read for more than 30 minutes before you start coding.
- Do not quietly skip a requirement. Write it in `SUBMISSION.md` under "what does not
  work". An empty section there looks worse than a full one.
- Do not work more than 4 hours.

## If you get stuck

Getting stuck is normal. It is not a problem.

**The 20 minute rule.** If you are stuck for 20 minutes and you are not moving forward,
message me. Do not wait longer. Do not push through it alone.

Being stuck and trying new ideas is good. That is how you learn. Being stuck and repeating
the same thing is not. Twenty minutes is the line between them.

When you message me, send:

1. what you were trying to do
2. what you wrote
3. what happened instead
4. what you already tried

I will ask you a question first — usually "what did you expect to happen?" That is not me
stalling. Your answer tells me if the problem is a missing fact, a wrong idea about how
Python works, or a typo. Those need three different answers from me.

Then: small hint → bigger hint → the docs → break it into pieces.

I will not hand you the answer straight away. I will also not leave you stuck.

## What to send me when you finish

1. The full output of one run
2. Your median function
3. Any error you could not fix
4. How long it really took

## Review

**Outcome:** **ACCEPTED** — 2026-08-15 — [REVIEW.md](REVIEW.md)

First round was CHANGES REQUESTED on 2026-08-14: maths correct including the even-length
median, but the program crashed on its own input file, no tests existed, and the base
`input()` requirement had been replaced by the stretch goal.

Accepted after three rework rounds. All nine criteria met and verified by execution —
8 program runs and 4 tests, all correct, all exit 0. Deliverables: `stats_tool.py`,
`test_stats.py`, `SUBMISSION.md`, plus `learning.py` as study evidence.

**Objective met.** Implementation ability is now measured. Gap 1 in `Learning_Progress.md`
is closed.
