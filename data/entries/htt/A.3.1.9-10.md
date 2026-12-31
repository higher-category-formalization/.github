---
id: htt-A.3.1.9-10
work: htt
refs: ["A.3.1.9", "A.3.1.10"]
section: "A.3"
kind: Remark
title: "Enriched right adjoint yields F(S ⊗ X) → S ⊗ FX, not its reverse"
edition: "2017-04-09"
printed_pages: "854–856"
pdf_pages: "872–874"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=872"
hub_issue: 2938
category: ["wrong-direction", "false-claim", "proof-gap"]
severity: statement
status: open
human_review: pending
reviewers: []
---

## Statement

From the prose introducing Remark A.3.1.9 (p. 854, [PDF p. 872](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=872)):

> We wish to study the situation where $G$ (but not $F$) has the structure of an $\mathbf{S}$-enriched functor. Thus, for every triple of objects $X \in \mathcal{C}$, $Y \in \mathcal{D}$, $S \in \mathbf{S}$, we have a canonical map
> $$\begin{aligned}
> \operatorname{Hom}_{\mathcal{C}}(S \otimes X, GY) &\simeq \operatorname{Hom}_{\mathbf{S}}(S, \operatorname{Map}_{\mathcal{C}}(X, GY)) \\
> &\to \operatorname{Hom}_{\mathbf{S}}(S, \operatorname{Map}_{\mathcal{D}}(FX, FGY)) \\
> &\simeq \operatorname{Hom}_{\mathcal{D}}(S \otimes FX, FGY) \\
> &\to \operatorname{Hom}_{\mathcal{D}}(S \otimes FX, Y).
> \end{aligned}$$
> Taking $Y = F(S \otimes X)$ and applying this map to the unit of the adjunction between $F$ and $G$, we obtain a map $S \otimes FX \to F(S \otimes X)$, which we will denote by $\beta_{X,S}$. The collection of maps $\beta_{X,S}$ is simply another way of encoding the data of $G$ as an $\mathbf{S}$-enriched functor. If the maps $\beta_{X,S}$ are isomorphisms, then $F$ is again an $\mathbf{S}$-enriched functor and $(F, G)$ is an adjunction between $\mathbf{S}$-enriched categories. We wish to study an analogous situation where the maps $\beta_{X,S}$ are only assumed to be weak equivalences.

And Remark A.3.1.9 and Proposition A.3.1.10 (p. 855, [PDF p. 873](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=873)):

> **Remark A.3.1.9.** Suppose that $\mathbf{S}$ is the category $\mathcal{S}\mathrm{et}_\Delta$ of simplicial sets with its usual model structure. Then the map $\beta_{X,S}$ is automatically a weak equivalence for every cofibrant object $X \in \mathcal{C}$. To prove this, we consider the collection $\mathcal{K}$ of simplicial sets $S$ such that $\beta_{S,X}$ is an equivalence. It is not difficult to show that $\mathcal{K}$ is closed under weak equivalences, homotopy pushout squares, and coproducts. Since $\Delta^0 \in \mathcal{K}$, we conclude that $\mathcal{K} = \mathcal{S}\mathrm{et}_\Delta$.
>
> **Proposition A.3.1.10.** Let $\mathcal{C}$ and $\mathcal{D}$ be $\mathbf{S}$-enriched model categories. Let
> $$\mathcal{C} \underset{G}{\overset{F}{\rightleftarrows}} \mathcal{D}$$
> be a Quillen adjunction between the underlying model categories.
>
> *Assume that every object of $\mathcal{C}$ is cofibrant, and that the map $\beta_{X,S} : S \otimes F(X) \to F(S \otimes X)$ is a weak equivalence for every pair of cofibrant objects $X \in \mathcal{C}$, $S \in \mathbf{S}$. The following are equivalent:*
>
> (1) *The adjunction $(F, G)$ is a Quillen equivalence.*
> (2) *The restriction of $G$ determines a weak equivalence of $\mathbf{S}$-enriched categories $\mathcal{D}^\circ \to \mathcal{C}^\circ$ (see §A.3.2).*

## Background

When a right adjoint $G : \mathcal{D} \to \mathcal{C}$ is an $\mathbf{S}$-enriched functor, it comes with canonical maps
$$\operatorname{Map}_{\mathcal{D}}(Z, Y) \longrightarrow \operatorname{Map}_{\mathcal{C}}(GZ, GY)$$
for all $Z, Y \in \mathcal{D}$. By contrast, the left adjoint $F : \mathcal{C} \to \mathcal{D}$ is *not* assumed to be $\mathbf{S}$-enriched, so no map $\operatorname{Map}_{\mathcal{C}}(X, GY) \to \operatorname{Map}_{\mathcal{D}}(FX, FGY)$ is supplied.

The genuine enriched mate induced by $G$ is obtained by starting on the $\mathcal{D}$-side and using the unit $\eta_X : X \to GFX$:
$$\begin{aligned}
\operatorname{Hom}_{\mathcal{D}}(S \otimes FX, Y) &\simeq \operatorname{Hom}_{\mathbf{S}}(S, \operatorname{Map}_{\mathcal{D}}(FX, Y)) \\
&\longrightarrow \operatorname{Hom}_{\mathbf{S}}(S, \operatorname{Map}_{\mathcal{C}}(GFX, GY)) \\
&\xrightarrow{\ \eta_X^*\ } \operatorname{Hom}_{\mathbf{S}}(S, \operatorname{Map}_{\mathcal{C}}(X, GY)) \\
&\simeq \operatorname{Hom}_{\mathcal{C}}(S \otimes X, GY) \\
&\simeq \operatorname{Hom}_{\mathcal{D}}(F(S \otimes X), Y).
\end{aligned}$$
By Yoneda (taking $Y = S \otimes FX$ and applying this map to $\mathrm{id}_{S \otimes FX}$), this produces a canonical natural transformation in the **opposite** direction:
$$\alpha_{X,S} : F(S \otimes X) \longrightarrow S \otimes FX.$$
It is the family of maps $\alpha_{X,S}$ (a colax/oplax tensorial strength on $F$) that encodes the $\mathbf{S}$-enrichment of the right adjoint $G$.

## Issue

1. **Invalid construction and reversed mate direction (p. 854):** The displayed chain uses a nonexistent enriched action of $F$, $\operatorname{Map}_{\mathcal{C}}(X, GY) \to \operatorname{Map}_{\mathcal{D}}(FX, FGY)$, instead of the given enriched action of $G$, and therefore produces a map $\beta_{X,S} : S \otimes FX \to F(S \otimes X)$ in the **reverse** direction from the canonical mate $\alpha_{X,S} : F(S \otimes X) \to S \otimes FX$.
2. **Remark A.3.1.9 (p. 855):** Because $\beta_{X,S}$ does not exist from the enrichment of $G$ alone (and the literal natural reverse mate is refuted), Remark A.3.1.9 is false as printed. (Moreover, the subscript order flips from $\beta_{X,S}$ to $\beta_{S,X}$ in the second sentence.) Note that for the *correct* mate $\alpha_{X,S} : F(S \otimes X) \to S \otimes FX$, the left adjoint $F$ preserves colimits and homotopy pushouts, so the argument that $\mathcal{K} = \{S : \alpha_{X,S} \text{ is a weak equivalence}\}$ is closed under weak equivalences, homotopy pushout squares, and coproducts actually works!
3. **Proposition A.3.1.10 (pp. 855–856):** The hypothesis states $\beta_{X,S} : S \otimes F(X) \to F(S \otimes X)$, but the proof on p. 856 actually writes
   $$i'_S : \operatorname{Map}_{\mathrm{h}\mathcal{D}}(F(X') \otimes S, Y) \to \operatorname{Map}_{\mathrm{h}\mathcal{C}}(X' \otimes S, G(Y)) = \operatorname{Map}_{\mathrm{h}\mathcal{D}}(F(X' \otimes S), Y),$$
   which is precomposition with the **true** mate $\alpha_{X',S} : F(X' \otimes S) \to F(X') \otimes S$ (even though the proof still labels it $\beta_{X',S}$).

## Proposed Correction

Replace the displayed chain on p. 854 with the Yoneda chain using the $\mathbf{S}$-enrichment of $G$ and the unit $X \to GFX$ (shown in **Background** above), obtaining the canonical mate $\alpha_{X,S} : F(S \otimes X) \to S \otimes FX$. Replace $\beta_{X,S} : S \otimes FX \to F(S \otimes X)$ by $\alpha_{X,S} : F(S \otimes X) \to S \otimes FX$ throughout Remark A.3.1.9 (also fixing $\beta_{S,X}$ to $\alpha_{X,S}$) and Proposition A.3.1.10 (and its proof on p. 856).

## Notes

- Related Hub issue: [#2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938).
- Mounted formalization: [Book #2265](https://github.com/higher-category-formalization/higher-topos-theory/pull/2265) refutes the printed enrichment construction and literal natural reverse mate using $\mathrm{Pos}$ and $\mathrm{Sd} \dashv \mathrm{Ex}$; Remark A.3.1.9 is marked refuted, while Proposition A.3.1.10 remains planned.
- Per Hub [#2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938), an independent one-edge-circle example also rules out even a pointwise reverse weak equivalence (it fails the printed premise and does not refute the conditional biconditional), and a graded-vector-space example shows that an independently chosen reverse isomorphism is insufficient unless compatible with the specified enriched functor $G$.
- Human review status: `pending`.
