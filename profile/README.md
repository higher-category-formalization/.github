## Higher Category Formalization Project

**We want to prove theorems about (∞,1)-categories once in Rzk and reuse them in Lean 4.** Our long-term goal is to formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) and [*Higher Algebra*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/04-higher-algebra.md).

[Project overview](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme) · [Mathematical roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/index.md) · [Latest progress](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md) · [Open issues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues)

### Why use both Rzk and Lean?

In [Rzk](https://github.com/higher-category-formalization/rzk-formalizations), we use [simplicial homotopy type theory](https://github.com/rzk-lang/sHoTT) to study ∞-categories synthetically. This lets us treat functors as functions between types. In [Lean 4](https://github.com/higher-category-formalization/lean-formalizations), we work with concrete models such as quasicategories and complete Segal spaces.

Every diagram of sets has a unique map to the constant one-point diagram. In higher categories, a contractible space of maps plays the role of a unique map. Our first test case is the corresponding theorem for ∞-categories.

> If *t* is a final object of *C*, then the constant functor at *t* is final in Fun(*K*, *C*) for any ∞-category *K*.

- The [Rzk proof](https://github.com/higher-category-formalization/rzk-formalizations/blob/d171b847b3e968dcc04bd3b42903b78b03f4ca1d/src/categories/01-final-objects.rzk.md#L8-L21) uses function extensionality to show that pointwise contractibility makes the whole space of natural transformations contractible.
- The [Lean proof](https://github.com/higher-category-formalization/lean-formalizations/blob/34ea5784bbd6d211c042c241c427693824027715/LeanFormalizations/Quasicategories/FinalObjects.lean#L347-L422) fills boundaries of simplices in the functor quasicategory.

These proofs are independent. [Deriving the Lean theorem from the Rzk proof](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) is still open. One key step is to show that the two definitions of finality agree in the model.

### Progress

Our [12 December 2026 snapshot](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/328b6f909c9b77a12a67f0e8ae16a12c7c8430e7/okf/generated/progress.md) records **13 of 27 selected milestones** as complete. We track coverage of *Higher Topos Theory* separately, [chapter by chapter](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean).

| Area | Results so far |
| --- | --- |
| [Synthetic ∞-categories](https://github.com/higher-category-formalization/rzk-formalizations/blob/main/FORMALIZATIONS.md) | Pointwise limits, left and right Kan extensions, and Quillen’s Theorem B for fibration base change. |
| [*Higher Topos Theory* in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv) | **56 of 1,730 numbered items** checked (48 proved, 8 reused), all in Chapters 1 and 2. |
| [*Higher Algebra* in Rzk](https://github.com/higher-category-formalization/rzk-formalizations/blob/main/src/categories/99x-suspension-loop.rzk.md) | Zero morphisms, fiber and cofiber squares, and the suspension–loop adjunction for chosen squares. |
| [Rzk verification in Lean](https://github.com/higher-category-formalization/rzk-lean-core) | Soundness proofs for the checks on universe constraints and tope certificates. |

Our independent verifier targets a version of Rzk with a hierarchy of universes. We aim to [prove its soundness in Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530). This would guarantee that every theorem it accepts holds in a concrete model under its stated assumptions.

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
