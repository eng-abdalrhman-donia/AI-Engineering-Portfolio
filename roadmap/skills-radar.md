# Skills Radar

Running log of the industry skills scan defined in [CLAUDE.md](../CLAUDE.md) §120.

One dated line per scan, **including the scans that find nothing.** A radar that only
records hits gives no sense of how often the field actually moves, and "nothing changed"
is the normal and expected result.

Entries are never deleted. Watching a skill move from *emerging* → *expected* → *assumed*
over months is useful evidence, and it is only visible if the earlier entries survive.

---

## How to read this

| Column | Meaning |
|---|---|
| **Date** | When the scan ran |
| **Finding** | What was seen, in one line. `—` means nothing had changed. |
| **Verdict** | Passed the §120 filter, or not |
| **Roadmap change** | What actually changed as a result. Usually nothing. |

The filter, restated, because it is the part that matters:

> **Does this change what a Junior AI Engineer must be able to do, or is it a tool that
> will look different in six months?**

Only the first changes the plan. Fundamentals do not become legacy, and a scan is never a
reason to skip them.

---

## Log

| Date | Finding | Verdict | Roadmap change |
|---|---|---|---|
| 2026-08-15 | **Junior AI/ML roles weight software engineering fundamentals first** — programming, problem solving, code quality — ahead of model work | **Confirms current plan.** AI-001 was exactly this | None. Validates the AI-000 → AI-001 sequence |
| 2026-08-15 | **"Critically review, test and improve AI-assisted output" is now a named hiring skill**, not just an internal good habit | **Passes.** Changes what a junior must be able to do | Testing and code review promoted from *habit* to *named skill area* with its own evidence trail. Reinforces §69 and §118.7 |
| 2026-08-15 | **SQL, ETL and data versioning listed as baseline data skills.** SQL was absent from the §12.4 skill map | **Passes.** Durable, not a passing tool. Free to practise locally with SQLite | **SQL added to §12.4.** Sequenced after pandas, before ML |
| 2026-08-15 | RAG, agentic AI, prompt engineering, LLM fine-tuning all listed as core | Already covered by §12.7 and §63 | None |
| 2026-08-15 | Cloud AI platforms listed as in demand | **Held.** Fails the $0 constraint (§6, §90) | None — added to watch list |
| 2026-08-15 | Named current models cited as things to "understand" | **Noise.** Tools, not capabilities. Will look different in six months | None |

---

## Watch list

Skills seen in the wild but **not** yet added to the roadmap, with the reason they are
being held back. Reviewed when the prerequisite that blocks them is met.

| Skill | First seen | Why it is being held | Unblocked by |
|---|---|---|---|
| Cloud AI platforms (AWS/GCP/Azure ML) | 2026-08-15 | $0 budget (§6) and no forced cloud dependence (§90). The *principles* — packaging, config, serving — can be taught locally and will transfer | Teach locally first. Revisit only if a genuinely free tier covers a real exercise |
| MLOps tooling | 2026-08-15 | Prerequisites absent. Means nothing without models worth deploying | After a trained, evaluated model exists |
| LLM fine-tuning | 2026-08-15 | Needs embeddings, tokenization, training loops and evaluation first (§63) | The NLP track |

## Sources

Scan of 2026-08-15:

- [The 16 Essential AI Engineer Skills You Need to Know in 2026 — DataCamp](https://www.datacamp.com/blog/essential-ai-engineer-skills)
- [AI Job Market 2026: A Junior Engineer's Survival Guide — Transparent](https://www.transparent.tech/ai-job-market-junior-engineer-survival-guide-2026/)
- [AI Skills in Demand 2026 — Futurense](https://futurense.com/blog/ai-skills-in-demand)
- [Top AI Engineer Skills to Learn in 2026 — BSBI](https://www.berlinsbi.com/blog/top-ai-engineer-skills)

---

## Retired

Things removed from the roadmap because the field moved on. Kept so the reasoning is
visible later.

| Skill | Removed | Why |
|---|---|---|
| *(none)* | — | — |
