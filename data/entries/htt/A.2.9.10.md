---
id: htt-A.2.9.10
work: htt
refs: ["A.2.9.10"]
section: "A.2"
kind: Remark
title: "Matching vs. latching object and endomorphisms in Reedy indexing"
edition: "2017-04-09"
printed_pages: "836–837"
pdf_pages: "854–855"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=854"
hub_issue: 2881
category: ["typo", "missing-hypothesis", "false-claim"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Remark A.2.9.10.** Let $X : \mathcal{J} \to \mathcal{C}$ be as in Notation A.2.9.7. Then the $J$th matching object $M_J(X)$ can also be identified with the colimit
> $$\varinjlim_{(f : J' \to J) \in S} X(J'),$$
> where $S$ is any full subcategory of $\mathcal{J}_{/J}$ with the following properties:
>
> (1) Every morphism $f : J' \to J$ which belongs to $\mathcal{J}^R$ and is not an isomorphism also belongs to $S$.
>
> (2) If $f : J' \to J$ belongs to $S$, then $J \not\preceq J'$.
>
> This follows from a cofinality argument since every morphism $f : J' \to J$ in $S$ admits a canonical factorization
> $$J' \xrightarrow{f'} J'' \xrightarrow{f''} J,$$
> where $f'$ belongs to $\mathcal{J}^L$ and $f''$ belongs to $\mathcal{J}^R$. Assumption (2) guarantees that the map $f''$ is not an isomorphism.
>
> Similarly, when convenient, we can replace the limit $\varprojlim_{f:J\to J'} X(J')$ defining the matching object $M_J(X)$ by a limit over a slightly larger category.

## Background

In Notation A.2.9.7 (p. 836), the **latching object** $L_J(X)$ of a diagram $X : \mathcal{J} \to \mathcal{C}$ is the colimit
$$\varinjlim_{J' \in \mathcal{J}^R_{/J},\, J' \neq J} X(J'),$$
while the **matching object** $M_J(X)$ is the dual limit
$$\varprojlim_{J' \in \mathcal{J}^L_{J/},\, J' \neq J} X(J').$$

In Definition A.2.9.1 (p. 835), a Reedy category is a small category $\mathcal{J}$ equipped with a factorization system $\mathcal{J}^L, \mathcal{J}^R \subseteq \mathcal{J}$ such that:
1. Every isomorphism in $\mathcal{J}$ is an identity map.
2. Writing $X \preceq_0 Y$ if there is a morphism $X \to Y$ in $\mathcal{J}^R$ or $Y \to X$ in $\mathcal{J}^L$, and writing $X \prec_0 Y$ if $X \preceq_0 Y$ and $X \neq Y$, there are no infinite descending chains $\cdots \prec_0 X_2 \prec_0 X_1 \prec_0 X_0$.

As Remark A.2.9.2 notes, $\preceq$ denotes the transitive closure of $\preceq_0$ (a well-founded partial ordering). Crucially, Definition A.2.9.1 does **not** exclude non-identity, non-invertible endomorphisms $f : J \to J$ belonging to $\mathcal{J}^R$ or $\mathcal{J}^L$.

## Issue

There are two distinct issues in Remark A.2.9.10:

1. **Latching vs. matching typo:** The first sentence writes "the $J$th matching object $M_J(X)$ can also be identified with the colimit", whereas the incoming colimit $\varinjlim_{(f:J'\to J)\in S} X(J')$ computes the **latching object $L_J(X)$**. The dual outgoing limit computes the matching object $M_J(X)$ (as stated correctly in the final paragraph on p. 837).
2. **Non-identity right endomorphisms break conditions (1)–(2):** Under the literal Definition A.2.9.1, $\mathcal{J}^R$ may contain a non-identity endomorphism $f : J \to J$ (which is not an isomorphism by axiom (1)). Condition (1) then forces $f \in S$, whereas condition (2) forbids $f \in S$ because $J \preceq J$ (via $\mathrm{id}_J$). Thus no full subcategory $S \subseteq \mathcal{J}_{/J}$ can satisfy both (1) and (2) simultaneously. Moreover, in Notation A.2.9.7 the latching index explicitly requires $J' \neq J$; if non-identity right endomorphisms are allowed, the incoming slice condition must exclude equal endpoints ($J' = J$).

## Proposed Correction

- Replace "matching object $M_J(X)$" in the first sentence with "latching object $L_J(X)$".
- Either strengthen Definition A.2.9.1 to exclude non-identity endomorphisms in $\mathcal{J}^R$ and $\mathcal{J}^L$ (matching the standard definition of a Reedy category; see also [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852)), or explicitly require $J' \neq J$ in condition (1) (and dually in the outgoing slice computing $M_J(X)$).

## Notes

- Related Hub issue: [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881).
- Related Reedy-endomorphism issue covering A.2.9.14–26: [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852).
- Human review status: `pending`.
