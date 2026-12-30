---
id: htt-A.3.6.14
work: htt
refs: ["A.3.6.14"]
section: "A.3"
kind: Lemma
title: "Domain of G must be Aᵒᵖ for π*(G) to typecheck"
edition: "2017-04-09"
printed_pages: "902"
pdf_pages: "920"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=920"
hub_issue: 3100
category: ["typo", "wrong-variance"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Lemma A.3.6.14.** Let $\mathbf{A}$ be a combinatorial model category, let $A$ be a partially ordered set, and set $B = \{(a, b) \in A^{\mathrm{op}} \times A : a \ge b\}$, regarded as a partially ordered subset of $A^{\mathrm{op}} \times A$. Let $\pi : B \to A^{\mathrm{op}}$ denote the projection onto the first factor.
>
> Suppose we are given diagrams $F : B \to \mathbf{A}$, $G : A \to \mathbf{A}$, and a natural transformation $\alpha : \pi^*(G) \to F$, which induces weak equivalences $G(a) \to F(a, b)$ for each $(a, b) \in B$. Then $\alpha$ exhibits $G$ as a homotopy right Kan extension of $F$.

## Issue

The projection $\pi$ has codomain $A^{\mathrm{op}}$, so the pullback $\pi^*(G) = G \circ \pi$ (and the assertion that $G$ is a homotopy right Kan extension of $F$ along $\pi$) requires $G$ to be a functor with domain $A^{\mathrm{op}}$, not $A$. In the intended application immediately below (Proposition A.3.6.15), the corresponding functor is indeed $Z : A^{\mathrm{op}} \to \mathbf{A}$.

## Proposed Correction

Replace $G : A \to \mathbf{A}$ with $G : A^{\mathrm{op}} \to \mathbf{A}$.

## Notes

- Related Hub issue: [#3100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3100).
