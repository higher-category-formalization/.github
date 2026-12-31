---
id: htt-A.3.2.26
work: htt
refs: ["A.3.2.26"]
section: "A.3"
kind: Lemma
title: "Fixed-object-function mapping corners need not be fibrant or fibrations"
edition: "2017-04-09"
printed_pages: "865–866"
pdf_pages: "883–884"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=883"
hub_issue: 2949
category: ["false-claim", "proof-gap", "missing-hypothesis"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Lemma A.3.2.26.** Let $\mathbf{S}$ be an excellent model category. Fix a diagram of $\mathbf{S}$-enriched categories
> $$\begin{array}{ccc} \mathcal{C} & \xrightarrow{\ u\ } & \mathcal{C}' \\ F \downarrow & & \downarrow F' \\ \mathcal{D} & \xrightarrow{\ u'\ } & \mathcal{D}'. \end{array}$$
> *Assume that*
>
> *(a)* *For every pair of objects $X, Y \in \mathcal{C}$, the diagram*
> $$\begin{array}{ccc} \operatorname{Map}_{\mathcal{C}}(X, Y) & \longrightarrow & \operatorname{Map}_{\mathcal{D}}(FX, FY) \\ \downarrow & & \downarrow \\ \operatorname{Map}_{\mathcal{C}'}(uX, uY) & \longrightarrow & \operatorname{Map}_{\mathcal{D}'}(u'FX, u'FY) \end{array}$$
> *is a homotopy pullback square involving fibrant objects of $\mathbf{S}$ and the vertical arrows are fibrations.*
>
> *Let $G : \mathcal{A} \to \mathcal{B}$ be a functor between $\mathbf{S}$-enriched categories which is a transfinite composition of pushouts of generating cofibrations of the form $[1]_S \to [1]_{S'}$, where $S \to S'$ is a cofibration in $\mathbf{S}$ and let $\phi$ be a function from the set of objects of $\mathcal{B}$ (which is isomorphic to the set of objects of $\mathcal{A}$) to $\mathcal{C}$. Then the diagram*
> $$\begin{array}{ccc} \operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{B}, \mathcal{C}) & \longrightarrow & \operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{F\phi}(\mathcal{B}, \mathcal{D}) \times_{\operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{F\phi}(\mathcal{A}, \mathcal{D})} \operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{A}, \mathcal{C}) \\ \downarrow & & \downarrow \\ \operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{u\phi}(\mathcal{B}, \mathcal{C}') & \longrightarrow & \operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{u'F\phi}(\mathcal{B}, \mathcal{D}') \times_{\operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{u'F\phi}(\mathcal{A}, \mathcal{D}')} \operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{u\phi}(\mathcal{A}, \mathcal{C}') \end{array}$$
> *is a homotopy pullback square between fibrant objects of $\mathbf{S}$, and the vertical arrows are fibrations.*

## Background

Immediately above Lemma A.3.2.26 (p. 865), for $\mathbf{S}$-enriched categories $\mathcal{C}, \mathcal{D}$ and a function $\phi : \operatorname{Ob}(\mathcal{C}) \to \operatorname{Ob}(\mathcal{D})$, the object $\operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{C}, \mathcal{D}) \in \mathbf{S}$ is defined by the universal property
$$\operatorname{Hom}_{\mathbf{S}}(K, \operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{C}, \mathcal{D})) \simeq \operatorname{Hom}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{C}, \mathcal{D}^K)$$
for all $K \in \mathbf{S}$, where $\operatorname{Hom}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}$ denotes $\mathbf{S}$-enriched functors equal to $\phi$ on objects.

Lemma A.3.2.26 is used in the proof of Theorem A.3.2.24 (p. 865), which characterizes fibrant objects and fibrations in $\mathcal{C}\mathrm{at}_{\mathbf{S}}$ for an excellent model category $\mathbf{S}$. Its proof claims that the class of morphisms $G : \mathcal{A} \to \mathcal{B}$ satisfying the conclusion is weakly saturated, reducing to the generating case $G : [1]_S \to [1]_{S'}$.

## Issue

The unrestricted statement of Lemma A.3.2.26 is **false**: as documented by the Lean-checked counterexample in [Hub #2944 comment](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869), the fixed-object-function mapping-space corners need **not** be fibrant in $\mathbf{S}$, and the indicated vertical arrows need **not** be fibrations! (A subtle issue arises already for the empty/initial map and non-cofibrant/unconstrained $\mathcal{A}$, since the class of morphisms satisfying the conclusion of the lemma involves mapping spaces out of $\mathcal{A}$ itself — and $\operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{A}, \mathcal{C})$ is not assumed fibrant when $\mathcal{A}$ is arbitrary, nor is the right-hand pullback automatically formed from fibrant objects and fibrations.)

**Wrong arrows in the fibration conditions.** Hypothesis *(a)* and the conclusion both ask that the *vertical* arrows be fibrations. In the displayed squares these are the maps induced by $u$ and $u'$. The proof of Theorem A.3.2.24 uses the *horizontal* arrows, induced by $F$ and $F'$: there $F$ is a local fibration, $F'$ is a fibration and $u$ is only assumed to be a weak equivalence, and p. 868 cites the lemma for a square "in which the horizontal arrows are fibrations". Both occurrences of "vertical" should read "horizontal".

This change does not repair the fibrancy claim. If $G$ is an identity, the horizontal arrows of the conclusion are isomorphisms, but the corner $\operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{A}, \mathcal{C})$ still need not be fibrant.

Importantly, this counterexample to Lemma A.3.2.26 as printed does **not** refute Theorem A.3.2.24 (p. 865), which is [proved in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/172a554246dd070391bc174e362a0cbb718f63b1/HigherToposTheory/Chapter3/EnrichedModel/EnrichedFibrations.lean#L610-L612) without the lemma.

## Proposed Correction

Replace "vertical arrows" by "horizontal arrows" in *(a)* and in the conclusion. In addition, supply explicit cofibrancy/relative-cell-complex hypotheses on the domain $\mathcal{A}$ and the morphism $G : \mathcal{A} \to \mathcal{B}$ (or work directly with the fixed-label ordinary diagonal for batched relative cell complexes and retracts under those assumptions), ensuring that the mapping objects $\operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{\phi}(\mathcal{A}, \mathcal{C})$ and $\operatorname{Map}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}^{F\phi}(\mathcal{A}, \mathcal{D})$ are fibrant and that the relevant restriction maps are fibrations.

## Notes

- Related Hub issue: [#2949](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2949).
- Lean-checked counterexample: [Hub #2944 comment](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869).
- Partial positive formalizations noted on Hub [#2949](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2949): [Shared PR #857](https://github.com/higher-category-formalization/lean-formalizations/pull/857) (fixed-label ordinary diagonal for supplied batched relative cell complexes) and [Shared PR #859](https://github.com/higher-category-formalization/lean-formalizations/pull/859) (fixed-label retracts under its supplied assumptions). These do not establish the unrestricted lemma.
- Human review status: `pending`.
