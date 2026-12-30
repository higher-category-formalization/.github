---
id: htt-A.3.5.10
work: htt
refs: ["A.3.5.10"]
section: "A.3"
kind: Proposition
title: "Homotopy colimit target C[W⁻¹] and inherited cross-rank failure"
edition: "2017-04-09"
printed_pages: "895"
pdf_pages: "913"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=913"
hub_issue: 3176
category: ["typo", "false-claim", "missing-hypothesis"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Proposition A.3.5.10.** Let $A$ be a partially ordered set, let $\mathcal{C}$ be an $A$-filtered $\mathbf{S}$-enriched category, and let $\psi : W \to \operatorname{Hom}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}([1]_{\mathbf{S}}, \mathcal{C})$ be a map of sets. Let $\chi : A \to \mathcal{C}\mathrm{at}_{\mathbf{S}}$ be defined as in Remark A.3.5.8. Then the isomorphism $\varinjlim \chi \simeq \mathcal{C}[W^{-1}]$ exhibits $\mathcal{C}$ as the homotopy colimit of the diagram $\chi$.

## Background

In the proof immediately following Proposition A.3.5.10, a cofibrant replacement $\chi' \to \chi$ in $\operatorname{Fun}(A, \mathcal{C}\mathrm{at}_{\mathbf{S}})$ is constructed via Lemma A.3.5.9, and the proof concludes by showing that the induced map
$$\mathcal{C}'[W^{-1}] \simeq \varinjlim \chi' \to \varinjlim \chi \simeq \mathcal{C}[W^{-1}]$$
is a weak equivalence of $\mathbf{S}$-enriched categories. Thus the intended target of the homotopy colimit is the localization $\mathcal{C}[W^{-1}]$, not $\mathcal{C}$.

## Issue

There are two distinct issues:

1. **Missing localization in the conclusion.** The final sentence states that the isomorphism "exhibits $\mathcal{C}$ as the homotopy colimit of the diagram $\chi$," omitting $[W^{-1}]$. Both the displayed isomorphism $\varinjlim \chi \simeq \mathcal{C}[W^{-1}]$ and the proof refer to $\mathcal{C}[W^{-1}]$. For a single-rank poset $A = \{0\}$ and $\mathcal{C} = [1]_{\mathbf{S}}$ with $W$ consisting of the unique nonidentity morphism, the diagram $\chi$ evaluates to $\mathcal{C}[W^{-1}]$, which is not weakly equivalent to $\mathcal{C}$.
2. **Inherited cross-rank failure from Remark A.3.5.8.** The isomorphism $\varinjlim \chi \simeq \mathcal{C}[W^{-1}]$ used in both the statement and proof fails when marked morphisms cross incomparable ranks (see [#3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109)). With two incomparable ranks and a marked zero morphism belonging to no stage $\mathcal{C}_{\le a}$, even the localized category $\mathcal{C}[W^{-1}]$ fails to be the homotopy colimit of $\chi$ (see the formal cross-rank analysis in [FilteredHomotopyColimitCrossRank.lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/6a9de5772cae0e0707afff758f9b370d7a184f06/HigherToposTheory/Chapter3/EnrichedModel/FilteredHomotopyColimitCrossRank.lean#L1185-L1229)).

## Proposed Correction

Replace "exhibits $\mathcal{C}$ as the homotopy colimit" by "exhibits $\mathcal{C}[W^{-1}]$ as the homotopy colimit," **and** add the hypothesis required to validate Remark A.3.5.8 (e.g., that each marked morphism in $W$ has nonempty connected stage support in $A$, and that $\mathcal{C} \cong \varinjlim_a \mathcal{C}_{\le a}$).

## Notes

- Related Hub issue: [#3176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3176).
- Directly dependent on Remark A.3.5.8 ([#3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109)).
