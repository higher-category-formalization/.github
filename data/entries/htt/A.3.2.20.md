---
id: htt-A.3.2.20
work: htt
refs: ["A.3.2.20"]
section: "A.3"
kind: Lemma
title: "Transfer of literal Axiom (A5) fails without cofibrancy of all objects"
edition: "2017-04-09"
printed_pages: "864"
pdf_pages: "882"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=882"
hub_issue: 4222
category: ["missing-hypothesis", "false-claim"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Lemma A.3.2.20.** Suppose we are given a monoidal left Quillen functor $T : \mathbf{S} \to \mathbf{S}'$ between model categories $\mathbf{S}$ and $\mathbf{S}'$ satisfying axioms *(A1)* through *(A4)* of Definition A.3.2.16. If $\mathbf{S}$ satisfies axiom *(A5)*, then so does $\mathbf{S}'$.

## Background

In §A.3.2, the invertibility hypothesis *(A5)* is formulated under the standing assumption (claimed in Remark A.3.2.17, p. 863) that Axioms *(A1)*–*(A4)* already force every object of $\mathbf{S}$ and $\mathbf{S}'$ to be cofibrant. As documented in [#3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253), Axiom *(A2)* ("every monomorphism is a cofibration, and cofibrations are stable under products") does **not** force the initial-object map $\emptyset \to X$ to be a monomorphism, so Axioms *(A1)*–*(A4)* alone do not imply that every object is cofibrant.

## Issue

Under the literal reading of *(A5)* — whose domain includes the condition that every object of $\mathbf{S}'$ is cofibrant — Lemma A.3.2.20 is **false** as stated: a monoidal left Quillen functor $T : \mathbf{S} \to \mathbf{S}'$ between model categories satisfying *(A1)*–*(A4)*, with $\mathbf{S}$ satisfying *(A5)*, need not force every object of $\mathbf{S}'$ to be cofibrant.

Specifically, as formalized in [Book #2069](https://github.com/higher-category-formalization/higher-topos-theory/pull/2069), the monoidal left Quillen inclusion from $\mathcal{S}\mathrm{et}$ into a square-zero model category satisfies *(A1)*–*(A4)* on both sides and *(A5)* on $\mathcal{S}\mathrm{et}$, yet the square-zero target fails to have all objects cofibrant, refuting the literal statement of Lemma A.3.2.20. The **intrinsic inversion condition** alone (without bundling cofibrancy of all objects into *(A5)*) is not refuted by this example.

## Proposed Correction

Either strengthen Axiom *(A2)* in Definition A.3.2.16 to require that every object is cofibrant (or that $\emptyset \to X$ is always a monomorphism), or state explicitly in Lemma A.3.2.20 that every object of $\mathbf{S}'$ is cofibrant (or clarify that *(A5)* refers only to the intrinsic invertibility condition).

## Notes

- Related Hub issue: [#4222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4222).
- Closely related entries: Remark A.3.2.17–21 ([#3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253)) and Remark A.3.2.21 ([#4308](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4308), the reverse-transfer counterpart).
- Formalized counterexample: [Book #2069](https://github.com/higher-category-formalization/higher-topos-theory/pull/2069) (mounted; refutes the literal statement while leaving the intrinsic inversion condition unrefuted).
- Human review status: `pending`.
