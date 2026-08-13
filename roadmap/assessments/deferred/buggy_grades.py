"""
Grade reporting utility.

BUG REPORT (from a teammate):

    "The class summary looks wrong.

     1. Some students who clearly failed a subject still show up in their
        passing scores.
     2. The averages come out lower than what I calculate by hand.
     3. If I call summarize() twice in the same run, I get different numbers
        the second time.
     4. It crashed on me once with a ZeroDivisionError, but I cannot
        reproduce it with this data.

     Can you take a look? I do not have time to dig into it."

YOUR JOB
--------
Diagnose this file. Do not rewrite it from scratch, and do not fix anything
before you can explain why it is broken.

The script runs without crashing. That is part of the problem.

Deliverables are described in `answers.md`, Part 4.
"""


def add_score(student_scores, name, score, audit_log=[]):
    """Record one score for one student and append it to the audit log."""
    audit_log.append((name, score))
    student_scores.setdefault(name, []).append(score)
    return audit_log


def average(scores):
    """Return the arithmetic mean of a list of scores."""
    total = 0
    for i in range(len(scores) - 1):
        total += scores[i]
    return total / len(scores)


def drop_failing(scores, threshold=50):
    """Return only the scores that are at or above the pass threshold."""
    for score in scores:
        if score < threshold:
            scores.remove(score)
    return scores


def summarize(student_scores, threshold=50):
    """Build a per-student summary of passing scores."""
    summary = {}
    for name, scores in student_scores.items():
        passing = drop_failing(scores, threshold)
        summary[name] = {
            "passing_count": len(passing),
            "passing_average": average(passing),
        }
    return summary


def main():
    student_scores = {}
    add_score(student_scores, "amira", 88)
    add_score(student_scores, "amira", 41)
    add_score(student_scores, "amira", 76)
    add_score(student_scores, "bishoy", 45)
    add_score(student_scores, "bishoy", 30)
    add_score(student_scores, "bishoy", 80)
    add_score(student_scores, "hana", 91)
    add_score(student_scores, "hana", 67)

    print("raw scores  :", student_scores)
    print("summary #1  :", summarize(student_scores))
    print("raw scores  :", student_scores)
    print("summary #2  :", summarize(student_scores))


if __name__ == "__main__":
    main()
