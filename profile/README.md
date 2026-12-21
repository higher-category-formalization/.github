## Higher Category Formalization Project

**Can a proof about ∞-categories written in Rzk give us a theorem in Lean?** We have proved the same theorem about final objects independently in both systems. We are working to show that the synthetic proof carries over to a concrete model.

We also formalize Jacob Lurie’s [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory) directly in Lean. This gives us a way to compare the statements, hypotheses and proofs in the two approaches.

[Formalization progress](#formalization-progress) · [Other Projects](#other-projects) · [Project hub](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme) · [Mathematical roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/index.md) · [Findings](#findings) · [AI contributor guide](#contribute-with-an-ai-agent)

### Formalization progress

[![HTT ledger coverage over time, with and without reuse](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/htt.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean)

[Book counts at Hub revision `c0d4299f`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/c0d4299ffcb5a310a5e302c57f9edca18f9299a1/okf/generated/progress.md#higher-topos-theory-in-lean) · [Latest chapter breakdown](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean)

| Higher Topos Theory | Proved in Lean | Reused | Covered | Coverage |
| --- | ---: | ---: | ---: | ---: |
| Chapters 1–7 and Appendix A | 686 | 60 | 746 / 1,730 | 43.1% |

### Other Projects

The two Lean book counts use the same [snapshot](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/c0d4299ffcb5a310a5e302c57f9edca18f9299a1/okf/generated/progress.md#riehlverity-and-cisinski-in-lean) as the HTT table.

| Project | Status | What you can read or check |
| --- | --- | --- |
| [Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | Partial Lean coverage | [*Elements of ∞-Category Theory*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#riehlverity-and-cisinski-in-lean) covers 125 of 1,097 entries, including 53 reused results. |
| [Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | Partial Lean coverage | [*Higher Categories and Homotopical Algebra*](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#riehlverity-and-cisinski-in-lean) covers 51 of 848 entries, including 45 reused results. |
| [Rzk libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | New proofs and definitions paused | [Existing proofs](https://github.com/higher-category-formalization/rzk-formalizations) include the final-object example. [Verification records](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#rzk-verification-evidence) track the checks. |
| [Directed type theory (DTT)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/directed-type-theory/index.md) | Active | The [C1 implementation roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/directed-type-theory/implementation-roadmap.md) connects the rules of the theory to an independent verifier in Lean. |
| [mRsk](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1982) | Active | The [compiler](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1090) targets C1. [Soundness](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530) and [proof transfer](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/31) remain open. |
| [Higher Algebra](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/04-higher-algebra.md) | Paused | The [book roadmap](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#lurie--higher-algebra) records partial work on pointed and stable ∞-categories. |

[![Riehl–Verity source coverage in Lean](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/rv.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

[![Cisinski source coverage in Lean](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/cisinski.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#riehlverity-and-cisinski-in-lean)

### Findings

[Findings from formalization](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md) lists **unverified reports** of possible source errors, missing assumptions and checker behavior. [Notes on proposed errata (PDF)](https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf) gives mathematical explanations and counterexamples for selected reports. If you recognize a passage, please share your edition and page number on the linked issue.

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

### Contribute with an AI agent

Use the following steps to give your AI coding agent a task and prepare its work for review.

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
