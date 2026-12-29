---
id: htt-A.1.5.11
work: htt
refs: ["A.1.5.11"]
section: "A.1"
kind: Lemma
title: "Typo: compactness applies to the descended root X′"
edition: "2017-04-09"
printed_pages: "806"
pdf_pages: "824"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=824"
hub_issue: 2965
category: ["typo"]
severity: statement
status: open
human_review: supported
reviewers: []
---

## Statement

> **Lemma A.1.5.11.** Let $\mathcal{C}$ be a presentable category, $\kappa$ a regular cardinal such that $\mathcal{C}$ is $\kappa$-accessible, and $S = \{f_s : C_s \to D_s\}$ a collection of morphisms of $\mathcal{C}$ such that each $C_s$ is $\kappa$-compact. Let $\{Y_\alpha\}_{\alpha \in A}$ be an $S$-tree in $\mathcal{C}$ with root $X$ and suppose that $A$ is $\kappa$-small. Then there exists a map $X' \to X$, where $X$ is $\kappa$-compact, an $S$-tree $\{Y'_\alpha\}_{\alpha \in A}$ with root $X'$, and an isomorphism of $S$-trees
> $$\{Y'_\alpha \coprod_{X'} X\}_{\alpha \in A} \simeq \{Y_\alpha\}_{\alpha \in A}$$
> *(see Remark A.1.5.3).*

## Issue

In the clause "Then there exists a map $X' \to X$, where $X$ is $\kappa$-compact", the second $X$ is a typo for $X'$. The original root $X$ is an arbitrary object of the $\kappa$-accessible category $\mathcal{C}$ and is not assumed to be $\kappa$-compact; the lemma descends the $\kappa$-small $S$-tree along a map from a $\kappa$-compact object $X'$ into $X$ (as the proof immediately begins by writing $X$ as a $\kappa$-filtered colimit of $\kappa$-compact objects $\{X_i\}_{i \in I}$).

## Proposed Correction

Change "where $X$ is $\kappa$-compact" to "where $X'$ is $\kappa$-compact".

## Notes

- Related Hub issue: [#2965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965).
- Human source check recorded on Hub [#2965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965): [supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965#issuecomment-7892042700).
- Also appears on p. 805 of the 2012 edition (per the Hub issue record).
