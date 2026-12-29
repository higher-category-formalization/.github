---
id: htt-A.3.2-before-1
work: htt
refs: ["A.3.2"]
section: "A.3"
kind: Prose
title: "Underived localization need not be strong monoidal without cofibrancy"
edition: "2017-04-09"
printed_pages: "857"
pdf_pages: "875"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=875"
hub_issue: 3356
category: ["missing-hypothesis", "false-claim", "imprecise"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

From the prose immediately preceding Definition A.3.2.1 (p. 857):

> Let $\mathbf{S}$ be an monoidal model category and let $\mathcal{C}\mathrm{at}_{\mathbf{S}}$ denote the category of (small) $\mathbf{S}$-enriched categories in which morphisms are given by $\mathbf{S}$-enriched functors. The goal of this section is to describe a model structure on $\mathcal{C}\mathrm{at}_{\mathbf{S}}$. We first note that the monoidal structure on $\mathbf{S}$ induces a monoidal structure on its homotopy category $\mathrm{h}\mathbf{S}$, which is determined up to (unique) isomorphism by the requirement that there exist a monoidal structure on the functor
> $$\mathbf{S} \to \mathrm{h}\mathbf{S}$$
> given by inverting all weak equivalences. Consequently, we note that any $\mathbf{S}$-enriched category $\mathcal{C}$ gives rise to an $\mathrm{h}\mathbf{S}$-enriched category $\mathrm{h}\mathcal{C}$ having the same objects as $\mathcal{C}$ and where mapping spaces are given by
> $$\operatorname{Map}_{\mathrm{h}\mathcal{C}}(X, Y) = [\operatorname{Map}_{\mathcal{C}}(X, Y)].$$

## Background

In a monoidal model category $\mathbf{S}$, the pushout-product axiom guarantees that the tensor product $\otimes : \mathbf{S} \times \mathbf{S} \to \mathbf{S}$ preserves weak equivalences between **cofibrant** objects (by Ken Brown's lemma). Accordingly, the homotopy category $\mathrm{h}\mathbf{S}$ carries a **derived** monoidal structure $\otimes^{\mathbf{L}}$ computed by
$$[X] \otimes^{\mathbf{L}} [Y] = [QX \otimes QY],$$
where $QX \to X$ and $QY \to Y$ are cofibrant replacements.

## Issue

For a general monoidal model category $\mathbf{S}$, the *underived* tensor product $\otimes$ need **not** preserve weak equivalences between arbitrary (non-cofibrant) objects. Therefore, the localization functor $\mathbf{S} \to \mathrm{h}\mathbf{S}$ is in general **not** strong monoidal: even if the monoidal unit $\mathbf{1}$ is cofibrant, one does not necessarily have $[X] \otimes^{\mathbf{L}} [Y] \simeq [X \otimes Y]$ when $X$ and $Y$ are not cofibrant.

In particular, the underived formula $\operatorname{Map}_{\mathrm{h}\mathcal{C}}(X, Y) = [\operatorname{Map}_{\mathcal{C}}(X, Y)]$ only yields an $\mathrm{h}\mathbf{S}$-enriched category via a **right-lax** monoidal structure on the localization functor $\mathbf{S} \to \mathrm{h}\mathbf{S}$: the composition maps in $\mathrm{h}\mathcal{C}$ are formed via the canonical comparison
$$[QX \otimes QY] \longrightarrow [X \otimes Y]$$
(using the derived tensor product in $\mathrm{h}\mathbf{S}$), which is an isomorphism when all objects of $\mathbf{S}$ are cofibrant (or when the mapping objects are cofibrant), rather than a strong monoidal structure on the arbitrary underived localization.

## Proposed Correction

Replace the claim that the localization functor $\mathbf{S} \to \mathrm{h}\mathbf{S}$ carries a (strong) monoidal structure with the statement that $\mathrm{h}\mathbf{S}$ carries the **derived** monoidal structure $\otimes^{\mathbf{L}}$, for which the localization functor $\mathbf{S} \to \mathrm{h}\mathbf{S}$ is lax monoidal (via $[QX \otimes^{\phantom{L}} QY] \to [X \otimes Y]$), and is strong monoidal on the full subcategory of cofibrant objects (hence on all of $\mathbf{S}$ when every object of $\mathbf{S}$ is cofibrant, as under Axiom (A2) of Definition A.3.2.16). This lax structure already suffices to form the $\mathrm{h}\mathbf{S}$-enriched homotopy category $\mathrm{h}\mathcal{C}$ with $\operatorname{Map}_{\mathrm{h}\mathcal{C}}(X, Y) = [\operatorname{Map}_{\mathcal{C}}(X, Y)]$.

## Notes

- Related Hub issue: [#3356](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3356).
- Formalization: [Book #1641](https://github.com/higher-category-formalization/higher-topos-theory/pull/1641) (merged and mounted) constructs the derived right-lax localization, together with the comparison to the strong monoidal localization when all objects are cofibrant.
- Note on the source text: p. 857 also contains the minor typo "an monoidal model category" (twice).
- Human review status: `pending`.
