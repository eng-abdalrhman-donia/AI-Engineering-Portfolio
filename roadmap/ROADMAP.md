# Roadmap

**Status: NOT YET WRITTEN — awaiting baseline assessment evidence.**

---

## Why this file is empty

Writing a phased curriculum before knowing the starting point would produce a plan built
on assumption. The most likely failure modes are both expensive:

- assigning work that depends on prerequisites that are not actually in place, which
  produces weeks of copying code without understanding it, or
- assigning fundamentals that are already solid, which wastes time and destroys momentum.

So the roadmap is built *after* `AI-000` (baseline assessment), from what the submission
actually demonstrates.

## What will be in it

Once `AI-000` is reviewed, this file will contain:

1. **Diagnosis** — verified strengths, verified gaps, and the prerequisite chain that
   follows from them.
2. **Phases** — a small number of phases, each with an entry condition, a focus, the
   skills it develops, and an exit condition expressed as demonstrable capability rather
   than as topics covered.
3. **Current position** — which phase is active and what remains in it.
4. **Revision log** — every change to the plan, with the evidence that motivated it.

The roadmap is a living plan. It changes when performance shows it should, and each
change is recorded rather than silently applied.

## What is known so far

The floor check (2026-08-12) established that the intern is **not** a beginner. The
profile is substantial theoretical exposure — most of the DeepLearning.AI ML
Specialization, prior Python and C++ — with implementation ability that is as yet
completely unmeasured.

That second half is the constraint on this file. Everything from machine learning onward
already exists as *recognition*; what is missing is the ability to build any of it. So the
roadmap cannot be a topic sequence, because the topics have largely been covered and it
did not work. It has to be a sequence of things built.

## Provisional shape

**Provisional.** Nothing below is committed until `AI-001` returns the first
implementation evidence.

| Phase | Entry condition | Focus | Exit condition |
|---|---|---|---|
| **0 — Can I build anything?** | Now | Small complete programs in pure Python. Functions, lists, dicts, files, errors. | Three working programs built unaided, each explainable line by line |
| **1 — Can I handle data?** | Phase 0 exit | NumPy and pandas, introduced by needing them — after the pure-Python version has been written by hand | A messy real dataset cleaned and queried, with cleaning decisions justified |
| **2 — Can I rebuild what I already studied?** | Phase 1 exit | Linear and logistic regression implemented from scratch, then with scikit-learn. Evaluation done properly. | The ML Specialization material rebuilt rather than re-watched |
| **3 — Can I finish something?** | Phase 2 exit | One complete project end to end: problem, data, model, evaluation, error analysis, documentation | A project another engineer would take seriously |
| **4+** | Not planned yet | Deep learning, NLP, LLM systems | — |

Phase 2 is the point of the whole sequence. The theory is already there; it has never been
built. Rebuilding it is what will convert it into ability, and it is also what will reveal
how much was genuinely retained.

**Phase 2 will not be assigned as "finish the ML Specialization."** Per `CLAUDE.md` §116,
the material is cut into daily slices — specific videos or sections, each attached to a
task with something to build and its own acceptance criteria. The full decomposition gets
written into this file before Phase 2 starts, so the whole path is visible rather than
being fed out one instruction at a time.

Mathematics is not a separate phase. It is introduced where it is needed and not before —
a gradient when something is being optimised, a matrix shape when data is being fed to a
model. The floor check question about mathematical background went unanswered, so the
starting point is genuinely unknown and will be probed when Phase 2 makes it matter.

## How this file changes

Phases move when the exit condition is demonstrated, not when a number of weeks has
passed. The revision log below records every change and the evidence behind it.

| Date | Change | Evidence |
|---|---|---|
| 2026-08-12 | File created, empty pending assessment | Repository initialized |
| 2026-08-12 | Provisional five-phase shape added; entry point set to "measure implementation ability" rather than "programming foundations" | Floor check disproved the beginner self-report |

## Assessment records

| Assessment | Date | Record | Outcome |
|---|---|---|---|
| Floor check | 2026-08-12 | [tasks/AI-000-baseline-assessment/](../tasks/AI-000-baseline-assessment/) | Submitted and reviewed — self-reported beginner level disproved |
| Checkpoint (deferred) | — | [assessments/deferred/](assessments/deferred/) | Reserved — reuse once Python fundamentals and basic pandas are in place |

Submitted assessments live in their task folder rather than here, per `CLAUDE.md` §113.
This directory holds only material that has not been assigned yet.
