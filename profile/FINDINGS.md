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
- **TeX transcription.** In [2.1.2.5](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312#issuecomment-7619376253), the IAS edition already includes the anodyne hypothesis omitted in the transcription. In [2.2.4.1](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1037#issuecomment-7649314873), the IAS proof consistently evaluates at $x$.

[All source reports, including closed issues](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue%20label%3Asource%3Aerratum) · [HTT source ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/ledger.csv)

## Extra assumptions in our proofs

A proof can typecheck while leaving open how to obtain its inputs from the cited hypotheses. The [Rzk library audit](https://github.com/higher-category-formalization/rzk-formalizations/blob/086b01d72e67686d3f582d55c7b1e2ebf345595a/FORMALIZATIONS.md#L6-L23) records these results as **conditional**.

| Result | What the formalization uses | What remains to compare |
| --- | --- | --- |
| Pointwise Kan extensions | A family of chosen limits or colimits varying with the diagram and the point | Derive the adjoints from the source’s completeness or cocompleteness assumptions. |
| Quillen’s Theorem A | Both implications between internal predicates | Relate both sides to the source’s flat functors, diagrams and points. |
| Quillen’s Theorem B | A coherent family or a small classifier | Construct the required input from equivalences on transitions. |

[Source audit and follow-up work](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1387)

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

The [model audit](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1402#issuecomment-7688134094) identifies a **conditional obstruction** to the proposed interpretation. Applying it to the concrete Reedy model still requires a semantic substitution and a comparison from interpreted sections to sections of the boundary restriction. The existing soundness theorem retains its stated hypotheses.

[Open mathematical and metatheoretic problems](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/open-problems/index.md)

## Issue index

This index includes open and closed public reports across the organization. The daily check looks for `source:erratum` and selected phrases in issue titles. It proposes changes for review. The explanations above are maintained separately.

**Lean checked** links to a formal proof. **Regression tested** links to a specific checker test. **Unverified** means the index records neither for that report, even if the issue is closed. [How reports are selected and verified](../scripts/README.md)

<!-- findings:start -->

| Issue | Topic | Report | Evidence |
| --- | --- | --- | --- |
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
