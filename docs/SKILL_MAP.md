# Skill Map

The long-term competency map for the internship. Referenced from
[CLAUDE.md](../CLAUDE.md) §9.2.

**This is not a curriculum and not a checklist.** It is the territory. It exists so that
planning has a dependency-aware picture of what "AI Engineer" contains, and so that a gap can
be named precisely instead of vaguely.

Rules that govern its use:

- Topics are introduced **only after their prerequisites exist** (§9.2 of the manual).
- Nothing here is assigned as a block. Material is cut into task-sized slices with their own
  deliverables (§4.3).
- A topic appearing here says nothing about the intern's level. Levels live in
  [`Learning_Progress.md`](../Learning_Progress.md), which is the canonical source, using the
  state vocabulary in §3.3 of the manual.
- New entries arrive through the industry skills scan (§9.3) and enter at their correct
  dependency position, never at the front.

---

## 1. Programming foundations

Python syntax · variables and data types · control flow · functions · modules · classes ·
exceptions · file handling · environments · package management · debugging · command line usage

## 2. Software engineering

Git · GitHub · repository organization · code organization · testing · documentation ·
configuration · logging · reproducibility · clean code · design principles ·
**reviewing, testing and correcting AI-generated code**

> The last item is a named hiring requirement for juniors, not merely an internal habit
> (skills scan, 2026-08-15). It needs its own evidence trail.

## 3. Mathematics

Linear algebra · probability · statistics · calculus · optimization concepts

> Mathematics is not taught as a separate phase. It is introduced where the work needs it — a
> gradient when something is being optimized, a matrix shape when data is fed to a model.

## 4. Data

NumPy · pandas · cleaning · EDA · visualization · feature engineering · data validation ·
**SQL / SQLite**

> SQL entered from the skills scan (2026-08-15) as a baseline data skill. Practised free and
> locally with SQLite. Sequenced after pandas, before ML.

## 5. Machine learning

Problem formulation · supervised learning · regression · classification · trees · ensemble
methods · clustering · preprocessing · model selection · validation · evaluation ·
interpretability · error analysis

## 6. Deep learning

Tensors · neural networks · forward propagation · loss · gradients · backpropagation ·
optimization · regularization · CNNs where useful · sequence modeling where useful ·
TensorFlow / Keras

## 7. NLP and modern AI

Text preprocessing · representations · embeddings · similarity · language modeling concepts ·
attention · transformers · tokenization · pretrained models · fine-tuning concepts ·
inference · retrieval · vector search · RAG · evaluation

## 8. AI engineering and production

APIs · model serving · packaging · configuration · logging · testing · reproducibility ·
basic MLOps · deployment concepts · system design · production-minded AI architecture ·
engineering judgment

---

## Prerequisite chains

Do not assign work from the right-hand column before the left-hand column is demonstrated.

| Before assigning | Require working understanding of |
|---|---|
| Retrieval / RAG | Text processing, embeddings, vector similarity, retrieval, evaluation |
| Fine-tuning | Embeddings, tokenization, training loops, evaluation |
| Complex deep learning | Tensors, forward pass, loss, gradients, optimization, validation |
| Any ML modelling | Data handling, train/validation/test methodology, metric selection, leakage awareness |
| Production architecture | Enough software engineering to reason about the architecture |
| MLOps tooling | A trained, evaluated model that is worth deploying |
| pandas / NumPy | The pure-Python version written by hand first |

The general rule in both directions: **build the chain, and do not specialize early.** A
strong general foundation comes before any branch. Specialization follows demonstrated
strength, interest, and job relevance.

## Held back

Skills that are real but deliberately not in the plan yet are tracked with their reason and
unblocking condition in [`roadmap/skills-radar.md`](../roadmap/skills-radar.md), not here.
