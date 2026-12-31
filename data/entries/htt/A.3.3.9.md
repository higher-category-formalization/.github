---
id: htt-A.3.3.9
work: htt
refs: ["A.3.3.9"]
section: "A.3"
kind: Proposition
title: "Retract closure in the proof via left Kan extensions and Beck–Chevalley mates"
edition: "2017-04-09"
printed_pages: "873–875"
pdf_pages: "891–893"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=892"
hub_issue: 2868
category: ["proof-gap", "typo"]
severity: proof
status: open
human_review: pending
reviewers: []
---

## Statement

> **Proposition A.3.3.9.** Let $\mathbf{S}$ be an excellent model category and let $f : \mathcal{C} \to \mathcal{C}'$ be a cofibration of small $\mathbf{S}$-enriched categories. Then
>
> (1) For every combinatorial $\mathbf{S}$-enriched model category $\mathbf{A}$, the pullback map $f^* : \mathbf{A}^{\mathcal{C}'} \to \mathbf{A}^{\mathcal{C}}$ preserves projective cofibrations.
>
> (2) For every projectively cofibrant object $F \in \mathbf{S}^{\mathcal{C}}$, the unit map $F \to f^* f_! F$ is a projective cofibration.

From the opening sentence of the proof (p. 874):

> *Proof of Proposition A.3.3.9.* The collection of $\mathbf{S}$-enriched functors $f$ which satisfy (1) and (2) is clearly closed under the formation of retracts.

## Background

Suppose $f : \mathcal{C} \to \mathcal{C}'$ is a retract of $g : \mathcal{D} \to \mathcal{D}'$ in the arrow category of small $\mathbf{S}$-enriched categories, given by commutative squares with $g i = i' f$, $f r = r' g$, $r i = \operatorname{id}_{\mathcal{C}}$, and $r' i' = \operatorname{id}_{\mathcal{C}'}$.

The functoriality of restriction $f \mapsto f^*$ is contravariant: we have $f^* = i^* \circ g^* \circ (r')^*$. However, for an arbitrary functor $h$, the restriction functor $h^*$ need **not** preserve projective cofibrations (unlike the left Kan extension $h_!$, which is always left Quillen for the projective model structure). Therefore, one cannot deduce (1) or (2) for $f$ from $g$ merely by applying raw restriction along $i$ and $r'$.

## Issue

The proof dismisses retract closure as "clearly" true without supplying the argument needed to exhibit $f^*$ (and the unit $\eta_f : F \to f^* f_! F$) as a retract using only **left Quillen** functors alongside $g^*$ (and $\eta_g$).

(Minor typos also appear in the proof: on p. 874, "$f^*$ is a projective cofibration" should be "$f^*(\alpha)$ is a projective cofibration" and "projective cofibration in $\mathbf{S}$" should be "projective cofibration in $\mathbf{A}^{\mathcal{C}}$"; on p. 875, "Since $F$ is bijective on objects" should be "Since $f$ is bijective on objects," and in the final line "$f_C \to f^* f_! F_C$" should be "$F_C \to f^* f_! F_C$.")

## Proposed Correction

Replace the unproved assertion of retract closure with the **Beck–Chevalley retract argument** using the left Kan extensions $i_!, i'_!, r_!, r'_!$:

- From $g i = i' f$ and $f r = r' g$, form the Beck–Chevalley mates
  $$m_1 : i_! f^* \longrightarrow g^* i'_! \qquad\text{and}\qquad m_2 : r_! g^* \longrightarrow f^* r'_!.$$
  Define $s = r_!(m_1) : f^* \cong r_! i_! f^* \to r_! g^* i'_!$ and $t = m_2 \circ i'_! : r_! g^* i'_! \to f^* r'_! i'_! \cong f^*$. Passing to adjoints under $r_! i_! \dashv i^* r^* = \operatorname{id}$, the composite $t \circ s$ corresponds to
  $$f^* \xrightarrow{f^* \eta_{i'}} f^* (i')^* i'_! \xrightarrow{f^* (i')^* \eta_{r'} i'_!} f^* (i')^* (r')^* r'_! i'_! \cong f^*,$$
  which is $\operatorname{id}_{f^*}$ by functoriality of the adjunction unit for $r' i' = \operatorname{id}_{\mathcal{C}'}$. Thus $f^*$ is a retract of $r_! \circ g^* \circ i'_!$.
- **For (1):** Since $i'_!$ and $r_!$ are left Quillen functors for the projective model structures, $r_! \circ g^* \circ i'_!$ preserves projective cofibrations whenever $g^*$ does; hence so does its retract $f^*$.
- **For (2):** For any projectively cofibrant $F \in \mathbf{S}^{\mathcal{C}}$, the object $i_! F \in \mathbf{S}^{\mathcal{D}}$ is projectively cofibrant. Under the identification $g_! i_! F \cong i'_! f_! F$, checking adjoints shows that $s_{f_! F} \circ \eta_f(F) = r_!(\eta_g(i_! F))$ (since $(i^* \eta_g i_!) \circ \eta_i = \eta_{gi} = \eta_{i'f} = (f^* \eta_{i'} f_!) \circ \eta_f$). Together with $t_{f_! F} \circ s_{f_! F} = \operatorname{id}$, this exhibits $\eta_f(F)$ as a retract of $r_!(\eta_g(i_! F))$. Because $r_!$ preserves projective cofibrations, $\eta_f(F)$ is a projective cofibration whenever $\eta_g(i_! F)$ is.

## Notes

- Related Hub issue: [#2868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2868).
- The statement of Proposition A.3.3.9 is unaffected.
