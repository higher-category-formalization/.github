# Findings by source and implementation

> **This is an index of reports, not a list of author-confirmed errata.**
> Neither inclusion nor issue closure establishes that a correction has been accepted.
> A Lean check is evidence for the exact test or counterexample it verifies.

[Source texts](#source-texts) · [Formalization and implementation](#formalization-and-implementation) · [Unclassified](#unclassified) · [Mathematical notes (PDF)](findings.pdf) · [Automatic issue index](../FINDINGS.md)

This reading guide groups reports by the passage or code they concern. A problem in a proof can leave the theorem intact. Some implementation tasks illustrate a limitation the author already describes. Follow the issue number for the argument or to suggest a correction. This guide can include relevant passages documented in implementation issues that do not match the automatic title and label rules.

## Source texts

### Jacob Lurie — Higher Topos Theory

**IAS** denotes the [April 2017 PDF](https://www.math.ias.edu/~lurie/papers/HTT.pdf). Pages refer to printed numbers unless marked PDF.

Use the GitHub issue number as the report ID and the original proposition, lemma, or section number to locate the passage. Titles of new source reports should identify the book, the passage, and the issue in one line. Use `source:erratum` for reports about the source text, not for implementation-only problems.

#### Chapter 1

##### Section 1.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#781](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781) | IAS | Example 1.1.5.9 | 23 | The mapping object uses finite chains. An arbitrary poset can also have infinite chains. |

##### Section 1.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#633](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/633) | IAS | Prop. 1.2.4.3 | 61 | For restriction to the boundary, use the dual of Prop. 2.1.2.1. Cor. 2.1.2.2 covers the projection. |
| [#3443](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3443) | IAS; 2012 author PDF | Rem. 1.2.5.4 | 36 (PDF 54 in both) | The ordinary equivalence subspace can fail compact generation even for a one-object category. Use the compactly generated subspace topology; the points and paths are unchanged. [Book PR #1258](https://github.com/higher-category-formalization/higher-topos-theory/pull/1258) separates the two constructions. |

#### Chapter 2

##### Section 2.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355) | IAS | Prop. 2.1.2.11 | 65 | A homotopy over the base can move the section. The lifting square needs it fixed throughout. [Lean example](#lean-htt-book) |

##### Section 2.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1306](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306) | IAS | Lemma 2.2.3.7 | 83 | The final face begins at n−i, so the retraction should use the fiber over n−i. |
| [#1289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289) | IAS | Cor. 2.2.3.14 | 86–87 | The lifting argument on p. 87 concerns a contravariant fibration. |

##### Section 2.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3852) | IAS | §2.3.1 (ordinary correspondences) | 98 (PDF 116) | Representation by Hom_D(Fx,y) reverses transformations F→G. Use Fun(C,D)ᵒᵖ, or cores on both sides. The ordinary adjunction criterion is unchanged; native Mathlib check reported in the issue. |
| [#1827](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1827) | IAS | Lemma 2.3.3.6 | 103 | Use the edge {0,2} in the product with Δⁿ and give H target Δ² × Δⁿ. |
| [#1831](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1831) | IAS | Prop. 2.3.4.5 | 107–108 | The proof uses conditions (1) and (2) of Definition 2.3.4.1. |

##### Section 2.4

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805) | IAS | Prop. 2.4.1.8 | 118–119 | In the horn attachment use Δⁿ⁺¹, not Δᵐ⁺¹. In the second proof use K × {0} as the second pushout summand, not K × Δ¹; the diagram target is Y. The printed pushout folds onto the prism but duplicates boundary vertices. |
| [#1785](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1785) | IAS | Prop. 2.4.2.11 | 126 | Three references to p in the proof concern the map r. |
| [#1786](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786) | IAS | Remarks 2.4.2.13–14 | 126–127 | Trace the two claims to 2.4.1.7 and 2.4.2.7 respectively. |
| [#1730](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1730) | IAS | Before Prop. 2.4.4.2 | 130 | Repeating the first vertex gives the required slice vertex σ = s₀(ē). |
| [#626](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/626) | IAS | Cor. 2.4.4.5 | 132 | Choosing an object whose image is equivalent to p(X) uses essential surjectivity of q. |
| [#2103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2103) | IAS | Lemma 2.4.4.8 | 133 | The vertex over 0 must be initial in the pullback total space. |
| [#615](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/615) | IAS | Lemma 2.4.5.1 | 135 | The two boundary restrictions stay within C and D respectively. |
| [#2159](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2159) | IAS | Lemma 2.4.6.2 | 136 | The edge hypothesis concerns the given horn h₀. The filler h appears only in the conclusion. |
| [#1789](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789) | IAS | Def. 2.4.7.2 and Lemma 2.4.7.5 | 140 | Both passages use S as the base where the text says T. |
| [#2123](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2123) | IAS | Prop. 2.4.7.7 and Lemma 2.4.7.8 | 141 | The comparison lands over A × T. The following homotopy takes values in Y. The corrected 2.4.7.7 projection is mounted via Book PR #434; 2.4.7.8–9 remain planned. |
| [#1869](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1869) | IAS | Prop. 2.4.7.10 | 142 (PDF 160) | Use D × C. The report also identifies a failure of the filtration for n ≥ 2. |

#### Chapter 3

##### Section 3.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1847](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1847) | IAS | Prop. 3.1.1.5 | 149 | For n = 1 the flat prism pushout misses required markings. [Lean witness](https://github.com/higher-category-formalization/higher-topos-theory/pull/236) |
| [#2209](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2209) | IAS | Prop. 3.1.3.5 | 156–157 | A finite poset example shows why the comparison must preserve Cartesian edges. |
| [#2224](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2224) | IAS | Prop. 3.1.3.5 | 157 | Glue along the terminal face and use the full interval in the boundary prism. |
| [#2625](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2625) | IAS | Cor. 3.1.4.3 | 161 | The pushout-product glues along A × A′ and lands in B × B′. The triviality condition refers to f or f′. |

##### Section 3.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2957](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2957) | IAS | Prop. 3.2.1.11 (proof, case (1)) | 174 (PDF 192) | Use the initial vertex v₀ for the nontrivial prism pushout; evaluation at all other vertices is an isomorphism. |
| [#2069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2069) | IAS | Lemma 3.2.2.9 | 183 | The second pushout needs the entire last edge. |
| [#2711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2711) | IAS | Cor. 3.2.2.13 (2) | 187 | An r-coCartesian edge lies in T, the domain of r ∶ T → S. Its projection to S determines both pullbacks. |
| [#3384](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3384) | IAS | Rem. 3.2.5.3 | 196 ([PDF 214](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=214)) | The canonical strict-fiber isomorphism goes from the opposite mapping simplex to the relative nerve, not conversely. [Book PR #786](https://github.com/higher-category-formalization/higher-topos-theory/pull/786) implements the corrected direction. |
| [#3639](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3639) | IAS | Remark 3.2.5.10(3) | 197–198 (PDF 215, 216) | Strict counit straightening identifies two of the four chains ending at 2; the minimum comparison descends. The all-degree forgetful comparison onto N([n])ᵒᵖ is split surjective in the reported native check. [Book PR #1451](https://github.com/higher-category-formalization/higher-topos-theory/pull/1451) is merged. A [paper calculation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3639#issuecomment-8045075396) gives a relative deformation by closing each finite-ordinal flag to an interval, hence a categorical equivalence after arbitrary base change, although the comparison is not a Kan fibration. |
| [#3349](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3349) | IAS | Rem. 3.2.5.14 | 199–200 ([PDF 217–218](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=217)) | The lower-right corner of the marked base-change square is over N(C), not over C. |

##### Section 3.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3006](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3006) | IAS | Cor. 3.3.1.6 | 208–209 | The comparison of the two pullbacks is contravariant, not covariant, as the right-fibration fiber test requires. |
| [#3655](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3655) | IAS | Definition 3.3.2.2 | 211 (PDF 229) | Compose with the fibrewise opposite before taking the opposite classifying diagram; otherwise fibres are opposite. [Book PR #939](https://github.com/higher-category-formalization/higher-topos-theory/pull/939) is merged; the mounted relative-nerve result explicitly uses the corrected convention. |
| [#3661](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3661) | IAS | Corollary 3.3.3.2 | 216 (PDF 234) | Take the limit of the opposite diagram in Cat∞, equivalently the colimit in Cat∞ᵒᵖ. [Book PR #1473](https://github.com/higher-category-formalization/higher-topos-theory/pull/1473) is merged and mounted with the corrected variance. |

#### Chapter 4

##### Section 4.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#4115](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4115) | IAS | Remark 4.1.1.6 | 225 ([PDF 243](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=243)); Prop. 2.2.4.1, 88 | The right-mapping comparison uses Nᵒᵖ in Dᵒᵖ; the printed projection to N exists, but replace the right apex by Sd(N) in the natural four-arrow chain. [Book #1678](https://github.com/higher-category-formalization/higher-topos-theory/pull/1678) is mounted with this correction; a [source-only refinement](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4115#issuecomment-8042343875) rules out even an alternative strictly natural simplicial arrow, not individual non-natural maps. |
| [#2567](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2567) | IAS | Cor. 4.1.2.3 | 229 | Folding two intervals joined at their terminal vertex identifies their initial vertices. The induced map fails to be monic, so it cannot be right anodyne. [Lean correction](#lean-htt-book) |

##### Section 4.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2024](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2024) | IAS | Prop. 4.2.1.6 | 241 | Keep K on the left of the join. The left anodyne inclusion acts on the right. |
| [#2091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2091) | IAS | After Def. 4.2.2.1 | 243 | The left adjoint sends X to K ⋄ₛ X, keeping K fixed. |
| [#2033](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2033) | IAS | Lemma 4.2.2.3 | 243–244 | For n ≥ 2 the intermediate prism attachments fail to be horn pushouts. |
| [#3387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3387) | IAS | Thm. 4.2.4.1 | 257, 259 ([PDF 275, 277](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=275)) | Swap three unprimed condition references in the proof; the theorem and its maps do not change. |
| [#3400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3400) | IAS | Prop. 4.2.4.4 and Cor. A.3.4.14 | 258, 890 ([PDF 276, 908](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=276)) | The comparison in 4.2.4.4 and A.3.4.14 can fail for an arbitrary C-chunk. Saturating the chunk under homotopy-category isomorphisms suffices. [Appendix passage](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=908). A [Lean check](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3400#issuecomment-7929653742) verifies the finite obstruction; a later independent check verifies a coherent-action lifting ingredient. [Book draft #1435](https://github.com/higher-category-formalization/higher-topos-theory/pull/1435) reports the wider literal counterexample; clean-main integration and independent review are separate. |
| [#3965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965) | IAS | Remark 4.2.4.5 | 258 (PDF 276); Def. A.3.4.9, 888 | A projective C-chunk need not contain injectively fibrant diagrams. The [paper argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965#issuecomment-7999254879) uses countable groupoids equivalent to BC₂ with an action of the free group on countably many generators. The full ambient and both-replacement comparison is proved in [Book #1762](https://github.com/higher-category-formalization/higher-topos-theory/pull/1762); the printed arbitrary-chunk case remains planned. A [source-level strictification](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965#issuecomment-8025858328) gives the projective comparison for countable groups in this chunk; freeness is used in the injective obstruction. The paper argument is not formalized. |

##### Section 4.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3120](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3120) | IAS | Remark 4.3.1.2 | 261 | The second paragraph needs D to be an ∞-category; the first characterization holds for general inner fibrations. |

##### Section 4.4

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2390](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2390) | IAS | Lemma 4.4.2.1 (proof) | 295 (PDF 313) | In the right-square comparison, use the span on {y, z, y′} and a right anodyne inclusion. The pasting law is unchanged; its corrected form is implemented in `HigherToposTheory/Chapter4/PushoutPasting.lean`. |

#### Chapter 5

##### Section 5.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3663](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3663) | IAS | Lemma 5.1.4.4 | 322 (PDF 340) | The lifted triangle is in D₍/p₎, not D₍/q₎. [Book PR #962](https://github.com/higher-category-formalization/higher-topos-theory/pull/962) uses the intended type. |
| [#3131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3131) | IAS | Lemma 5.1.5.4 | 326 | The proof uses a covariant equivalence, as in clause (1) and the left-fibration test cited there. |

##### Section 5.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3585](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3585) | IAS | Lemma 5.2.5.3(3) | 356 (PDF 374) | Restore K in the product domain and in id_K×diag. [Book PR #847](https://github.com/higher-category-formalization/higher-topos-theory/pull/847) uses the corrected restriction. |
| [#3581](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3581) | IAS | Remark 5.2.6.4 | 362–363 (PDF 380, 381) | Reverse eleven vertical arrows across five diagrams; leave the horizontal arrows unchanged. |
| [#3062](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3062) | IAS | Lemma 5.2.6.7 | 364 | The functor extended along j_C is j_C′ ∘ f, as the displayed Kan-extension equation already indicates. |
| [#2959](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959) | IAS | Prop. 5.2.8.17 (proof) | 378 (PDF 396) | Invertibility of sᵣ(f), not sₗ(f), detects membership in the left class. Correct the sentence after the degenerate triangle and the criterion (*). |

##### Section 5.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2410](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2410) | IAS | Remark 5.3.1.6 | 382 | Model the n-sphere by the boundary of the (n+1)-simplex. For n = 0 the two endpoints of an interval give the required two points. |
| [#1974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1974) | IAS | Lemma 5.3.1.14 | PDF 402 | A simplex can have identified boundary faces. The induction needs a justification for applying an inclusion lemma. |
| [#2375](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2375) | IAS | Prop. 5.3.1.15 | 385 | The mapping space and nullhomotopy domain are both spheres of dimension n−2. |
| [#2379](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2379) | IAS | Prop. 5.3.1.15 | 385 | The added last-horn face sets the penultimate coordinate to zero. |
| [#1956](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956) | IAS | Lemma 5.3.2.6 | 392 | The initial fiber is weakly contractible but can fail the Kan condition. [Shared example](#lean-shared-library) · [Book version](#lean-htt-book) The [representable-fiber test](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956#issuecomment-8042974653) is exact: ordinary homotopy-category initiality is insufficient (the unique vertex of K(C₂,2)). This is supplemental paper evidence, not another source error. |
| [#2106](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2106) | IAS | Prop. 5.3.3.3 | 394 | The cofinal map N(A) → I has the target needed for restriction from Fun(I, 𝒮). |
| [#3590](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3590) | IAS | Propositions 5.3.5.13–14 | 409–410 (PDF 427, 428) | Three misprints in .13; in .14 apply right exactness to Yoneda, not the representable presheaf. [Book PR #1425](https://github.com/higher-category-formalization/higher-topos-theory/pull/1425) merged. A [stronger paper example](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3590#issuecomment-8042363483) has a terminal base object and a representable Ind-object, but the two-point mapping-space test is not filtered. |
| [#3536](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3536) | IAS | Def. 5.3.6.5; Prop. 6.5.2.16(2); Prop. 7.3.2.12; Def. 7.3.6.1; Prop. 7.3.6.6 (proof) | 415, 671, 762, 780, 782 ([PDF 433](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=433)) | Five local corrections: colimits rather than limits; u rather than f; reverse the subobject inverse-image type and take U on Y; p* is the left adjoint; use the proof of 7.3.6.4 for the cell-like-to-trivial-fibre direction, not the self-reference. |

##### Section 5.4

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3405](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3405) | IAS | Cor. 5.4.1.5 | 421–422 ([PDF 439–440](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=439)) | Condition (6) needs essential κ-smallness for the fixed κ. |
| [#3398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3398) | IAS | Example 5.4.1.8 | 423 ([PDF 441](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=441)) | For essentially small D and locally small C, Fun(D,C) is locally small, not essentially small. |
| [#3640](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3640) | IAS | Lemma 5.4.3.3 | 430 (PDF 448) | The simultaneous family requires 5.4.3.2, not 5.4.3.1 (downstream source note in the Issue). |
| [#3323](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3323) | IAS | Lemma 5.4.5.6 | 437 ([PDF 455](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=455)) | The known comparison is for F; the final conclusion is for F′. |
| [#2873](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2873) | IAS | Lemma 5.4.5.11 | 440–441 (PDF 458–459) | In part (1), add the τ-small bound on K. The identity diagram on ℕ has no cone if only κ-smallness with κ > ℵ₀ is required. The weakly contractible test shape in part (2) is K′. |
| [#2872](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2872) | IAS | Lemma 5.4.5.13 and Cor. 5.4.6.7 (proofs) | 441, 448 (PDF 459, 466) | Restrict the cylinder to both ends. The end not fixed by p is the constant diagram at the varying cone vertex, on opposite ends in the two proofs. |
| [#3039](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3039) | IAS | Lemma 5.4.6.4 | 446 | The lower right corner of the restriction square is the undercategory in J, since the restricted composite lands in J. |
| [#3052](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3052) | IAS | Lemma 5.4.6.5 | 447 | The last line of the proof uses κ-cofinality for u and v, not τ-cofinality. |
| [#3053](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3053) | IAS | Props. 5.4.6.6 and 5.5.3.12 | 447, 469 | Both projections have source X′; use f : C → X′ and specialize to id_X′ in both propositions. |
| [#3339](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3339) | IAS | Lemma 5.4.7.5 | 450 ([PDF 468](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=468)) | The retract argument proves τ-compactness of F(D), not D. |
| [#3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700) | IAS | Proposition 5.4.7.10 | 452 (PDF 470) | Literal intersection can fail accessibility without repleteness: a split idempotent with omitted image obstructs filtered colimits for every regular cardinal. Existing colimits of the intersection are preserved by the inclusion in this example. [Book PR #1486](https://github.com/higher-category-formalization/higher-topos-theory/pull/1486) gives a conditional repair using stability under equivalence. |

##### Section 5.5

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3181](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3181) | IAS | Lemma 5.5.2.1 | 462–463 | Use the opposite Yoneda embedding followed by the mapping-space functor represented by f. At a point the printed functor need not recover f. |
| [#3104](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3104) | IAS | Lemmas 5.5.4.3–4 | 474–475 | Require κ < τ in addition to the printed sharp-bound relation. At inaccessible equality the global colimit can be an equivalence although no small filtered restriction is. |
| [#3232](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3232) | IAS | Lemma 5.5.5.10 | 489 ([PDF 507](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=507)) | Saturation gives saturation in the slice, not strong saturation. For ordinary sets over X the strong saturation of the epis is precisely the arrows preserving the image in X. |
| [#3225](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3225) | IAS | Rem. 5.5.6.27 | 500 ([PDF 518](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=518)) | The converse needs a Postnikov pretower, not just a highly connected pretower; the transition index is opposite. For the separate criterion (*) in Spaces, [bounded native receivers](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3225#issuecomment-8043729603) use eventual (n+1)-truncation equivalences and actual strict Kan-tower projection; arbitrary coherent-tower comparison remains open. |
| [#3298](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3298) | IAS | Cor. 5.5.7.3 | 502 ([PDF 520](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=520)) | In (5), the ambient object in the retract criterion must be κ-compact. |
| [#3300](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3300) | IAS | Cor. 5.5.7.4 | 502 ([PDF 520](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=520)) | The ω-compactness claims in (3) and (5) can fail at n = −1; use κ-compactness in both. |
| [#3252](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3252) | IAS | Lemma 5.5.9.7 | 519, 524–525 ([PDF 537, 542–543](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=537)) | The support-and-β map in (i) need not be monic; the weak-equivalence statement has a separate, independently reviewed proof in [Book PR #1176](https://github.com/higher-category-formalization/higher-topos-theory/pull/1176). |
| [#3291](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3291) | IAS | Lemma 5.5.9.8 | 522 ([PDF 540](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=540)) | The shifted successor square omits all-fresh tuples; it needs a separate attachment for them. |

#### Chapter 6

##### Section 6.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3344](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3344) | IAS | Prop. 6.1.5.3 | 565 ([PDF 583](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=583)) | Open the proof with Giraud conditions (i)–(iv), not a pre-existing ∞-topos. |

##### Section 6.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3353](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3353) | IAS | Prop. 6.2.1.2 | 573–575 ([PDF 591–593](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=591)) | The successor uses κ-accessibility of the ambient category and the enlarged family S′. With i,j fixed the inner colimit recovers qᵢⱼ, not q. |
| [#3163](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3163) | IAS | Construction 6.2.2.9 | 580 | The final plus arrow is ρ!, left Kan extension along ρ, not π!. |
| [#3080](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3080) | IAS | Prop. 6.2.3.7(3) | 588 | Read F : X → Y. It takes an effective epimorphism in X to one in Y. |
| [#3143](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3143) | IAS | Remark 6.2.3.8 | 588 | The base change of X → T along S → T is X ×_T S → S. The other projection need not be an effective epimorphism. |
| [#3584](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3584) | IAS | Lemma 6.2.4.5 | 598 (PDF 616) | Replace F′ by its image in F, not conversely. |
| [#3174](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3174) | IAS | Proposition 6.2.4.6(2) | 599 (PDF 617) | The effective cover u″ must land in Y′, so the refinement and actual lift both typecheck. Downstream Issue comment. |

##### Section 6.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3947](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3947) | IAS | Prop. 6.3.2.2 | 603–604 ([PDF 621–622](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=622)) | Source audit of the statement quoted in the work unit: the tested functor lands in X′, the identity specialization is id_X′, and the first proof sentence establishing the topos property concerns X′. The two primed projections start at X′; the later X and Y′ refer to the given topoi. This is a typing correction, not a refutation. |
| [#3638](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3638) | IAS | Proposition 6.3.3.8; proof of 6.3.3.1 | 609 (PDF 627) | Require a topos fibration, not arbitrary p or Cartesian with topos fibres. The latter fails for the tower with idempotent empty/inhabited transitions, with a split model over the actual Kan coherent nerve. Correct the adjacent base variance. Full higher verification remains open. |
| [#3333](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3333) | IAS | Lemma 6.3.4.2 | 610 ([PDF 628](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=628)) | The composite in (2) takes values in D, not C. |
| [#3636](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3636) | IAS | Remark 6.3.4.10 | 615 (PDF 633) | Proposed corepresenter Fun(Cᵒᵖ,X) corrects mate variance. The ordinary walking-cospan comparison is checked, not the general higher comparison. |
| [#3571](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3571) | IAS | Prop. 6.3.5.5 (proof); Cor. 6.3.5.6 | 618, 620–621 ([PDF 636](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=636)) | Strict precomposition need not be a left fibration; replace its source up to equivalence and use the homotopy fibre. The slice of spaces over the empty object is equivalent to a point, not necessarily literally a singleton. In the proof the arrow from 1_U targets U; right Kan extension is from the full subcategory including 1_U. [Book PR #1400](https://github.com/higher-category-formalization/higher-topos-theory/pull/1400) is merged; the literal corollary row remains planned. |
| [#3916](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3916) | IAS | Remarks 6.3.5.17–18 (proof/notation) | 627 (PDF 645) | The definition of S′ is circular as printed; a base-change saturation argument needs justification. Precomposition by f* reverses the displayed direct-image direction. [Book PR #1711](https://github.com/higher-category-formalization/higher-topos-theory/pull/1711) documents partial results, not the full general claims. |
| [#3665](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3665) | IAS | Lemma 6.3.5.21 | 628–629 (PDF 646, 647) | Condition (b) already has the common target. In (c) compare S(f)→S(id_Y); in (d) right Kan extend. The representing Hom is over LTop; keep fibrewise limit conditions. The [étale section mate](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3665#issuecomment-8031529484) repairs (a)↔(b) using the original graph/projection adjunction, conditional on coherent section and slice infrastructure; not a proof of the whole lemma. |

##### Section 6.4

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3577](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3577) | IAS | Lem. 6.4.5.6 (proof) | 655–656 ([PDF 674](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=674)) | The truncation of Y maps to sheaves on C, not sheaves on Y. The theorem and the proof square already have the correct site. |

##### Section 6.5

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3645](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645) | IAS | Remark 6.5.1.15 | 662 (PDF 680) | Require finite n; presheaf infinity-connective morphisms are equivalences but those in a nonhypercomplete localization need not be. [Book PR #1462](https://github.com/higher-category-formalization/higher-topos-theory/pull/1462) merged. |
| [#3647](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3647) | IAS | Remark 6.5.1.15 (formal counterexample) | 662 (PDF 680) | Formal counterpart of [#3645](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645): independently reviewed [Book PR #1462](https://github.com/higher-category-formalization/higher-topos-theory/pull/1462) is merged; no proof of the unrestricted statement. |
| [#3085](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3085) | IAS | Lemma 6.5.2.3 | 666–667 | The conclusion is a C′-subcategory localization of the object C. Taking all objects as local would incorrectly force an equivalence. |
| [#3250](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3250) | IAS | Lemma 6.5.2.7 | 668 ([PDF 686](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=686)) | Use (n−1)-truncated morphisms at finite rank and the intersection of the finite-rank classes at infinity. The ambient category in the statement is Fun(Δ¹,X), not X (p. 667). |
| [#3672](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3672) | IAS | Proposition 6.5.2.8 | 668 (PDF 686) | The last step needs 1-connectivity, not 0-connectivity; the original ∞-connectivity is sufficient. |
| [#3667](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3667) | IAS | Proposition 6.5.2.13 | 670 (PDF 688) | The image f*(u), rather than u, is inverted by the hypercomplete target. Open [Book PR #1390](https://github.com/higher-category-formalization/higher-topos-theory/pull/1390). |

#### Chapter 7

##### Section 7.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3304](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3304) | IAS | Prop. 7.1.2.1 | 692–693 ([PDF 710–711](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=710)) | Both relative singular maps in (W) and (F) are covariant in the target over X. |
| [#3103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3103) | IAS | Lemma 7.1.4.1(2) | 698 | Require the test subset to be nonempty. The empty test would force a greatest index, not just the least index in the hypothesis. |
| [#3528](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3528) | IAS | Lem. 7.1.4.2 (scope) | 700–701 ([PDF 719](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=719)) | The proof uses paracompactness and an open Fσ basis, not an arbitrary space. Retain the paracompact Hausdorff scope of the following theorem; the proof gap does not by itself refute the unit assertion. [Book PR #1362](https://github.com/higher-category-formalization/higher-topos-theory/pull/1362) uses the restricted scope. |
| [#3281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3281) | IAS | Lemma 7.1.5.2 | 704–705 ([PDF 722–723](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=722)) | The literal support subcomplex need not be Kan or admit a common witness for finite parameters; its inclusion is still a homotopy equivalence. |
| [#3548](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548) | IAS | Lem. 7.1.5.2; Rem. 7.1.5.3; consequence for 7.1.5.7 | 704–706, 709 ([PDF 722](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=722)) | Independent point-fibre horn confirms [#3281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3281). The same horn obstructs the printed closed-subspace Kan fibration even for a nonempty closed subspace; the tower proof in 7.1.5.8 needs additional justification. The second inclusion in 7.1.5.3 is distinct. A [finite-pair approximation argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548#issuecomment-8028008497) proposes the weaker general weak homotopy equivalence of the literal inclusion, without Kan-ness; the general argument is not Lean-checked. [Open Book PR #1373](https://github.com/higher-category-formalization/higher-topos-theory/pull/1373) records the formal obstruction and the corrected scope. |
| [#3673](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3673) | IAS | Corollary 7.1.5.5 | 708 (PDF 726) | Shrink the locally finite ambient opens by ambient extensions of the prescribed Uᵥ; normalize the primed coordinates. [Book PR #1441](https://github.com/higher-category-formalization/higher-topos-theory/pull/1441) open. |
| [#3583](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583) | IAS | Lemma 7.1.5.7; Proposition 7.1.5.8 | 709, 711 (PDF 727, 729) | Downstream of [#3281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3281) and [#3548](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548): nonempty closed restriction can fail Kan lifting. K in the strict-limit comparison is the full mapping space, not Map⁰; the tower proof gap is not a counterexample to the theorem. Separate descent proofs cover all space-valued sheaves if stage interiors cover, and ordinary set sheaves under the original paracompact Hausdorff closed exhaustion. A [proposed finite-truncation argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583#issuecomment-8027368841) yields [stagewise Postnikov-completed descent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583#issuecomment-8031669527) conditional on that argument; untruncated descent follows with convergence on the ambient space and stages, for example with a paracompact Hausdorff open cover of finite covering dimension locally (no uniform bound). No unrestricted formal proof. |
| [#3657](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3657) | IAS | Remark 7.1.6.5 | 714 (PDF 732) | Take Sh(Y)→Sh(X) after passing to the opposite functor category. |

##### Section 7.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3851](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3851) | IAS | Remark 7.2.1.16 | 723 (PDF 741) | Both lower corners can fail finite localicity: use the Hilbert-cube basis in [Exodromy, Warning 3.2.6](https://webhomes.maths.ed.ac.uk/~cbarwick/papers/exodromy_book.pdf#page=51). Finite limits in hC suffice. Inversion of discrete maps must also mean left-exact localization; the ordinary-localization counterexample is on paper. [Book #1616](https://github.com/higher-category-formalization/higher-topos-theory/pull/1616) proves a conditional comparison, not the unrestricted remark. |
| [#3184](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3184) | IAS | Prop. 7.2.2.4(2) | 725 | The second product factor is U(S′), as in the displayed pair of restriction maps. |
| [#3472](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3472) | IAS; 2012 author PDF | Lemma 7.2.2.10 | 726 (PDF 744); 724 (PDF 742) | Without finite products, forgetting the basepoint need not preserve the Segal square of a group object. A two-element group gives a 10-versus-9 test. Finite products suffice; [Book PR #1285](https://github.com/higher-category-formalization/higher-topos-theory/pull/1285) proves the finite-limit version. The application to ∞-topoi survives. |
| [#3598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3598) | IAS | Lemma 7.2.2.11(2)(c) | 728 (PDF 746) | The conclusion is n-connectivity, not (n−1)-truncatedness. Downstream source note. |
| [#3660](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3660) | IAS | Notation 7.2.2.22 | 731 (PDF 749) | The left vertical arrow is f′, the right is f. |
| [#3662](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3662) | IAS | Lemma 7.2.2.25 | 733–734 (PDF 751, 752) | Z′ denotes the unbanded gerbe mapping space, with pullback squares required; it is not the unrestricted category of maps of arrows. Z″ and ψ″ impose band preservation. For K(ℤ/3,2) over a point, unrestricted, unbanded and banded maps have respectively three, two and one components. |
| [#3319](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3319) | IAS | Rem. 7.2.3.3 | 738 ([PDF 756](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=756)) | Compact Hausdorffness alone does not give the finite-complex inverse-limit converse; compact metrizability suffices. [Mardešić, Theorem 4](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-4/issue-2/On-covering-dimension-and-inverse-limits-of-compact-spaces/10.1215/ijm/1255455869.pdf#page=14). Alternatively retain compact Hausdorffness and use compact metrizable stages of bounded dimension ([Mardešić, Theorem 1](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-4/issue-2/On-covering-dimension-and-inverse-limits-of-compact-spaces/10.1215/ijm/1255455869.pdf#page=8)). |
| [#3659](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3659) | IAS | Proposition 7.2.4.5(3) | 743 (PDF 761) | A neighbourhood disjoint from U gives b∉B, not b∈B. Use the strict frontier bound. [Book PR #953](https://github.com/higher-category-formalization/higher-topos-theory/pull/953) merged. |
| [#3854](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3854) | IAS | Remark 7.2.4.11 | 744 (PDF 762) | In the proof split at m≤k, not m≤n. Either printed choice can fail on a point; the mounted proof already uses k. |
| [#3013](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3013) | IAS | Lemma 7.2.4.12 | 744–745 | The stronger printed bound fails even on a point. The bound used in 7.2.4.13 is < m − k; the argument from strong connectivity applies to compact open U. If cocompactness is relative to U, arbitrary noncompact U can fail even the corrected bound; keep U compact open. |
| [#3857](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3857) | IAS | Theorem 7.2.4.14 (proof) | 747 (PDF 765) | In gluing, delete E=(V∖U)∩closure(K), not the entire boundary in V. A four-point Heyting space detects the erroneous equality. The corrected dimension argument is mounted. |
| [#3856](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3856) | IAS | Corollary 7.2.4.15 | 747 (PDF 765) | A continuous non-spectral map from [0,ω₁]×S to the Sierpiński space satisfies the printed dimension-image condition but breaks strong 0-connectivity of a torsor stack. Require compact-open pullbacks (spectrality); the mounted repair assumes this. Paper counterexample, not a new Lean proof. [Follow-up on #3014](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3014#issuecomment-8015910164) requests assessment before further unrestricted proof work; the spectral case remains valid within its stated scope. |

##### Section 7.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3578](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3578) | IAS | §7.3 opening | 749 ([PDF 767](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=767)) | The displayed pushforward comparison goes from sheaves on X′ to sheaves on Y, not the reverse. The base-change mate already goes from X to Y′. |
| [#3240](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3240) | IAS | Rem. 7.3.1.17 | 755 ([PDF 773](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=773)) | Properness of the sheaf-topos map need not imply universal closedness of the underlying map of spaces. Even T₀ alone does not suffice. Under the stronger assumption of a bijection on opens, surjectivity is equivalent to universal closedness; a sober source and T₀ target give a homeomorphism. |
| [#3664](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3664) | IAS | Proposition 7.3.2.7 | 761 (PDF 779) | Use the fully faithful inclusion π_*, not reflector π*. [Book PR #1175](https://github.com/higher-category-formalization/higher-topos-theory/pull/1175) merged. |
| [#3732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3732) | IAS | Lemma 7.3.3.5 | 765 (PDF 783) | Axes union is not full. Haine–Ramzi–Steinebrunner Cor. 5.9 repairs the full hull and slice comparisons; [Book PR #1513](https://github.com/higher-category-formalization/higher-topos-theory/pull/1513) uses a separate route. |
| [#3516](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3516) | IAS | Cor. 7.3.4.10 (scope) | 773–774 ([PDF 791](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=791)) | Read locally compact Hausdorff as in 7.3.4.9; intersections of compact subsets need not be compact without Hausdorffness. [Book PR #1335](https://github.com/higher-category-formalization/higher-topos-theory/pull/1335) is mounted with the contextual hypothesis. |
| [#3668](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3668) | IAS | Corollary 7.3.4.11 | 775 (PDF 793) | Correct compact/open index and interchange upper φ_U and φ_K labels; keep the bottom arrows. |
| [#3130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3130) | IAS | Lemma 7.3.5.1 and Thm. 7.3.5.2 | 777–778 | Reverse both displayed restriction squares: they start at the value on the union and end at the intersection. See also [#3322](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3322). |
| [#3322](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3322) | IAS | Lemma 7.3.5.1 and 7.3.5.2 | 777–778 ([PDF 795–796](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=795)) | Same display correction as [#3130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3130). In the theorem the intersection term also needs the subscript ₀. |
| [#4075](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4075) | IAS | (ZR3), before Prop. 7.3.6.10 | 784 ([PDF 802](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=802)) | Clarify boundedness on all power-bounded elements A° for raw higher-rank valuations. On Qₚ⟨T⟩ the Gauss valuation refined by negative residue degree is continuous and extends the scalar norm, but v(T)=(0,−1); it excludes a presentation of the entire rigid disk. This is a proposed point-description correction, not a refutation of the cell-like comparison. [Huber, Lemma 4.4 and Prop. 4.5](https://math.stanford.edu/~conrad/Perfseminar/refs/Huberformalrigid.pdf#page=31). |


#### Appendix A

##### Section A.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3427](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3427) | IAS; 2012 author PDF | Rem. A.1.2.6 | 791 (PDF 809); 790 (PDF 808) | For the four-element Boolean lattice, the ordinary lifting classes force two middle objects that obstruct enrichment. Additional compatibility or modified lifting and saturation classes are needed; the ordinary factorization is unaffected. [Book PR #1247](https://github.com/higher-category-formalization/higher-topos-theory/pull/1247) formalizes the obstruction. In the powerset test family, the exact enriched repair is to include all supported singleton generators; not a general enriched factorization theorem. |
| [#2761](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761) | IAS | Example A.1.5.4 | 800 | Each stage map is a pushout of a member of S. It need not belong to S unless the class is closed under pushouts. |
| [#2965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965) | IAS; 2012 author PDF | Lemma A.1.5.11 | 806 (PDF 824); 805 (PDF 823) | Compactness is asserted for the descended root X′, not the arbitrary original root X. |

##### Section A.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2910](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2910) | IAS | Lemma A.2.6.9, observations (ii)–(iii) | 822–823 | The intermediate subset needs to be **good**. In (iii) the pushout gives the bottom horizontal leg, not the lower vertical leg. The statement is unchanged. |
| [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881) | IAS | Remark A.2.9.10 | 836–837 (PDF 854–855) | The incoming colimit computes the latching object. The dual outgoing limit computes the matching object. If nonidentity right endomorphisms are allowed, the incoming slice must exclude equal endpoints. |
| [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852) | IAS | A.2.9.14–17, .19–20, .22(ii), .23, .26 | 837–842, 845, 847 (PDF 855–860, 863, 865) | Distinguished endomorphisms can obstruct stage pushouts, both existence and uniqueness of extensions, lifting and the coend pushout-product. Exclude them in the strict Reedy setting; the local stage condition is also necessary for the original Joyal homotopy pushout. A.2.9.20 needs the right-sided condition; its induction asserts a cofibration. See [Book #929](https://github.com/higher-category-formalization/higher-topos-theory/pull/929), [#1593](https://github.com/higher-category-formalization/higher-topos-theory/pull/1593), [#1382](https://github.com/higher-category-formalization/higher-topos-theory/pull/1382) (1593 and 1382 merged; corrected stage theorem mounted). The A.2.9.23 comparison remains partial in main; [Book #1958](https://github.com/higher-category-formalization/higher-topos-theory/pull/1958) is a separate open candidate for the corrected full comparison and combinatorial refutation. |

##### Section A.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938) | IAS | Prop. A.3.1.10 | 854–856 | The proposed correction reverses the displayed tensor comparison so its direction matches the hom-set computation used in the proof. |
| [#3356](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3356) | IAS | Before Def. A.3.2.1 | 857 ([PDF 875](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=875)) | A cofibrant unit does not make the arbitrary underived localization strong monoidal. Derived right-lax localization is used in [Book #1641](https://github.com/higher-category-formalization/higher-topos-theory/pull/1641), with comparison to the strong construction when all objects are cofibrant; merged and mounted. |
| [#3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253) | IAS | Rem. A.3.2.17; A.3.2.20–21 | 863–864 ([PDF 881–882](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=881)) | Even A1–A4 together do not force all objects cofibrant; separate the literal A5 domain from the intrinsic inversion test. [Harpaz’s construction](https://mathoverflow.net/a/243418). [Mounted Lean counterpart](#lean-htt-book). |
| [#2949](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2949) | IAS | Lemma A.3.2.26 | 865–866 | A [Lean-checked counterexample in #2944](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869) shows that the fixed-object-function mapping-space corners need not be fibrant and the indicated vertical maps need not be fibrations. This does not refute A.3.2.24. Reviewed [Shared draft 857](https://github.com/higher-category-formalization/lean-formalizations/pull/857) checks the fixed-label ordinary diagonal for supplied batched relative cell complexes. Reviewed [Shared draft 859](https://github.com/higher-category-formalization/lean-formalizations/pull/859) treats fixed-label retracts under its supplied assumptions. This does not establish the unrestricted theorem. |
| [#3361](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3361) | IAS | Prop. A.3.3.8 | 872–873 ([PDF 890–891](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=890)) | Keep the proof's object and Hom types consistent with the stated direction of f. |
| [#2868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2868) | IAS | Prop. A.3.3.9 (proof) | 873–874 (PDF 891–892) | The claim stands. Use the retract of restriction functors constructed with left Kan extensions and Beck–Chevalley mates; a raw restriction along either retraction need not preserve projective cofibrations. |
| [#3278](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3278) | IAS | Lemma A.3.4.15 | 891 ([PDF 909](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=909)) | The second factor v″ should be a projective trivial fibration, not an injective trivial cofibration. |
| [#3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109) | IAS | Remark A.3.5.8 | 894 | A cross-rank marked zero morphism in integer-module enrichment may belong to no lower chart. Strict gluing needs support for the marks. |
| [#3176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3176) | IAS | Prop. A.3.5.10 | 895 | The displayed comparison and proof concern the localized category, not the original one. A one-rank walking arrow distinguishes them. |
| [#3093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3093) | IAS | Def. A.3.6.5 | 899 | Read the unspecified strong cofibrancy of F′ as projective cofibrancy, matching the proof's two tensor diagrams. [Book #1494](https://github.com/higher-category-formalization/higher-topos-theory/pull/1494) is mounted; the global predicate now ranges over fibrant objects without the unused enrichment binder. |
| [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974) | IAS | Remark A.3.6.7 | 899 ([PDF 917](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=917)) | Both invariance assertions fail for the printed strict-product hypothesis: in the diamond model, e ≃ 1 but e × y = 0, while the homotopy product is y. Require pointwise homotopy products; the original condition is sufficient and equivalent in right proper model categories. [Reviewed Book #1754](https://github.com/higher-category-formalization/higher-topos-theory/pull/1754), mounted; the literal row is refuted. A [source-level characterization](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974#issuecomment-8041911204) replaces right properness by preservation of weak equivalences between cofibrants under product with the fixed fibrant factor. |
| [#3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091) | IAS | Prop. A.3.6.10 | 900 | The final Hom target in (ii) ⇒ (i) is [X] rather than the repeated [P]. |
| [#3100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3100) | IAS | Lemma A.3.6.14 | 902 | The projection lands in Aᵒᵖ, so G must have source Aᵒᵖ for π*G and the right Kan extension to type-check. |
| [#3407](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3407) | IAS | Prop. A.3.6.15 | 902–903 ([PDF 920–921](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=920)) | The proof lacks an off-diagonal map W(a) → Y(b); the theorem is distinct from the ill-typed construction. Separately the reduction to a simplicial model must transport the derived multiplication condition, not the printed strict-product condition; see [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974). |
| [#3069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3069) | IAS | Lemma A.3.7.1 | 908 | In the proof use the second pushout A ⨿_{A′} Y, not A′ ⨿_A Y. The original legs are A′ → A and A′ → Y. |

### Denis-Charles Cisinski — Higher Categories and Homotopical Algebra

#### Section 4.1 — Cisinski

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1908](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1908) | [Author’s PDF, 2019-07-04](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=157) | §4.1.12 and square (4.1.13.1) | 141 | Precomposition along F → F′ restricts sections over F′ to sections over F. The displayed arrows run backwards. |

### Cisinski, Cnossen and Walde — Synthetic Category Theory, Vol. I

#### Section 13.4 — Synthetic Category Theory

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1535](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1535) | 2026-12-10 / 2026-11-14 | Thm. 13.4.5, (i) ⇒ (ii) | 415 / 407 respectively | Presheaf restriction preserves colimits pointwise. Having a left adjoint explains preservation of limits. |

### Emily Riehl and Michael Shulman — A Type Theory for Synthetic ∞-Categories

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1421](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1421) | [arXiv:1705.07442v5](https://arxiv.org/pdf/1705.07442v5#page=40) | Prop. 8.13 | 40–41 | Covariance at one point controls composites starting there. The converse needs every starting point. Theorem 9.1 uses only the forward implication. |

### Nima Rasekh — Yoneda Lemma for Simplicial Spaces

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1543](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1543) | [arXiv:1711.03160v3](https://arxiv.org/pdf/1711.03160v3#page=31) | Between Lemma 3.43 and Thm. 3.44 | 31 | The undercategory fixes the source d₁ at x. Its projection returns the target d₀. |

## Formalization and implementation

Short labels in the Code column link to the [declaration names and file paths](#code-references). Lean names omit the enclosing namespace.

### Lean (HTT Book)

| Issue | Repository | Code | Report |
| --- | --- | --- | --- |
| [#722](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/722) | higher-topos-theory | [Fixed section](#code-references) | Compare a moving section with the fixed-section correction to [HTT 2.1.2.11](#section-21). |
| [#2065](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2065) | higher-topos-theory | [Fiberwise test](#code-references) | A finite example illustrates why the local criterion cannot be strengthened to a global one (HTT Remark 2.4.2.12). |
| [#2348](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2348) | higher-topos-theory | [Interval collapse](#code-references) | Tensoring with the marked unit sends the interval collapse to a map that fails Cartesian equivalence (HTT Remark 3.1.4.5). |
| [#2467](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2467) | higher-topos-theory | [Pushout map](#code-references) | For [HTT 4.1.2.3](#section-41), the induced map of pushouts is cofinal under the printed hypotheses. If that induced map is also monic, it is right anodyne. The same issue treats pushout stability of cofinal maps in 4.1.2.7. |
| [#2089](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2089) | higher-topos-theory | [Initial fiber](#code-references) | Apply the [shared result](#lean-shared-library) to [HTT 5.3.2.6](#section-53). The right-fibration case also gives Kan. |
| [#3185](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3185) | higher-topos-theory | Chapter 6, UniversalColimits: hasUniversalColimits_tfae | The mounted convenience wrapper quantifies over shapes in the entire ambient universe, which forces thinness by the same-universe coproduct argument. The per-shape result does not have this restriction. The bounded statement is now mounted via [Book PR #1107](https://github.com/higher-category-formalization/higher-topos-theory/pull/1107). This is not an HTT source erratum. |
| [#3373](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3373) | higher-topos-theory | [Square-zero cofibrancy](#code-references) | [Book PR #1204](https://github.com/higher-category-formalization/higher-topos-theory/pull/1204) machine-checks a noncofibrant object in Harpaz’s model satisfying A1–A4. This verifies one part of [#3253](#section-a3), not the claims about strict inversion. |

### Lean (Shared library)

| Issue | Repository | Code | Report |
| --- | --- | --- | --- |
| [#625](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/625) | lean-formalizations | [Cartesian triangle](#code-references) | Over an arbitrary simplicial base the second and composite edges can be Cartesian while the first fails to be Cartesian (HTT 2.4.1.7). |
| [#1955](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1955) | lean-formalizations | [Filtered fibration](#code-references) | Separate filteredness from the Kan condition with an explicit initial fiber. See [HTT 5.3.2.6](#section-53). |

### Rzk and mRsk

| Issue | Repository | Code | Report |
| --- | --- | --- | --- |
| [#689](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/689) | rzk-lean-core | [Conversion certificate](#code-references) | Check conversion traces and replay variance counterexamples as checker regression tests. |
| [#1833](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1833) | rzk-shott | [`I-detects-discreteness`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/simplicial-hott/07-discrete.rzk.md#L1318-L1326) | An arbitrary equivalence between A and its interval maps need not certify that the constant-map function is an equivalence. The report questions the encoding of GWB Axiom 6. |

### Code references

- **Fixed section** (#722) — `isLeftAnodyne_of_section_fixedHomotopy`
- **Fiberwise test** (#2065) — `exists_cartesianFibration_counterexample_of_fiberwise`
- **Interval collapse** (#2348) — `intervalCollapse_flatTensorOverUnit_counterexample`
- **Pushout map** (#2467) — `isRightAnodyne_of_isPushout_of_isRightAnodyne_of_mono`
- **Initial fiber** (#2089) — `isWeaklyContractible_initialFiber_of_isCartesianFibration`
- **Cartesian triangle** (#625) — `LeanFormalizations/Quasicategories/CartesianTriangleCounterexample.lean`
- **Filtered fibration** (#1955) — `LeanFormalizations/Quasicategories/FilteredCartesianFibrationInitialFiber.lean`
- **Square-zero cofibrancy** (#3373) — `satisfiesAxioms_without_allObjectsCofibrant` in `HigherToposTheory/Chapter3/EnrichedModel/SquareZeroCofibrancyCounterexample.lean`
- **Conversion certificate** (#689) — `RzkCore/ConversionCertificate.lean`

### Lean–Rzk bridge

| Issue | Repository | Code | Report |
| --- | --- | --- | --- |
| [#3738](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3738) | rzk-lean-core | C1Guard.relativeTest; C1ReedyLift.lifting | Pointwise relative lifts need not assemble naturally over the walking parallel pair. The checked contributor handoff under [#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732) gives a global lifting-property criterion and marks-compatible subfunctors; repository adoption and independent review remain pending. |

## Unclassified

No entries in this selection. Reports with an uncertain source or implementation target belong here until the issue identifies it.
