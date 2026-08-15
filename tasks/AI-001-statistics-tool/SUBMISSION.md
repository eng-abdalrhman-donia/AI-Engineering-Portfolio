# Submission — AI-001

**Task:** AI-001 — Build a statistics tool in pure Python
**Date:** 2026-08-12
**Status:** completed

---

## What I built: A comprehensive python tool to calculate stats.

<!-- One or two sentences. What does the program do? -->

## Design decision:

### I choose reading input as one line, values separated by comma, because of reading a string with the split() method is:

1. much better execution speed.

2. much better user experience.

### than using direct list with append method.

<!-- How did you choose to collect the numbers — one per line, or comma-separated? Why? -->

## What works:

### The stats_tool.py works perfectly and as expected.

<!-- Which of the six statistics work. Which edge cases you handled. -->

## What does not work:

- I have no idea about writing test_stats.py, I know nothing about testing in this way.

- But I tested my program against the 3 cases, and all passed.

<!-- Be specific. "Median is wrong when there is an even number of values" is a useful
     sentence. An empty section here is more suspicious than a full one. -->

## Where I got stuck:

1. I got stuck a littile bit on how to handle even list's length, but I searched to learn how to calculate the median in this case, and it's done.

2. I got stuck on how to process the empty input. A user hits enter with no input creates a list [''], which considered a true list because '' is an element. 

<!-- What stopped you, for how long, and what got you moving again. If nothing stopped
     you, say that — it is a real result and it changes tomorrow's task. -->

## How I verified it:

I don't understand what I'm supposed to do in this section.

<!-- Your three checks. What did you expect, what did you get? -->

## Time spent:

1. Learning before building: 2 hours.

2. Building: 2 hours.

3. Learning while building: 2 hours.

4. Debuggin and Fixes: 2.5 hours.

<!-- Reading: ?  Building: ?  Total: ? -->
