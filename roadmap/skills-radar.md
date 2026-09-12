# Skills Radar

Running log of the industry skills scan defined in [CLAUDE.md](../CLAUDE.md) §9.3.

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
| **Verdict** | Passed the §9.3 filter, or not |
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
| 2026-08-15 | **"Critically review, test and improve AI-assisted output" is now a named hiring skill**, not just an internal good habit | **Passes.** Changes what a junior must be able to do | Testing and code review promoted from *habit* to *named skill area* with its own evidence trail. Reinforces `CLAUDE.md` §5 |
| 2026-08-15 | **SQL, ETL and data versioning listed as baseline data skills.** SQL was absent from the skill map | **Passes.** Durable, not a passing tool. Free to practise locally with SQLite | **SQL added to [docs/SKILL_MAP.md](../docs/SKILL_MAP.md) §4 (Data).** Sequenced after pandas, before ML |
| 2026-08-15 | RAG, agentic AI, prompt engineering, LLM fine-tuning all listed as core | Already covered by [docs/SKILL_MAP.md](../docs/SKILL_MAP.md) §7 and its prerequisite chain | None |
| 2026-08-15 | Cloud AI platforms listed as in demand | **Held.** Fails the $0 constraint (`CLAUDE.md` §2 rule 1, §10.7) | None — added to watch list |
| 2026-08-15 | Named current models cited as things to "understand" | **Noise.** Tools, not capabilities. Will look different in six months | None |
| 2026-09-09 | **Python appears in 61.5% of AI engineering postings** — the single most requested skill, ahead of cloud (54.7%) and foundation models (51.0%) | **Confirms current plan.** Phase 0 is pure Python | None. Validates spending Phase 0 on Python rather than rushing to models |
| 2026-09-09 | **CI/CD named in 33.9% of postings** | **Held.** A third of postings is not yet baseline, and the prerequisites are absent — there is nothing built to integrate or deploy. Free to practise later (GitHub Actions is free on public repos), so it does not fail the $0 rule | None — added to watch list |
| 2026-09-09 | RAG at 31.6%; generative AI fluency described as "no longer optional" | Already covered by [docs/SKILL_MAP.md](../docs/SKILL_MAP.md) §7 and its prerequisite chain. Enters at its dependency position, not at the front | None |
| 2026-09-09 | **Only 2.5% of postings target 0–2 years' experience;** junior IC roles ask a median of 2 years | **Market structure, not a skill.** Does not change what a junior must be *able to do*, so it fails the filter | None to the plan. Reinforces `CLAUDE.md` §10.6 — depth over project count is the only lever available |
| 2026-09-09 | **"A portfolio of deployed work tells you more than any credential"** — shipped work weighted above degrees (48.6% of roles accept a Bachelor's or Master's) | **Confirms current plan.** This repository *is* the strategy | None. Reinforces Phase 3 as the phase that matters most for employability |

---

## Watch list

Skills seen in the wild but **not** yet added to the roadmap, with the reason they are
being held back. Reviewed when the prerequisite that blocks them is met.

| Skill | First seen | Why it is being held | Unblocked by |
|---|---|---|---|
| Cloud AI platforms (AWS/GCP/Azure ML) | 2026-08-15 | $0 budget (`CLAUDE.md` §2 rule 1) and no forced cloud dependence (§10.7). The *principles* — packaging, config, serving — can be taught locally and will transfer | Teach locally first. Revisit only if a genuinely free tier covers a real exercise |
| MLOps tooling | 2026-08-15 | Prerequisites absent. Means nothing without models worth deploying | After a trained, evaluated model exists |
| LLM fine-tuning | 2026-08-15 | Needs embeddings, tokenization, training loops and evaluation first (see the skill map prerequisite chains) | The NLP track |
| CI/CD for ML | 2026-09-09 | Prerequisites absent — nothing exists yet to integrate or deploy, and a pipeline around one script would be complexity for appearance (`CLAUDE.md` §2 rule 11). Passes the $0 test, so the block is sequencing only | Phase 3, once a project exists that is worth automating |

## Sources

Scan of 2026-09-09 — triggered by committing the roadmap phases (§9.3: scan before a
material plan change). **Nothing passed the filter.** The plan did not move:

- [AI Engineering Jobs in 2026: A Data-Backed Market Map — Axial Search](https://axialsearch.com/insights/ai-engineering-jobs)
- [AI Engineer Job Outlook 2026 — 365 Data Science](https://365datascience.com/career-advice/career-guides/ai-engineer-job-outlook-2025/)
- [Key Skills When Hiring AI Engineers in 2026 — Unico Connect](https://unicoconnect.com/blogs/ai-engineer-skills-when-hiring)
- [15 AI Engineer Skills Every Hire Should Have in 2026 — AY Automate](https://www.ayautomate.com/blog/ai-engineer-skills-2026)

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
