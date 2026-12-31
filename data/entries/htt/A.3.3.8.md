---
id: htt-A.3.3.8
work: htt
refs: ["A.3.3.8"]
section: "A.3"
kind: Proposition
title: "Swapped C and C' throughout the proof"
edition: "2017-04-09"
printed_pages: "872–873"
pdf_pages: "890–891"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=890"
hub_issue: 3361
category: ["wrong-index", "typo"]
severity: proof
status: open
human_review: pending
reviewers: []
---

## Statement

From the proof of **Proposition A.3.3.8** (pp. 872–873), for an equivalence $f : \mathcal{C} \to \mathcal{C}'$ of small $\mathbf{S}$-enriched categories:

> ($*$) For every pair of objects $C, D \in \mathcal{C}'$, the map
> $$\operatorname{Map}_{\mathcal{C}'}(C, D) \to \operatorname{Map}_{\mathcal{C}}(f(C), f(D))$$
> is a cofibration in $\mathbf{S}$.

And later on p. 872:

> ... it will suffice to show that each of the generating cofibrations $\mathcal{F}^C_A \to \mathcal{F}^C_{A'}$ is good, where $C \in \mathcal{C}'$ and $j : A \to A'$ is a cofibration in $\mathbf{A}$. Unwinding the definitions, we must show that for each $D \in \mathcal{C}'$ the induced map
> $$(A' \otimes \operatorname{Map}_{\mathcal{C}'}(C, D)) \coprod_{A \otimes \operatorname{Map}_{\mathcal{C}'}(C, D)} (A \otimes \operatorname{Map}_{\mathcal{C}}(f(C), f(D))) \xrightarrow{\theta} A' \otimes \operatorname{Map}_{\mathcal{C}}(f(C), f(D))$$
> is a trivial cofibration.

And on p. 873:

> First, choose a trivial cofibration $g : \mathcal{C} \to \mathcal{C}''$, where $\mathcal{C}''$ is fibrant. Then $g$ satisfies ($*$), so $g_!$ is a Quillen equivalence. By a two-out-of-three argument, we see that $f_!$ is a Quillen equivalence if and only if $(g \circ f)_!$ is a Quillen equivalence. Replacing $\mathcal{C}$ by $\mathcal{C}''$, we may reduce to the case where $\mathcal{C}$ is itself fibrant.
>
> Choose a cofibration $j : \mathcal{C} \coprod \mathcal{C}' \to \mathcal{D}$, where $\mathcal{D}$ is fibrant and equivalent to the final object of $\mathcal{C}\mathrm{at}_{\mathbf{S}}$. Then $f$ factors as a composition
> $$\mathcal{C}' \xrightarrow{f'} \mathcal{C} \times \mathcal{D} \xrightarrow{f''} \mathcal{C}.$$
> Since $\mathcal{C}$ and $\mathcal{D}$ are fibrant, the product $\mathcal{C} \times \mathcal{D}$ is equivalent to $\mathcal{C}$. Moreover, the map $f''$ admits a section $s : \mathcal{C} \to \mathcal{C} \times \mathcal{D}$. ...
>
> We first show that $f'$ satisfies ($*$). Fix a pair of objects $X, Y \in \mathcal{C}'$. Then $f'$ induces the composite map
> $$\operatorname{Map}_{\mathcal{C}'}(X, Y) \xrightarrow{u} \operatorname{Map}_{\mathcal{C}}(fX, fY) \times \operatorname{Map}_{\mathcal{C}'}(X, Y) \xrightarrow{u'} \operatorname{Map}_{\mathcal{C}}(fX, fY) \times \operatorname{Map}_{\mathcal{D}}(jX, jY) \simeq \operatorname{Map}_{\mathcal{C} \times \mathcal{D}}(f'X, f'Y).$$
> ...
> The proof that $s$ satisfies ($*$) is similar: for every pair of objects $U, V \in \mathcal{C}$, the map
> $$\operatorname{Map}_{\mathcal{C}}(U, V) \to \operatorname{Map}_{\mathcal{C} \times \mathcal{D}}(sU, sV) \simeq \operatorname{Map}_{\mathcal{C}}(U, V) \times \operatorname{Map}_{\mathcal{D}}(jU, jV)$$
> is a monomorphism since it admits a left inverse and is therefore a cofibration.

## Background

The statement of Proposition A.3.3.8 fixes $f : \mathcal{C} \to \mathcal{C}'$. Consequently:

- $f$ sends objects $C, D \in \mathcal{C}$ to $f(C), f(D) \in \mathcal{C}'$ and induces maps $\operatorname{Map}_{\mathcal{C}}(C, D) \to \operatorname{Map}_{\mathcal{C}'}(f(C), f(D))$.
- Generating projective cofibrations $\mathcal{F}^C_A \to \mathcal{F}^C_{A'}$ in $\mathbf{A}^{\mathcal{C}}$ are indexed by $C \in \mathcal{C}$, and goodness is checked pointwise at $D \in \mathcal{C}$.
- Because $f_! \mathcal{F}^C_A \cong \mathcal{F}^{f(C)}_A$ in $\mathbf{A}^{\mathcal{C}'}$, evaluating $f^* f_! \mathcal{F}^C_A$ at $D \in \mathcal{C}$ yields $A \otimes \operatorname{Map}_{\mathcal{C}'}(f(C), f(D))$.
- To compose $g \circ f$ with $f : \mathcal{C} \to \mathcal{C}'$, the auxiliary trivial cofibration $g$ must have domain $\mathcal{C}'$, not $\mathcal{C}$.

## Issue

The proof consistently reverses the roles of $\mathcal{C}$ and $\mathcal{C}'$ in condition ($*$), in the test map $\theta$, and throughout the general-case reduction on p. 873, making the expressions $f(C)$, $g \circ f$, and the factorization $\mathcal{C}' \to \mathcal{C} \times \mathcal{D} \to \mathcal{C}$ ill-typed against $f : \mathcal{C} \to \mathcal{C}'$.

(The paragraph asserting that $K \to K'$ for $K, K' : \mathcal{C}' \to \mathbf{A}$ is a weak equivalence iff $f^*K \to f^*K'$ is a weak equivalence already uses the correct roles of $\mathcal{C}$ and $\mathcal{C}'$.)

## Proposed Correction

Interchange $\mathcal{C}$ and $\mathcal{C}'$ in all affected lines so that they match $f : \mathcal{C} \to \mathcal{C}'$:

- In ($*$): for every pair $C, D \in \mathcal{C}$, the map $\operatorname{Map}_{\mathcal{C}}(C, D) \to \operatorname{Map}_{\mathcal{C}'}(f(C), f(D))$ is a cofibration in $\mathbf{S}$.
- In the generating-cofibration check: take $C, D \in \mathcal{C}$, so that $\theta$ is
  $$(A' \otimes \operatorname{Map}_{\mathcal{C}}(C, D)) \coprod_{A \otimes \operatorname{Map}_{\mathcal{C}}(C, D)} (A \otimes \operatorname{Map}_{\mathcal{C}'}(f(C), f(D))) \xrightarrow{\theta} A' \otimes \operatorname{Map}_{\mathcal{C}'}(f(C), f(D)).$$
- On p. 873: choose a trivial cofibration $g : \mathcal{C}' \to \mathcal{C}''$ with $\mathcal{C}''$ fibrant, reducing to the case where $\mathcal{C}'$ is fibrant; then factor $f$ as
  $$\mathcal{C} \xrightarrow{f'} \mathcal{C}' \times \mathcal{D} \xrightarrow{f''} \mathcal{C}'$$
  with section $s : \mathcal{C}' \to \mathcal{C}' \times \mathcal{D}$, take $X, Y \in \mathcal{C}$ in the verification for $f'$ (swapping $\mathcal{C}$ and $\mathcal{C}'$ in the displayed composite), and take $U, V \in \mathcal{C}'$ in the verification for $s$ (swapping $\mathcal{C}$ and $\mathcal{C}'$ in the displayed map).

## Notes

- Related Hub issue: [#3361](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3361).
- The statement of Proposition A.3.3.8 is unaffected.
