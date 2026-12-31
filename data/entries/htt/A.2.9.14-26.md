---
id: htt-A.2.9.14-26
work: htt
refs: ["A.2.9.14", "A.2.9.15", "A.2.9.16", "A.2.9.17", "A.2.9.19", "A.2.9.20", "A.2.9.22", "A.2.9.23", "A.2.9.26"]
section: "A.2"
kind: Proposition
title: "Non-identity distinguished endomorphisms break strict Reedy theory"
edition: "2017-04-09"
printed_pages: "837–842, 845, 847"
pdf_pages: "855–860, 863, 865"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=855"
hub_issue: 2852
category: ["missing-hypothesis", "false-claim", "proof-gap", "typo"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

This entry records a systemic defect affecting the Reedy model structure results of §A.2.9, stemming from Definition A.2.9.1 (p. 835, [PDF p. 853](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=853)), which requires only that every *isomorphism* in $\mathcal{J}$ be an identity map and does **not** exclude non-identity, non-invertible endomorphisms in $\mathcal{J}^R$ or $\mathcal{J}^L$.

Key affected passages:

- **Proposition A.2.9.14** (p. 837, [PDF p. 855](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=855)):
  > Let $\mathcal{J}$ be a Reedy category with a good filtration $\{\mathcal{J}_\beta\}_{\beta < \alpha}$ and let $\beta < \alpha$ be an ordinal, so that $\mathcal{J}_\beta$ is obtained from $\mathcal{J}_{<\beta}$ by adjoining a single new object $J$. Then we have a homotopy pushout square (with respect to the Joyal model structure):
  > $$\begin{array}{ccc} \mathrm{N}(\mathcal{J}_{<\beta})_{/J} \star \mathrm{N}(\mathcal{J}_{<\beta})_{J/} & \longrightarrow & \mathrm{N}(\mathcal{J}_{<\beta}) \\ \downarrow & & \downarrow \\ \mathrm{N}(\mathcal{J}_{<\beta})_{/J} \star \{J\} \star \mathrm{N}(\mathcal{J}_{<\beta})_{J/} & \longrightarrow & \mathrm{N}(\mathcal{J}_\beta). \end{array}$$
  *(In its proof on p. 840, [PDF p. 858](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=858), the definition of $K$ also writes "spanned by those simplices which do not contain every vertex $J_n$" instead of "every vertex $J_i$".)*

- **Corollary A.2.9.15** (pp. 837–838, [PDF pp. 855–856](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=855)): equivalence between extending $X : \mathcal{J}_{<\beta} \to \mathcal{C}$ to $\overline{X} : \mathcal{J}_\beta \to \mathcal{C}$ and giving a factorization $L_J(X) \to C \to M_J(X)$ of $\alpha : L_J(X) \to M_J(X)$. *(Also has the minor typo "let let $\beta < \alpha$" on p. 837.)*

- **Remark A.2.9.16** (p. 838, [PDF p. 856](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=856)): $\infty$-categorical analogue, specifying $\overline{X}(J) \in \mathcal{C}_{L_J(X)//M_J(X)}$.

- **Lemma A.2.9.17** (pp. 838–839, [PDF pp. 856–857](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=856)):
  > Let $\mathcal{J}$ be a Reedy category equipped with a good filtration $\{\mathcal{J}_\beta\}_{\beta < \alpha}$. Fix $\beta < \alpha$ and let $\mathcal{J}_\beta$ be obtained from $\mathcal{J}_{<\beta}$ by adjoining the object $J$. Let $f : J \to J$ be a map which is not the identity, let $\mathcal{I}$ denote the category $(\mathcal{J}_{J/})_{/f} \simeq (\mathcal{J}_{/J})_{f/}$ of factorizations of the morphism $f$, and let $\mathcal{I}_0 = \mathcal{I} \times_{\mathcal{J}} \mathcal{J}_{<\beta}$. Then the nerve $\mathrm{N}\mathcal{I}_0$ is weakly contractible.
  *(Its proof on p. 839 concludes that $\mathcal{I}_2$ is weakly contractible because "the category $\mathcal{I}_2$ consists of a single object (with no nontrivial endomorphisms)".)*

- **Proposition A.2.9.19** (p. 841, [PDF p. 859](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=859)): existence and characterization of the Reedy model structure on $\operatorname{Fun}(\mathcal{J}, \mathbf{A})$ via conditions $(C)$, $(F)$, $(W)$, $(WC)$, $(WF)$. *(Also writes "Similarly, $f$ is a fibration" when introducing $(WF)$ for trivial fibrations.)*

- **Lemma A.2.9.20** (pp. 841–842, [PDF pp. 859–860](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=859)):
  > Let $\mathcal{J}$ be a Reedy category containing an object $J$, let $\mathbf{A}$ be a model category, and let $f : F \to G$ be a natural transformation in $\operatorname{Fun}(\mathcal{J}, \mathbf{A})$. Let $\mathcal{I} \subseteq \mathcal{J}^R_{/J}$ be a sieve: that is, $\mathcal{I}$ is a full subcategory of $\mathcal{J}^R_{/J}$ with the property that if $I \to I'$ is a morphism in $\mathcal{J}^R_{/J}$ such that $I' \in \mathcal{I}$, then $I \in \mathcal{I}$. Let $\mathcal{I}' \subseteq \mathcal{I}$ be another sieve. Then
  >
  > *(a)* If the map $f$ satisfies condition $(C)$ of Proposition A.2.9.19 for every object $I \in \mathcal{I}$, then the induced map
  > $$\chi_{\mathcal{I}', \mathcal{I}} : \varinjlim(F|\mathcal{I}) \coprod_{\varinjlim(F|\mathcal{I}')} \varinjlim(G|\mathcal{I}') \to \varinjlim(G|\mathcal{I})$$
  > is a cofibration in $\mathbf{A}$.
  >
  > *(Proof, p. 842)*: "We will prove more generally that $\chi_{\delta,\gamma,\beta}$ is an equivalence for every $\delta \leq \gamma \leq \beta \leq \alpha$."

- **Example A.2.9.22*(ii)*** (p. 845, [PDF p. 863](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=863)):
  > *(ii)* A natural transformation $F \to G$ in $\operatorname{Fun}(\mathcal{J}, \mathbf{A})$ satisfies condition $(F)$ of Proposition A.2.9.19 if and only if the induced transformation $F|\mathcal{J}^L \to G|\mathcal{J}^L$ is an injective fibration in $\operatorname{Fun}(\mathcal{J}^L, \mathbf{A})$.

- **Remark A.2.9.23** (p. 845, [PDF p. 863](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=863)):
  > **Remark A.2.9.23.** Let $\mathcal{J}$ be a Reedy category and $\mathbf{A}$ a combinatorial model category, so that the injective and projective model structures on $\operatorname{Fun}(\mathcal{J}, \mathbf{A})$ are well-defined. The identity functor from $\operatorname{Fun}(\mathcal{J}, \mathbf{A})$ to itself can be regarded as a left Quillen equivalence from the projective model structure to the Reedy model structure and from the Reedy model structure to the injective model structure.

- **Proposition A.2.9.26** (p. 847, [PDF p. 865](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=865)):
  > **Proposition A.2.9.26.** Let $\otimes : \mathbf{A} \times \mathbf{B} \to \mathbf{C}$ be a left Quillen bifunctor (see Proposition A.3.1.1) and let $\mathcal{J}$ be a Reedy category. Then the coend functor
  > $$\int_{\mathcal{J}} : \operatorname{Fun}(\mathcal{J}, \mathbf{A}) \times \operatorname{Fun}(\mathcal{J}^{\mathrm{op}}, \mathbf{B}) \to \mathbf{C}$$
  > is also a left Quillen bifunctor, where we regard $\operatorname{Fun}(\mathcal{J}, \mathbf{A})$ and $\operatorname{Fun}(\mathcal{J}^{\mathrm{op}}, \mathbf{B})$ as endowed with the Reedy model structure.
  *(The sentence introducing the coend on p. 847 also writes "where $\mathbf{C}$ is a category which admits small limits" instead of "small colimits".)*

## Background

In the standard definition of a Reedy category, the degree function strictly raises degrees on non-identity morphisms of $\mathcal{J}^R$ and strictly lowers degrees on non-identity morphisms of $\mathcal{J}^L$. Consequently, every object $J \in \mathcal{J}$ has $\operatorname{End}_{\mathcal{J}^R}(J) = \{\mathrm{id}_J\}$ and $\operatorname{End}_{\mathcal{J}^L}(J) = \{\mathrm{id}_J\}$. This does not make every endomorphism in $\mathcal{J}$ trivial: in $\Delta$ the composite $[1] \to [0] \to [1]$ is a non-identity endomorphism that belongs to neither $\Delta^L$ nor $\Delta^R$. Such endomorphisms factor through an object of lower degree, and they are the case treated by Lemma A.2.9.17.

Lurie's Definition A.2.9.1 (p. 835) replaces the degree function by the relation $\preceq_0$ ($X \preceq_0 Y$ if there is a morphism $X \to Y$ in $\mathcal{J}^R$ or $Y \to X$ in $\mathcal{J}^L$), and defines $X \prec_0 Y$ to mean $X \preceq_0 Y$ **and $X \neq Y$**. Because condition (1) only forbids non-identity *isomorphisms*, any monoid with no non-trivial units (such as the free monoid $\mathbb{N}$ on one generator $t$, placed in $\mathcal{J}^R$ or $\mathcal{J}^L$) satisfies Definition A.2.9.1.

## Issue

Allowing non-identity distinguished endomorphisms in $\mathcal{J}^R$ or $\mathcal{J}^L$ obstructs the entire strict Reedy attachment induction:

1. **Lemma A.2.9.17 and Proposition A.2.9.14:** If $f : J \to J$ is a non-identity endomorphism in $\mathcal{J}^R$ or $\mathcal{J}^L$, its unique factorization $J \xrightarrow{f'} I \xrightarrow{f''} J$ has $I = J \notin \mathcal{J}_{<\beta}$ (since either $f = f'' \circ \mathrm{id}_J$ or $f = \mathrm{id}_J \circ f'$). Thus $\mathcal{I}_2$ in the proof of Lemma A.2.9.17 is empty rather than a single object, and the local stage condition needed for the Joyal homotopy pushout square of Proposition A.2.9.14 fails.
2. **Extensions, lifting, Reedy model structure, and coends (A.2.9.15–16, .19, .22*(ii)*, .26):** Non-identity distinguished endomorphisms obstruct both existence and uniqueness of extensions (Cor. A.2.9.15, Rem. A.2.9.16), the lifting/characterization arguments (Prop. A.2.9.19, Ex. A.2.9.22*(ii)*), and the coend pushout-product (Prop. A.2.9.26).
3. **Remark A.2.9.23:** Under the literal Reedy definition allowing non-identity distinguished endomorphisms, Remark A.2.9.23 is refuted by a combinatorial counterexample formalized in [Book #1958](https://github.com/higher-category-formalization/higher-topos-theory/pull/1958).
4. **Lemma A.2.9.20 (pp. 841–842):** The proof requires the right-sided condition (on $\mathcal{J}^R_{/J}$), and the induction sentence on p. 842 erroneously asserts "$\chi_{\delta,\gamma,\beta}$ is an equivalence" instead of "$\chi_{\delta,\gamma,\beta}$ is a cofibration" (it is proving part *(a)*, and the next sentence says "which are cofibrations by the inductive hypothesis").
5. **Minor adjacent typos:** On p. 840 (proof of Prop. A.2.9.14), "every vertex $J_n$" should be "every vertex $J_i$"; on p. 837 (Cor. A.2.9.15), "let let $\beta < \alpha$"; on p. 841 (Prop. A.2.9.19), "Similarly, $f$ is a fibration" should be "trivial fibration"; on p. 847 (before Prop. A.2.9.26), "admits small limits" should be "admits small colimits".

## Proposed Correction

Strengthen Definition A.2.9.1 to exclude non-identity endomorphisms in $\mathcal{J}^R$ and $\mathcal{J}^L$ ($\operatorname{End}_{\mathcal{J}^R}(J) = \{\mathrm{id}_J\} = \operatorname{End}_{\mathcal{J}^L}(J)$ for every $J \in \mathcal{J}$). With trivial distinguished endomorphisms, the stage homotopy pushout, extensions, Reedy model structure, and Quillen equivalence comparisons hold.

In Lemma A.2.9.20 (p. 842), state the right-sided condition explicitly and replace "$\chi_{\delta,\gamma,\beta}$ is an equivalence" with "$\chi_{\delta,\gamma,\beta}$ is a cofibration".

## Notes

- Related Hub issue: [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852). See also [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881) for Remark A.2.9.10.
- Related Book PRs cited on Hub [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852): [Book #929](https://github.com/higher-category-formalization/higher-topos-theory/pull/929), [Book #1593](https://github.com/higher-category-formalization/higher-topos-theory/pull/1593) (merged), [Book #1382](https://github.com/higher-category-formalization/higher-topos-theory/pull/1382) (merged, corrected stage theorem mounted), and [Book #1958](https://github.com/higher-category-formalization/higher-topos-theory/pull/1958) (mounted: corrected comparison with trivial distinguished endomorphisms and combinatorial counterexample to the literal Remark A.2.9.23, marked refuted).
- Human review status: `pending`.
