# AI-002 — Lesson

**Everything you need to learn for [TASK.md](TASK.md). Taught here, by me.**

| | |
|---|---|
| **Time** | 45–60 minutes, including the exercises |
| **Read it** | Before you start the task |
| **Prerequisite** | None beyond `AI-001` |

---

## How to use this file

**Do not read it all and then start.** That is the pattern that made you quit twice.

Read one section. Do its **Try it now** exercise. Then go to the next section. Each exercise
is two or three minutes of typing in a throwaway file — call it `scratch.py`, delete it
afterwards. It is not part of what you hand in.

If you find yourself reading for 45 minutes with no code typed, stop reading and start the
task. Come back to this file when you hit the wall. **Hit the wall, then read** is the cycle,
not the other way round.

---

## 1. A CSV file is just text

A `.csv` file opens in Excel, so it looks like a spreadsheet. It is not one. It is a plain
text file. You could write it in Notepad.

```text
order_id,customer,price
1001,Amina,4.50
1002,Ben,22.00
```

Three lines of text. The first line is the **header** — it names the columns. Every line
after it is a **row**. Inside a line, the commas separate the **fields**.

That is the whole format. There is nothing else to it. CSV means "comma separated values"
and the name is the specification.

**Why this matters to you:** because it is text, Python reads it the same way it reads any
text file. There is no magic spreadsheet object. You get lines, and you cut them up.

**Try it now.** Open `orders.csv` in a text editor — VS Code, Notepad, anything. Not Excel.
Look at the raw text. Count the lines. You will see things that are not right. Note down what
you see before you read section 3.

---

## 2. Opening a file

You did a version of this in `AI-001` before it was removed. Here it is properly.

```python
with open("orders.csv") as f:
    for line in f:
        print(line)
```

Three things are happening.

**`open("orders.csv")`** gives you a *file object*. Not the text. A thing that knows how to
get the text.

**`with ... as f:`** is the important part. A file that is opened must be closed. If you
forget, the file stays locked and, when writing, your data can be lost. `with` closes it for
you the moment the block ends — **even if your code crashes inside the block.** That is why
you use it. You will see older code that says `f = open(...)` and `f.close()` at the end.
That code is one exception away from never closing the file.

**`for line in f:`** reads the file *one line at a time*. It does not load the whole file
into memory. That is irrelevant for 14 rows, and it is the difference between working and not
working when you meet a 4 GB file next year.

One detail that will bite you: each `line` still has its newline character `\n` on the end.
`"1001,Amina,4.50\n"`. If you compare that to `"1001,Amina,4.50"` it will not match, and you
will lose ten minutes. `.strip()` removes it.

**Try it now.** Make a file `tiny.txt` with three lines in it. Loop over it and print each
line. Then print `repr(line)` instead of `line` — `repr` shows you the invisible characters.
Find the `\n`. Now you have seen it once and it will never confuse you again.

---

## 3. The comma problem — the interesting part of this task

Here is the obvious way to cut a line into fields:

```python
fields = line.split(",")
```

This works, until it doesn't. Take a row where a field *contains* a comma:

```text
3,"Smith, John",Poems,12.50
```

Four fields: an id, a name, a title, a price. The name has a comma inside it, so it is
wrapped in quotes. That is how CSV says *"this comma is data, not a separator."*

Now watch `split(",")` handle it. I ran this before writing it down:

```python
line = '3,"Smith, John",Poems,12.50'
fields = line.split(",")
```

`fields` comes back as:

```text
['3', '"Smith', ' John"', 'Poems', '12.50']
```

**Five fields instead of four.** The name got torn in half. And everything after it has
shifted one place to the left. `fields[3]` should have been the price `12.50`. It is
`'Poems'`.

Sit with that for a second, because this is the real lesson.

**Sometimes this crashes.** `float('Poems')` raises `ValueError`, you see a traceback, you
find the bug in five minutes. This is the *lucky* case.

**Sometimes it does not crash.** If the shifted field happens to be a number — a quantity, a
year, an id — then `float()` succeeds. You get a number. It is the **wrong** number. No error,
no traceback, no warning. Your report is confidently, quietly wrong.

The second one is the bug that costs people their jobs. A model trained on silently misaligned
columns does not crash. It just gets worse, and nobody knows why.

**`orders.csv` contains this situation. Twice.** I put it there on purpose.

**Try it now.** In `scratch.py`, take the line above and run `.split(",")` on it. Print the
result and its length. See the five fields with your own eyes. This takes 60 seconds and it is
the single most useful minute in this lesson.

---

## 4. `csv.reader` — the standard library's answer

Python ships with a module that already knows the quoting rules.

```python
import csv

with open("orders.csv") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
```

`csv.reader` wraps a file object and gives you back **a list of strings for each row**, with
the quoting already handled. Same line as before, run through it:

```text
['3', 'Smith, John', 'Poems', '12.50']
```

Four fields. The quotes are gone — they were syntax, not data. `row[3]` is `'12.50'`, which is
what you wanted.

Three things to know about what it gives you:

1. **Every field is a string.** `'12.50'`, never `12.50`. Converting is your job.
2. **The header is just the first row.** `csv.reader` does not know it is special. You have to
   deal with it.
3. **A short row comes back short.** If a line has 3 fields where the header has 5, you get a
   list of length 3. Asking for `row[4]` raises `IndexError`. Checking the length first is
   cheaper than catching the error.

**This is not a decision I am making for you.** The task says the quoted rows must come out
right; it does not say how. You could write your own parser that tracks whether it is inside
quotes. That is real work and it is a legitimate choice — say so in `SUBMISSION.md` and I will
take it seriously. `csv.reader` is the boring, correct answer, and knowing when boring and
correct is the right call *is* engineering judgment.

What you may **not** do is `pandas.read_csv()`. That is one line and it skips every idea in
this lesson.

**Try it now.** Run the `csv.reader` snippet above against `orders.csv`. Just print every row.
Do not compute anything yet. Look at what comes back — especially rows `1002`, `1008` and
`1012`.

---

## 5. `sys.argv` — getting the filename from the command line

In `AI-001` the filename was written inside the code, so the program only worked from one
folder. Real tools take the path from the person running them.

```python
import sys

print(sys.argv)
```

`sys.argv` is **a list of strings** — the words typed on the command line.

```text
$ python scratch.py orders.csv
['scratch.py', 'orders.csv']
```

`sys.argv[0]` is always the program name. `sys.argv[1]` is the first thing the user typed
after it. That is your file path.

And if the user types nothing:

```text
$ python scratch.py
['scratch.py']
```

The list has one item. `sys.argv[1]` raises `IndexError`. **That is a case your task must
handle**, and `len(sys.argv)` tells you before you ask.

**Try it now.** Print `sys.argv` in `scratch.py`. Run it three times: with no argument, with
one, with two. Watch the list change.

---

## 6. When things go wrong

You already know `try` / `except` — you used it in `stats_tool.py:62-70`. This is the same
tool pointed at new problems. Three errors will show up in this task. I ran each one to be
sure:

| What happens | The error | Where it comes from |
|---|---|---|
| The file is not there | `FileNotFoundError` | `open("nope.csv")` |
| No filename was typed | `IndexError` | `sys.argv[1]` when nothing was typed |
| A field is not a number | `ValueError` | `float("")` or `float("N/A")` |

The shape is always the same:

```python
try:
    risky_thing()
except SomeError:
    print("a message a human can understand")
```

**Two rules for this task.**

**Catch the specific error, not everything.** `except FileNotFoundError:` is right. `except:`
on its own catches everything — including your own typos — and hides the bugs you most need to
see. Name the error you expect.

**A message plus exit 0 beats a traceback.** A traceback means *"the programmer did not think
about this."* A clear sentence means *"this was expected, here is what went wrong."* You
learned in `AI-001` that exit 1 means failure to the rest of the system. A missing file is not
your program failing — it is your program working correctly and telling someone the input was
wrong.

One useful thing you may not know: `float()` already ignores surrounding spaces.
`float("  18.25  ")` returns `18.25`, no error. So whitespace is not a case you need special
code for. Handling a problem that does not exist is its own kind of bug.

**Try it now.** In `scratch.py`, cause all three errors on purpose. See each traceback. Then
wrap each in `try`/`except` and print a message instead. Three minutes, and you will recognise
all three instantly for the rest of your career.

---

## 7. Red → green — writing the test first

This is the one genuinely new idea, and it is the point of the task.

You already know what a test is. You wrote `test_stats.py` and explained it correctly in your
own words. This is the same file. You just write it **earlier**.

Here is the whole cycle, with a throwaway example unrelated to your task.

**Step 1 — write the test. `thing.py` does not exist yet.**

```python
# test_thing.py
import thing

def check(name, got, want):
    if got == want:
        print(f"PASS  {name}")
    else:
        print(f"FAIL  {name}: got {got}, want {want}")

check("doubles 3", thing.double(3), 6)
```

**Step 2 — run it. It fails.**

```text
ModuleNotFoundError: No module named 'thing'
```

**That failure is correct.** This is "red". You have just written down, in code, what you are
about to build — before building it.

**Step 3 — now write `thing.py`.**

```python
def double(n):
    return n * 2
```

**Step 4 — run the test again.**

```text
PASS  doubles 3
```

That is "green". Done.

### Why this is better than what you did in AI-001

Last time the code existed first. So your tests could only describe **what the code already
did**. If the code was wrong, the test agreed with it — a test written afterwards cannot
disagree with the thing it was copied from.

Written first, the test describes what the code **should** do. Now it is the thing that tells
you when you have got there, and it can tell you that you have not.

There is a second effect, and it is the bigger one. **You cannot write a test for a function
you have not designed.** To write `check("skips empty price", ...)` you must first decide: what
is this function called? What does it take? What does it give back? You are forced to answer
those before writing any logic.

That is design. In `AI-001` you designed by writing code until it worked. This is the other way
round, and it is why your seven functions ended up with a dead parameter in them.

**Try it now.** Do the `thing.py` example above for real. Both files. Watch it fail, then make
it pass. It takes four minutes and it is the whole skill in miniature.

---

## Where my teaching stops

I have taught you the **pieces**: opening a file, what `csv.reader` gives back, what `sys.argv`
is, which errors to expect, how red→green works.

I have not shown you them **assembled**, and I will not. No loop that reads a file and computes
a summary. Putting the pieces together — deciding what your functions are, in what order, what
to do with a bad row — is the task, and it is the part that makes you an engineer instead of
someone who has read about engineering.

If you are stuck on a piece, ask me. If you are stuck on how the pieces fit, ask me and I will
ask you a question back.

---

## Now go and check that I told you the truth

**This is not optional and it is not busywork.**

I am an AI. I am confident and I am sometimes wrong, and a confident wrong explanation is
harder to catch than an obviously wrong one. The habit of verifying AI output against real
documentation is a skill employers now name explicitly when hiring — it was the second finding
in [roadmap/skills-radar.md](../../roadmap/skills-radar.md) on 2026-08-15.

So spend **10 minutes**, no more, checking me:

| Read | Check that I was right about |
|---|---|
| [`csv.reader` — official docs](https://docs.python.org/3/library/csv.html#csv.reader) | It returns a list of strings, and it handles quoted commas |
| [`sys.argv` — official docs](https://docs.python.org/3/library/sys.html#sys.argv) | `argv[0]` is the program name |
| [`open()` — official docs](https://docs.python.org/3/library/functions.html#open) | What `with` actually does for you |

Do not read these front to back. Find the one sentence that confirms or contradicts me.

**If you find a mistake in this lesson, tell me.** I will fix it and I will credit you in the
review. Finding an error in your manager's explanation is a good day, not an awkward one.

Optional, if you want a second voice on files:
[Python for Everybody, Chapter 7](https://www.py4e.com/html3/07-files) — free, no signup, the
book you used for `AI-001`. Skip the section on writing files.

---

## Before you start the task

Answer these to yourself. If one of them is fuzzy, that section is worth re-reading — and only
that section.

1. Why does a CSV file use quotes around some fields but not others?
2. What does `csv.reader` give you back for one row — and what type is the price in it?
3. What does `sys.argv` hold when the user types no filename at all?
4. Why is `except ValueError:` better than a bare `except:`?
5. Why does a test written *after* the code prove less than one written *before* it?
6. Why is a wrong number worse than a crash?

Question 6 is the one that matters most. Now open [TASK.md](TASK.md).
