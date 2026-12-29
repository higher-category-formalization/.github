---
id: htt-A.3.6.5
work: htt
refs: ["A.3.6.5"]
section: "A.3"
kind: Definition
title: "Projective cofibrancy of F' in condition (*)"
edition: "2017-04-09"
printed_pages: "899"
pdf_pages: "917"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=917"
hub_issue: 3093
category: ["ambiguity", "typo"]
severity: statement
status: fixed-in-formalization
human_review: pending
reviewers: []
---

## Statement

> **Definition A.3.6.5.** Let $\mathbf{A}$ be a combinatorial model category containing a fibrant object $Y$. We will say that *multiplication by $Y$ preserves homotopy colimits* if the following condition is satisfied:
>
> ($*$) Let $A$ be a (small) partially ordered set, let $F : A \to \mathbf{A}$ be a projectively cofibrant diagram, and let $F' : A \to \mathbf{A}$ be another strongly cofibrant diagram equipped with a natural transformation $F'(a) \to F(a) \times Y$ which is weak equivalence for each $a \in A$. Then the induced map $\varinjlim F' \to (\varinjlim F) \times Y$ exhibits $\varinjlim F'$ as a homotopy product of $Y$ with $\varinjlim F$ in $\mathbf{A}$.
>
> We will say that *multiplication in $\mathbf{A}$ preserves homotopy colimits* if condition ($*$) is satisfied for every fibrant object $Y \in \mathbf{A}$.

## Background

For any small category $A$ and any combinatorial model category $\mathbf{A}$, the functor category $\mathbf{A}^A$ carries the **projective model structure**, in which weak equivalences and fibrations are defined objectwise. The colimit functor $\varinjlim : \mathbf{A}^A \to \mathbf{A}$ is a left Quillen functor with respect to the projective model structure, so the ordinary colimit $\varinjlim D$ computes the homotopy colimit whenever $D$ is **projectively cofibrant**.

## Issue

Condition ($*$) requires $F'$ to be "another strongly cofibrant diagram," a term left unspecified here (and mismatched with the preceding phrase "a projectively cofibrant diagram" for $F$). For $\varinjlim F'$ to compute the homotopy colimit of $F'$ and match the projectively cofibrant hypothesis on $F$, the intended condition is **projective cofibrancy**.

(There is also a minor grammatical typo: "which is weak equivalence" should be "which is a weak equivalence." See also [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974) regarding the separate strict-product issue in Remark A.3.6.7.)

## Proposed Correction

Replace "another strongly cofibrant diagram" with **"another projectively cofibrant diagram"**, and write "which is a weak equivalence for each $a \in A$."

## Notes

- Related Hub issue: [#3093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3093).
- [Book PR #1494](https://github.com/higher-category-formalization/higher-topos-theory/pull/1494) is merged and mounted; the global predicate ranges over fibrant objects without the unused enrichment binder.
