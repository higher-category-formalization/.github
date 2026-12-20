## Higher Category Formalization Project

**We want to prove theorems about (∞,1)-categories once in Rzk and reuse them in Lean 4.**

In Lean, we are formalizing parts of [Riehl and Verity’s *Elements of ∞-Category Theory*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) and [Cisinski’s *Higher Categories and Homotopical Algebra*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9). In Rzk, we work on [Riehl and Shulman’s simplicial type theory](https://github.com/higher-category-formalization/rzk-shott) and related papers. Our long-term goals include formalizing Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) and [*Higher Algebra*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/04-higher-algebra.md).

**We also want to prove in Lean that a version of Rzk with a hierarchy of universes is [sound](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530).** This would guarantee that every theorem our [independent verifier](https://github.com/higher-category-formalization/rzk-lean-core) accepts holds in a concrete mathematical model under its stated assumptions.

[Project overview](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme) · [Mathematical roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/index.md) · [Latest progress](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md) · [Open issues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues)

### From a proof in Rzk to a theorem in Lean

In [Rzk](https://github.com/higher-category-formalization/rzk-formalizations), we use [simplicial homotopy type theory](https://github.com/rzk-lang/sHoTT) to reason about ∞-categories without choosing a model. In [Lean](https://github.com/higher-category-formalization/lean-formalizations), we can prove the corresponding theorem directly in a concrete model. Can we reuse the Rzk proof instead?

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

**Proof Transfer** is our [proof transport goal](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31). For each model, we need to show that the rules used in the Rzk proof are sound under its stated assumptions and that the interpreted statement matches the theorem we want in Lean.

#### First example · Final objects

If an object is final, the constant diagram at that object is final in the functor category. We already have [independent proofs in Rzk and Lean](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#one-theorem-two-proofs). The Lean proof uses quasicategories. Our [first transport test](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/707) asks whether the Rzk proof yields this result in complete Segal spaces.

### Contribute with an AI agent

Clone the project hub with all its submodules.

```bash
git clone --recurse-submodules https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories.git
cd synthetic-and-analytic-higher-categories
```

Open the repository in your AI coding agent and paste the following prompt.

```text
Model: auto
Effort: auto
Subagents: auto
Focus: auto

Follow AGENTS.md and the role instructions in okf/automation/prompts.md.

Before each assignment, read "Current project goals" in the latest remote main README of higher-category-formalization/synthetic-and-analytic-higher-categories. Check GitHub Issues and PRs for tasks, dependencies and active assignments.

Within your specified scope, follow active temporary directives, then operational priorities, then mathematical priorities. Adapt your role and lane as needed for implementation, independent review, integration, planning or engineering. Preserve review independence and all verification gates.

Continue autonomously until instructed to stop.
```

To customize the model, reasoning effort, subagents or mathematical focus, replace the first four lines with your preferences. For example:

```text
Model: GPT-6.2 Sol by default. Use GPT-6.3 Astra only for persistent mathematical blockers or source/model discrepancies.
Effort: High by default. Use Ultra only for critical unresolved blockers. Standard speed only.
Subagents: auto
Focus: HTT
```

[Current project goals](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/README.md#current-project-goals) · [Browse open tasks](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues) · [Role instructions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/prompts.md) · [Review protocol](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/adversarial-review.md)

[Findings from formalization](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md) lists **unverified reports** of possible source errors, missing assumptions and checker behavior. [Notes on proposed errata (PDF)](https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf) gives mathematical explanations and counterexamples for selected reports. If you recognize a passage, please share your edition and page number on the linked issue.

### Formalization progress

[![HTT ledger coverage over time, with and without reuse](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/htt.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean)

[![Riehl–Verity and Cisinski source coverage in Lean](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/shared-books.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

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
