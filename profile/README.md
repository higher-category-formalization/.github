# Higher Category Formalization Project

The Higher Category Formalization Project (HCF) has two research objectives.

- **Book formalization in Lean.** We are formalizing Jacob Lurie’s [*Higher Algebra*](https://github.com/higher-category-formalization/higher-algebra) and [*Higher Topos Theory*](https://github.com/higher-category-formalization/higher-topos-theory), including the mathematical prerequisites used in their proofs.
- **Synthetic proof transfer.** We study which rules and assumptions let us prove results about ∞-categories synthetically and interpret those proofs in concrete models in Lean.

[HA Progress](#higher-algebra-in-lean) · [HTT Progress](#higher-topos-theory-in-lean) · [Findings](#findings) · [Research Overview](#research-overview) · [Contributions](#contributions) · [Project Hub](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme)

<a id="formalization-progress"></a>

## Main Formalization Progress

### Higher Algebra in Lean

Each numbered catalog item counts once. Reviewed statements include those with a linked or verified proof. Only verified proofs count toward Lean proof coverage. [Review criteria](https://github.com/higher-category-formalization/higher-algebra/blob/main/docs/reviews.md) · [Active Lean track](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/29#issuecomment-8136716961)

[![Higher Algebra statement reviews and verified Lean proofs over time](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/ha.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-algebra-in-lean)

[HA by chapter](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#ha-by-chapter) · [Catalog counts and exact revision](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-algebra-in-lean) · [Available Lean work](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Atrack%3A04-ha+label%3Alane%3Alean+label%3Akind%3Awork-unit+label%3Astatus%3Aready) · [Lean code](https://github.com/higher-category-formalization/higher-algebra)

### Higher Topos Theory in Lean

Each numbered entry counts once. Ledger resolution counts proofs, reuse, refutations and entries whose remaining work is out of scope. Lean proof coverage counts proofs and reuse. A separate audit checks whether the Lean statements match the book. [Statement audit](https://github.com/higher-category-formalization/.github/blob/main/profile/audit/README.md)

[![HTT progress over time at the Hub's selected ledger revisions](https://raw.githubusercontent.com/higher-category-formalization/synthetic-and-analytic-higher-categories/main/okf/generated/htt.svg)](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean)
> **[Explore HTT progress](https://higher-category-formalization.github.io/.github/)** by chapter, reference or Lean declaration. [Download the reader (ZIP)](https://github.com/higher-category-formalization/.github/raw/refs/heads/main/docs/HTT-Progress.zip) · [How it updates](https://github.com/higher-category-formalization/.github/blob/main/docs/README.md)

[Chapter counts and exact ledger revision](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean) · [Live Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv) · [Lean code](https://github.com/higher-category-formalization/higher-topos-theory) · [Reliability pilot · 24 Dec 2026](https://github.com/higher-category-formalization/.github/blob/main/profile/reliability/README.md)

## Findings

[**Findings from Formalization**](https://github.com/higher-category-formalization/.github/blob/main/profile/FINDINGS.md)

Browse preliminary reports by book, paper or implementation. Each report links to the discussion and any recorded checks.

[Check an HA passage](https://github.com/higher-category-formalization/.github/blob/main/profile/REVIEW-HA.md) · [Check an HTT passage](https://github.com/higher-category-formalization/.github/blob/main/profile/REVIEW.md) · [HTT audit dashboard](https://github.com/higher-category-formalization/.github/blob/main/profile/audit/README.md) · [Notes on proposed errata (PDF)](https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf)

## Research Overview

[**Relations with Other Projects**](https://github.com/higher-category-formalization/.github/blob/main/profile/RELATIONS.md) compares our work with other Lean and Rzk libraries, including two formalizations of the same cofinality criterion.

### Higher Algebra

We formalize stable ∞-categories, spectra and ∞-operads in Lean. The [catalog](https://github.com/higher-category-formalization/higher-algebra/blob/main/catalog/items.csv) gives each numbered passage matching paths for its statement and proof. For example, [HA 1.1.1.1](https://github.com/higher-category-formalization/.github/blob/main/profile/RELATIONS.md#how-higher-algebra-uses-higher-topos-theory) uses an HTT result to characterize zero objects.

The [Track 04 blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/04-higher-algebra.md) describes the mathematical dependencies. [Source reports](https://github.com/higher-category-formalization/.github/blob/main/profile/finding/ha.md) document possible corrections to the printed text.

### Higher Topos Theory

We work with concrete models of ∞-categories, primarily quasicategories. The [source ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv) connects numbered statements to Lean declarations. Its notes explain which hypotheses a proof uses and which parts of a statement remain open.

The [shared Lean library](https://github.com/higher-category-formalization/lean-formalizations) supplies constructions used across books. Our [mathematical blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/index.md) relates these constructions to their synthetic counterparts.

### Synthetic Higher Category Theory

[Simplicial homotopy type theory](https://github.com/rzk-lang/sHoTT) lets us reason about ∞-categories without first choosing a concrete model. Our [Rzk formalizations](https://github.com/higher-category-formalization/rzk-formalizations) use this approach.

Our [synthetic mathematics blueprint](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/synthetic-proof-transfer.md) starts from mathematical questions and asks which rules, universe bounds and assumptions each proof needs. The [earlier C1 work](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/blueprint/05-rzk-core-and-cctt-semantics.md) records checked examples and the implementation history.

<a id="from-a-proof-in-rzk-to-a-theorem-in-lean"></a>

### Semantics and Proof Transfer

For a given proof, we must justify the rules it uses in a concrete model and show that its interpretation gives the intended Lean statement, including the hypotheses and specified maps.

```mermaid
flowchart LR
    A["A theorem about<br/>∞-categories"]

    A --> B["Synthetic proof<br/>sHoTT / directed type theory"]
    A --> C["Target theorem<br/>Lean 4 / Mathlib"]

    B --> D["Identify rules<br/>and assumptions"]
    D --> E["Interpret in a<br/>concrete model"]
    E --> F["Compare statements<br/>and specified maps"]
    C --> F

    F --> G["Goal<br/>Transferred theorem in Lean"]

    style B fill:#dbeafe,color:#111
    style C fill:#dcfce7,color:#111
    style D fill:#fef3c7,color:#111
    style E fill:#fef3c7,color:#111
    style F fill:#ede9fe,color:#111
    style G fill:#fce7f3,color:#111
```

**Example.** The [verification record for `S-is-rezk-II`](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/de47bc6c01c0f0eca9736d0808015cdb0adc0423/okf/generated/progress.md#rzk-verification-evidence) documents a successful Rzk typecheck. Lean replay, the model assumptions and the full transfer are still marked unknown at that revision. [See the current evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#rzk-verification-evidence).

## Other Projects

[**Rzk and proof transfer**](https://github.com/higher-category-formalization/.github/blob/hcf-live-synthetic/README.md) · Typechecking at the Hub revisions, changes in the Lean core and bridge, and evidence for proof replay.

[**Riehl–Verity and Cisinski progress**](https://github.com/higher-category-formalization/.github/blob/hcf-live-books/README.md) · Chapter coverage, changes since the previous Hub update and reports awaiting a human reading.

| Project | Scope |
| --- | --- |
| [Riehl–Verity](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | Lean formalization of *Elements of ∞-Category Theory* |
| [Cisinski](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | Lean formalization of *Higher Categories and Homotopical Algebra* |
| [Rzk libraries](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/30) | Synthetic formalizations of higher category theory (new proofs and definitions paused) |

<a id="contribute-with-an-ai-agent"></a>

## Contributions

[**Contributor acknowledgements**](https://github.com/higher-category-formalization/.github/blob/main/profile/CONTRIBUTORS.md) · Recognizing mathematical, technical, review, and community contributions across HCF.

[Work queues by lane](https://github.com/higher-category-formalization/.github/blob/hcf-live-queues/README.md) · [Last refresh](https://github.com/higher-category-formalization/.github/actions/workflows/lane-queues.yml) · Check current assignments and pauses before picking up work.

[**Help verify Higher Algebra**](https://github.com/higher-category-formalization/.github/blob/main/profile/REVIEW-HA.md) · Check a passage against the September 2017 edition. For Lean work, choose a [ready Track 04 issue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue+is%3Aopen+label%3Atrack%3A04-ha+label%3Alane%3Alean+label%3Akind%3Awork-unit+label%3Astatus%3Aready) and follow the [HA contributor guide](https://github.com/higher-category-formalization/higher-algebra/blob/main/AGENTS.md).

[**Help verify Higher Topos Theory**](https://github.com/higher-category-formalization/.github/blob/main/profile/REVIEW.md) · Pick one passage by topic, check it against the source and share your reasoning. No Lean experience is required for a source check.

We welcome help checking statements against the original literature, writing Lean proofs and independently reviewing formalizations. For a source correction, follow the issue linked from [Findings](#findings). For a formalization task, start with the [open issues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues) and the [contribution workflow](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/workflows/parallel-workflow.md).

[Project Hub](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#readme) · [AI Agent Instructions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#agent-instructions)

When citing a formalization, include the source reference, declaration name and exact repository revision. See [citation and licensing](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories#citation--licensing).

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
  - Contact: `hirayama.ryoji.k8@s.mail.nagoya-u.ac.jp`
