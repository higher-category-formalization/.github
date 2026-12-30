---
id: htt-A.3.7.1
work: htt
refs: ["A.3.7.1"]
section: "A.3"
kind: Lemma
title: "Swapped pushout subscript in the proof (A ⨿_{A'} Y, not A' ⨿_A Y)"
edition: "2017-04-09"
printed_pages: "906–908"
pdf_pages: "924–926"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=926"
hub_issue: 3069
category: ["typo", "wrong-index"]
severity: proof
status: open
human_review: pending
reviewers: []
---

## Statement

From the proof of **Lemma A.3.7.1** (p. 908), given the trivial fibration $f : A' \to A$ and the cofibration $u : A' \to Y$:

> Choose a trivial cofibration $A' \coprod_A Y \to Z$, where $Z$ is fibrant. We observe that the map $Y \to A' \coprod_A Y$ is the pushout of a weak equivalence by a cofibration and therefore a weak equivalence (since $\mathbf{A}$ is left proper). It follows that the map $Y \to Z$ is a weak equivalence between fibrant objects of $\mathbf{A}$.

## Issue

The two given morphisms share the domain $A'$, not $A$: they are the trivial fibration $f : A' \to A$ (chosen on p. 906) and the cofibration $u : A' \to Y$ (chosen on p. 907). Therefore the pushout along the span $A \xleftarrow{f} A' \xrightarrow{u} Y$ is **$A \coprod_{A'} Y$**, not $A' \coprod_A Y$. (Using $A \coprod_{A'} Y$ also matches the concluding sentence of the proof, where the composite $t'' : A' \xrightarrow{u} Y \to Z$ factors through $A$ via $A' \xrightarrow{f} A \to A \coprod_{A'} Y \to Z$.)

## Proposed Correction

Replace both occurrences of $A' \coprod_A Y$ on p. 908 with $A \coprod_{A'} Y$:

> Choose a trivial cofibration $A \coprod_{A'} Y \to Z$, where $Z$ is fibrant. We observe that the map $Y \to A \coprod_{A'} Y$ is the pushout of a weak equivalence by a cofibration and therefore a weak equivalence (since $\mathbf{A}$ is left proper).

## Notes

- Related Hub issue: [#3069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3069).
- The statement of Lemma A.3.7.1 is unaffected.
