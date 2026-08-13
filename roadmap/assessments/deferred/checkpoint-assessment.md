# Baseline Assessment — Submission

**Task:** AI-000
**Date started:**
**Date submitted:**
**Total time spent:**

---

## Ground rules

Read these before you start. They decide whether this assessment is worth anything.

**Part 0 and Part 1:** use anything you like.

**Parts 2 through 5:** no AI assistance. No Claude, no Copilot, no ChatGPT, no
autocomplete that writes logic for you. Turn Copilot off.

**Looking things up is allowed and encouraged** in Parts 3–5 — official documentation,
your own old code, `help()` in the REPL. Being able to use documentation is a skill I
want to measure, not a form of cheating. What is not allowed is searching for a solution
to the problem itself. When you do look something up, note it in the "notes" field for
that part. That is data, not an admission.

**"I do not know how to do this yet" is a correct and valuable answer.** It costs you
nothing. An inflated result produces a roadmap aimed at the wrong level, and you lose
weeks to work that is either impossible or pointless. Say where you hit the wall and what
specifically you could not figure out. That single sentence is worth more to me than a
solution you did not write.

**Stop at 4 hours** even if you are mid-question. Note where you stopped. Running over
tells me nothing useful and breaks the schedule on day one.

---

## Part 0 — Environment check

*~15 min. Run each command and paste the actual output. If a command fails, paste the
error — that is the useful result.*

```
python --version
```
```
<paste output>
```

```
pip --version
```
```
<paste output>
```

```
git --version
```
```
<paste output>
```

```
git config user.name
git config user.email
```
```
<paste output>
```

```
python -c "import numpy; print('numpy', numpy.__version__)"
python -c "import pandas; print('pandas', pandas.__version__)"
python -c "import sklearn; print('sklearn', sklearn.__version__)"
python -c "import matplotlib; print('matplotlib', matplotlib.__version__)"
python -c "import tensorflow as tf; print('tensorflow', tf.__version__)"
```
```
<paste output — errors are expected and fine>
```

**Questions:**

1. Are you working inside a virtual environment right now? How do you know?
   >

2. Which editor / IDE do you use, and do you know how to run a Python file from the
   terminal rather than from a Run button?
   >

3. Have you used the Windows terminal (PowerShell) for anything beyond running a script?
   Name something.
   >

---

## Part 1 — Self-report

*~10 min. Rate yourself honestly. This is the weakest evidence in the whole assessment —
I am collecting it only to compare against what Parts 2–5 actually show. A large gap in
either direction is useful information.*

Scale: `0` never touched · `1` seen it · `2` can use it with docs open · `3` comfortable · `4` could teach it

| Skill | 0–4 | Where did this come from? (course, project, job, self-taught) |
|---|---|---|
| Python basics (loops, functions, dicts) | | |
| Python OOP (classes) | | |
| Reading/writing files | | |
| Debugging your own code | | |
| Command line | | |
| Git | | |
| NumPy | | |
| pandas | | |
| Plotting (matplotlib/seaborn) | | |
| Probability | | |
| Statistics | | |
| Linear algebra | | |
| Calculus / derivatives | | |
| Machine learning concepts | | |
| scikit-learn | | |
| Model evaluation metrics | | |
| Neural networks | | |
| TensorFlow / Keras or PyTorch | | |
| NLP | | |
| LLMs / APIs / RAG | | |
| Writing tests | | |
| SQL | | |

**Two open questions:**

1. What is the most complex thing you have built on your own, start to finish? Describe it
   in 3–4 sentences. If the honest answer is "coursework exercises", say that.
   >

2. What do you most want to be able to do in 6 months?
   >

---

## Part 2 — Conceptual questions

*~50 min. 2–5 sentences each. No AI, no searching. Write what you actually think, in your
own words — including "not sure, my guess is…". A wrong answer you reasoned toward is far
more useful to me than a correct one you looked up, because it shows me where your mental
model breaks.*

**Q1.** What is the difference between a list and a tuple in Python, and give one
situation where the difference would actually change how your program behaves?
>

**Q2.** What does this print, and why?
```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
```
>

**Q3.** What is a virtual environment, and what specific problem does it solve? If you do
not use one, say so.
>

**Q4.** `git add` and `git commit` are two separate commands. What does each one actually
do, and why is there a step in between at all?
>

**Q5.** You just committed and pushed a file containing your API key. What do you do?
>

**Q6.** Mean and median. Describe a concrete situation where reporting the mean would
mislead someone, and say why the median behaves differently there.
>

**Q7.** Two variables are strongly correlated, but neither causes the other. Explain how
that can happen and give an example.
>

**Q8.** You have 100 samples and 5 features per sample, and you write `y = Xw`. What are
the shapes of `X`, `w`, and `y`? If you do not know, say so rather than guessing at
notation.
>

**Q9.** What is overfitting? How would you detect that it is happening, and what does
holding out a test set actually buy you?
>

**Q10.** A colleague says their new fraud detection model is 97% accurate. In this
dataset, 2% of transactions are fraudulent. What is your reaction, and what questions do
you ask them?
>

**Q11.** Have you ever built and trained a neural network? If yes: describe, step by
step in your own words, what happens in one iteration of a training loop. If no: write
"not yet" and move on — do not guess.
>

**Q12.** Describe the last real bug you fixed in your own code. What was the symptom, how
did you find the cause, and how long did it take?
>

---

## Part 3 — Coding tasks

*~60 min for both. No AI. Documentation is fine. Write these in the same folder as this
file.*

### Task A — `task_a.py`

Write a function `word_frequency(path, n)` that reads a plain text file and returns the
`n` most frequent words as a list of `(word, count)` tuples, most frequent first.

Requirements:
- Case-insensitive: `The` and `the` are the same word.
- Strip surrounding punctuation: `dog.` and `dog` are the same word.
- Ties in count are broken alphabetically.
- Decide and handle: the file does not exist; the file is empty; `n` is larger than the
  number of distinct words.
- Create your own small `sample.txt` (4–5 sentences, your choice) to test against.
- Write at least 3 assertions or tests of your own that check the behaviour you consider
  most likely to break.

**Paste your actual output here:**
```
<output>
```

**Notes** — what you looked up, what you found awkward, what you are unsure about:
>

### Task B — `task_b.py`

Write a function `summarize_by_group(records, group_key, value_key)`.

`records` is a list of dictionaries. Group them by the value at `group_key`, and for each
group return `count`, `total`, `mean`, `min`, and `max` of the numbers at `value_key`.

Requirements:
- **Pure Python.** No pandas, no NumPy, no `collections.Counter` or `defaultdict` for the
  aggregation itself. I want to see the loop.
- Records where `value_key` is missing or `None` are skipped, but each group must report
  how many were skipped.
- If a record is missing `group_key` entirely, raise an error with a message that would
  actually help whoever hit it.
- A group where every value was skipped must not crash. Decide what `mean` should be in
  that case and be ready to defend the choice.
- Write at least 3 tests of your own, including one for the all-skipped case.

**Paste your actual output here:**
```
<output>
```

**Notes:**
>

**Question:** In two or three sentences — what did you decide `mean` should be for a group
with no usable values, and why that instead of the alternatives?
>

---

## Part 4 — Debugging

*~30 min. Open `buggy_grades.py`. Read the bug report at the top. No AI.*

The script runs. It does not crash. Its output is wrong.

Work in this order, and do not skip ahead: **read → predict → run → diagnose → fix.**

**Step 1.** Before running it, read the code and write down what you expect the output to
be:
>

**Step 2.** Now run it and paste the real output:
```
<output>
```

**Step 3.** For each defect you find, fill in a row. There is more than one. If you find
only some, submit only those — a partial diagnosis honestly reported is a real result.

| # | Function | What is wrong | Which reported symptom it causes | How you found it |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

**Step 4.** The teammate mentioned a `ZeroDivisionError` they could not reproduce. Can you
explain what input would trigger it, by reasoning about the code rather than by
brute-forcing it?
>

**Step 5.** Fix the bugs in a **copy** named `fixed_grades.py`. Leave `buggy_grades.py`
untouched — I want to diff them. Make the smallest changes that are actually correct.

**Paste the output of `fixed_grades.py`:**
```
<output>
```

**Step 6.** One of these bugs has a side effect on data that the caller owns. Which one,
and why is that kind of bug especially dangerous in a data pipeline?
>

---

## Part 5 — Data exercise

*~60 min. Open `messy_orders.csv`. It is small and deliberately dirty. No AI.*

Pick your track and say which:

- **Track 1 — pandas**, if you can use it.
- **Track 2 — the standard library** `csv` module, if pandas is not yet something you can
  work in.

Track 2 is not the lesser answer. Doing Track 2 well beats doing Track 1 badly, and I
would rather see clean reasoning in plain Python than half-understood pandas.

**My track:**

Write your work in `task_c.py`. For every question, the answer must come from code you
ran, not from reading the file by eye.

**Q1.** List every data quality problem you can find in this file. Be specific — name the
column and give an example value.
>

**Q2.** How many distinct real orders are in this file? The row count is not the answer.
State the assumption you had to make and why.
>

**Q3.** What is the total revenue (`quantity` × `unit_price`) across all orders? For each
messy value you had to deal with, state the decision you made and your reason.
>

**Q4.** Which city produced the highest total revenue, and how much?
>

**Q5.** What is the median `customer_age`?
>

**Q6.** *(This is the question I care most about.)* Of all the cleaning decisions you
made, which ones would you want to confirm with the person who owns this data before
publishing a number based on them? Why those specifically?
>

**Paste your final output:**
```
<output>
```

**Notes:**
>

---

## Closing

**Where did you stop, and why?**
>

**Which part was hardest, and what specifically made it hard?**
>

**Did you use AI anywhere in Parts 2–5?** An honest yes here costs you nothing and keeps
the assessment usable. A hidden yes produces a roadmap pitched at a level you cannot
work at, and you will feel it within a week.
>

**Anything you want me to know before I review this?**
>
