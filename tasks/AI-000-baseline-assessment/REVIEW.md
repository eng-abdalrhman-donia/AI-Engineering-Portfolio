# Review — AI-000

| | |
|---|---|
| **Task** | AI-000 — Environment check and first program |
| **Submitted** | 2026-08-12 — floor check only |
| **Reviewed** | 2026-08-12 |
| **Outcome** | **PARTIALLY ACCEPTED** |

---

## Summary

The floor check is **accepted**. It was answered honestly, unaided, and in 20 minutes.

The remaining blocks of AI-000 are **cancelled by manager decision**, not by any failure
on the intern's part. They were pitched at a level the floor check disproved. Replaced by
`AI-001`.

## What was submitted

[`floor-check.md`](floor-check.md), all 11 questions plus both open
questions. 20 minutes against a 15-minute budget — acceptable.

## Assessment of the answers

Six of the eleven questions have a checkable answer. All six are correct.

| Q | Answer given | Verdict |
|---|---|---|
| 3 | `x + y` → `7` | Correct |
| 4 | `"5" + "2"` → `"52"` | Correct, and the most informative answer in the set |
| 6 | A loop iterates over values, has a beginning and an end | Correct |
| 7 | `f(3) = 2·3 + 1 = 7` | Correct, working shown |
| 8 | Mean of 4, 8, 6 = 6, sum over count | Correct method |
| 2 | Variable = "a pointer to a place in memory that stores data" | See below |

**Q4 is the significant one.** String concatenation versus numeric addition is the
question that separates people who have written Python from people who have read about
it. Predicting `"52"` rules out the self-reported level. It was also predicted, not
looked up, which is what makes it usable as evidence.

**Q2 is a C++ answer, not a Python one.** "A pointer to a place in memory" is how
variables work in C and C++, and roughly how many people first learn to think about them.
In Python the model differs in ways that will matter later — a name is bound to an object,
several names can be bound to the same object, and assignment rebinds the name rather than
writing into a box. That distinction is the root cause of an entire family of bugs that
will be encountered eventually. Not a correction needed today; noted for when it becomes
load-bearing.

**Q8's notation was sloppy.** Written as `4 + 8 + 6 = 18 / 3 = 6`, which as a chain of
equalities is false — it asserts `18 = 6`. The reasoning was right and the intent was
clear, so this is a presentational note rather than a mathematical one. It is worth
correcting early because the same habit in code comments and technical writing makes work
harder to review.

**Q11 was not answered.** The question asked about mathematics beyond secondary school;
the response addressed the university's quality instead. Whatever the institution is
worth, the information requested is still needed — it determines where the mathematics
track starts. Carried forward as an open question.

## The finding that changes the plan

Question B: most of the DeepLearning.AI Machine Learning Specialization was completed,
stopping partway through the final section. Combined with prior Python and C++ exposure
and an abandoned data analysis course, the self-description "zero, I don't know anything"
does not survive contact with the evidence.

The accurate description is different, and more useful: **substantial theoretical exposure
with near-absent implementation ability.** Those are not the same problem and they do not
have the same fix.

This also explains the self-assessment rather than contradicting it. Competence is felt
through having built things. Someone who has absorbed a great deal of theory and built
nothing with it will experience that as knowing nothing, because in the only sense that
generates the feeling, they don't. The feeling is real; the conclusion drawn from it is
wrong.

The stated cause of the previous stall — *"I'm burned with theoretical content, I love
implementing things and interact with them"* — is consistent with this and is being
treated as a design constraint rather than a preference. It is recorded in `CLAUDE.md`
Sections 111 and 112.

## Manager error, recorded

AI-000 was rewritten once already today, downward, on the strength of the intern's
self-report before any evidence had been collected. The result was a first day built
around `print()` and the difference between `"5"` and `5` — assigned to someone who had
just predicted that behaviour correctly without prompting.

That would have been precisely the failure mode described in question B: introductory
theory, nothing built, disengagement. The floor check caught it, which is the entire
reason it ran before the day's work rather than after.

The general lesson is recorded in `CLAUDE.md` §111 as an operating rule: for this intern,
conceptual questions overestimate ability and self-report underestimates it. Only
implementations settle the question.

## Open questions

1. **Implementation ability — completely unmeasured.** Nothing has been built under
   observation. This is the most important open question in the file and `AI-001` exists
   to answer it.
2. **Mathematics background** beyond secondary school. Q11 unanswered.
3. **Whether the C++ work produced running programs** or only coursework fragments.
4. **How much of the ML Specialization is retained**, and in which form — recognition or
   production. Not being tested now; it would be theory-testing, which is the wrong
   instrument. It will surface naturally once those topics are rebuilt by hand.

## Outcome

**PARTIALLY ACCEPTED.**

- Floor check: **accepted**, no changes requested.
- Blocks A, C and D of AI-000: **cancelled** by manager decision. Superseded by `AI-001`.

No rework is required. Proceed directly to `AI-001`.
