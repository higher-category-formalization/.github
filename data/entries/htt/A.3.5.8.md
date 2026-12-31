---
id: htt-A.3.5.8
work: htt
refs: ["A.3.5.8"]
section: "A.3"
kind: Remark
title: "Cross-rank marked morphisms in filtered localization colimits"
edition: "2017-04-09"
printed_pages: "894"
pdf_pages: "912"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=912"
hub_issue: 3109
category: ["false-claim", "missing-hypothesis", "counterexample"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

> **Remark A.3.5.8.** Let $\mathcal{C}$ be an $A$-filtered $\mathbf{S}$-enriched category and let $\psi : W \to \operatorname{Hom}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}([1]_{\mathbf{S}}, \mathcal{C})$ be a map of sets. For each $a \in A$, we let $W_a \subseteq W$ be the subset consisting of those elements $w \in W$ such that the morphism $\psi(w)$ belongs to $\mathcal{C}_{\le a}$. This data determines a diagram $\chi^W : A \to \mathcal{C}\mathrm{at}_{\mathbf{S}}$ described by the formula $a \mapsto \mathcal{C}_{\le a}[W_a^{-1}]$. Moreover, we have a canonical isomorphism of $\mathbf{S}$-enriched categories $\mathcal{C}[W^{-1}] \simeq \varinjlim(\chi)$.

## Background

In **Definition A.3.5.7** (HTT p. 894), an *$A$-filtered* $\mathbf{S}$-enriched category is an $\mathbf{S}$-enriched category $\mathcal{C}$ equipped with a map $r : \operatorname{Ob}(\mathcal{C}) \to A$ to a poset $A$ such that whenever $r(C) \not\le r(D)$, the mapping object $\operatorname{Map}_{\mathcal{C}}(C, D)$ is **weakly equivalent** to an initial object $\emptyset \in \mathbf{S}$ (written $\operatorname{Map}_{\mathcal{C}}(C, D) \simeq \emptyset$).

For a marked set $W$ with $\psi : W \to \operatorname{Hom}_{\mathcal{C}\mathrm{at}_{\mathbf{S}}}([1]_{\mathbf{S}}, \mathcal{C})$, the localization $\mathcal{C}[W^{-1}]$ is formed as the pushout of $\mathcal{C}$ along the coproduct $\coprod_{w \in W} ([1]_{\mathbf{S}} \to \mathcal{E})$ (using Notation A.3.5.1). Similarly, each stage $\mathcal{C}_{\le a}[W_a^{-1}]$ pushes out $\mathcal{C}_{\le a}$ along $\coprod_{w \in W_a} ([1]_{\mathbf{S}} \to \mathcal{E})$. For each $w \in W$, let
$$S_w = \{a \in A \mid w \in W_a\} = \{a \in A \mid r(\operatorname{dom}\psi(w)) \le a \text{ and } r(\operatorname{cod}\psi(w)) \le a\}$$
denote the *stage support* of $w$. Because colimits commute with pushouts, the colimit $\varinjlim_{a \in A} \mathcal{C}_{\le a}[W_a^{-1}]$ is obtained from $\varinjlim_{a \in A} \mathcal{C}_{\le a}$ by attaching one copy of the localization map $[1]_{\mathbf{S}} \to \mathcal{E}$ along $\psi(w)$ **for each connected component of $S_w$**.

## Issue

Because Definition A.3.5.7 only requires $\operatorname{Map}_{\mathcal{C}}(C, D) \simeq \emptyset$ rather than strict initiality, a morphism $w \in W$ can run between objects $C, D$ with $r(C) \not\le r(D)$—for example, a zero morphism in a category enriched in chain complexes of $\mathbb{Z}$-modules (where the initial object $0$ is also terminal).

- If $A$ has no common upper bound above $r(C)$ and $r(D)$, then $S_w = \emptyset$, so $\psi(w)$ belongs to **no** stage $\mathcal{C}_{\le a}$ and is never inverted in $\varinjlim(\chi^W)$, even though it is inverted in $\mathcal{C}[W^{-1}]$.
- More generally, if $S_w$ has more than one connected component, $\varinjlim(\chi^W)$ attaches multiple distinct copies of $\mathcal{E}$ along $\psi(w)$, rather than the single copy attached in $\mathcal{C}[W^{-1}]$.

(As a minor notation slip, the final display writes $\varinjlim(\chi)$ instead of $\varinjlim(\chi^W)$.)

## Counterexample

Take an enrichment where the initial object admits a morphism (for instance, integer-module / chain-complex enrichment, where the zero object $0$ is both initial and terminal), a poset $A$ with two incomparable elements $a_1, a_2$ and no common upper bound, and objects $C, D \in \mathcal{C}$ with $r(C) = a_1$, $r(D) = a_2$. A marked zero morphism $w : C \to D$ satisfies $W_{a_1} = W_{a_2} = \emptyset$, so $\varinjlim(\chi^W)$ does not invert $w$, whereas $\mathcal{C}[W^{-1}]$ does.

## Proposed Correction

Either:

1. Strengthen the assumption so that every marked morphism $w \in W$ has **nonempty and connected stage support** $S_w$ (and ensure $\mathcal{C} \cong \varinjlim_a \mathcal{C}_{\le a}$), under which the strict isomorphism $\mathcal{C}[W^{-1}] \cong \varinjlim(\chi^W)$ holds; or
2. In general, describe $\varinjlim(\chi^W)$ as localizing $\varinjlim_a \mathcal{C}_{\le a}$ at one copy of each mark $w \in W$ per connected component of its stage support $S_w$.

## Notes

- Related Hub issue: [#3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109).
- Downstream impact on Proposition A.3.5.10 is recorded in [#3176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3176).
- [Book PR #2102](https://github.com/higher-category-formalization/higher-topos-theory/pull/2102) mounts the formal refutation of the literal remark.
