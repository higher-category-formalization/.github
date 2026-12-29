---
id: htt-A.3.2.17-21
work: htt
refs: ["A.3.2.17", "A.3.2.20", "A.3.2.21"]
section: "A.3"
kind: Remark
title: "Axiom (A2) does not force all objects of S to be cofibrant"
edition: "2017-04-09"
printed_pages: "863–864"
pdf_pages: "881–882"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=881"
hub_issue: 3253
category: ["false-claim", "missing-hypothesis"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

Definition A.3.2.16 (p. 863, [PDF p. 881](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=881)) states, in part:

> *(A2)* Every monomorphism in $\mathbf{S}$ is a cofibration, and the collection of cofibrations is stable under products.

Immediately following it, Remark A.3.2.17 (p. 863, [PDF p. 881](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=881)) reads:

> **Remark A.3.2.17.** Axiom *(A2)* of Definition A.3.2.16 implies that every object of $\mathbf{S}$ is cofibrant. In particular, $\mathbf{S}$ is left proper.

This feeds into Lemma A.3.2.20 and Remark A.3.2.21 (p. 864, [PDF p. 882](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=882)):

> **Lemma A.3.2.20.** Suppose we are given a monoidal left Quillen functor $T : \mathbf{S} \to \mathbf{S}'$ between model categories $\mathbf{S}$ and $\mathbf{S}'$ satisfying axioms *(A1)* through *(A4)* of Definition A.3.2.16. If $\mathbf{S}$ satisfies axiom *(A5)*, then so does $\mathbf{S}'$.
>
> **Remark A.3.2.21.** Using a similar argument, we can prove a converse to Lemma A.3.2.20 in the case where $T$ is a Quillen equivalence.

## Background

An object $X$ in a model category $\mathbf{S}$ is cofibrant if the unique morphism $\emptyset \to X$ from the initial object is a cofibration. For Axiom *(A2)* ("every monomorphism in $\mathbf{S}$ is a cofibration") to imply that every object is cofibrant, every map $\emptyset \to X$ would have to be a **monomorphism** — equivalently, $\mathbf{S}$ would have to have a **strict** initial object (every morphism $Y \to \emptyset$ is an isomorphism), or at least every $\emptyset \to X$ must be monic. (For example, in a pointed category, $\emptyset = 0 = *$, and $0 \to X$ is always a monomorphism; more generally, in any category with a strict initial object, $\emptyset \to X$ is always monic.)

In a general model category satisfying Axioms *(A1)*–*(A4)*, however, the initial object $\emptyset$ need not be strict and $\emptyset \to X$ need not be a monomorphism.

## Issue

1. **Remark A.3.2.17 is false as stated.** Even all four axioms *(A1)*–*(A4)* together do **not** imply that every object of $\mathbf{S}$ is cofibrant. A concrete counterexample is Yonatan Harpaz's construction ([MathOverflow answer 243418](https://mathoverflow.net/a/243418)), using a square-zero model structure (see also the entries for Lemma A.3.2.20 and Remark A.3.2.21).
2. **Consequence for Axiom *(A5)* (Lemma A.3.2.20 and Remark A.3.2.21):** The invertibility hypothesis *(A5)* as defined in §A.3.2 relies on the cofibrancy of all objects of $\mathbf{S}$ (or must be separated into its literal domain requirement vs. the intrinsic inversion test). The failure of Remark A.3.2.17 therefore directly affects the literal statements of Lemma A.3.2.20 (Hub [#4222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4222)) and Remark A.3.2.21 (Hub [#4308](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4308)).

## Proposed Correction

Explicitly add **"Every object of $\mathbf{S}$ is cofibrant"** (or equivalently, require that $\emptyset \to X$ be a monomorphism for every $X \in \mathbf{S}$, or that the initial object $\emptyset$ be strict) to Axiom *(A2)* of Definition A.3.2.16. (Note that adding "every object of $\mathbf{S}$ is cofibrant" is actually weaker than strictness of $\emptyset$ and directly captures what Remark A.3.2.17 and §A.3.2 use; it is also preserved by left Quillen functors.)

Alternatively, if leaving *(A2)* unchanged, separate the literal *(A5)* domain hypothesis (requiring all objects cofibrant) from the intrinsic inversion condition on $\mathbf{S}$-enriched categories.

## Notes

- Related Hub issue: [#3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253).
- Individual follow-up entries on the same square-zero phenomenon: Lemma A.3.2.20 ([#4222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4222)) and Remark A.3.2.21 ([#4308](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4308)).
- Literature reference: [Harpaz's MathOverflow answer](https://mathoverflow.net/a/243418).
- Formalized Lean counterparts are recorded via [Book #2069](https://github.com/higher-category-formalization/higher-topos-theory/pull/2069) and [Book #2195](https://github.com/higher-category-formalization/higher-topos-theory/pull/2195).
- Human review status: `pending`.
