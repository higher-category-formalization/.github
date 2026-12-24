# Higher Category Formalization Project

The Higher Category Formalization Project (HCF) has two research objectives.

- **Higher Topos Theory in Lean.** We are formalizing Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) systematically, including the mathematical prerequisites used in its proofs.
- **Synthetic proof transfer.** We are developing [mRsk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1982), a variant of Rzk, and a way to interpret synthetic proofs about ∞-categories in concrete models in Lean.

[HTT Progress](#main-formalization-progress) · [Findings](#findings) · [Research Overview](#research-overview) · [Contributions](#contributions) · [Project Hub](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme)

<a id="formalization-progress"></a>

## Main Formalization Progress

### Higher Topos Theory in Lean

The graph tracks numbered entries in the book. The two curves distinguish results proved in our Lean development from total coverage including results reused from existing libraries.

[![HTT ledger coverage over time, with and without reuse](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/htt.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean)

[Current counts and chapter breakdown](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean) · [Source ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv) · [Lean code](https://github.com/higher-category-formalization/higher-topos-theory)

## Findings

Formalization can reveal missing hypotheses, ambiguities and possible errors in the mathematical literature. We also record unexpected behavior in proof checkers. These reports are preliminary. If you have checked a passage, please share the edition, page number and your observations on the linked issue.

**[Findings from Formalization](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md)** · [Notes on Proposed Errata (PDF)](https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf)

## Research Overview

### Higher Topos Theory

We work with concrete models of ∞-categories, primarily quasicategories. The [source ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv) connects numbered statements to Lean declarations. Its notes explain which hypotheses a proof uses and which parts of a statement remain open.

**Follow one theorem.** [Joyal’s Theorem A](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter4/QuillenTheoremA.lean#L96-L111) (HTT 4.1.3.1, IAS p. 236) tests cofinality using comma objects. See [why the two endpoints of an interval behave differently](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/Examples/Cofinality.lean#L34-L48), then [how the theorem detects filteredness](https://github.com/higher-category-formalization/higher-topos-theory/blob/937790821e8f0b22ef070743f3eaa8abfab7d1d9/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L539-L560). The [HTT Reader prototype](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4104) explores this reading path offline.

The [shared Lean library](https://github.com/higher-category-formalization/lean-formalizations) supplies constructions used across books. Our [mathematical blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/index.md) relates these constructions to their synthetic counterparts.

### Synthetic Higher Category Theory

[Simplicial homotopy type theory](https://github.com/rzk-lang/sHoTT) lets us reason about ∞-categories without first choosing a concrete model. Our [Rzk formalizations](https://github.com/higher-category-formalization/rzk-formalizations) use this approach.

In mRsk, types inhabit a hierarchy of universes. The [compiler](https://github.com/higher-category-formalization/rzk-lean-core) under development translates declarations into explicit derivations in [C1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/directed-type-theory/index.md), a directed type theory designed for independent checking in Lean.

<a id="from-a-proof-in-rzk-to-a-theorem-in-lean"></a>

### Semantics and Proof Transfer

The diagram shows our research goals. To use a synthetic proof in a concrete model, we must justify the rules used in the proof and show that the interpreted statement gives the intended Lean theorem, with the required hypotheses and maps. Both [full soundness](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) and [proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) remain open.

```mermaid
flowchart LR
    A["Higher Topos Theory<br/>Higher Algebra"]

    A --> B["Synthetic Approach<br/>Rzk / sHoTT"]
    A --> C["Analytic Approach<br/>Lean 4 / Mathlib"]

    B --> D["Verified Rzk Compiler"]
    D --> E["Soundness & Semantics"]
    E --> F["Proof Transfer"]
    C --> F

    F --> G["Theorems reusable across<br/>models of ∞-categories"]

    style B fill:#dbeafe,color:#111
    style C fill:#dcfce7,color:#111
    style D fill:#fef3c7,color:#111
    style E fill:#fef3c7,color:#111
    style F fill:#ede9fe,color:#111
    style G fill:#fce7f3,color:#111
```

## Other Projects

| Project | Scope |
| --- | --- |
| [Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | Lean formalization of *Elements of ∞-Category Theory* |
| [Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | Lean formalization of *Higher Categories and Homotopical Algebra* |
| [Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/04-higher-algebra.md) | Lurie’s *Higher Algebra*, including pointed and stable ∞-categories (paused) |
| [Rzk libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | Synthetic formalizations of higher category theory (new proofs and definitions paused) |

<a id="contribute-with-an-ai-agent"></a>

## Contributions

We welcome help checking statements against the original literature, writing Lean proofs and independently reviewing formalizations. For a source correction, follow the issue linked from [Findings](#findings). For a formalization task, start with the [open issues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues) and the [contribution workflow](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/parallel-workflow.md).

[Project Hub](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme) · [AI Agent Instructions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#agent-instructions)

## Co-founders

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
