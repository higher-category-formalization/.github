## Higher Category Formalization Project

**We want to prove theorems about (∞,1)-categories once in Rzk and reuse them in Lean 4.** Our long-term goal is to formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) and [*Higher Algebra*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/04-higher-algebra.md).

**We also want to prove in Lean that a version of Rzk with a hierarchy of universes is [sound](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530).** This would guarantee that every theorem our [independent verifier](https://github.com/higher-category-formalization/rzk-lean-core) accepts holds in a concrete mathematical model under its stated assumptions.

[Project overview](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme) · [Mathematical roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/index.md) · [Latest progress](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md) · [Open issues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues)

### Why use both Rzk and Lean?

In [Rzk](https://github.com/higher-category-formalization/rzk-formalizations), we use [simplicial homotopy type theory](https://github.com/rzk-lang/sHoTT) to study ∞-categories *synthetically*. We can reason about objects, arrows, and functors without choosing a particular model.

In [Lean 4](https://github.com/higher-category-formalization/lean-formalizations), we use Mathlib to study concrete models such as quasicategories and complete Segal spaces. We can compare how these models represent the same concepts.

Our goal is to [connect these approaches](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) so that one synthetic proof can apply in several models. For each model, we need to verify the rules and assumptions the proof uses and show that the definitions agree. Our [example with final objects](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#one-theorem-two-proofs) illustrates what remains to be proved.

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
