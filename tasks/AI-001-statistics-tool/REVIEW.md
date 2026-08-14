# Review — AI-001

| | |
|---|---|
| **Task** | AI-001 — Build a statistics tool in pure Python |
| **Reviewed** | 2026-08-14 |
| **Outcome** | **CHANGES REQUESTED** |
| **Reviewer** | Claude (manager) |

---

## The headline

Your maths is correct. Every statistic gives the right answer, including the even-length
median, including on an unsorted list. That was the hard part of the task and you got it.

Your program still crashes.

Both of those sentences are true at the same time. That is the whole review.

---

## What I did to check

I did not read your code and guess. I ran it.

1. Ran `stats_tool.py` exactly as you handed it in.
2. Ran it from a different folder.
3. Imported your functions and tested them against answers I already knew.
4. Called every function with an empty list.

Everything below comes from those four runs.

---

## What works — real credit

**The median is right.** This is the thing I said was most likely to be quietly wrong.
It is not wrong. I tested it:

| Input | Your answer | Correct |
|---|---|---|
| `[1, 3, 2]` — odd | `2.0` | yes |
| `[1, 2, 3, 4]` — even | `2.5` | yes |
| `[10, 1, 3, 2]` — even **and unsorted** | `2.5` | yes |
| `[7]` — one value | `7.0` | yes |

The third row matters most. You sort inside the function, so an unsorted list still works.
Many people forget that and only find out much later.

**The mean and sum are right.** `[4, 8, 6]` gives `18.0` and `6.0`. That is the same
question you answered by hand in the floor check. Now you can make a computer do it. That
question is now closed.

**One function per statistic.** You did this. The structure is easy to read.

**You wrote this yourself.** I can tell, and I mean that as a compliment. The small
mistakes in this file are the mistakes of a person building something. An AI would not
have written `calculate_mean(user_numbers, count, summation)` and then ignored two of its
own parameters. That fingerprint is worth more to me than a clean file would be.

**`learning.py` is good work.** You read Chapter 8 and wrote your own examples with the
output next to each one. Slices, `pop()` vs `del` vs `remove()`, the note that
`[start:end]` does not include `end`. That is the learn-then-build cycle working. Keep
doing this.

**You did the stretch goal.** Reading from a file is real. See the problem below, though.

**You told me you searched.** You said you looked up how to handle the even case. I asked
you not to. But you told me instead of hiding it, and honest reporting is worth more to me
than perfect obedience. Searching for the *maths definition* is fine. Searching for
`statistics.median()` would not have been. You stayed on the right side of that line.

---

## What fails

### 1. The program crashes. This is the big one.

I ran your file. Here is what happened:

```
ValueError: could not convert string to float: 'hello'
ValueError: Please, enter only numbers then retry!
--- EXIT CODE: 1 ---
```

Your `user_numbers.txt` has `hello` on the last line. So the file you handed in does not
run.

Look at what `raise` actually does:

```python
raise ValueError("Please, enter only numbers then retry!")
```

`raise` does not handle an error. `raise` **creates** an error. Nothing in your program
catches it, so Python stops the program and prints the traceback.

You wrote a polite message and then crashed anyway. The user never sees your message
clearly — they see it buried in 15 lines of Python internals.

Handling an error means:

- the user sees your message
- the user does **not** see a traceback
- the program stops on purpose, not by accident

You already know the tool for this. You used `try` / `except` inside
`handle_no_number_input`. You need the same idea one level up, in `main()`.

**Why this matters beyond today:** later you will load a CSV with 40,000 rows and one bad
value in row 12,000. The difference between "row 12000: expected a number, got 'N/A'" and
a raw traceback is the difference between fixing it in 30 seconds and losing an hour.

### 2. "What does not work: all works" — this is false

Your `SUBMISSION.md` says everything works. The file you handed in with it crashes.

I am not annoyed about the crash. Crashes are normal. I am telling you about this because
of what it means: **you did not run the final version before you sent it.**

That is the habit to fix, and it is more important than any Python you learned today.

The rule from now on:

> Run it one last time, exactly as you are handing it in, right before you write the
> submission.

I warned you in the task that an empty "what does not work" section looks worse than a
full one. This is why. If you had written *"it crashes on the `hello` line, I ran out of
time"*, this review would say PARTIALLY ACCEPTED and I would trust your next submission
more.

An engineer who reports their own bugs is trusted. One who says "all works" gets checked
every time.

### 3. No tests exist

Acceptance criteria said: **at least 3 checks exist and pass.**

Your "How I verified it" section describes three *features you built*. It does not
describe three *checks you ran*. Those are different things.

A check looks like this — you know the answer first, then you see if the program agrees:

```python
print(calculate_median([1, 2, 3, 4]))   # I expect 2.5
```

If it prints `2.5`, you have proof. If it prints `2.0`, you just found a bug in 3 seconds
instead of 3 weeks.

I wrote those checks for you today, to write this review. That is my job for one day. From
now on it is yours.

### 4. You did the extra part instead of the required part

The task said:

- Required: **ask the user for numbers** with `input()`
- Extra, only if you finish: read from a text file

Your program never calls `input()`. You did the extra and skipped the base.

I understand why — the file version is more interesting. But in a real job this is the
mistake that hurts most. The ticket said A, you delivered B, B was more fun. Your manager
finds out at the demo.

If you want to change a requirement, that is allowed. Ask first, or write it in the
submission. Do not swap it silently.

Also: the task said to name the file `numbers.txt`. You named it `user_numbers.txt`. Small
thing, but the task told you the name.

### 5. It only works from one folder

```python
with open("user_numbers.txt", "r") as file:
```

That is a relative path. It means "look in whatever folder I was launched from" — not
"look next to the script". I ran your program from `C:\Users\LE` and got:

```
FileNotFoundError: No such file or directory: 'user_numbers.txt'
```

Your program works on your machine, from your folder, right now. That is not the same as
working.

### 6. Dead parameters

```python
def calculate_mean(user_numbers, count, summation):
    count = calculate_count(user_numbers)
    summation = calculate_summation(user_numbers)
```

You ask for `count` and `summation`, then throw both away on the next two lines and
compute them again.

Same thing in `calculate_median_if_odd` and `calculate_median_if_even`.

This is not just untidy. It is a lie about how the function works. Someone reading the
first line believes those values matter. They do not. Pick one: either take them as
parameters, or compute them inside. Not both.

### 7. `import math` is never used

Delete it. Unused imports make a reader ask "where is maths used here?" and waste their
time looking.

---

## Acceptance criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Runs and does not crash | **FAIL** — exit code 1 on the file you submitted |
| 2 | All six numbers shown | PASS |
| 3 | Mean and median written by you, no library | PASS |
| 4 | Even-length median correct | PASS — verified on 3 cases |
| 5 | Bad input does not crash it | **FAIL** — it raises and dies |
| 6 | Each statistic has its own function | PASS |
| 7 | At least 3 checks exist and pass | **FAIL** — none exist |
| 8 | `SUBMISSION.md` filled in, including what does not work | **FAIL** — "all works" is not true |
| 9 | You can explain any line | **Pending** — questions below |

Five pass, three fail, one open. The three failures are all the same shape: the maths was
finished and the engineering around it was not.

---

## What I need back — 5 fixes

Roughly 90 minutes. Do not rebuild the file. It is mostly good.

**1. Stop the crash.**
Catch your own `ValueError` in `main()`. The user should see one clean line and nothing
else. No traceback.

**2. Put `input()` back.**
This was the base requirement. Keep the file reading too — it is good. Let the program do
both: ask the user which one they want, or read the file if it exists and ask if it does
not. Your choice. Write down which you picked and why.

**3. Write real checks.**
At least 3. Numbers where you already know the answer. Each one prints whether it passed.
Put them in a new file called `test_stats.py` in the same folder. Include at least one
even-length list and one empty list.

**4. Fix `SUBMISSION.md`.**
Fill in every section properly. "What does not work" must be honest. Say **why** you chose
your input method. And tell me where the 10 hours went — see below.

**5. Clean up.**
Remove `import math`. Fix the dead parameters in the three functions that have them.

**Not required today,** so do not spend time on it: making the file path work from any
folder, and merging your two median functions into one. Both are real improvements. Both
can wait.

---

## Explain your code

Answer these in `SUBMISSION.md` or in chat. In your own words. Do not look anything up. "I
do not know" is a perfectly good answer and tells me something useful.

**Q1.** Line 39:

```python
even_median_index_2 = even_median_index_1 - 1
```

Why minus one? Why not plus one? Draw the list `[1, 2, 3, 4]` and show me the two indexes
you are picking.

**Q2.** Lines 66–71. You try `int(number)` first, and only try `float(number)` if that
fails. What would break if you deleted the `int()` attempt and only used `float()`?

**Q3.** Line 67 stores the result in `val`. Where is `val` used afterwards?

**Q4.** Line 82 converts every value with `float()`. But `handle_no_number_input` already
converted all of them a moment earlier. Why does your program do the conversion twice? Is
that a problem?

---

## Two things about how you worked

**Ten hours.** The task said 3.5 hours and told you not to go over 4. You spent 10.

I am not angry. But I need to know where it went, because 10-hour days are how people quit
in week three, and you have quit twice before.

Tell me the split:

- reading — how long?
- writing code — how long?
- stuck and not moving — how long?

If most of it was stuck-and-not-moving, that is a scheduling problem and I fix it by
making tasks smaller. If most of it was building and reading and you enjoyed it, that is a
different thing, and my job is to tell you to stop at 4 hours anyway. Consistency for
months beats one big day. See `CLAUDE.md` §71.

**The 20-minute rule.** You told me you were stuck on the even-length median. You never
messaged me. You were meant to, after 20 minutes.

You solved it, so it worked out. But I would rather you message me and be wrong than sit
alone for hours. That rule is not a test of toughness. Using it is not failing.

**Your daily report is empty.**
[Reports/Daily_Reports/2026-08-12.md](../../Reports/Daily_Reports/2026-08-12.md) still has
my instruction lines in it. Fill it in. I will never write in that file — it is the only
first-hand record in this repository, and if I wrote it, it would be worth nothing.

---

## Where you actually stand

You asked me at the start what level you were. Here is the honest answer after seeing you
build something.

**You can write working Python.** Not "you remember Python". You built a program with
seven functions that produces correct answers. That question is now closed, and the answer
is better than your self-report predicted. Again.

**Your gap is not knowledge. It is engineering discipline.**

Every one of today's failures is the same failure:

- did not run the final version → said it works when it does not
- did not check answers → no tests
- did not re-read the task → built the extra, skipped the base
- did not stop the clock → 10 hours

None of these are about Python. All of them are about the habits around the code. That is
good news. Those are faster to learn than a language, and this is exactly what the
internship is for.

**What we now know that we did not know yesterday:** you can implement. Gap 1 in
`Learning_Progress.md` — the biggest open question in your file — is closed.

Send the 5 fixes back and this becomes ACCEPTED. Then tomorrow gets harder.
