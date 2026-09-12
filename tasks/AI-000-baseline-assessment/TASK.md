# AI-000 — Environment Check and First Program

| | |
|---|---|
| **Task ID** | AI-000 |
| **Title** | Environment check and first program |
| **Type** | Onboarding / foundations |
| **Priority** | High |
| **Estimated time** | 4 hours |
| **Difficulty** | Level 1 — Guided |
| **Status** | DONE — PARTIALLY ACCEPTED (floor check accepted; remaining blocks cancelled by manager decision) |
| **Assigned** | 2026-08-12 |
| **Skill area** | Python fundamentals, command line, environment |

---

## Context

This task replaces the original AI-000, which was a six-part diagnostic assuming prior
programming experience. You reported starting from zero, so that assessment was withdrawn
on the day it was written. It is preserved in
[`roadmap/assessments/deferred/`](../../roadmap/assessments/deferred/) and will be used
later as a checkpoint to measure how far the intern has come. **Do not read those files** —
their value depends on seeing them cold.

Your machine is in better shape than expected. Python 3.14.6, pip, git 2.55, numpy,
pandas and scikit-learn are all installed and working. That is most of the setup work
already done, so today is mostly programming rather than installation.

## Objective

Three things, in order of importance:

1. Write and run your first working Python programs.
2. Build one habit from day one: **predict what code will do before you run it.**
3. Give me enough evidence to plan week one accurately.

## Why this matters

The habit in point 2 is the real content of today.

The difference between people who learn to program and people who stall out is usually
not intelligence or time. It is that one group builds a mental model of what the machine
is doing, and the other group changes code semi-randomly until the error goes away. The
second approach works for about three weeks and then collapses, because nothing is
transferable.

Predicting output before running is how you find out whether your model is right. When
your prediction is wrong, you have found a gap in your understanding — which is the most
valuable thing that can happen to you today. **Wrong predictions are the point, not a
failure.** Write them down honestly, including the embarrassing ones.

## Prerequisites

None.

## What you need to learn

Exactly these, and nothing beyond them today:

- what a program is, and how to run one from the terminal
- `print()`
- variables and assignment
- two data types: text (`str`) and whole numbers (`int`)
- why `"5" + "2"` is not `7`
- `input()` and converting text to numbers
- comparisons (`==`, `!=`, `<`, `>`, `<=`, `>=`)
- `if` / `elif` / `else`, and why indentation matters in Python

Not today: loops, functions, lists, files, classes. They come later, in that order. If you
find yourself reading about them, stop — scope discipline is part of the job.

## Free learning resource

**Python for Everybody** by Charles Severance — <https://www.py4e.com/html3/>

Free textbook, no signup, no payment, written specifically for people who have never
programmed. There are matching free videos at <https://www.py4e.com/lessons> if you prefer
watching to reading.

Read exactly this:

| Chapter | How to read it |
|---|---|
| [Ch 1 — Why should you learn to write programs?](https://www.py4e.com/html3/01-intro) | Skim. Do not memorise anything. |
| [Ch 2 — Variables, expressions and statements](https://www.py4e.com/html3/02-variables) | Read properly. This is today's core. |
| [Ch 3 — Conditional execution](https://www.py4e.com/html3/03-conditional) | Read sections 3.1–3.5 only. Stop at `try`/`except`. |

Skip the exercises at the end of the chapters — you will do mine instead.

---

## The task

Work through the blocks in order. Create your files in `learning/python/day-01/`.

**Type every line of code by hand. Do not copy and paste.** You will make typos, get
error messages, and have to fix them. That is not wasted time — reading error messages is
a core skill and today is the cheapest possible place to start learning it.

### Block A — Environment (20 min)

Open a terminal in VS Code (`Ctrl` + `` ` ``) and run each of these. Paste the real output
into your notes file.

```
python --version
pip --version
git --version
```

Then install the one missing library:

```
pip install matplotlib
```

Then check it worked:

```
python -c "import matplotlib; print(matplotlib.__version__)"
```

**Answer in your notes:** in your own words, what do you think `pip` is for? Guess. You
have not been told yet, and I want your guess rather than a correct answer.

### Block B — Floor check (15 min)

Fill in [`floor-check.md`](floor-check.md), in this folder.

Eleven quick questions. "No" and "I don't know" are complete answers. Do not look anything
up — a looked-up answer points my planning at a level that isn't yours, and you pay for
that later. Fifteen minutes, then stop.

### Block C — First programs (2h 30)

Create `learning/python/day-01/practice.py`. You will keep adding to this one file.

For **every** step below, follow the same three-move sequence:

> **1. Write your prediction in a comment. 2. Run it. 3. Note whether you were right.**

Your file should end up looking something like this — the comments are as important as the
code, and I will be reading them:

```python
# Step 1
# I predict: it prints Hello
print("Hello")
# Actual: Hello. Correct.
```

Run the file with `python learning/python/day-01/practice.py` from the terminal.

---

**Step 1 — Make something happen (10 min)**

Type and run:
```python
print("Hello")
print("My name is")
```

Then: make it print your name on the second line.

---

**Step 2 — Variables (25 min)** · *read py4e Ch 2 first*

Predict each line before running:
```python
name = "Abdalrhman"
age = 25
print(name)
print(age)

age = 26
print(age)
```

**Your turn:** create three variables of your own — your city, your favourite number, and
the current year. Print all three.

**In your notes:** the value of `age` changed. What do you think the `=` sign actually
does? It is not "equals" in the maths sense. Guess.

---

**Step 3 — Text and numbers are different things (30 min)**

This step is the most important one today. Predict *all four* before you run any of them:
```python
print(2 + 3)
print("2" + "3")
print(type(2))
print(type("2"))
```

Then predict this one, run it, and read the error message carefully:
```python
print("2" + 3)
```

**In your notes:** copy the exact error message. Then explain, in your own words, what
Python is complaining about. Not the textbook answer — your own reading of it.

Now try:
```python
print(int("2") + 3)
```

**In your notes:** what did `int()` do?

---

**Step 4 — Getting input (25 min)**

```python
name = input("What is your name? ")
print("Hello " + name)
```

Now predict what this does when you type `5`:
```python
number = input("Give me a number: ")
print(number + 10)
```

Run it. **Read the error.** Then fix it yourself using what you learned in Step 3.

**In your notes:** what type does `input()` always give you, even when you type a number?

---

**Step 5 — Making decisions (50 min)** · *read py4e Ch 3, sections 3.1–3.5*

Predict, then run:
```python
age = 20
if age >= 18:
    print("adult")
else:
    print("minor")
```

Change `age` to `15` and run it again.

Now deliberately break it — remove the four spaces before `print("adult")` and run it.
**Copy the error into your notes.** Indentation is not decoration in Python; it is how the
language knows what belongs inside the `if`.

**Your turn — this is today's deliverable.** Write a program that:

1. asks the user for a number,
2. converts it to a whole number,
3. prints `"negative"`, `"zero"`, or `"positive"` depending on what it is.

You will need `elif`. Work out how it fits from the chapter rather than asking me.

Test it with `-5`, `0`, and `7`. Paste all three runs into your notes.

---

### Block D — Notes (20 min)

Create `learning/python/day-01/NOTES.md` as you go — not at the end. Record:

- the outputs Block A asked for
- your answers to every "in your notes" question above
- **every prediction you got wrong, and what you now think the right model is**
- anything that confused you and is still confusing

That last point is the single most useful thing you can give me. "I don't understand why
indentation matters" is a sentence that changes tomorrow's assignment. Silence looks
identical to understanding, and I will plan wrong.

### Stretch — only if you have time and energy left

Do not start this if you are tired. Stopping at Block D is a complete, successful day.

In `learning/python/day-01/guessing_game.py`: the program picks a secret number (just set
it in a variable for now — no randomness yet), asks the user to guess once, and says
`"too high"`, `"too low"`, or `"correct"`.

## Deliverables

In `learning/python/day-01/`:

1. `practice.py` — with prediction comments throughout
2. `NOTES.md`
3. `guessing_game.py` — only if you did the stretch

Plus:

4. `floor-check.md`, completed

## Acceptance criteria

- [ ] Environment commands run and output recorded; matplotlib installed
- [ ] Floor check completed honestly, without looking anything up
- [ ] `practice.py` runs without errors when finished
- [ ] Steps 1–5 all attempted
- [ ] Predictions written **before** running, including the wrong ones
- [ ] The Step 3 and Step 5 error messages are copied into notes with your own explanation
- [ ] The Step 5 program correctly handles negative, zero, and positive, with all three
      runs pasted
- [ ] `NOTES.md` names at least one thing that is still confusing

Getting everything right is not on this list. Working through it honestly is.

## What you should not do

- **Do not use AI to write any of today's code**, including Copilot. Turn it off. Today is
  the one day where having it write for you costs you the most — you would produce working
  files and learn nothing, and I would plan week one against a level that isn't yours.
- Do not copy and paste code. Type it.
- Do not skip writing predictions because you are confident. The confident wrong ones are
  the valuable ones.
- Do not read ahead into loops, functions or lists today.
- Do not hide confusion. It is the most useful thing you can report.
- Do not work past 4 hours.

## What to submit back

Tell me when the files are written, then paste into chat:

1. Your Block A command output
2. The two error messages from Steps 3 and 5, with your own explanation of each
3. Your three test runs from the Step 5 program
4. The list of predictions you got wrong
5. What is still confusing

I will read the files directly and review against the criteria above.

## Review

**Outcome:** *pending submission*

**Reviewer notes:**

*(filled in at review)*
