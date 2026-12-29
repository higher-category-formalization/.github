---
id: htt-A.2.6.9
work: htt
refs: ["A.2.6.9"]
section: "A.2"
kind: Lemma
title: "Missing 'good' and wrong arrow label in observations (ii)–(iii)"
edition: "2017-04-09"
printed_pages: "822–823"
pdf_pages: "840–841"
source_url: "https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=840"
hub_issue: 2910
category: ["typo", "missing-word"]
severity: proof
status: open
human_review: pending
reviewers: []
---

## Statement

From the proof of Lemma A.2.6.9 (p. 822):

> We now make the following observations:
>
> *(i)* Given an increasing transfinite sequence of good subsets $\{A_\gamma\}_{\gamma < \beta}$, the union $\bigcup A_\gamma$ is good. This follows from the assumption that $C \cap W$ is weakly saturated.
>
> *(ii)* Let $B \subseteq A$ be good and let $B_0 \subseteq B$ be $\tau$-small. Then there exists a $\tau$-small subset $B' \subseteq B$ containing $B_0$. This follows from our assumption that $W$ satisfies condition $(2'_\tau)$ of Proposition A.2.6.5.
>
> *(iii)* Suppose that $B, B' \subseteq A$ are such that $B$, $B'$, and $B \cap B'$ are good. Then $B \cup B'$ is good. To prove this, we consider the pushout diagram
> $$\begin{array}{ccc} Y_{B \cap B'} & \longrightarrow & Y_B \\ \downarrow & & \downarrow \\ Y_{B'} & \longrightarrow & Y_{B \cup B'}. \end{array}$$
> Every morphism in this diagram belongs to $C$ (Lemma A.1.5.6), and the upper horizontal map belongs to $W$ by virtue of assumption (4). Since $C \cap W$ is stable under pushouts, we conclude that the lower vertical map belongs to $W$. Assumption (4) now implies that the composite map $X \to Y_{B'} \to Y_{B \cup B'}$ belongs to $W$, as desired.

## Issue

There are two minor proof slips on p. 822; the statement of Lemma A.2.6.9 is unaffected:

1. In observation *(ii)*, the word **good** is omitted before "subset $B' \subseteq B$". Without it, the claim is trivial (take $B' = B_0$) and does not use condition $(2'_\tau)$ of Proposition A.2.6.5. On p. 823, the proof of claim $(*)$ invokes *(ii)* to choose "any $\tau$-small **good** subset" of $A$ and of $A'$.
2. In observation *(iii)*, the sentence "we conclude that the lower vertical map belongs to $W$" names the wrong edge of the pushout square (and calls a horizontal map "vertical"). The pushout of the upper horizontal map $Y_{B \cap B'} \to Y_B$ is the **bottom horizontal** map $Y_{B'} \to Y_{B \cup B'}$, which is indeed the second factor of the composite $X \to Y_{B'} \to Y_{B \cup B'}$ invoked in the next sentence.

## Proposed Correction

- In observation *(ii)*: "Then there exists a $\tau$-small **good** subset $B' \subseteq B$ containing $B_0$."
- In observation *(iii)*: "Since $C \cap W$ is stable under pushouts, we conclude that the **lower horizontal** map belongs to $W$." (Equivalently, "the bottom horizontal map $Y_{B'} \to Y_{B \cup B'}$ belongs to $W$.")

## Notes

- Related Hub issue: [#2910](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2910).
- Human review status: `pending`.
