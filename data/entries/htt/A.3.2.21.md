---
id: htt-A.3.2.21
work: htt
refs: ["A.3.2.21"]
section: "A.3"
kind: Remark
title: "Reverse transfer of literal Axiom (A5) fails without cofibrancy of all objects"
edition: "2017-04-09"
printed_pages: "864"
pdf_pages: "882"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=882"
hub_issue: 4308
category: ["missing-hypothesis", "false-claim"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Remark A.3.2.21.** Using a similar argument, we can prove a converse to Lemma A.3.2.20 in the case where $T$ is a Quillen equivalence.

## Background

This remark asserts the reverse direction of Lemma A.3.2.20 (p. 864): given a monoidal left Quillen equivalence $T : \mathbf{S} \to \mathbf{S}'$ between model categories satisfying Axioms *(A1)*–*(A4)* of Definition A.3.2.16, if $\mathbf{S}'$ satisfies Axiom *(A5)*, then so does $\mathbf{S}$.

As noted in Remark A.3.2.17–21 ([#3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253)) and Lemma A.3.2.20 ([#4222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4222)), Axioms *(A1)*–*(A4)* alone do **not** imply that every object is cofibrant (because $\emptyset \to X$ need not be a monomorphism).

## Issue

Remark A.3.2.21 fails under the literal domain of Axiom *(A5)* (which includes cofibrancy of all objects): a square-zero model category $\mathbf{S}$ admits a monoidal left Quillen equivalence to $\mathcal{S}\mathrm{et}$ (with the trivial model structure), where both sides satisfy *(A1)*–*(A4)* and the intrinsic inversion test holds in both, yet the source $\mathbf{S}$ does not have all objects cofibrant. Thus the literal *(A5)* domain fails in $\mathbf{S}$ even though $\mathbf{S}' = \mathcal{S}\mathrm{et}$ is excellent.

## Proposed Correction

Either strengthen Axiom *(A2)* in Definition A.3.2.16 to require that every object is cofibrant, or explicitly add the assumption that every object of $\mathbf{S}$ is cofibrant to Remark A.3.2.21 (or separate the intrinsic invertibility condition from the cofibrancy requirement).

## Notes

- Related Hub issue: [#4308](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4308).
- Closely related entries: Remark A.3.2.17–21 ([#3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253)) and Lemma A.3.2.20 ([#4222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4222)).
- Formalized counterexample: [Book #2195](https://github.com/higher-category-formalization/higher-topos-theory/pull/2195), mounted via [Hub PR #4490](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4490).
- Human review status: `pending`.
