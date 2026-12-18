# Findings from Formalization

Where does a formal proof diverge from the argument on paper? This page collects counterexamples, differences between source editions, extra assumptions in our translations and tests of the Rzk checker. Follow the links to inspect the proofs, examples and recorded test results.

[Statements and proofs](#statements-and-proofs) · [Extra assumptions](#extra-assumptions-in-our-proofs) · [Rzk checker behavior](#rzk-checker-behavior) · [Open questions](#open-questions) · [Issue index](#issue-index)

## Statements and proofs

References to the IAS edition of [Jacob Lurie’s *Higher Topos Theory* (HTT)](https://www.math.ias.edu/~lurie/papers/HTT.pdf) use the April 9, 2017 PDF. We identify the separate TeX transcription where relevant.

| Source | What changes | Evidence |
| --- | --- | --- |
| [HTT 2.1.2.11, IAS](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=83) | Let $s$ be a section of $p$. Even over a point, a homotopy over the base from $s \circ p$ to the identity need not imply that $s$ is left anodyne. Requiring the homotopy to fix the section throughout the interval suffices. | **Checked in Lean** · [Counterexample](https://github.com/higher-category-formalization/higher-topos-theory/blob/0486af503fe2a06e676410ea7d1ad8bdc2ca0744/HigherToposTheory/Chapter2/SectionHomotopies.lean#L268-L276) and [corrected theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/0486af503fe2a06e676410ea7d1ad8bdc2ca0744/HigherToposTheory/Chapter2/SectionHomotopies.lean#L62-L67) |
| [HTT 2.4.1.7, TeX transcription](https://github.com/mjdonovan/HTT/blob/38bec533b6c3f80180a4d33425dd329e21602a67/chap2sec4-cartfib.tex#L105-L133) | For an inner fibration over an arbitrary simplicial set, the second and long edges of a triangle can be Cartesian while the first is not. Cancellation holds over a quasicategory. | **Checked in Lean** · [Counterexample](https://github.com/higher-category-formalization/lean-formalizations/pull/381) and [quasicategory case](https://github.com/higher-category-formalization/lean-formalizations/pull/399) |
| [HTT 1.1.5.9, IAS](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=41) | Adjoin a top element $\infty$ to the natural numbers. Allowing every chain from $0$ to $\infty$ gives uncountably many vertices. The actual mapping simplicial set has only countably many. The proposed correction uses **finite** chains. | **Proposed correction** · [Counting argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781) and [stronger obstruction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781#issuecomment-7684716403), both informal |
| [Riehl–Shulman, Proposition 8.13, v5](https://arxiv.org/pdf/1705.07442v5#page=40) | In the converse, covariance of $\mathrm{hom}(a,-)$ at one isolated point cannot detect missing composites elsewhere. The Rzk proof takes a witness for **every** starting point $a$. | **Quantifier clarification** · [Model example](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1421) and [Rzk declaration](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/simplicial-hott/08-covariant.rzk.md#L1078-L1115) |

### Proof details and edition differences

These reports concern a step in a proof or the wording of a particular edition. The linked issues explain which version was checked.

- **IAS proof steps.** The [relative lifting citation in 1.2.4.3](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/633), [fiber index in 2.2.3.7](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306), [fibration direction in 2.2.3.14](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289), [use of essential surjectivity in 2.4.4.5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/626) and [restriction maps in 2.4.5.1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/615) leave the theorem statements unchanged.
- **TeX transcription.** In [2.1.2.5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312#issuecomment-7619376253), the IAS edition already includes the anodyne hypothesis omitted in the transcription. In [2.2.4.1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1037#issuecomment-7649314873), the IAS proof consistently evaluates at $x$. In [2.2.5.2](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1499), the pinned TeX transcript describes the cubical inclusion $K \subseteq (\Delta^1)^{n-1}$ as a trivial fibration of simplicial sets; comparison with the April 9, 2017 IAS PDF remains unverified.
- **Other cited sources.** [Cisinski–Cnossen–Walde, *Synthetic Category Theory* I, Theorem 13.4.5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1535) needs clarification of why presheaf restriction preserves colimits in the proof of (i) $\Rightarrow$ (ii). [Nima Rasekh, *Yoneda Lemma for Simplicial Spaces*, arXiv:1711.03160v3, p. 31](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1543) has an endpoint discrepancy in the undercategory projection before Theorem 3.44.

[All source reports, including closed issues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue%20label%3Asource%3Aerratum) · [HTT source ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv)

## Extra assumptions in our proofs

A proof can typecheck while leaving open how to obtain its inputs from the cited hypotheses. The [Rzk library audit](https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/FORMALIZATIONS.md#L6-L23) records these results as **conditional**.

| Result | What the formalization uses | What remains to compare |
| --- | --- | --- |
| Pointwise Kan extensions | A family of chosen limits or colimits varying with the diagram and the point | Derive the adjoints from the source’s completeness or cocompleteness assumptions. |
| Quillen’s Theorem A | Both implications between internal predicates | Relate both sides to the source’s flat functors, diagrams and points. |
| Quillen’s Theorem B | A coherent family or a small classifier | Construct the required input from equivalences on transitions. |

The [reviewed source comparisons and repair plans](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1537) for [#1391](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1391) (pointwise Kan extensions) and [#1392](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392) (Quillen A) are integrated in [Track 01](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/5e3bd098592cf50ea046d9dd3c9ae275b51b9b32/okf/blueprint/01-infty-categories-basics.md#kan-extensions-and-quillen-a-in-the-synthetic-model). The Phase I [directed type theory research draft](https://github.com/higher-category-formalization/directed-type-theory/blob/d36f28c4e744366afa0c44ad5587cbf463645d75/okf/research/00-program/integrated.md) proposes a paper construction assembling pointwise comma limits into a coherent right Kan extension on eligible diagrams without a chosen family of cones ([#1530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1530#issuecomment-7701626182)). Independent mathematical audit ([#1561](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1561)), repository boundary mapping ([#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563)) and Lean formalization remain open, and the Rzk-syntax recovery of that construction as well as Quillen A ([#1392](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1392)) and Quillen B remain separate.

[Source audit and follow-up work](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387) · [Directed type theory program](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1530)

## Rzk checker behavior

The [comparison runs](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/682#issuecomment-7638456687) used identical inputs with [Rzk v0.11.4](https://github.com/rzk-lang/rzk/tree/fbd8b2676c1aeabdad4ec3fc4df8b0948218584a) and [revision `575d5954`](https://github.com/rzk-lang/rzk/tree/575d5954fec92e539f05511b2c7c1c9c3bc1ddf1). The first four rows use `--rstt-safe=off`. The upstream changes cover [conversion](https://github.com/rzk-lang/rzk/pull/377) and [modal checking](https://github.com/rzk-lang/rzk/pull/378).

| Test input | v0.11.4 | `575d5954` |
| --- | --- | --- |
| One-way restriction forgetting used as equality at an identity endpoint or a lambda boundary | Accepted both | Rejected both |
| Valid function conversion under a restricted domain | Rejected | Accepted |
| Modal match on a recursive datatype | Accepted | Rejected |
| Sharp disjunction with insufficient branch coverage | Accepted | Rejected |
| Hurkens’ paradox with `--rstt-safe=off` | Accepted | Accepted |
| The same file with `--rstt-safe=error` | Rejected | Rejected |

The Hurkens example isolates the effect of the safety setting. These runs establish how the checkers treated specific files. Proving soundness for the language is a [separate goal](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/530).

[Reproduce the regression tests](https://github.com/higher-category-formalization/rzk-lean-core/blob/98c3642e1250833bd02a6423b7c592ef5b17becf/tests/soundness/README.md) · [Library comparison and performance follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/760#issuecomment-7636701638)

## Open questions

**Can pointwise choices always give a natural section?** Consider the horizontal interval with a constant discrete two-point family. Prescribe different values at its endpoints. One can choose values point by point, but a section would have to carry the interval edge to an edge between distinct points in a discrete space.

The [model audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094) identifies a **conditional obstruction** to unrestricted pointwise trace realization. The existing soundness theorem retains its stated hypotheses.

- ~~Applying it to the concrete Reedy model still requires a semantic substitution and a comparison from interpreted sections to sections of the boundary restriction.~~ **Checked in Lean (bounded two-point interval example)** — Lean proofs now rule out a global section for distinct endpoint values while proving that evaluation, forgetting and weakened `recOr` respect substitution and boundary computation on arbitrary face tests ([IntervalObstruction](https://github.com/higher-category-formalization/rzk-lean-core/blob/c925cef92e1a8eea96d21f47f8c32904d9340b3b/Bridge/RzkBridge/IntervalObstruction.lean), [IntervalCoercion](https://github.com/higher-category-formalization/rzk-lean-core/blob/c925cef92e1a8eea96d21f47f8c32904d9340b3b/Bridge/RzkBridge/IntervalCoercion.lean), [Hub #1517](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1517)).
- ~~Guarded horizontal shape products and their matching two-color negative control on ordinal Reedy displays.~~ **Checked in Lean** ([OrdinalShapeProduct](https://github.com/higher-category-formalization/rzk-lean-core/blob/47f5a6c5d4cfbf0b19ec96b03f6692fe2bda4531/Bridge/RzkBridge/OrdinalShapeProduct.lean), [Hub #1568](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1568)).
- ~~Unit family and vertical path identity displays on ordinal Reedy displays.~~ **Checked in Lean** ([OrdinalIdentity](https://github.com/higher-category-formalization/rzk-lean-core/blob/ae04f00701057420285d0bc5e8beabe90e35fbe5/Bridge/RzkBridge/OrdinalIdentity.lean), [Hub #1570](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/1570)).
- **Still open:** strictly stable based path elimination (`J`) via the generic triple ([#1566](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1566)), replacing pointwise trace realization with a direct compatible-section soundness induction ([#1560](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1560), [#703](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/703)), and independently auditing and formalizing the extended directed-type-theory research program — including coherent representable assembly, general dependent modal locks and sharp operations ([#1530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1530), [#1561](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1561), [#1563](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1563)).

[Open mathematical and metatheoretic problems](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/open-problems/index.md)

## Issue index

This index includes open and closed public reports across the organization. The daily check looks for `source:erratum` and selected phrases in issue titles. It proposes changes for review. The explanations above are maintained separately.

**Lean checked** links to a formal proof. **Regression tested** links to a specific checker test. **Unverified** means the index records neither for that report, even if the issue is closed. [How reports are selected and verified](../scripts/README.md)

<!-- findings:start -->

| Issue | Topic | Report | Evidence |
| --- | --- | --- | --- |
| [Hub #2159](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2159) | Source correction | `Lemma 2.4.6.2 refers to the filler before it is introduced` | Unverified |
| [Hub #2123](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2123) | Source correction | `Correct the targets in 2.4.7.7 and 2.4.7.8 (IAS p. 141)` | Unverified |
| [Hub #2106](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2106) | Source correction | `Proposition 5.3.3.3 uses a cofinal map into I` | Unverified |
| [Hub #2103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2103) | Source correction | `Lemma 2.4.4.8 uses initiality in the pullback total space` | Unverified |
| [Hub #2091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2091) | Source correction | `Fix the functor formula for the relative fat undercategory (4.2.2.1)` | Unverified |
| [Hub #2089](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2089) | Counterexample | `Adopt the corrected initial-fiber statement and counterexample for HTT 5.3.2.6` | Unverified |
| [Hub #2069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2069) | Source correction | `Lemma 3.2.2.9: use the whole last edge in the second pushout` | Unverified |
| [Hub #2065](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2065) | Counterexample | `Formalize a finite counterexample to the global Cartesian criterion (HTT 2.4.2.12)` | Unverified |
| [Hub #2033](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2033) | Source correction | `The filtration in the proof of Lemma 4.2.2.3 is not by horn pushouts for n ≥ 2` | Unverified |
| [Hub #2024](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2024) | Source correction | `The proof of Proposition 4.2.1.6 puts the left anodyne inclusion in the wrong join factor` | Unverified |
| [Hub #1974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1974) | Source correction | `The induction step in the proof of Lemma 5.3.1.14 treats an attaching map as an inclusion` | Unverified |
| [Hub #1956](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956) | Source correction | `The initial fiber in Lemma 5.3.2.6 need not be Kan` | Unverified |
| [Hub #1955](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1955) | Counterexample | `Filtered initial fibers of Cartesian fibrations and the Kan counterexample (HTT 5.3.2.6)` | Unverified |
| [Hub #1908](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1908) | Source correction | `The section-space restriction arrows on p. 141 have reversed variance` | Unverified |
| [Hub #1869](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1869) | Source correction | `Read D × C for C × D in HTT Proposition 2.4.7.10; its proof's filtration fails for n ≥ 2` | Unverified |
| [Hub #1847](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1847) | Source correction | `HTT Proposition 3.1.1.5 proof: for n = 1 the marked prism is not a pushout of the flat prism` | Unverified |
| [Hub #1833](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1833) | Source correction | `rzk-shott I-detects-discreteness (GWB Axiom 6) uses unpointed Equiv A (𝕀 → A), refuted by colim F^n L` | Unverified |
| [Hub #1831](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1831) | Source correction | `HTT Proposition 2.3.4.5 proof cites conditions (2) and (3) of Definition 2.3.4.1, meaning (1) and (2)` | Unverified |
| [Hub #1827](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1827) | Source correction | `HTT Lemma 2.3.3.6 proof: Δ^{1,2}×Δⁿ should be Δ^{0,2}×Δⁿ, and the target of H should be Δ²×Δⁿ` | Unverified |
| [Hub #1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805) | Source correction | `HTT Proposition 2.4.1.8 proof: Δ^{m+1} for Δ^{n+1}, and K × Δ¹ for K × {0}` | Unverified |
| [Hub #1789](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789) | Source correction | `Read S for T in HTT Definition 2.4.7.2 and the proof of Lemma 2.4.7.5` | Unverified |
| [Hub #1786](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786) | Source correction | `Cite 2.4.1.7 and 2.4.2.7 rather than 2.4.2.8 in HTT Remarks 2.4.2.13 and 2.4.2.14` | Unverified |
| [Hub #1785](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1785) | Source correction | `Read r for p in three places of the proof of HTT Proposition 2.4.2.11` | Unverified |
| [Hub #1730](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1730) | Source correction | `Use σ = s₀(ē), not s₁(ē), as the vertex of D_{/ē} before HTT Proposition 2.4.4.2` | Unverified |
| [Hub #1543](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1543) | Source correction | `Clarify which endpoint the undercategory projection uses before Rasekh Theorem 3.44` | Unverified |
| [Hub #1535](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1535) | Source correction | `Clarify why presheaf restriction preserves colimits in CCW Theorem 13.4.5` | Unverified |
| [Hub #1499](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1499) | Source correction | `Record the cubical inclusion wording in the pinned HTT 2.2.5.2 transcript` | Unverified |
| [Hub #1421](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1421) | Source correction | `Clarify the starting-point quantifier in Riehl–Shulman v5 Proposition 8.13` | Unverified |
| [Hub #1306](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306) | Source correction | `Correct the deformation retract fiber index in the IAS proof of HTT Lemma 2.2.3.7` | Unverified |
| [Hub #1289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289) | Source correction | `Correct the fibration direction in the IAS proof of HTT Corollary 2.2.3.14` | Unverified |
| [Hub #1037](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1037) | Source correction | `Check the intermediate evaluation point in the pinned TeX proof of HTT 2.2.4.1` | Unverified |
| [Hub #781](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781) | Source correction | `Example 1.1.5.9 needs finite chains for the literal hom identification` | Unverified |
| [Hub #722](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/722) | Counterexample | `Check the counterexample and fixed-section correction for HTT 2.1.2.11` | [Lean checked](https://github.com/higher-category-formalization/higher-topos-theory/blob/0486af503fe2a06e676410ea7d1ad8bdc2ca0744/HigherToposTheory/Chapter2/SectionHomotopies.lean#L268-L276) |
| [Hub #689](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/689) | Rzk checker | `Check invariant conversion traces and replay the upstream variance counterexamples` | [Regression tested](https://github.com/higher-category-formalization/rzk-lean-core/pull/33) |
| [Hub #633](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/633) | Source correction | `Correct the relative right-fibration citation in the IAS proof of HTT Proposition 1.2.4.3` | Unverified |
| [Hub #626](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/626) | Source correction | `Correct the essential-surjectivity justification in the IAS proof of HTT Corollary 2.4.4.5` | Unverified |
| [Hub #625](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/625) | Counterexample | `Formalize the arbitrary-base Cartesian triangle cancellation counterexample` | [Lean checked](https://github.com/higher-category-formalization/lean-formalizations/pull/381) |
| [Hub #615](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/615) | Source correction | `Record the restriction-map typo in the IAS proof of HTT Lemma 2.4.5.1` | Unverified |
| [Hub #355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355) | Source correction | `Reconcile the fiberwise homotopy hypothesis in HTT 2.1.2.11` | [Lean checked](https://github.com/higher-category-formalization/higher-topos-theory/blob/0486af503fe2a06e676410ea7d1ad8bdc2ca0744/HigherToposTheory/Chapter2/SectionHomotopies.lean#L268-L276) |
| [Hub #312](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312) | Source correction | `Reconcile the printed alternative in HTT Proposition 2.1.2.5` | Unverified |

<!-- findings:end -->
