# Submission — AI-001

**Task:** AI-001 — Build a statistics tool in pure Python
**Date:** 2026-08-12
**Status:** completed

---

## What I built: A comprehensive python tool to calculate stats.

<!-- One or two sentences. What does the program do? -->

## Design decision: by reading from txt file.

<!-- How did you choose to collect the numbers — one per line, or comma-separated? Why? -->

## What works: all works, and I handled all cases you asked me for.

<!-- Which of the six statistics work. Which edge cases you handled. -->

## What does not work: all works.

<!-- Be specific. "Median is wrong when there is an even number of values" is a useful
     sentence. An empty section here is more suspicious than a full one. -->

## Where I got stuck: I got stuck a littile bit on how to handle even list's length, but I searched to learn how to calculate the median in this case, and it's done.

<!-- What stopped you, for how long, and what got you moving again. If nothing stopped
     you, say that — it is a real result and it changes tomorrow's task. -->

## How I verified it:

1. Empty Inputs: I make it raise a ValueError: "Please, enter at least one number and retry!", and stop the program.

2. No-Number Inputs: I make it raise a ValueError: "Please, enter only numbers then retry!", and stop the program.

3. Even list's length: handled by calculating the median using this formula: sum of the two numbers at the middle, divided by 2.

<!-- Your three checks. What did you expect, what did you get? -->

## Time spent: 10 hours.

<!-- Reading: ?  Building: ?  Total: ? -->
