---
id: htt-A.3.6.7
work: htt
refs: ["A.3.6.7"]
section: "A.3"
kind: Remark
title: "Invariance of multiplication preserving homotopy colimits needs homotopy products"
edition: "2017-04-09"
printed_pages: "899"
pdf_pages: "917"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=917"
hub_issue: 3974
category: ["false-claim", "missing-hypothesis", "counterexample"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Remark A.3.6.7.** Let $\mathbf{A} \underset{G}{\overset{F}{\rightleftarrows}} \mathbf{B}$ be a Quillen equivalence between combinatorial model categories and let $Y \in \mathbf{B}$ be a fibrant object. Then multiplication by $Y$ preserves homotopy colimits in $\mathbf{B}$ if and only if multiplication by $G(Y)$ preserves homotopy colimits in $\mathbf{A}$. Since the right derived functor $RG$ is essentially surjective on homotopy categories, we see that multiplication in $\mathbf{B}$ preserves homotopy colimits if and only if multiplication in $\mathbf{A}$ preserves homotopy colimits.

## Background

In **Definition A.3.6.5** (HTT p. 899), condition ($*$) asks that for every small poset $A$, every projectively cofibrant diagram $F : A \to \mathbf{A}$, and every projectively cofibrant diagram $F' : A \to \mathbf{A}$ equipped with an objectwise weak equivalence $F'(a) \to F(a) \times Y$, the induced map $\varinjlim F' \to (\varinjlim F) \times Y$ exhibits $\varinjlim F'$ as a homotopy product of $Y$ with $\varinjlim F$.

Note that $F(a) \times Y$ is the **strict** categorical product in $\mathbf{A}$, even though $F(a)$ is only assumed cofibrant (not fibrant). A strict product with a fibrant object $Y$ agrees with the homotopy product $F(a) \times^h Y$ when $(-) \times Y$ preserves weak equivalences between cofibrant objects—for example, whenever $\mathbf{A}$ is **right proper** (since $Y \to 1$ is a fibration, pulling back a weak equivalence $F(a) \xrightarrow{\sim} \widehat{F(a)}$ into a fibrant replacement along $Y \to 1$ preserves weak equivalences). Without right properness (or that weaker preservation property), the strict product $F(a) \times Y$ can fail to compute the homotopy product, and therefore condition ($*$) is not a homotopy-invariant property of the underlying $\infty$-category!

## Issue

Both "if and only if" invariance assertions in Remark A.3.6.7 fail under the literal strict-product hypothesis of Definition A.3.6.5: a Quillen equivalence does not preserve failure or success of strict products $F(a) \times Y$ to compute homotopy products.

## Counterexample

As recorded in [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974) and formally refuted in [Book PR #1754](https://github.com/higher-category-formalization/higher-topos-theory/pull/1754), in the diamond model category there exist objects with $e \simeq 1$ and $e \times y = 0$ while the homotopy product of $e$ and $y$ is $y$. Comparing with a Quillen-equivalent model category where strict products with fibrant objects agree with homotopy products falsifies both biconditionals under the literal strict-product wording.

## Proposed Correction

Reformulate Definition A.3.6.5($*$) using **pointwise homotopy products**: require $F'(a)$ to be exhibited as a homotopy product of $F(a)$ and $Y$ for each $a \in A$ (rather than requiring a weak equivalence to the strict product $F(a) \times Y$). Equivalently, retain the strict-product condition only in model categories where taking the product with the fixed fibrant factor $Y$ preserves weak equivalences between cofibrant objects (in particular, in **right proper** model categories).

## Notes

- Related Hub issue: [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974).
- Formal refutation of the literal remark is merged and mounted in [Book PR #1754](https://github.com/higher-category-formalization/higher-topos-theory/pull/1754).
- A source-level characterization replacing right properness with preservation of weak equivalences between cofibrant objects under product with the fixed fibrant factor is given in [this comment on #3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974#issuecomment-8041911204).
- See also Definition A.3.6.5 ([#3093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3093)) and Proposition A.3.6.15 ([#3407](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3407)).
