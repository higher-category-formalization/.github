---
id: htt-A.3.4.15
work: htt
refs: ["A.3.4.15"]
section: "A.3"
kind: Lemma
title: "Factorization class of v'' in the proof of chunk existence"
edition: "2017-04-09"
printed_pages: "890–891"
pdf_pages: "908–909"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=909"
hub_issue: 3278
category: ["wrong-class", "typo"]
severity: proof
status: open
human_review: pending
reviewers: []
---

## Statement

From the proof of **Lemma A.3.4.15** (p. 891):

> For each $\alpha \in A$, we can choose $\mathbf{S}$-enriched functors
> $$F_\alpha : \mathbf{A}^{\mathcal{C}_\alpha \otimes [1]_{\mathbf{S}}} \to \mathbf{A}^{\mathcal{C}_\alpha \otimes [2]_{\mathbf{S}}} \qquad G_\alpha : \mathbf{A}^{\mathcal{C}_\alpha \otimes [1]_{\mathbf{S}}} \to \mathbf{A}^{\mathcal{C}_\alpha \otimes [2]_{\mathbf{S}}},$$
> such that $F$ carries each morphism $u : f \to g$ in $\mathbf{A}^{\mathcal{C}}$ to a factorization
> $$f \xrightarrow{u'} f' \xrightarrow{u''} g,$$
> where $u'$ is a projective trivial cofibration and $u''$ is a projective fibration, and $G$ carries $u$ to a factorization
> $$f \xrightarrow{v'} g' \xrightarrow{v''} g,$$
> where $v'$ is a projective cofibration and $v''$ is an injective trivial cofibration.

## Background

In the **projective** model structure on the enriched functor category $\mathbf{A}^{\mathcal{C}_\alpha}$ (where $\mathbf{A}$ is a combinatorial $\mathbf{S}$-enriched model category), the two weak factorization systems are:

1. **(projective trivial cofibration, projective fibration)**, and
2. **(projective cofibration, projective trivial fibration)**.

Here projective fibrations and projective trivial fibrations are defined objectwise (they are the same as objectwise fibrations and objectwise trivial fibrations). By the small object argument, both factorizations can be chosen functorially as $\mathbf{S}$-enriched functors $\mathbf{A}^{\mathcal{C}_\alpha \otimes [1]_{\mathbf{S}}} \to \mathbf{A}^{\mathcal{C}_\alpha \otimes [2]_{\mathbf{S}}}$.

## Issue

The proof describes the second factor $v''$ of $G_\alpha(u)$ as an **injective trivial cofibration**, which is the wrong class entirely: it belongs to the left class of a factorization system rather than the right class, so $G_\alpha$ would not supply a (cofibration, trivial fibration) factorization in the projective model structure.

(Minor subscript typos also occur in the same sentence: $F$, $G$, and $\mathbf{A}^{\mathcal{C}}$ stand for $F_\alpha$, $G_\alpha$, and $\mathbf{A}^{\mathcal{C}_\alpha}$.)

## Proposed Correction

Replace "an injective trivial cofibration" with **"a projective trivial fibration"** (so that $G_\alpha$ supplies functorial factorization into a projective cofibration followed by a projective trivial fibration), and restore the subscript $\alpha$ in $F_\alpha$, $G_\alpha$, and $\mathbf{A}^{\mathcal{C}_\alpha}$.

## Notes

- Related Hub issue: [#3278](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3278).
- The statement of Lemma A.3.4.15 is unaffected.
