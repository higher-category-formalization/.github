## Higher Category Formalization Project

**We want to prove theorems about (∞,1)-categories once in Rzk and reuse them in Lean 4.** Our long-term goal is to formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) and [*Higher Algebra*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/04-higher-algebra.md).

[Project overview](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme) · [Mathematical roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/index.md) · [Progress dashboard](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md) · [Get involved](#get-involved)

### From synthetic proofs to concrete models

In [Rzk](https://github.com/higher-category-formalization/rzk-formalizations), we use [simplicial homotopy type theory](https://github.com/rzk-lang/sHoTT) to reason about objects, arrows, and functors without choosing a model. In [Lean 4](https://github.com/higher-category-formalization/lean-formalizations), we use Mathlib to study concrete models such as quasicategories and complete Segal spaces.

Consider [final objects](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#one-theorem-two-proofs). In Rzk, an object is final if the space of arrows into it from each object is contractible. In our Lean formalization of quasicategories, an object is final if every simplex boundary ending at it admits a filler. To [reuse a proof across models](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31), we need to prove that these definitions agree.

We also need to justify the rules behind the proof. We are developing an [independent verifier in Lean](https://github.com/higher-category-formalization/rzk-lean-core) for a version of Rzk with a hierarchy of universes. Our [soundness goal](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) is to prove that every theorem the verifier accepts holds in a concrete model under its stated assumptions.

### Follow our progress

| Area | Where to look |
| --- | --- |
| Synthetic ∞-categories | [Rzk proofs by topic](https://github.com/higher-category-formalization/rzk-formalizations/blob/main/FORMALIZATIONS.md) · [Milestones](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-rzk) |
| *Higher Topos Theory* in Lean | [Chapter coverage](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean) · [Declarations by section and item](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv) |
| *Higher Algebra* | [Rzk milestones](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-algebra-in-rzk) · [Lean milestones](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-algebra-in-lean) |
| Proof transfer | [Model comparison](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) · [Verifier and semantics](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#rzk-core-and-path-2-semantics) · [Verification evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#rzk-verification-evidence) |

### Get involved

Explore [open problems](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/open-problems/index.md) and [related formalizations](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/references/lean-infty-prior-art.md). To contribute, browse [open tasks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22kind%3Awork-unit%22%20label%3A%22status%3Aready%22) and follow the [contribution workflow](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/parallel-workflow.md).

### Co-founders

- **Keima Akasaka**
  - Affiliation: Chiba University (ALDIC-PhD Program)
  - Website: <https://keima-akasaka.pages.dev/en>
  - GitHub: <https://github.com/Yonoha>
  - ORCID: <https://orcid.org/0009-0004-0810-1209>
  - Contact: `quasi.cosmoi@gmail.com`

- **Ryoji Hirayama**
  - Affiliation: Graduate School of Mathematics, Nagoya University
  - Website: <https://hirym.com>
  - GitHub: <https://github.com/kotonagusi>
  - ORCID: <https://orcid.org/0009-0000-0567-5793>
