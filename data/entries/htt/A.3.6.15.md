---
id: htt-A.3.6.15
work: htt
refs: ["A.3.6.15"]
section: "A.3"
kind: Proposition
title: "Missing off-diagonal map W(a) → Y(b) and derived multiplication transport in the proof"
edition: "2017-04-09"
printed_pages: "902–903"
pdf_pages: "920–921"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=921"
hub_issue: 3407
category: ["proof-gap", "wrong-variance", "missing-hypothesis"]
severity: proof
status: open
human_review: pending
reviewers: []
---

## Statement

From the proof of **Proposition A.3.6.15** (p. 903), where $A = A_0 \cup \{\infty\}$, $B = \{(a, b) \in A^{\mathrm{op}} \times A : a \ge b\}$, $Y : A \to \mathbf{A}$, $Z : A^{\mathrm{op}} \to \mathbf{A}$, and $P : B \to \mathbf{A}$ with functorial standard diagrams $Z(a) \times Y(b) \leftarrow P(a, b) \to X$:

> Making fibrant replacements if necessary, we may assume that each diagram $\sigma_{a,b}$ is standard. According to the main result of [19], there exists a Quillen equivalence $\mathbf{A}' \underset{G}{\overset{F}{\rightleftarrows}} \mathbf{A}$, where $\mathbf{A}'$ is a combinatorial *simplicial* model category. In view of Remark A.3.6.4, we may replace $\mathbf{A}$ by $\mathbf{A}'$ and thereby reduce to the case where $\mathbf{A}$ is a simplicial model category.
>
> ...
>
> Let $W : A \to \mathbf{A}$ be a cofibrant replacement for the functor $a \mapsto C \times Y(a)$.
> Let $G' : A^{\mathrm{op}} \to \mathcal{S}\mathrm{et}_\Delta$ be defined by the formula $G'(a) = \operatorname{Map}_{\mathbf{A}}(W(a), X)$.
> Define $G'' : B \to \mathcal{S}\mathrm{et}_\Delta$ by the formula
> $$G''(a, b) = \operatorname{Map}_{\mathbf{A}}(C, Z(a)) \times_{\operatorname{Map}_{\mathbf{A}}(W(a), Z(a) \times Y(b))} \operatorname{Map}_{\mathbf{A}}(W(a), P(a, b)).$$
> Let $\pi : B \to A^{\mathrm{op}}$ denote projection onto the first factor, so that we have natural transformations of diagrams
> $$\pi^* G \xleftarrow{\alpha} G'' \xrightarrow{\beta} \pi^* G'.$$
>
> We observe that $\beta$ induces a trivial Kan fibration $G''(a, b) \to G'(a)$ for all $(a, b) \in B$. In particular, for $a \le b$ the induced map $G''(a, a) \to G''(a, b)$ is a homotopy equivalence. Condition $(ii)$ guarantees that $\alpha$ induces a homotopy equivalence $G''(a, b) \to G(a)$ if $a = b$ and therefore for all $(a, b) \in B$.
>
> Using Lemma A.3.6.14, we conclude that $\alpha$ and $\beta$ exhibit $G$ and $G'$ as homotopy right Kan extensions of $G''$ along $\pi$. In particular, $G$ and $G'$ are equivalent in the homotopy category $\mathrm{h}\operatorname{Fun}(A^{\mathrm{op}}, \mathbf{A})$.

## Background

In the poset $B = \{(a, b) \in A^{\mathrm{op}} \times A : a \ge b\}$, an inequality $(a, b) \le (a', b')$ means $a \ge a'$ and $b \le b'$. Since $Y : A \to \mathbf{A}$ is covariant, for $(a, b) \in B$ (so $b \le a$) the functor $Y$ supplies a transition morphism
$$Y(b) \longrightarrow Y(a),$$
**not** a morphism $Y(a) \to Y(b)$.

Meanwhile, the fiber product defining $G''(a, b)$ relies on a map
$$\operatorname{Map}_{\mathbf{A}}(C, Z(a)) \longrightarrow \operatorname{Map}_{\mathbf{A}}(W(a), Z(a) \times Y(b)),$$
which takes a morphism $f : C \to Z(a)$ and pairs it with $W(a) \to C \xrightarrow{f} Z(a)$ on the first factor and a morphism $W(a) \to Y(b)$ on the second factor.

## Issue

There are two substantive gaps in the proof (as well as minor secondary slips):

1. **Missing off-diagonal map $W(a) \to Y(b)$.** Because $W(a) \to C \times Y(a)$ only provides a map $W(a) \to Y(a)$, and $a \ge b$ gives a morphism $Y(b) \to Y(a)$ in the opposite direction, there is no canonical map $W(a) \to Y(b)$ for off-diagonal pairs $a > b$. Thus the displayed fiber product $G''(a, b)$ is ill-typed as written.
2. **Reduction to a simplicial model category.** Hypothesis $(iii)$ invokes Definition A.3.6.5 ("multiplication in $\mathbf{A}$ preserves homotopy colimits"). As documented in Remark A.3.6.7 ([#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974)), the literal **strict-product** version of Definition A.3.6.5 is **not** invariant under Quillen equivalences. Therefore, replacing $\mathbf{A}$ by a Quillen-equivalent combinatorial simplicial model category $\mathbf{A}'$ must transport the **derived** (pointwise homotopy-product) multiplication condition, not the printed strict-product condition.

(Minor secondary slips on p. 903:
- Since $(a, b) \in B$ satisfies $a \ge b$, the order comparison in the paragraph after the display is $b \le a$ with induced map $G''(a, b) \to G''(a, a)$, not $a \le b$ with $G''(a, a) \to G''(a, b)$.
- The natural transformations $\pi^* G \xleftarrow{\alpha} G'' \xrightarrow{\beta} \pi^* G'$ point into $\pi^* G$ and $\pi^* G'$, opposite to the direction $\pi^*(G) \to F$ in Lemma A.3.6.14 (which yields a homotopy right Kan extension).
- The final sentence of that paragraph writes $\mathrm{h}\operatorname{Fun}(A^{\mathrm{op}}, \mathbf{A})$ instead of $\mathrm{h}\operatorname{Fun}(A^{\mathrm{op}}, \mathcal{S}\mathrm{et}_\Delta)$.)

## Proposed Correction

- Replace the strict-product hypothesis in $(iii)$ with the homotopy-invariant (pointwise homotopy-product) version of Definition A.3.6.5 (see [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974)), so that hypothesis $(iii)$ transports along a Quillen equivalence to a combinatorial simplicial model category $\mathbf{A}'$.
- Replace the ill-typed construction of $G''(a, b)$ with a comparison that only uses the functorial direction $Y(b) \to Y(a)$ for $b \le a$ (and reconcile the direction of $\alpha, \beta$ with Lemma A.3.6.14, as well as the typo $\mathbf{A} \to \mathcal{S}\mathrm{et}_\Delta$).

## Notes

- Related Hub issue: [#3407](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3407).
- The statement of Proposition A.3.6.15 is distinct from the ill-typed construction of $G''$ in its proof; see [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974) for the strict-vs-derived multiplication condition and [#3100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3100) for Lemma A.3.6.14.
