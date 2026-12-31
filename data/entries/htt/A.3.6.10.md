---
id: htt-A.3.6.10
work: htt
refs: ["A.3.6.10"]
section: "A.3"
kind: Proposition
title: "Repeated [P] instead of [X] in the final Hom target"
edition: "2017-04-09"
printed_pages: "900"
pdf_pages: "918"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=918"
hub_issue: 3091
category: ["typo"]
severity: proof
status: open
human_review: pending
reviewers: []
---

## Statement

From the proof of **Proposition A.3.6.10** (p. 900), for a standard diagram $Z \times Y \xleftarrow{p} P \to X$:

> First suppose that $(ii)$ is satisfied. We wish to show that for every object $[W] \in \mathrm{h}\mathbf{A}$, the composition
> $$\begin{aligned}
> \operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W], [Z]) &\to \operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W] \times [Y], [Z] \times [Y]) \\
> &\simeq \operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W] \times [Y], [P]) \\
> &\to \operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W] \times [Y], [P])
> \end{aligned}$$
> is bijective.

## Issue

The final term repeats $[P]$ instead of $[X]$. The last arrow is postcomposition with the second leg $P \to X$ of the standard diagram, and the condition that $Z$ be a weak exponential of $X$ by $Y$ asks that the composite $\operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W], [Z]) \to \operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W] \times [Y], [X])$ be bijective.

## Proposed Correction

Replace the final $\operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W] \times [Y], [P])$ by $\operatorname{Hom}_{\mathrm{h}\mathbf{A}}([W] \times [Y], [X])$.

## Notes

- Related Hub issue: [#3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091).
- The statement of Proposition A.3.6.10 is unaffected.
