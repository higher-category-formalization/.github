# Findings by source and implementation

[Findings](../FINDINGS.md) · [Source texts](#source-texts) · [Implementation](#formalization-and-implementation) · [Mathematical notes (PDF)](findings.pdf)

This page contains the editorial reports. The [individual guides](../FINDINGS.md) also include automatic summaries of new issues.

These reports are preliminary. A gap in a proof can leave the theorem intact. Some implementation examples illustrate a limitation the author already describes. Follow an issue number to read the argument or suggest a correction.

An issue can close for several reasons. Closure alone does not mean that the author has accepted a correction.

## Reading the checks

Each link covers the specific claim, example or passage in its evidence. A check can cover only part of a report.

- **Machine** links to a formal check, such as a Lean counterexample.
- **Independent** links to a separate review or reproduction, which may use AI.
- **Human** records a person's comparison with the cited edition. The outcome can be **supported**, **partial**, **disputed** or **inconclusive**. Support concerns the reported discrepancy, not every proposed repair.
- **Checked by** is an optional public credit for a human source check. A dash means no evidence or public credit is recorded in that field. [How to add your check](../REVIEW.md#ask-an-ai-to-record-your-check).

The [Findings overview](../FINDINGS.md#reading-the-checks) counts human checks recorded here against all HTT reports in the individual guide.

## Source texts

### Jacob Lurie — Higher Topos Theory

**IAS** refers to the April 9, 2017 edition. Citations use printed page numbers. A second line gives the author's 2012 edition where relevant.

Use the GitHub issue number as the report ID and the original proposition, lemma, or section number to locate the passage. Titles of new source reports should identify the book, the passage, and the issue in one line. Use `source:erratum` for reports about the source text, not for implementation-only problems.

<a id="chapter-1"></a>

#### Chapter 1 — An Overview of Higher Category Theory

<a id="section-11"></a>

##### Section 1.1 — Foundations for Higher Category Theory

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#781](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781) | Example 1.1.5.9<br>IAS p. 23 | The mapping object uses finite chains. An arbitrary poset can also have infinite chains. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/781#issuecomment-7892024603) | — |

<a id="section-12"></a>

##### Section 1.2 — The Language of Higher Category Theory

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#633](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/633) | Prop. 1.2.4.3<br>IAS p. 61 | For restriction to the boundary, use the dual of Prop. 2.1.2.1. Cor. 2.1.2.2 covers the projection. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/633#issuecomment-7892025143) | — |
| [#3443](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3443) | Rem. 1.2.5.4<br>IAS p. 36<br>2012 p. 36 | The ordinary equivalence subspace can fail compact generation even for a one-object category. Use the compactly generated subspace topology; the points and paths are unchanged. [Book PR #1258](https://github.com/higher-category-formalization/higher-topos-theory/pull/1258) separates the two constructions. | — | — |
| [#5550](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5550) | Prop. 1.2.13.8 (proof)<br>IAS p. 49 | The extension of the cone on p₀ lands in the slice C₍/q₎, not C. The trivial fibration and colimit criterion are in that slice. | — | — |

<a id="chapter-2"></a>

#### Chapter 2 — Fibrations of Simplicial Sets

<a id="section-21"></a>

##### Section 2.1 — Left Fibrations

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355) | Prop. 2.1.2.11<br>IAS p. 65 | A homotopy over the base can move the section. The lifting square needs it fixed throughout. [Lean example](#lean-htt-book) | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/82)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355#issuecomment-7629171951)<br>[Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355#issuecomment-7892026179) | — |
| [#5588](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5588) | Lemma 2.1.3.4 (proof)<br>IAS p. 67 | The first attachment fills Δⁿ×{0}, not its boundary. For n=1 this is the missing bottom edge. | — | — |

<a id="section-22"></a>

##### Section 2.2 — Simplicial Categories and ∞-Categories

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#1306](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306) | Lemma 2.2.3.7<br>IAS p. 83 | The final face begins at n−i, so the retraction should use the fiber over n−i. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306#issuecomment-7892026734) | — |
| [#1289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289) | Cor. 2.2.3.14<br>IAS pp. 86–87 | The lifting argument on p. 87 concerns a contravariant fibration. The linked human check covers this wording. The first equivalence refers to f′_s, and the endpoint B×{1} uses e′:B→X, not the map into X′ ([follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289#issuecomment-8182829655)). | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289#issuecomment-7892027285) | — |

<a id="section-23"></a>

##### Section 2.3 — Inner Fibrations

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3852) | §2.3.1 (ordinary correspondences)<br>IAS p. 98 | Representation by Hom_D(Fx,y) reverses transformations F→G. Use Fun(C,D)ᵒᵖ, or cores on both sides. The ordinary adjunction criterion is unchanged; native Mathlib check reported in the issue. | — | — |
| [#5604](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5604) | Prop. 2.3.2.1 (proof)<br>IAS p. 100 | The last index is Y(m+1), not Y(m+2); τᵢⱼ are attached for 0 ≤ j ≤ m. | — | — |
| [#1827](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1827) | Lemma 2.3.3.6<br>IAS p. 103 | Use the edge {0,2} in the product with Δⁿ and give H target Δ² × Δⁿ. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1827#issuecomment-7892028866) | — |
| [#5606](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5606) | Prop. 2.3.3.8 (proof)<br>IAS p. 104 | Define σ′₀=dᵢσ′, not dᵢσ. The face to be adjusted belongs to the chosen lift σ′. | — | — |
| [#1831](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1831) | Prop. 2.3.4.5<br>IAS pp. 107–108 | The proof uses conditions (1) and (2) of Definition 2.3.4.1. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1831#issuecomment-7892029411) | — |

<a id="section-24"></a>

##### Section 2.4 — Cartesian Fibrations

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805) | Prop. 2.4.1.8<br>IAS pp. 118–119 | In the horn attachment use Δⁿ⁺¹, not Δᵐ⁺¹. In the second proof use K × {0} as the second pushout summand, not K × Δ¹; the diagram target is Y. The printed pushout folds onto the prism but duplicates boundary vertices. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805#issuecomment-7892029952) | — |
| [#5587](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5587) | Cor. 2.4.2.5 (proof)<br>IAS p. 122 | Show that p restricted to X′ is a right fibration; p itself need not be one. Δ¹ → * is Cartesian but not right-fibered. | — | — |
| [#1785](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1785) | Prop. 2.4.2.11<br>IAS p. 126 | Three references to p in the proof concern the map r. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1785#issuecomment-7892030460) | — |
| [#1786](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786) | Rems. 2.4.2.13–14<br>IAS pp. 126–127 | Trace the two claims to 2.4.1.7 and 2.4.2.7 respectively. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786#issuecomment-8082506826) | [@ochachacha](https://github.com/ochachacha) |
| [#5620](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5620) | Prop. 2.4.3.1 (proof)<br>IAS p. 127 | The lifted Cartesian arrow is f′:d→c with prescribed target c, not c→d. | — | — |
| [#1730](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1730) | Before Prop. 2.4.4.2<br>IAS p. 130 | Repeating the first vertex gives the required slice vertex σ = s₀(ē). | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1730#issuecomment-7892031016) | — |
| [#626](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/626) | Cor. 2.4.4.5<br>IAS p. 132 | Choosing an object whose image is equivalent to p(X) uses essential surjectivity of q. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/626#issuecomment-7892031579) | — |
| [#2103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2103) | Lemma 2.4.4.8<br>IAS p. 133 | The vertex over 0 must be initial in the pullback total space. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2103#issuecomment-7892032116) | — |
| [#615](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/615) | Lemma 2.4.5.1<br>IAS p. 135 | The two boundary restrictions stay within C and D respectively. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/615#issuecomment-7892032630) | — |
| [#2159](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2159) | Lemma 2.4.6.2<br>IAS p. 136 | The edge hypothesis concerns the given horn h₀. The filler h appears only in the conclusion. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2159#issuecomment-7892033115) | — |
| [#1789](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789) | Def. 2.4.7.2 and Lemma 2.4.7.5<br>IAS p. 140 | Both passages use S as the base where the text says T. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789#issuecomment-7892033665) | — |
| [#2123](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2123) | Prop. 2.4.7.7 and Lemma 2.4.7.8<br>IAS p. 141 | The comparison lands over A × T. The following homotopy takes values in Y. The [mounted Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/d785e711c84a8f7cd1aa1673666729a0dd96da7d/docs/ledger.csv#L283-L285) records 2.4.7.7–9 as proved under the hypotheses listed there. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2123#issuecomment-7892034209) | — |
| [#1869](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1869) | Prop. 2.4.7.10<br>IAS p. 142 | Use D × C. The report also identifies a failure of the filtration for n ≥ 2. | — | — |

<a id="chapter-3"></a>

#### Chapter 3 — The ∞-Category of ∞-Categories

<a id="section-31"></a>

##### Section 3.1 — Marked Simplicial Sets

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#1847](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1847) | Prop. 3.1.1.5<br>IAS p. 149 | For n = 1 the flat prism pushout misses required markings. [Lean witness](https://github.com/higher-category-formalization/higher-topos-theory/pull/236) | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1847#issuecomment-7892034741) | — |
| [#2209](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2209) | Prop. 3.1.3.5<br>IAS pp. 156–157 | A finite poset example shows why the comparison must preserve Cartesian edges. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2209#issuecomment-7892035242) | — |
| [#2224](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2224) | Prop. 3.1.3.5<br>IAS p. 157 | Glue along the terminal face and use the full interval in the boundary prism. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2224#issuecomment-7892035787) | — |
| [#2625](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2625) | Cor. 3.1.4.3<br>IAS p. 161 | The pushout-product glues along A × A′ and lands in B × B′. The triviality condition refers to f or f′. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2625#issuecomment-7892036330) | — |

<a id="section-32"></a>

##### Section 3.2 — Straightening and Unstraightening

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#2957](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2957) | Prop. 3.2.1.11 (proof, case (1))<br>IAS p. 174 | Use the initial vertex v₀ for the nontrivial prism pushout; evaluation at all other vertices is an isomorphism. | — | — |
| [#5427](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5427) | Cor. 3.2.1.16 (proof)<br>IAS p. 178 | In both IAS 2017 and March 2012, compare the two endpoint sections of the cylinder projection, then compose with the straightened homotopy; the printed endomorphisms are not sections of that homotopy. | — | — |
| [#2069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2069) | Lemma 3.2.2.9<br>IAS p. 183 | The second pushout needs the entire last edge. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2069#issuecomment-7892036817) | — |
| [#2711](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2711) | Cor. 3.2.2.13 (2)<br>IAS p. 187 | An r-coCartesian edge lies in T, the domain of r ∶ T → S. Its projection to S determines both pullbacks. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2711#issuecomment-7892037358) | — |
| [#3384](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3384) | Rem. 3.2.5.3<br>IAS p. 196 | The canonical strict-fiber isomorphism goes from the opposite mapping simplex to the relative nerve, not conversely. [Book PR #786](https://github.com/higher-category-formalization/higher-topos-theory/pull/786) implements the corrected direction. | — | — |
| [#3639](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3639) | Rem. 3.2.5.10(3)<br>IAS pp. 197–198 | For [2], straightening along the counit identifies two of the four chains ending at 2, leaving three vertices. [Book PR #1451](https://github.com/higher-category-formalization/higher-topos-theory/pull/1451) proves the mismatch. [Book #2446](https://github.com/higher-category-formalization/higher-topos-theory/pull/2446) formalizes the [interval deformation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3639#issuecomment-8045075396) for finite linear orders. For these orders the comparison remains a categorical equivalence after every base change, even though it fails Kan lifting for [2]. | — | — |
| [#3349](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3349) | Rem. 3.2.5.14<br>IAS pp. 199–200 | The lower-right corner of the marked base-change square is over N(C), not over C. | — | — |

<a id="section-33"></a>

##### Section 3.3 — Applications

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3006](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3006) | Cor. 3.3.1.6<br>IAS pp. 208–209 | The comparison of the two pullbacks is contravariant, not covariant, as the right-fibration fiber test requires. | — | — |
| [#3655](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3655) | Def. 3.3.2.2<br>IAS p. 211 | Compose with the fibrewise opposite before taking the opposite classifying diagram; otherwise fibres are opposite. [Book PR #939](https://github.com/higher-category-formalization/higher-topos-theory/pull/939) is merged; the mounted relative-nerve result explicitly uses the corrected convention. | — | — |
| [#3661](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3661) | Cor. 3.3.3.2<br>IAS p. 216 | Take the limit of the opposite diagram in Cat∞, equivalently the colimit in Cat∞ᵒᵖ. [Book PR #1473](https://github.com/higher-category-formalization/higher-topos-theory/pull/1473) is merged and mounted with the corrected variance. The [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3661#issuecomment-8128426575) reports a sharp independent shape criterion for equality of limit and colimit values for every diagram of shape Kᵒᵖ: the idempotent completion of K has a zero object. This concerns values rather than naturality, and does not change the mounted variance correction. | — | — |
| [#5589](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5589) | Prop. 3.3.4.5 (proof)<br>IAS p. 221 | The lower-right model-category slice in the square is over Kᵒᵖ, not K. | — | — |

<a id="chapter-4"></a>

#### Chapter 4 — Limits and Colimits

<a id="section-41"></a>

##### Section 4.1 — Cofinality

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#4115](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4115) | Remark 4.1.1.6; Prop. 2.2.4.1<br>IAS pp. 225, 88 | The right-mapping comparison uses Nᵒᵖ in Dᵒᵖ; the printed projection to N exists, but replace the right apex by Sd(N) in the natural four-arrow chain. [Book #1678](https://github.com/higher-category-formalization/higher-topos-theory/pull/1678) gives this correction. [Book #2305](https://github.com/higher-category-formalization/higher-topos-theory/pull/2305) formalizes the [obstruction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4115#issuecomment-8042343875) to any strictly natural choice of the printed third arrow across all quasicategory triples. Individual maps may still exist. | — | — |
| [#5593](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5593) | Prop. 4.1.1.8 (proof)<br>IAS pp. 226–227 | The classifier is fixed at the final space *, not the cone apex y. Use section spaces, fibers at *, and the rightmost undercategories at y rather than the undefined x. The wrong apex test can still detect cofinality as a family: for a restriction of sections f:L→R the arrow is Map(L,L)→Map(L,R), not f. For inhabited L, f is a retract of this arrow; the empty case is detected after adjoining an identity summand and testing discrete labels. [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5593#issuecomment-8203465494). | — | — |
| [#2567](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2567) | Cor. 4.1.2.3<br>IAS p. 229 | Folding two intervals joined at their terminal vertex identifies their initial vertices. The induced map fails to be monic, so it cannot be right anodyne. [Lean correction](#lean-htt-book) | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2567#issuecomment-7892037860) | — |

<a id="section-42"></a>

##### Section 4.2 — Techniques for Computing Colimits

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#2024](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2024) | Prop. 4.2.1.6<br>IAS p. 241 | Keep K on the left of the join. The left anodyne inclusion acts on the right. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2024#issuecomment-7892038425) | — |
| [#2091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2091) | After Def. 4.2.2.1<br>IAS p. 243 | The left adjoint sends X to K ⋄ₛ X, keeping K fixed. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2091#issuecomment-7892038985) | — |
| [#2033](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2033) | Lemma 4.2.2.3<br>IAS pp. 243–244 | For n ≥ 2 the intermediate prism attachments fail to be horn pushouts. | — | — |
| [#3387](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3387) | Thm. 4.2.4.1<br>IAS pp. 257, 259 | Swap three unprimed condition references in the proof; the theorem and its maps do not change. | — | — |
| [#3400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3400) | Prop. 4.2.4.4 and Cor. A.3.4.14<br>IAS pp. 258, 890 | The comparison in 4.2.4.4 and A.3.4.14 can fail for an arbitrary C-chunk. Saturation under homotopy-category isomorphisms gives a paper correction; the [mounted saturated comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/d43aa6291f01bc5150d32410f76b64fe5a7016c4/HigherToposTheory/Chapter4/StrictEnrichedSupportedChunkCover.lean#L254-L268) requires supplied enriched factorization choices. The finite obstruction was checked first, and a [separate check](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3400#issuecomment-7981265185) verifies a coherent-action lifting ingredient. [Book #1435](https://github.com/higher-category-formalization/higher-topos-theory/pull/1435) is now merged and mounted: its [actual restriction and evaluation counterexamples](https://github.com/higher-category-formalization/higher-topos-theory/blob/d43aa6291f01bc5150d32410f76b64fe5a7016c4/Examples/StrictChunkCoherentCounterexample.lean) check the unequal-component obstruction; the formal development checks finite-fan closure/model-class ingredients. Book #1435 alone left the C-chunk and combinatoriality arguments separate. The later [Book #2461](https://github.com/higher-category-formalization/higher-topos-theory/pull/2461) is reviewed and mounted: it discharges those premises for the actual FolkCat example, proves the exact strict-representative criterion and sufficient saturated/cofibrant-index repairs, and refutes the arbitrary-chunk statement of A.3.4.14. The distinct 4.2.4.4 receiver should not be conflated with that corollary. | [Machine](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3400#issuecomment-7929653742)<br>[Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1435)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1435#issuecomment-8057699563) | — |
| [#3965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965) | Rem. 4.2.4.5 and Def. A.3.4.9<br>IAS pp. 258, 888 | The adopted mixed reading keeps the projective C-chunk condition and switches the model structure used to take bifibrant objects. [Source interpretation](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965#issuecomment-8131863681). For countable groupoids equivalent to BC₂ with an action of the free group on countably many generators, the projective comparison is an equivalence and the nerve of injectively bifibrant diagrams is empty. [Original argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965#issuecomment-7999254879) · [Projective strictification](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965#issuecomment-8025858328) · [Lean formalization](https://github.com/higher-category-formalization/higher-topos-theory/pull/2294). The comparison holds in the ambient category and with both kinds of replacements. [Book #1762](https://github.com/higher-category-formalization/higher-topos-theory/pull/1762). The injective-only examples have paper-level proofs. [Injective-only cases](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3965#issuecomment-8131310147). | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/blob/fa79219d35311a8335cd4ff4c1aef21859c9b806/HigherToposTheory/Chapter4/ChunkInjectiveRefutation.lean#L8020-L8075) | — |

<a id="section-43"></a>

##### Section 4.3 — Kan Extensions

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3120](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3120) | Rem. 4.3.1.2<br>IAS p. 261 | The second paragraph needs D to be an ∞-category; the first characterization holds for general inner fibrations. | — | — |
| [#5578](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5578) | Cor. 4.3.1.11; Prop. 4.3.1.12(1)<br>IAS p. 267 | The left map in the proof is inner anodyne, not an inner fibration. In (1), the coCartesian images are edges in X, not K. | — | — |
| [#5597](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5597) | Lemma 4.3.2.7 (proof)<br>IAS pp. 275–276 | Use φ indexed by β′+1,β′, the slice E at σ′₀, and the bottom-right undercategory in D′ at pF of the diagram. | — | — |
| [#5598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5598) | Prop. 4.3.2.8 (proof)<br>IAS p. 277 | Use a relative p-left Kan extension of the restriction to C⁰₍/C₎, not an absolute extension of the entire cone. | — | — |

<a id="section-44"></a>

##### Section 4.4 — Examples of Colimits

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#2390](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2390) | Lemma 4.4.2.1 (proof)<br>IAS p. 295 | In the right-square comparison, use the span on {y, z, y′} and a right anodyne inclusion. The pasting law is unchanged; its corrected form is implemented in `HigherToposTheory/Chapter4/PushoutPasting.lean`. | — | — |
| [#5549](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5549) | Prop. 4.4.2.6 (proof)<br>IAS p. 297 | A κ-small zero-dimensional simplicial set is a disjoint union of fewer than κ vertices, not necessarily a finite union. More sharply, arities T suffice for existence or preservation with initial objects and pushouts iff every infinite regular ρ<κ is bounded by an arity in T. Smaller blocks handle singular arities; size-<ρ subsets and the full powerset threshold distinguish necessity. [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5549#issuecomment-8203083896). | — | — |
| [#5551](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5551) | Prop. 4.4.4.5 (proof)<br>IAS p. 301 | The comparison at D is Map_C(D,C)→F(D), not F(C). A walking parallel pair gives two maps D→C but only id_C. | — | — |
| [#5581](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5581) | Before Cor. 4.4.4.9<br>IAS p. 302 | Strict constant-cone fibers and exponentiated mapping models need not be isomorphic as simplicial sets. In DK(F₂[3]) with K=Δ¹ their degree-one counts are two and four. An equivalence of models suffices. | — | — |
| [#5418](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5418) | After Rem. 4.4.5.5<br>IAS p. 305 | The endomorphism of X in the weak retraction diagram is i∘r, not r∘i. When X=Y the printed composite works for every retraction precisely if the endomorphism monoid in hC is directly finite. The successor/truncated predecessor on ℕ detect failure, whereas finite endomorphism monoids cannot. [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5418#issuecomment-8202771491). | — | — |
| [#5417](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5417) | Counterexample 4.4.5.19<br>IAS p. 309 | The map from BG to the sequential colimit would have a right homotopy inverse, not a left one; surjectivity on π₁ then gives the contradiction. | — | — |

<a id="chapter-5"></a>

#### Chapter 5 — Presentable and Accessible ∞-Categories

<a id="section-51"></a>

##### Section 5.1 — ∞-Categories of Presheaves

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#5582](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5582) | Lemma 5.1.2.1; Prop. 5.1.2.2 (proofs)<br>IAS p. 318 | The section-space codomain is Map_S(S,Y); t is a vertex of C. Factor K′→Map_S(S,X) into the section category, not an unrelated functor category. | — | — |
| [#3663](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3663) | Lemma 5.1.4.4<br>IAS p. 322 | The lifted triangle is in D₍/p₎, not D₍/q₎. [Book PR #962](https://github.com/higher-category-formalization/higher-topos-theory/pull/962) uses the intended type. | — | — |
| [#5625](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5625) | Lemma 5.1.5.2 (proof)<br>IAS p. 325 | The alternate presheaf model uses right fibrations over S, terminal representing vertex, right-anodyne inclusion and contravariant equivalence; or left fibrations over Sᵒᵖ consistently. | — | — |
| [#3131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3131) | Lemma 5.1.5.4<br>IAS p. 326 | The proof uses a covariant equivalence, as in clause (1) and the left-fibration test cited there. | — | — |

<a id="section-52"></a>

##### Section 5.2 — Adjoint Functors

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#5640](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5640) | Prop. 5.2.1.4 (proof)<br>IAS p. 339 | Compose the restriction of the first lift with the specified zero-fiber inclusion, use the dotted filler s‴ rather than the horn map s″ in the next sentence, and give the converse horn map target M, not C. The associated-functor assertion is unchanged. [Book proof](https://github.com/higher-category-formalization/higher-topos-theory/blob/064ddecad5165e5cecf5df60b9e7412ccdd5be09/HigherToposTheory/Chapter5/AssociatedIntervalFunctors.lean#L84-L178). | — | — |
| [#5530](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5530) | Prop. 5.2.2.6 (proof)<br>IAS p. 342 | Quantify objects of X, not C, and use a coCartesian lift in the long-edge step. A Cartesian lift need not have the prescribed source. Existence of a Cartesian lift from every specified source tests essential surjectivity of inverse transport, not existence of coCartesian lifts. Distinct six-object poset examples separate the implications, including one outside the two-adjunction hypothesis. [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5530#issuecomment-8203750972). | — | — |
| [#3585](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3585) | Lemma 5.2.5.3(3)<br>IAS p. 356 | Restore K in the product domain and in id_K×diag. [Book PR #847](https://github.com/higher-category-formalization/higher-topos-theory/pull/847) uses the corrected restriction. | — | — |
| [#5289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5289) | Prop. 5.2.6.3 (proof)<br>IAS p. 361 | Use the co-Yoneda embedding P(C)ᵒᵖ → Fun(P(C), spaces) and compose on the right with G. Corepresentable functors are closed under limits, not colimits; the collection of representing objects is closed under colimits. The proposition is unchanged; the mounted proof uses pointwise Kan extension. | — | — |
| [#3581](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3581) | Rem. 5.2.6.4<br>IAS pp. 362–363 | Reverse eleven vertical arrows across five diagrams; leave the horizontal arrows unchanged. A separate Dold–Kan example on K(F₂,2)² shows that agreement on the 1-skeleton cannot determine an arbitrary pairing comparison. It does not disprove the comparison induced by an actual section; the specified mixed-unit coherence remains to be established. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3581#issuecomment-8120049374) | — |
| [#3062](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3062) | Lemma 5.2.6.7<br>IAS p. 364 | The functor extended along j_C is j_C′ ∘ f, as the displayed Kan-extension equation already indicates. | — | — |
| [#5585](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5585) | Prop. 5.2.7.4 (proof)<br>IAS p. 366 | The last comparison is α(LC) homotopic to Lα(C), not α(LC) twice. Naturality and cancellation give the second equivalence. | — | — |
| [#2959](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959) | Prop. 5.2.8.17 (proof)<br>IAS p. 378 | Invertibility of sᵣ(f), not sₗ(f), detects membership in the left class. Correct the sentence after the degenerate triangle and the criterion (*). | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959#issuecomment-7892039502) | — |

<a id="section-53"></a>

##### Section 5.3 — ∞-Categories of Inductive Limits

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#2410](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2410) | Rem. 5.3.1.6<br>IAS p. 382 | Model the n-sphere by the boundary of the (n+1)-simplex. For n = 0 the two endpoints of an interval give the required two points. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2410#issuecomment-7892040025) | — |
| [#1974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1974) | Lemma 5.3.1.14<br>IAS p. 384 | A simplex can have identified boundary faces. The induction needs a justification for applying an inclusion lemma. | — | — |
| [#2375](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2375) | Prop. 5.3.1.15<br>IAS p. 385 | The mapping space and nullhomotopy domain are both spheres of dimension n−2. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2375#issuecomment-7892040554) | — |
| [#2379](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2379) | Prop. 5.3.1.15<br>IAS p. 385 | The added last-horn face sets the penultimate coordinate to zero. | — | — |
| [#1956](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956) | Lemma 5.3.2.6<br>IAS p. 392 | The initial fiber is weakly contractible but can fail the Kan condition. [Shared example](#lean-shared-library) · [Book version](#lean-htt-book) The [representable-fiber test](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956#issuecomment-8042974653) is exact: ordinary homotopy-category initiality is insufficient (the unique vertex of K(C₂,2)). This is supplemental paper evidence, not another source error. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956#issuecomment-7892041073) | — |
| [#2106](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2106) | Prop. 5.3.3.3<br>IAS p. 394 | The cofinal map N(A) → I has the target needed for restriction from Fun(I, 𝒮). | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2106#issuecomment-7892041611) | — |
| [#3590](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3590) | Props. 5.3.5.13–14<br>IAS pp. 409–410 | Three misprints in .13; in .14 apply right exactness to Yoneda, not the representable presheaf. [Book PR #1425](https://github.com/higher-category-formalization/higher-topos-theory/pull/1425) merged. A [stronger paper example](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3590#issuecomment-8042363483) has a terminal base object and a representable Ind-object, but the two-point mapping-space test is not filtered. [Book #2419](https://github.com/higher-category-formalization/higher-topos-theory/pull/2419) formalizes the terminal-base, two-point example. The inference also fails when every representable is right exact: finite sets with nonincreasing maps for natural pair costs have finite products. The sequential Ind-object on ℕ with unbounded cost max(i,j) off the diagonal fails the countable test, although every finite-component test passes. [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3590#issuecomment-8201223604). | — | — |
| [#3536](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3536) | Def. 5.3.6.5; Prop. 6.5.2.16(2); Prop. 7.3.2.12; Def. 7.3.6.1; Prop. 7.3.6.6 (proof)<br>IAS pp. 415, 671, 762, 780, 782 | Five local corrections: colimits rather than limits; u rather than f; reverse the subobject inverse-image type and take U on Y; p* is the left adjoint; use the proof of 7.3.6.4 for the cell-like-to-trivial-fibre direction, not the self-reference. | — | — |
| [#4161](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4161) | Cor. 5.3.6.10<br>IAS p. 416 | With no colimits prescribed initially, the nerve of finite sets and injections has no free completion under all filtered colimits in the same universe. The inclusion has no left adjoint in this case. A [uniform cardinal bound](https://github.com/higher-category-formalization/higher-topos-theory/blob/39b24c7011d8caf6e3d62f138a174ee68c0b53cc/HigherToposTheory/Chapter5/LargeCocompletionInclusionAdjoint.lean#L710-L723) on the number of simplices in each degree of the allowed shapes suffices. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/blob/39b24c7011d8caf6e3d62f138a174ee68c0b53cc/HigherToposTheory/Chapter5/UnboundedCocompletionObstruction.lean#L1189-L1196)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/2178#issuecomment-8083001946) | — |
| [#5282](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5282) | Prop. 5.3.6.11 (proof)<br>IAS pp. 416–417 | Correct three relation/object indices: R to R₁ in the target of φ; R₁ to Rₙ in the definition of D″; C to Cᵢ in the product. The indexed universal-property equivalences and pointwise colimits justify induction by currying. | — | — |

<a id="section-54"></a>

##### Section 5.4 — Accessible ∞-Categories

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#5288](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5288) | Prop. 5.4.1.4; Lemma 5.4.4.2 (proofs)<br>IAS pp. 421, 432 | A Cartesian lift of f:d→d′ must end at c′, not d′; base homotopy groups of the total mapping space at a chosen total arrow, not f. In 5.4.4.2 the universal property describes A→T(K), not A→K′. The mounted proofs use the correctly typed constructions. | — | — |
| [#3405](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3405) | Cor. 5.4.1.5<br>IAS pp. 421–422 | For an uncountable regular κ, (6) needs essential κ-smallness for that same κ. [Book #2441](https://github.com/higher-category-formalization/higher-topos-theory/pull/2441) proves the [corrected equivalence](https://github.com/higher-category-formalization/higher-topos-theory/blob/8e34bba90997acf82bc18dd50e42fedbad927d4d/HigherToposTheory/Chapter5/EssentiallySmallSpaces.lean#L858-L871) for Kan complexes and gives both discrete and connected counterexamples to the printed condition. | — | — |
| [#3398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3398) | Example 5.4.1.8<br>IAS p. 423 | For essentially small D and locally small C, Fun(D,C) is locally small, not essentially small. | — | — |
| [#2446](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2446) | Lemma 5.4.2.8; Prop. 5.4.2.9 (proof)<br>IAS pp. 425–426, 819 | The sharp-cardinal hypothesis allows equality; the recursion can then exceed the smallness bound. For κ=κ′=ω, adjoining max(T)+1 to finite T can give all of ℕ. Under the literal κ′-filtered hypothesis, adjoin a single upper bound of the entire small set. For the weaker κ-filtered hypothesis used downstream, use the recursion only in the strict case; equality uses the single-bound argument. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2446#issuecomment-8167507207) | — |
| [#3640](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3640) | Lemma 5.4.3.3<br>IAS p. 430 | The simultaneous family requires 5.4.3.2, not 5.4.3.1 (downstream source note in the Issue). | — | — |
| [#3323](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3323) | Lemma 5.4.5.6<br>IAS p. 437 | The known comparison is for F; the final conclusion is for F′. | — | — |
| [#2873](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2873) | Lemma 5.4.5.11<br>IAS pp. 440–441 | In part (1), add the τ-small bound on K. The identity diagram on ℕ has no cone if only κ-smallness with κ > ℵ₀ is required. The weakly contractible test shape in part (2) is K′. | — | — |
| [#2872](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2872) | Lemma 5.4.5.13 and Cor. 5.4.6.7 (proofs)<br>IAS pp. 441, 448 | Restrict the cylinder to both ends. The end not fixed by p is the constant diagram at the varying cone vertex, on opposite ends in the two proofs. | — | — |
| [#5283](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5283) | Lemma 5.4.5.13; Lemma 5.4.6.1 (proofs)<br>IAS pp. 441, 443 | In 5.4.5.13 replace both stray τ compactness ranks by κ. In 5.4.6.1 use a κ-small weakly contractible test to apply 5.4.5.15: N(ℕ) is ℵ₁-small but not ω-small. The stronger τ-small comparison is separately available in the mounted Book. Preserve #2872’s distinct cylinder-endpoint correction. | — | — |
| [#3039](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3039) | Lemma 5.4.6.4<br>IAS p. 446 | The lower right corner of the restriction square is the undercategory in J, since the restricted composite lands in J. | — | — |
| [#3052](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3052) | Lemma 5.4.6.5<br>IAS p. 447 | The last line of the proof uses κ-cofinality for u and v, not τ-cofinality. The [mounted Lean proof](https://github.com/higher-category-formalization/higher-topos-theory/blob/d43aa6291f01bc5150d32410f76b64fe5a7016c4/HigherToposTheory/Chapter5/FilteredJoyalHomotopyPullbacks.lean#L340-L370) uses the stated κ-cofinal legs and produces κ-cofinal projections with a τ-filtered pullback. The proof-only rank correction is documented in the independent source review. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1759)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1759#issuecomment-7999350889)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1759#issuecomment-8060070413) | — |
| [#3053](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3053) | Props. 5.4.6.6 and 5.5.3.12<br>IAS pp. 447–448, 469 | Both projections have source X′. Use f : C → X′ and specialize to id_X′ in both propositions. The [mounted Lean proof of 5.4.6.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/d43aa6291f01bc5150d32410f76b64fe5a7016c4/HigherToposTheory/Chapter5/AccessibleJoyalHomotopyPullbacks.lean#L2993-L3005) uses the actual f into the pullback and both composites. The existing checks concern the projection test in 5.4.6.6 only. A [later proof of 5.5.3.12](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/HigherToposTheory/Chapter5/PresentableJoyalPullbacks.lean#L712-L727) uses the same correction. In the [last cone diagram](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3053#issuecomment-8173874401) on p. 448, take the [compact slice](https://github.com/higher-category-formalization/higher-topos-theory/blob/06c75c530c952581ec92eb159b01cd36d044fd9d/HigherToposTheory/Chapter5/AccessibleJoyalHomotopyPullbacks.lean#L2892-L2906) over $Y'=p'X'$. The cone maps to $\mathcal Y'$ by the presentation of $Y'$. The label $q$ belongs on the next arrow $\mathcal Y'\to\mathcal Y$. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1759)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1759#issuecomment-7999350889)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1759#issuecomment-8060070413) | — |
| [#3339](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3339) | Lemma 5.4.7.5<br>IAS p. 450 | The retract argument proves τ-compactness of F(D), not D. | — | — |
| [#3700](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3700) | Prop. 5.4.7.10<br>IAS p. 452 | Literal intersection can fail accessibility without repleteness: a split idempotent with omitted image obstructs filtered colimits for every regular cardinal. Existing colimits of the intersection are preserved by the inclusion in this example. [Book PR #1486](https://github.com/higher-category-formalization/higher-topos-theory/pull/1486) gives a conditional repair using stability under equivalence. | — | — |
| [#4252](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4252) | Prop. 5.4.7.11 and Remarks 5.4.7.12, 5.4.7.14<br>IAS pp. 452–453 | Literal membership need not survive equivalence. Take the full subcategory of 0-coskeletal Kan complexes with 2^(2^k) vertices (k ≥ 0). It satisfies (a)–(c).<br>**5.4.7.11 and 5.4.7.14.** With no marked edges, the constant two-vertex family over Δ² has an eight-vertex section object outside the subcategory in both the coCartesian and Cartesian cases ([Book #2146](https://github.com/higher-category-formalization/higher-topos-theory/pull/2146), [Book #2257](https://github.com/higher-category-formalization/higher-topos-theory/pull/2257)).<br>**5.4.7.12.** Over Δ⁰ the classifier takes a two-vertex value in the subcategory, yet the actual fibre has eight vertices and fails (ii) ([Book #2248](https://github.com/higher-category-formalization/higher-topos-theory/pull/2248)). The corrections assume repleteness. The two section theorems also use [explicit limit hypotheses](https://github.com/higher-category-formalization/higher-topos-theory/blob/eeaa357c8275d90eaea4c638c414d7d46e9d4ec3/HigherToposTheory/Chapter5/LimitClosedSectionCategories.lean#L183-L225). | — | — |

<a id="section-55"></a>

##### Section 5.5 — Presentable ∞-Categories

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3181](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3181) | Lemma 5.5.2.1<br>IAS pp. 462–463 | Use the opposite Yoneda embedding followed by the mapping-space functor represented by f. At a point the printed functor need not recover f. | — | — |
| [#3104](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3104) | Lemmas 5.5.4.3–4<br>IAS pp. 474–475 | Require κ < τ in addition to the printed sharp-bound relation. At inaccessible equality the global colimit can be an equivalence although no small filtered restriction is. | — | — |
| [#3232](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3232) | Lemma 5.5.5.10<br>IAS p. 489 | Saturation gives saturation in the slice, not strong saturation. For ordinary sets over X the strong saturation of the epis is precisely the arrows preserving the image in X. | — | — |
| [#5489](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5489) | Lemma 5.5.6.3 (proof)<br>IAS p. 493 | In (2)⇒(1), D belongs to C, and F(0) is the image of the first vertex of ∂Δⁿ, not an initial object of the boundary. | — | — |
| [#5545](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5545) | Rem. 5.5.6.10<br>IAS p. 495 | The object f:C→D is in C₍/D₎, not D₍/D₎. | — | — |
| [#3225](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3225) | Rem. 5.5.6.27<br>IAS p. 500 | The converse needs a Postnikov pretower, not just a highly connected pretower; the transition index is opposite. [Book #2430](https://github.com/higher-category-formalization/higher-topos-theory/pull/2430) proves the corrected converse. For the separate criterion (*) in Spaces, the [strict tower argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3225#issuecomment-8043729603) now covers Kan towers with fibration transitions and injectively fibrant inverse sequences. Comparison with arbitrary coherent towers remains open. | — | — |
| [#3298](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3298) | Cor. 5.5.7.3<br>IAS p. 502 | In (5), the ambient object in the retract criterion must be κ-compact. | — | — |
| [#3300](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3300) | Cor. 5.5.7.4<br>IAS p. 502 | The ω-compactness claims in (3) and (5) can fail at n = −1; use κ-compactness in both. | — | — |
| [#4504](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4504) | Prop. 5.5.7.10 (proof)<br>IAS p. 504<br>arXiv v4 p. 407 | The final sentence needs Indκ(C), not C: this presentable completion has all small colimits, and its κ-compact objects are closed under κ-small colimits. FinSet has finite but not countable coproducts. The [existing proof](https://github.com/higher-category-formalization/higher-topos-theory/blob/49bf5a72cf9a861e911ebcf3d3f349e4d5647875/HigherToposTheory/Chapter5/IdempotentCompletionKappaColimits.lean#L605-L634) uses the corrected argument; [Book #2302](https://github.com/higher-category-formalization/higher-topos-theory/pull/2302) supplies the independently reviewed and mounted finite and general rank witnesses; the proposition remains proved. | — | — |
| [#5522](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5522) | Prop. 5.5.8.10(6); Lemma 5.5.9.9; Cor. 7.3.4.12<br>IAS pp. 509, 519, 776 | Three proof corrections: the generating subcategory L(E), not L(D); right adjoint G preserves trivial fibrations; in the compact-sheaf proof the ambient presheaves and evaluation are on N(K(X)) (without the extra opposite). | — | — |
| [#3252](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3252) | Lemma 5.5.9.7<br>IAS pp. 519, 524–525 | The support-and-β map in (i) need not be monic; the weak-equivalence statement has a separate, independently reviewed proof in [Book PR #1176](https://github.com/higher-category-formalization/higher-topos-theory/pull/1176). | — | — |
| [#3291](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3291) | Lemma 5.5.9.8<br>IAS p. 522 | The shifted successor square omits all-fresh tuples; it needs a separate attachment for them. | — | — |

<a id="chapter-6"></a>

#### Chapter 6 — ∞-Topoi

<a id="section-61"></a>

##### Section 6.1 — ∞-Topoi: Definitions and Characterizations

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#5273](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5273) | Rem. 6.1.0.7; introduction to §6.2<br>IAS pp. 530, 570 | Literature note: Dheer, [Every ∞-topos is a sheaf ∞-topos, arXiv:2612.22604v1](https://arxiv.org/abs/2612.22604), Theorem 4.1 (p. 23), asserts existence of some small site. This is distinct from realizing every localization on a fixed site, which still fails (Dheer Example 2.10, p. 10; HTT Warning 7.2.2.31). The new theorem’s proof has not been independently verified here. [Book #2739](https://github.com/higher-category-formalization/higher-topos-theory/pull/2739) now records the negative fixed-site localization claim as proved; the varying-site reading remains open for source review. No Sullivan-premise conclusion is inferred. | — | — |
| [#5635](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5635) | Lemma 6.1.1.1 (proof)<br>IAS pp. 531–532 | The common target of f and g is Y: replace the lower-right slice and both fiber-product bases X₍/Y′₎ by X₍/Y₎. The domain of the inclusion inducing q′ is the joined product (K⋆{x}⋆{y})×Δ¹. After the lemma use X₍/S₎ in the adjunction diagram for f:S→T. The pullback criterion is unchanged. [Book proof](https://github.com/higher-category-formalization/higher-topos-theory/blob/2d3d20143ef0a4d96e1ef4703876114b25dde551/HigherToposTheory/Chapter6/ArrowPullbacks.lean#L1706-L1747). | — | — |
| [#5281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5281) | §6.1.2 (groupoid objects)<br>IAS pp. 535–536 | The groupoid-valued F and the set-valued Fₙ are presheaves, so their source is Cᵒᵖ. For a two-element object classifier and FinSet arrow 2→1, precomposition pulls two labels to four possible labels via the diagonal, not in the other direction. The mounted groupoid-object construction has correct variance. | — | — |
| [#5641](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5641) | Prop. 6.1.2.6 (proof)<br>IAS pp. 539–540 | The weak equivalence f bijective on vertices need not be mono, so h′f=gh need not be a cofibration. The nerve of the one-object monoid {1,0} with absorbing zero contracts to a point but collapses two edges. Use a section of the trivial Kan fibration g: the section is mono, a weak equivalence and bijective on vertices. The mounted proof in [Book #682](https://github.com/higher-category-formalization/higher-topos-theory/pull/682) already uses this repair; theorem not refuted. Fix the repeated restriction domain and the exceptional horn index. | [Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/682#issuecomment-7873268405) | — |
| [#3344](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3344) | Prop. 6.1.5.3<br>IAS p. 565 | Open the proof with Giraud conditions (i)–(iv), not a pre-existing ∞-topos. | — | — |
| [#4226](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4226) | Prop. 6.1.6.7 (proof)<br>IAS pp. 568–570 | The two rank conditions in the printed proof do not imply closure of κ-compact objects under pullbacks at the chosen rank. A separated-presheaf example on a three-level poset gives κ = (beth_ω)⁺ with both tests but a noncompact pullback. This is a proof gap, not a counterexample to the theorem. The [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4226#issuecomment-8127813734) reports a separately checked obstruction; [Book #2156](https://github.com/higher-category-formalization/higher-topos-theory/pull/2156) is independently reviewed, merged and mounted, proving the original conclusion for all sufficiently large regular ranks without the disputed closure step. | [Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/2156#issuecomment-8079579510) | — |

<a id="section-62"></a>

##### Section 6.2 — Constructions of ∞-Topoi

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3353](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3353) | Prop. 6.2.1.2<br>IAS pp. 573–575 | The successor uses κ-accessibility of the ambient category and the enlarged family S′. With i,j fixed the inner colimit recovers qᵢⱼ, not q. The [mounted Lean proof](https://github.com/higher-category-formalization/higher-topos-theory/pull/1779) obtains compact presentations from ambient accessibility and uses the enlarged generating family. Independent source review explicitly addresses the κ-accessibility correction; the qᵢⱼ wording has a separate [ordinary finite indexing check](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3353#issuecomment-7945948610), not a full higher-model verification of that wording. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1779)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1779#issuecomment-8001341647)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1779#issuecomment-8061927691) | — |
| [#4218](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4218) | Cor. 6.2.1.6<br>IAS pp. 576–577 | The printed accessibility argument invokes universality of all colimits in 6.2.1.5, not assumed by the corollary. [Book #2099](https://github.com/higher-category-formalization/higher-topos-theory/pull/2099) supplies a different proof using universality at a sufficiently large regular filtered rank; mounted, full statement proved. The proof gap is not a false theorem. | — | — |
| [#3163](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3163) | Construction 6.2.2.9<br>IAS p. 580 | The final plus arrow is ρ!, left Kan extension along ρ, not π!. | — | — |
| [#3080](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3080) | Prop. 6.2.3.7(3)<br>IAS p. 588 | Read F : X → Y. It takes an effective epimorphism in X to one in Y. | — | — |
| [#3143](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3143) | Rem. 6.2.3.8<br>IAS p. 588 | The base change of X → T along S → T is X ×_T S → S. The other projection need not be an effective epimorphism. | — | — |
| [#3584](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3584) | Lemma 6.2.4.5<br>IAS p. 598 | Replace F′ by its image in F, not conversely. | — | — |
| [#3174](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3174) | Prop. 6.2.4.6(2)<br>IAS p. 599 | The effective cover u″ must land in Y′, so the refinement and actual lift both typecheck. Downstream Issue comment. | — | — |

<a id="section-63"></a>

##### Section 6.3 — The ∞-Category of ∞-Topoi

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3947](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3947) | Prop. 6.3.2.2<br>IAS pp. 603–604 | Source audit of the statement quoted in the work unit: the tested functor lands in X′, the identity specialization is id_X′, and the first proof sentence establishing the topos property concerns X′. The two primed projections start at X′; the later X and Y′ refer to the given topoi. This is a typing correction, not a refutation. | — | — |
| [#3638](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3638) | Prop. 6.3.3.8; proof of 6.3.3.1<br>IAS pp. 604, 609 | Require a topos fibration, not arbitrary p or Cartesian with topos fibres. The latter fails for the tower with idempotent empty/inhabited transitions, with a split model over the actual Kan coherent nerve. The printed base N(A) is correct; the slips are N(A)ᵒᵖ in the proof of 6.3.3.1 and “Sᵒᵖ filtered” on p. 604. Full higher verification remains open. The [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3638#issuecomment-8126975188) separates the two conditions: for S = (1 ← 0 → 2), where Sᵒᵖ is filtered and S is not, geometric right adjoints given by binary products lead to a section category whose ten subterminal objects form a nondistributive lattice. The limit argument needs S filtered, not Sᵒᵖ. The higher example is not mounted. | — | — |
| [#4255](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4255) | Prop. 6.3.3.8; Thm. 6.3.3.1 (proof)<br>IAS p. 609 | Implementation follow-up to [#3638](#section-63): [Book #2155](https://github.com/higher-category-formalization/higher-topos-theory/pull/2155) proves the corrected topos-fibration case; [Book #2167](https://github.com/higher-category-formalization/higher-topos-theory/pull/2167) treats downstream filtered and small RTop limits over the corrected base. The corrected case and literal refutation ([Book #2176](https://github.com/higher-category-formalization/higher-topos-theory/pull/2176)) are now mounted. The refutation concerns the unrestricted printed statement, not the corrected topos-fibration case. | — | — |
| [#3333](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3333) | Lemma 6.3.4.2<br>IAS p. 610 | The composite in (2) takes values in D, not C. The [mounted Lean statement](https://github.com/higher-category-formalization/higher-topos-theory/blob/d43aa6291f01bc5150d32410f76b64fe5a7016c4/HigherToposTheory/Chapter6/ColimitCompletion/Statement.lean#L41-L46) uses the actual composite into D; the checked proof establishes the corrected lemma. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1869)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1869#issuecomment-8060735846) | — |
| [#3636](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3636) | Rem. 6.3.4.10<br>IAS p. 615 | Adjoint mates reverse natural transformations. For C the walking cospan, X = Spaces and Y = Fun(C,X), the printed corepresenter gives [11 components where 9 are required](https://github.com/higher-category-formalization/higher-topos-theory/blob/8e34bba90997acf82bc18dd50e42fedbad927d4d/HigherToposTheory/Chapter6/FunctorToposCorepresentability.lean#L7558-L7578). [Book #2369](https://github.com/higher-category-formalization/higher-topos-theory/pull/2369) proves that [Fun(Cᵒᵖ,X) corepresents e_C ∘ θ_X](https://github.com/higher-category-formalization/higher-topos-theory/blob/8e34bba90997acf82bc18dd50e42fedbad927d4d/HigherToposTheory/Chapter6/FunctorToposCorepresentability.lean#L3211-L3225) and that θ_X preserves small limits. | — | — |
| [#3571](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3571) | Prop. 6.3.5.5 (proof); Cor. 6.3.5.6<br>IAS pp. 618, 620–621 | Strict precomposition need not be a left fibration. Replace its source up to equivalence and use the homotopy fibre. The slice of spaces over the empty object is equivalent to a point and can have multiple presentations. In the proof the arrow from 1_U targets U. The right Kan extension is from the full subcategory including 1_U. The [mounted Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/d785e711c84a8f7cd1aa1673666729a0dd96da7d/docs/ledger.csv#L1162-L1163) records 6.3.5.5 as proved and 6.3.5.6 as refuted as printed. [Book PR #1400](https://github.com/higher-category-formalization/higher-topos-theory/pull/1400) proves the replacement up to equivalence. | — | — |
| [#3570](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3570) | Rem. 6.3.5.7; Cor. 6.3.5.9 (proof)<br>IAS pp. 618–619 | In 6.3.5.7, replace the target Z of the slice projection by X. Its right adjoint is φ* from X to Z = `X_{/V}`. In the converse of 6.3.5.9, replace `U ≃ Z_{/V}` by `Y ≃ Z_{/V}`, as supplied by the étale map `g_*`. The arrow U → V defines an object W of that slice, with `X ≃ Y_{/W}`. The [Book review](https://github.com/higher-category-formalization/higher-topos-theory/pull/1408#issuecomment-7951093167) records both corrections. | — | — |
| [#3916](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3916) | Rems. 6.3.5.17–18 (proof/notation)<br>IAS p. 627 | The definition of S′ is circular as printed; a base-change saturation argument needs justification. Precomposition by f* reverses the displayed direct-image direction. [Book PR #1711](https://github.com/higher-category-formalization/higher-topos-theory/pull/1711) documents partial results, not the full general claims. | — | — |
| [#3665](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3665) | Lemma 6.3.5.21<br>IAS pp. 628–629 | Condition (b) already has the common target. In (c) compare S(f)→S(id_Y); in (d) right Kan extend. The representing Hom is over LTop; keep fibrewise limit conditions. The [étale section mate](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3665#issuecomment-8031529484) repairs (a)↔(b) using the original graph/projection adjunction, conditional on coherent section and slice infrastructure; not a proof of the whole lemma. [Book #2278](https://github.com/higher-category-formalization/higher-topos-theory/pull/2278) is reviewed and mounted with the nondegenerate spaces × spaces witness, max/min deformations, and corrected (b)↔(c)↔(d) sheaf restriction comparison. The global (a)↔(b), LTop and p₀ conditions and the whole lemma remain open. | — | — |
| [#5580](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5580) | Prop. 6.3.6.2 (proof)<br>IAS pp. 635–636 | Choose a small model of Y′ (the τ-compact objects), not Y, and use τ, not κ, in the compactness adjective; the later κ=ω is intentional. | — | — |

<a id="section-64"></a>

##### Section 6.4 — n-Topoi

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#5586](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5586) | Prop. 6.4.1.6 (proof)<br>IAS p. 640 | Use P≤n−1(C), not P≤n(C). For n=1, a left-exact colimit-preserving localization from groupoids to sets cannot send BC₂ to a point while preserving its based self-pullback. | — | — |
| [#5267](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5267) | Example 6.4.3.3<br>IAS p. 645 | The unrestricted Hom-wise internal-equivalence-relation reading fails in finite ordinals of cardinality at most eight: the total relation on two points has representing pairs and triples of sizes four and eight, but no representing quadruples (size sixteen). The equivalence for finite-chain-representable relations remains; in any small category the unrestricted equivalence holds iff every relation’s first projection has a kernel pair. See [#4156](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4156) and the [mounted qualified ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/78e88e53a14faee8f0929e302ba792511d2c96e4/docs/ledger.csv), [Book #2739](https://github.com/higher-category-formalization/higher-topos-theory/pull/2739). Refuted only at the unrestricted reading. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/blob/78e88e53a14faee8f0929e302ba792511d2c96e4/Examples/EffectiveEquivalenceRelationsKernelPair.lean)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5267#issuecomment-8169604618) | — |
| [#5622](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5622) | Prop. 6.4.4.7 (proof)<br>IAS p. 652 | The full Cat∞-valued classifier is Oⁿ_X, not the Cartesian core O⁽ⁿ⁾_X. For n=1 the fiber over * has the noninvertible map ∅→*. | — | — |
| [#5624](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5624) | Prop. 6.4.4.9(iv) (proof)<br>IAS p. 653 | The bottom-right vertex of the first Cartesian square is W̄₋₁, not U₀×W̄₋₁; the truncation bound is fixed n−2, not the varying simplicial degree. | — | — |
| [#3577](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3577) | Lemma 6.4.5.6 (proof)<br>IAS pp. 655–656 | The truncation of Y maps to sheaves on C, not sheaves on Y. The theorem and the proof square already have the correct site. | — | — |

<a id="section-65"></a>

##### Section 6.5 — Homotopy Theory in an ∞-Topos

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3753](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3753) | Rem. 6.5.1.8<br>IAS p. 661 | If the test includes m = −2, the inclusion of a point into a discrete two-point space has trivial relative homotopy groups but fails to be an equivalence. For a boundedly truncated map, the [group test](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter6/TruncatedHomotopyDetection.lean#L186) works for m ≥ −1. At m = −2 it also needs [effective epimorphy](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter6/TruncatedHomotopyDetection.lean#L235). | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter6/TruncatedHomotopyDetection.lean#L316)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1554#issuecomment-7980985705) | — |
| [#3645](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645) | Rem. 6.5.1.15<br>IAS p. 662 | The human check covers the counterexample for n = ∞. Infinity-connective morphisms in presheaves are equivalences, while those in a nonhypercomplete localization need not be. Restrict the claim to finite n. [Book PR #1462](https://github.com/higher-category-formalization/higher-topos-theory/pull/1462) merged. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645#issuecomment-8082655630) | [@ochachacha](https://github.com/ochachacha) |
| [#3647](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3647) | Rem. 6.5.1.15 (formal counterexample)<br>IAS p. 662 | Formal counterpart of [#3645](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645): independently reviewed [Book PR #1462](https://github.com/higher-category-formalization/higher-topos-theory/pull/1462) is merged; no proof of the unrestricted statement. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1462)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3647#issuecomment-7965307198) | — |
| [#3085](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3085) | Lemma 6.5.2.3<br>IAS pp. 666–667 | The conclusion is a C′-subcategory localization of the object C. Taking all objects as local would incorrectly force an equivalence. The [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3085#issuecomment-8132130926) reports the converse under Cartesian closure: reflectivity and closure under Cartesian pullback give an ambient reflector with unit over base equivalences, and ambient vertical localization reflects in the strict fiber. External, not mounted. | — | — |
| [#3250](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3250) | Lemma 6.5.2.7<br>IAS p. 668 | Use (n−1)-truncated morphisms at finite rank and the intersection of the finite-rank classes at infinity. The ambient category in the statement is Fun(Δ¹,X), not X (p. 667). The [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3250#issuecomment-8132266350) also reports an external sharpness proof: in any nondegenerate ∞-topos one has exactly n-connective, n-truncated maps distinguishing the finite rank tests; a set of finite ranks detects the intersection exactly when unbounded. The degenerate topos is an exception; this is not a mounted result. | — | — |
| [#3672](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3672) | Prop. 6.5.2.8<br>IAS p. 668 | The last step needs 1-connectivity, not 0-connectivity; the original ∞-connectivity is sufficient. | — | — |
| [#3667](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3667) | Prop. 6.5.2.13<br>IAS p. 670 | The hypercomplete target inverts the image f*(u). [Book #1390](https://github.com/higher-category-formalization/higher-topos-theory/pull/1390) treats a supplied localization. The [proof of 6.5.2.13](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/HigherToposTheory/Chapter7/HypercompletionExistence.lean#L236-L242) gives the isomorphism for a hypercomplete Y. | — | — |
| [#5599](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5599) | Prop. 6.5.2.14 (proof)<br>IAS p. 670 | The representable χ_C is a functor Cᵒᵖ→Set. For C=[1], Hom(0,0)=1 but Hom(1,0)=∅. | — | — |
| [#5605](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5605) | Before Counterexample 6.5.4.2<br>IAS p. 682 | The target of the base-change transformation is π′_*ψ′*, not π′*ψ′*. The later occurrence is already correct. | — | — |

<a id="chapter-7"></a>

#### Chapter 7 — Higher Topos Theory in Topology

<a id="section-71"></a>

##### Section 7.1 — Paracompact Spaces

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3304](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3304) | Prop. 7.1.2.1<br>IAS pp. 692–693 | Both relative singular maps in (W) and (F) are covariant in the target over X. | — | — |
| [#3103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3103) | Lemma 7.1.4.1(2)<br>IAS p. 698 | Require the test subset to be nonempty. The empty test would force a greatest index, not just the least index in the hypothesis. | — | — |
| [#3528](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3528) | Lemma 7.1.4.2 (scope)<br>IAS pp. 700–701 | The proof uses paracompactness and an open Fσ basis, not an arbitrary space. Retain the paracompact Hausdorff scope of the following theorem; the proof gap does not by itself refute the unit assertion. [Book PR #1362](https://github.com/higher-category-formalization/higher-topos-theory/pull/1362) uses the restricted scope. | — | — |
| [#3281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3281) | Lemma 7.1.5.2<br>IAS pp. 704–705 | The literal support subcomplex need not be Kan or admit a common witness for finite parameters; its inclusion is still a homotopy equivalence. | — | — |
| [#3548](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548) | Lemma 7.1.5.2; Rem. 7.1.5.3; consequence for 7.1.5.7<br>IAS pp. 704–706, 709 | Independent point-fibre horn confirms [#3281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3281). The same horn obstructs the printed closed-subspace Kan fibration even for a nonempty closed subspace; the tower proof in 7.1.5.8 needs additional justification. The second inclusion in 7.1.5.3 is distinct. A [finite-pair approximation argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548#issuecomment-8028008497) proposes the weaker general weak homotopy equivalence of the literal inclusion, without Kan-ness; the [mounted proof](https://github.com/higher-category-formalization/higher-topos-theory/blob/172a554246dd070391bc174e362a0cbb718f63b1/HigherToposTheory/Chapter7/LocallyFiniteSupportHomotopyEquivalence.lean#L799-L801) gives a simplicial homotopy inverse by a different argument. [Book #1373](https://github.com/higher-category-formalization/higher-topos-theory/pull/1373) verifies the [failure of the Kan condition](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/HigherToposTheory/Chapter7/BaseChangeRealization.lean#L1526) over a point. | — | — |
| [#3673](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3673) | Cor. 7.1.5.5<br>IAS p. 708 | Shrink the locally finite ambient opens by ambient extensions of the prescribed Uᵥ and normalize the primed coordinates. [Book #1441](https://github.com/higher-category-formalization/higher-topos-theory/pull/1441) proves the [local extension in (a)](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/HigherToposTheory/Chapter7/ClosedSubspaceSectionExtension.lean#L884-L893). The [ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/docs/ledger.csv?plain=1#L1336) lists the remaining steps for the full corollary. | — | — |
| [#3583](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583) | Lemma 7.1.5.7; Prop. 7.1.5.8<br>IAS pp. 709, 711 | Downstream of [#3281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3281) and [#3548](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3548): nonempty closed restriction can fail Kan lifting. K in the strict-limit comparison is the full mapping space, not Map⁰; the tower proof gap is not a counterexample to the theorem. Separate descent proofs cover all space-valued sheaves if stage interiors cover, and ordinary set sheaves under the original paracompact Hausdorff closed exhaustion. A [proposed finite-truncation argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583#issuecomment-8027368841) yields [stagewise Postnikov-completed descent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583#issuecomment-8031669527) conditional on that argument; untruncated descent follows with convergence on the ambient space and stages, for example with a paracompact Hausdorff open cover of finite covering dimension locally (no uniform bound). The [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583#issuecomment-8128743700) reports a different full space-valued descent argument using countable closed-cover detection on paracompact Hausdorff spaces, iterated diagonals and shrinking. It does not establish the disputed Kan lifting. The [mounted proof of 7.1.5.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/172a554246dd070391bc174e362a0cbb718f63b1/HigherToposTheory/Chapter7/ClosedCoverEquivalenceDetection.lean#L1281-L1286) follows this argument for every paracompact Hausdorff closed exhaustion, without 7.1.5.7. | — | — |
| [#3829](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3829) | Rem. 7.1.6.2<br>IAS p. 714 | Under Definitions 5.3.4.5 and 5.4.2.5, a small ∞-category C with finite limits also needs [idempotent completeness](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/SmallProObjects.lean#L317) for every functor C → spaces to be accessible. The weaker claim about [preserving existing colimits](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/SmallProObjects.lean#L274) holds for sufficiently filtered diagrams. The [characterization of left exact functors](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/SmallProObjects.lean#L194) by Ind-objects of Cᵒᵖ still holds. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/Examples/FiniteLimitsNotIdempotentComplete.lean#L271)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/1613#issuecomment-7983764407) | — |
| [#3657](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3657) | Rem. 7.1.6.5<br>IAS p. 714 | Take Sh(Y)→Sh(X) after passing to the opposite functor category. | — | — |

<a id="section-72"></a>

##### Section 7.2 — Dimension Theory

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#5621](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5621) | Prop. 7.2.1.10 (proof)<br>IAS p. 720 | For m=0, start the cover over X(n), not X(0), when n>0. Early maps need only be effective epimorphisms. Shift the tower to n and descend afterwards. | — | — |
| [#3851](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3851) | Rem. 7.2.1.16<br>IAS p. 723 | Both lower corners can fail finite localicity (Hilbert-cube basis, Exodromy, Warning 3.2.6). Ordinary localization at maps between discrete presheaves also fails. Both counterexamples remain outside Lean. [Book #1616](https://github.com/higher-category-formalization/higher-topos-theory/pull/1616) and [#2205](https://github.com/higher-category-formalization/higher-topos-theory/pull/2205) prove the sheaf pullback in RTop for every small site. [Finite limits in hC](https://github.com/higher-category-formalization/higher-topos-theory/blob/39b24c7011d8caf6e3d62f138a174ee68c0b53cc/HigherToposTheory/Chapter7/HomotopyCategorySheavesRTop.lean#L106-L111) suffice for both lower corners to be 1-localic. | — | — |
| [#3184](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3184) | Prop. 7.2.2.4(2)<br>IAS p. 725 | The second product factor is U(S′), as in the displayed pair of restriction maps. | — | — |
| [#3472](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3472) | Lemma 7.2.2.10<br>IAS p. 726<br>2012 p. 724 | Without finite products, forgetting the basepoint need not preserve the Segal square of a group object. A two-element group gives a 10-versus-9 test. Finite products suffice; [Book PR #1285](https://github.com/higher-category-formalization/higher-topos-theory/pull/1285) proves the finite-limit version. The application to ∞-topoi survives. | — | — |
| [#3598](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3598) | Lemma 7.2.2.11(2)(c)<br>IAS p. 728 | The conclusion is n-connectivity, not (n−1)-truncatedness. Downstream source note. | — | — |
| [#3660](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3660) | Notation 7.2.2.22<br>IAS p. 731 | The left vertical arrow is f′, the right is f. | — | — |
| [#3855](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3855) | Rem. 7.2.2.23<br>IAS pp. 731–732 | Under the homotopy-class convention for bands, the second forgetful functor Band(X)→hX may fail to be an ordinary Grothendieck fibration; a sign local system over BC₂ identifies two composites with distinct vertical factors. A coherent model or fixed-map convention must be distinguished. In [the paper argument](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3855#issuecomment-8173348581), factoring the identified map through a proposed Cartesian lift gives two different vertical factorizations (compose with fibre negation); the fixed-band pullback on p. 732 only uses the first projection. The comparison to the actual projection remains unformalized. | — | — |
| [#3662](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3662) | Lemma 7.2.2.25<br>IAS pp. 733–734 | The displayed Z′ allows all squares. Unbanded gerbe maps require pullback squares, and Z″ selects those inducing the identity on the band. The third fibre uses ψ″. For K(ℤ/3,2) over a point, unrestricted, unbanded and banded maps have respectively three, two and one components. [The correction concerns the proof](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3662#issuecomment-7981120456). The lemma stands in this example. | — | — |
| [#3319](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3319) | Rem. 7.2.3.3<br>IAS p. 738 | Compact Hausdorffness alone does not give the finite-complex inverse-limit converse; compact metrizability suffices. Mardešić, Theorem 4. Alternatively retain compact Hausdorffness and use compact metrizable stages of bounded dimension (Mardešić, Theorem 1). | — | — |
| [#2986](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2986) | Remarks 7.2.4.3–4<br>IAS pp. 742–743 | In 7.2.4.3 the two subspaces are U and X∖U. For 7.2.4.4 add T₀ to the dimension-zero ⇒ Hausdorff direction: two indiscrete points form a Heyting space of dimension zero but are not Hausdorff. The corrected theorem and explicit counterexample are already in [Book #953](https://github.com/higher-category-formalization/higher-topos-theory/pull/953). [Independent integration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2986#issuecomment-7888638951). | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/blob/064ddecad5165e5cecf5df60b9e7412ccdd5be09/Examples/HeytingDimension.lean#L308-L353) | — |
| [#3659](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3659) | Prop. 7.2.4.5(3)<br>IAS p. 743 | A neighbourhood disjoint from U gives b∉B, not b∈B. Use the strict frontier bound. [Book PR #953](https://github.com/higher-category-formalization/higher-topos-theory/pull/953) merged. Under quasi-sobriety any closed cover gives the frontier equality; a common finite dimension bound descends by finite specialization chains. At the limit ordinal ω a countable closed cover by finite chains times Sierpiński need not bound the ambient dimension (the infinity fiber is not cocompact). The printed finite cocompact theorem stands. [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3659#issuecomment-8201778520). | — | — |
| [#4216](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4216) | Prop. 7.2.4.7 (proof)<br>IAS pp. 743–744 | The forward induction requires boundary dimension strictly below α, not ≤ α. The finite irreducible components of a proper boundary have strictly smaller rank. The mounted proof uses a strict bound; the proposition stands. [Book #2318](https://github.com/higher-category-formalization/higher-topos-theory/pull/2318) supplies the independently reviewed and mounted finite Alexandrov-chain witness and strict bounds including limit ordinal ranks. | — | — |
| [#3854](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3854) | Rem. 7.2.4.11<br>IAS p. 744 | In the proof split at m≤k, not m≤n. Either printed choice can fail on a point; the mounted proof already uses k. | — | — |
| [#3013](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3013) | Lemma 7.2.4.12<br>IAS pp. 744–745 | The stronger printed bound fails even on a point. The bound used in 7.2.4.13 is < m − k; the argument from strong connectivity applies to compact open U. If cocompactness is relative to U, arbitrary noncompact U can fail even the corrected bound; keep U compact open. | — | — |
| [#3857](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3857) | Thm. 7.2.4.14 (proof)<br>IAS p. 747 | In gluing, delete E=(V∖U)∩closure(K), not the entire boundary in V. The [four-point Heyting space](https://github.com/higher-category-formalization/higher-topos-theory/blob/8e34bba90997acf82bc18dd50e42fedbad927d4d/HigherToposTheory/Chapter7/HeytingVanishingGluingErratum.lean#L1022-L1055) in [Book #2450](https://github.com/higher-category-formalization/higher-topos-theory/pull/2450) detects the erroneous equality. The corrected dimension argument proves the theorem. | — | — |
| [#3856](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3856) | Cor. 7.2.4.15<br>IAS p. 747 | A continuous non-spectral map from [0, ω₁] × S to the Sierpiński space S satisfies the dimension-image condition, yet its direct image of a strongly 0-connective torsor stack fails strong 0-connectivity. [Book PR #2124](https://github.com/higher-category-formalization/higher-topos-theory/pull/2124) formalizes the counterexample. The [corrected theorem](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/HeytingVanishing.lean#L3990) retains the dimension-image condition and assumes spectrality. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/HeytingPushforwardCounterexample.lean#L3822)<br>[Independent](https://github.com/higher-category-formalization/higher-topos-theory/pull/2124#issuecomment-8076223074) | — |

<a id="section-73"></a>

##### Section 7.3 — The Proper Base Change Theorem

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#5590](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5590) | Prop. 7.3.3.9 (proof)<br>IAS p. 768 | In the middle of the comparison diagram use P(X;P(C)), not P(X;P(𝒳)). For the terminal left-exact localization of P([1]), the two middle categories need not agree. | — | — |
| [#5592](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5592) | Lemma 7.3.4.8 (proof)<br>IAS pp. 770–771 | In the pointwise limit test use K_W(K), not K_W(X); the constant diagram at F(K) takes values in C, not necessarily spaces. | — | — |
| [#3578](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3578) | §7.3 opening<br>IAS p. 749 | The displayed pushforward comparison goes from sheaves on X′ to sheaves on Y, not the reverse. The base-change mate already goes from X to Y′. | — | — |
| [#3240](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3240) | Rem. 7.3.1.17<br>IAS p. 755 | Properness of the sheaf-topos map need not imply universal closedness of the underlying map of spaces. Even T₀ alone does not suffice. Under the stronger assumption of a bijection on opens, surjectivity is equivalent to universal closedness; a sober source and T₀ target give a homeomorphism. The [Follow-up](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3240#issuecomment-8129028005) reports a general point-lifting criterion under geometric properness: for each irreducible closed D, if closure p(D) equals closure {y}, then y is in p(D). This is equivalent to universal closedness under the stated properness hypothesis. External, not mounted. | — | — |
| [#3664](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3664) | Prop. 7.3.2.7<br>IAS p. 761 | Use the fully faithful inclusion π_*, not reflector π*. [Book PR #1175](https://github.com/higher-category-formalization/higher-topos-theory/pull/1175) merged. | — | — |
| [#3732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3732) | Lemma 7.3.3.5<br>IAS p. 765 | Axes union is not full. Haine–Ramzi–Steinebrunner Cor. 5.9 repairs the full hull and slice comparisons; [Book PR #1513](https://github.com/higher-category-formalization/higher-topos-theory/pull/1513) uses a separate route. | — | — |
| [#3516](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3516) | Cor. 7.3.4.10 (scope)<br>IAS pp. 773–774 | Read locally compact Hausdorff as in 7.3.4.9; intersections of compact subsets need not be compact without Hausdorffness. Even with compact finite pairs, the germs of the sheaf of maps into a discrete two-point set at two nonseparated points give a diagonal, not the required pullback. [Book PR #1335](https://github.com/higher-category-formalization/higher-topos-theory/pull/1335) is mounted with the contextual hypothesis. | — | — |
| [#3668](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3668) | Cor. 7.3.4.11<br>IAS p. 775 | Correct compact/open index and interchange upper φ_U and φ_K labels; keep the bottom arrows. | — | — |
| [#3130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3130) | Lemma 7.3.5.1 and Thm. 7.3.5.2<br>IAS pp. 777–778 | Reverse both displayed restriction squares: they start at the value on the union and end at the intersection. See also [#3322](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3322). | — | — |
| [#3322](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3322) | Lemma 7.3.5.1 and 7.3.5.2<br>IAS pp. 777–778 | Same display correction as [#3130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3130). In the theorem the intersection term also needs the subscript ₀. The same reversal occurs in Proposition 6.5.4.4, IAS p. 683; start with the union and end with the intersection. | — | — |
| [#4075](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4075) | (ZR3) before Prop. 7.3.6.10<br>IAS p. 784 | Clarify boundedness on all power-bounded elements A° for raw higher-rank valuations. On Qₚ⟨T⟩ the Gauss valuation refined by negative residue degree is continuous and extends the scalar norm, but v(T)=(0,−1); it excludes a presentation of the entire rigid disk. This is a proposed point-description correction, not a refutation of the cell-like comparison. [Huber, Lemma 4.4 and Prop. 4.5][huber-valuation]. [Book #2286](https://github.com/higher-category-formalization/higher-topos-theory/pull/2286) has an independently reviewed bounded-valuation counterexample and Gauss-fiber calculation; the PR is merged and mounted (raw Gauss closure of P¹ over Fₚ versus the bounded affine-line locus in the stated scheme-theoretic sense, with open inclusion). The global proposition is still planned. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4665#issuecomment-8107187686) | — |

#### Appendix A

<a id="section-a1"></a>

##### Section A.1 — Category Theory

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#3427](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3427) | Rem. A.1.2.6<br>IAS p. 791<br>2012 p. 790 | For the four-element Boolean lattice, the ordinary lifting classes force two middle objects that obstruct enrichment. The ordinary factorization still exists. [Book PR #1247](https://github.com/higher-category-formalization/higher-topos-theory/pull/1247) formalizes the obstruction. The [corrected criterion](https://github.com/higher-category-formalization/higher-topos-theory/blob/43d9eb0eca26c4ff94c0de3b5a28954c3028141e/HigherToposTheory/Chapter1/EnrichedSmallObjectRepair.lean#L2568-L2598) keeps both ordinary classes. Let V be monoidal with pullbacks and C a tensored and cotensored V-category with locally presentable underlying category. For a small generating family I, an endpoint-preserving enriched functorial factorization exists exactly when every tensor of a generator belongs to the weak saturation of I. In the [powerset family](https://github.com/higher-category-formalization/higher-topos-theory/blob/43d9eb0eca26c4ff94c0de3b5a28954c3028141e/HigherToposTheory/Chapter1/EnrichedSmallObjectRepair.lean#L2884-L2894), this means that every supported singleton is a generator. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1247) | — |
| [#2761](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761) | Example A.1.5.4<br>IAS p. 800 | Each stage map is a pushout of a member of S. It need not belong to S unless the class is closed under pushouts. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761#issuecomment-7892042135) | — |
| [#2965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965) | Lemma A.1.5.11<br>IAS p. 806<br>2012 p. 805 | Compactness is asserted for the descended root X′, not the arbitrary original root X. | [Human · supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965#issuecomment-7892042700) | — |

<a id="section-a2"></a>

##### Section A.2 — Model Categories

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#2910](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2910) | Lemma A.2.6.9, observations (ii)–(iii)<br>IAS pp. 822–823 | The intermediate subset needs to be **good**. In (iii) the pushout gives the bottom horizontal leg, not the lower vertical leg. The statement is unchanged. | — | — |
| [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881) | Rem. A.2.9.10<br>IAS pp. 836–837 | The incoming colimit computes the latching object. The dual outgoing limit computes the matching object. If nonidentity right endomorphisms are allowed, the incoming slice must exclude equal endpoints. | — | — |
| [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852) | A.2.9.14–17, .19–20, .22(ii), .23, .26<br>IAS pp. 837–842, 845, 847 | Distinguished endomorphisms can obstruct stage pushouts, both existence and uniqueness of extensions, lifting and the coend pushout-product. Exclude them in the strict Reedy setting; the local stage condition is also necessary for the original Joyal homotopy pushout. A.2.9.20 needs the right-sided condition; its induction asserts a cofibration. See [Book #929](https://github.com/higher-category-formalization/higher-topos-theory/pull/929), [#1593](https://github.com/higher-category-formalization/higher-topos-theory/pull/1593), [#1382](https://github.com/higher-category-formalization/higher-topos-theory/pull/1382) (1593 and 1382 merged; corrected stage theorem mounted). [Book #1958](https://github.com/higher-category-formalization/higher-topos-theory/pull/1958) is now mounted: [corrected comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/HigherToposTheory/Chapter1/ReedyModelQuillenEquivalencesComplete.lean#L101-L125) with trivial distinguished endomorphisms and [combinatorial counterexample](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/Examples/ReedyModelQuillenEquivalencesComplete.lean#L475-L486) to the literal A.2.9.23, marked refuted. | — | — |

<a id="section-a3"></a>

##### Section A.3 — Simplicial Categories

| Issue | Passage | Report | Checks | Checked by |
| --- | --- | --- | --- | --- |
| [#2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938) | Rem. A.3.1.9; Prop. A.3.1.10<br>IAS pp. 854–856 | The enriched action of G yields the mate F(S⊗X)→S⊗FX, not its reverse. Mounted [Book #2265](https://github.com/higher-category-formalization/higher-topos-theory/pull/2265) refutes the printed enrichment construction and literal natural reverse mate using Pos and Sd⊣Ex. The [ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/a686e3f8ad8f7aa765189f849f4fa2eba5ef3b1a/docs/ledger.csv#L1625-L1626) records A.3.1.9 as refuted and A.3.1.10 as proved with the [variance correction](https://github.com/higher-category-formalization/higher-topos-theory/blob/a686e3f8ad8f7aa765189f849f4fa2eba5ef3b1a/docs/proof-deviations.csv#L5-L6). An independent one-edge-circle example [formalized in Book #2469](https://github.com/higher-category-formalization/higher-topos-theory/pull/2469) rules out even a pointwise reverse weak equivalence. It fails the printed premise and does not refute the conditional biconditional. A graded-vector-space example also shows that an independently chosen reverse isomorphism is insufficient unless compatible with the specified enriched G. The [project reading](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938#issuecomment-8172117398) requires a weak equivalence on the specified forward mate for cofibrant inputs. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/2265)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938#issuecomment-8114691375) | — |
| [#3356](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3356) | Before Def. A.3.2.1<br>IAS p. 857 | A cofibrant unit does not make the arbitrary underived localization strong monoidal. Derived right-lax localization is used in [Book #1641](https://github.com/higher-category-formalization/higher-topos-theory/pull/1641), with comparison to the strong construction when all objects are cofibrant; merged and mounted. | — | — |
| [#5546](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5546) | Before Prop. A.3.2.4<br>IAS p. 858 | C₀ is a collection of maps of S-enriched categories, in Cat_S, not a collection of morphisms in S. | — | — |
| [#3253](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3253) | Rem. A.3.2.17; A.3.2.20–21<br>IAS pp. 863–864 | Even A1–A4 together do not force all objects cofibrant; separate the literal A5 domain from the intrinsic inversion test. [Harpaz’s construction](https://mathoverflow.net/a/243418). [Mounted Lean counterpart](#lean-htt-book). | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1204) | — |
| [#4222](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4222) | Lemma A.3.2.20<br>IAS p. 864 | Same square-zero example as [#3253](#section-a3). A5 as defined requires all objects cofibrant. The monoidal left Quillen inclusion from sets into the square-zero model does not ensure this. [Book #2069](https://github.com/higher-category-formalization/higher-topos-theory/pull/2069) mounted; literal row refuted, intrinsic inversion condition alone not refuted. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/2069) | — |
| [#4308](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4308) | Rem. A.3.2.21<br>IAS p. 864 | Reverse-transfer counterpart to [#3253](#section-a3) and [#4222](#section-a3): a square-zero model maps by a monoidal left Quillen equivalence to sets. The literal A5 domain fails in the source, but the intrinsic inversion test alone holds in both. [Book #2195](https://github.com/higher-category-formalization/higher-topos-theory/pull/2195), mounted with [Hub #4490](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4490). | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/2195) | — |
| [#2949](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2949) | Lemma A.3.2.26<br>IAS pp. 865–866 | A [Lean-checked counterexample in #2944](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869) shows that the fixed-object-function mapping-space corners need not be fibrant and the indicated vertical maps need not be fibrations. Separately, “vertical” should read “horizontal” in (a) and in the conclusion, as in the application on p. 868; corner fibrancy still fails. This does not refute A.3.2.24, which is [proved without the lemma](https://github.com/higher-category-formalization/higher-topos-theory/blob/172a554246dd070391bc174e362a0cbb718f63b1/HigherToposTheory/Chapter3/EnrichedModel/EnrichedFibrations.lean#L610-L612). [Shared #857](https://github.com/higher-category-formalization/lean-formalizations/pull/857) checks the fixed-label ordinary diagonal for supplied batched relative cell complexes. [Shared #859](https://github.com/higher-category-formalization/lean-formalizations/pull/859) treats fixed-label retracts under its supplied assumptions. This does not establish the unrestricted theorem. | [Machine](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869) | — |
| [#3361](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3361) | Prop. A.3.3.8<br>IAS pp. 872–873 | Keep the proof's object and Hom types consistent with the stated direction of f. | — | — |
| [#2868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2868) | Prop. A.3.3.9 (proof)<br>IAS pp. 873–874 | The claim stands. Use the retract of restriction functors constructed with left Kan extensions and Beck–Chevalley mates; a raw restriction along either retraction need not preserve projective cofibrations. | — | — |
| [#3278](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3278) | Lemma A.3.4.15<br>IAS p. 891 | The second factor v″ should be a projective trivial fibration, not an injective trivial cofibration. | — | — |
| [#3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109) | Rem. A.3.5.8<br>IAS p. 894 | A cross-rank marked zero morphism in integer-module enrichment may belong to no lower chart. [Book #2102](https://github.com/higher-category-formalization/higher-topos-theory/pull/2102) mounted the literal refutation. The colimit localizes at one copy of each mark per connected component of its stage support; connected support suffices for the original strict comparison. | — | — |
| [#3176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3176) | Prop. A.3.5.10<br>IAS p. 895 | The text names C as the homotopy colimit. The display and proof use C[W⁻¹]. The walking arrow with a single rank distinguishes these targets. With the two incomparable ranks of [#3109](#section-a3), neither chart contains the mark and [even the localized category fails to be the homotopy colimit](https://github.com/higher-category-formalization/higher-topos-theory/blob/6a9de5772cae0e0707afff758f9b370d7a184f06/HigherToposTheory/Chapter3/EnrichedModel/FilteredHomotopyColimitCrossRank.lean#L1185-L1229). | — | — |
| [#3093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3093) | Def. A.3.6.5<br>IAS p. 899 | Read the unspecified strong cofibrancy of F′ as projective cofibrancy, matching the proof's two tensor diagrams. [Book #1494](https://github.com/higher-category-formalization/higher-topos-theory/pull/1494) is mounted; the global predicate now ranges over fibrant objects without the unused enrichment binder. | — | — |
| [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974) | Rem. A.3.6.7<br>IAS p. 899 | Both invariance assertions fail for the printed strict-product hypothesis: in the diamond model, e ≃ 1 but e × y = 0, while the homotopy product is y. Require pointwise homotopy products; the original condition is sufficient and equivalent in right proper model categories. [Reviewed Book #1754](https://github.com/higher-category-formalization/higher-topos-theory/pull/1754), mounted; the literal row is refuted. A [source-level characterization](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974#issuecomment-8041911204) replaces right properness by preservation of weak equivalences between cofibrants under product with the fixed fibrant factor. | — | — |
| [#3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091) | Prop. A.3.6.10<br>IAS p. 900 | The final Hom target in (ii) ⇒ (i) is [X] rather than the repeated [P]. | — | — |
| [#3100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3100) | Lemma A.3.6.14<br>IAS p. 902 | The projection lands in Aᵒᵖ, so G must have source Aᵒᵖ for π*G and the right Kan extension to type-check. | — | — |
| [#3407](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3407) | Prop. A.3.6.15<br>IAS pp. 902–903 | The proof lacks an off-diagonal map W(a) → Y(b); the theorem is distinct from the ill-typed construction. Separately the reduction to a simplicial model must transport the derived multiplication condition, not the printed strict-product condition; see [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974). | — | — |
| [#3069](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3069) | Lemma A.3.7.1<br>IAS p. 908 | In the proof use the second pushout A ⨿_{A′} Y, not A′ ⨿_A Y. The original legs are A′ → A and A′ → Y. | — | — |

### Jacob Lurie — Higher Algebra

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#5055](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5055) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=19) | Remark 1.1.1.7 | 19 | The cofiber restriction need not be a Kan fibration on all arrows of a pointed category. A rank-one endomorphism of a two-dimensional vector space in the full category of even-dimensional vector spaces has no cokernel. Restrict the target to arrows admitting cofibers; when all cofibers exist the original trivial-fibration conclusion holds. [HA #20](https://github.com/higher-category-formalization/higher-algebra/pull/20) states the correction; its proof remains separate. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5055#issuecomment-8144158086) | — |
| [#5094](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5094) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=30) | Lemma 1.1.3.3 | 30 | Add nonemptiness: the empty full subcategory of the terminal stable category is closed under cofibers and translations but has no zero object. With an object, the cofiber of its identity supplies zero. [HA #48](https://github.com/higher-category-formalization/higher-algebra/pull/48) separates fiber closure from the corrected stability claim. The unconditional fiber-closure and the corrected nonempty stability result are now separately proved and mounted; see [#5330](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5330#issuecomment-8171646292). | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5094#issuecomment-8146896654) | — |
| [#5125](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5125) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=35) | Proposition 1.1.4.5 | 35 | The cited HTT 5.4.7.11 requires a categorical fibration, but the HA hypothesis is only an inner fibration with edgewise exact coCartesian restrictions. Use the restrictions over simplices and their homotopy pullbacks instead. The statement is proved in [HA #174](https://github.com/higher-category-formalization/higher-algebra/pull/174), mounted via [#5476](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5476); proof issue [#5365](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5365). | — | — |
| [#5365](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5365) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=35) | Proposition 1.1.4.5 | 35 | Proof and independent review of the repair recorded in [#5125](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5125); no additional source discrepancy. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5365#issuecomment-8176819103) | — |
| [#5188](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5188) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=49) | Proposition 1.2.2.7 | 49–51 | Proof-index errors: on p. 50 the incoming differential starts at Eᵣ^(p+r,q−r+1), not Eᵣ^(p+r,q+r−1); on p. 51 the inclusion from Eᵣ^(p,q) is into π_(p+q) X(p−1,p+r−1), not the larger interval ending at p+r. Use the defining image for the monomorphism. The right (not left) vertical composite below the second diagram on p. 50 factors through zero; the last term in the second pullback diagram on p. 51 has degree p+q−1, not n−1. The p+r on p. 50 in the boundary map remains correct. The proposition is unchanged. [HA #87](https://github.com/higher-category-formalization/higher-algebra/pull/87) documents both corrections. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5188#issuecomment-8152025006)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5188#issuecomment-8152179618) | — |
| [#5170](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5170) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=64) | Example 1.2.3.27; Proposition 1.2.3.28 | 64–65 | Objectwise lattice-tensor values do not determine the functor: complex conjugation gives a different additive functor with the same isomorphism classes; specify a natural unit identification. Separately, in the proof of 1.2.3.28 use lower-degree subcomplexes and reverse the vertical arrows, not quotient projections for a differential lowering degree. The quasi-isomorphism assertion is unchanged. [Uniqueness report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5170#issuecomment-8151354624); [proof correction](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5170#issuecomment-8151508596); [HA #81](https://github.com/higher-category-formalization/higher-algebra/pull/81). | — | — |
| [#5211](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5211) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=67) | Remark 1.2.4.3 | 67 | Only the colimit of $X''(n)$ needs the shift $[-n]$ to recover the normalized term. Its value at $[n]$ already gives that term. With the [comparison and boundary conventions](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/HASpec/Ch01/S02/S04/I003.lean#L50-L78) used in the specification, consecutive comparison maps commute with the differential up to $(-1)^{n+1}$. [Rescaling](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5211#issuecomment-8158006211) the degree-$n$ map by $(-1)^{n(n+1)/2}$ gives the [chain isomorphism in the statement](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/HASpec/Ch01/S02/S04/I003.lean#L359-L365). The corrected isomorphism is now proved by [HABook.doldKanChainComplexes](https://github.com/higher-category-formalization/higher-algebra/blob/581cb3f57443aac2125d791b2f09f534a962ce39/HABook/Ch01/S02/S04/I003.lean), mounted by Hub #6047. | — | — |
| [#5697](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5697) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=72) | Corollary 1.2.4.12 | 72–73 | The hypothesis q ≥ 0 is insufficient for the all-integer conclusion, even for π₀. In D(ℤ), put ℤ[−n] only at semisimplicial degree n>0 and zero elsewhere. Realization is Σⁿℤ[−n] ≃ ℤ, but the nonnegative rows vanish. Assume exactness for all integer q as used in the truncation proof; any fixed lower cutoff fails. The corrected statement is under review in [HA #328](https://github.com/higher-category-formalization/higher-algebra/pull/328). [Finite checks and example](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5697#issuecomment-8192288105). | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5697#issuecomment-8191959313) | — |
| [#5160](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5160) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=89) | Remark 1.3.2.5 | 89 | Classical projectivity is not space-valued projectivity in N(A): for the nerve of an abelian category only the zero objects satisfy the HTT realization condition. The simplicial bar construction detects End(P) for nonzero P. Use preservation of simplicial colimits by the set-valued Hom functor instead. [HA #77](https://github.com/higher-category-formalization/higher-algebra/pull/77) states the corrected criterion. [HABook.projectiveObjectsNerve](https://github.com/higher-category-formalization/higher-algebra/blob/0ac15d052c7e66cf63e3efabc1cc3156cc8145f9/HABook/Ch01/S03/S02/I005.lean#L15-L24) proves it and the characterization of projectives in the nerve. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5160#issuecomment-8150565683) | — |
| [#5219](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5219) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=98) | Remark 1.3.3.6 | 98 | In the proof of (ii) ⇒ (i), the last term lies in $\mathcal C_{\leq -n}$ by (ii), which says that $F$ carries the heart into the heart. Citing (i) would assume the left t-exactness being proved. The [three conditions](https://github.com/higher-category-formalization/higher-algebra/blob/6161ea7ec66dde19db17d7eeeeb0d10644d0a1ae/HASpec/Ch01/S03/S03/I006.lean#L31-L37) are unchanged. [Proof reference](https://github.com/higher-category-formalization/higher-algebra/blob/6161ea7ec66dde19db17d7eeeeb0d10644d0a1ae/HASpec/Ch01/S03/S03/I006.lean#L67-L69). The criterion is now verified by [HABook.leftTExactCriterion](https://github.com/higher-category-formalization/higher-algebra/blob/581cb3f57443aac2125d791b2f09f534a962ce39/HABook/Ch01/S03/S03/I006.lean). | — | — |
| [#5229](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5229) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=100) | Proposition 1.3.3.7 (proof) | 99–100 | The truncation sequence is formed in the source of $F$. Its third term lies in $D^-(\mathcal A)_{\geq 2}$. The printed $\mathcal C_{\geq 2}$ refers to the target. This [correction in the proof](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/HASpec/Ch01/S03/S03/I007.lean#L91-L93) leaves the [recognition criterion](https://github.com/higher-category-formalization/higher-algebra/blob/addfa357887dd671a8d7971c021bef089d82b6fa/HASpec/Ch01/S03/S03/I007.lean#L32-L40) unchanged. The corrected recognition theorem is verified by [HABook.derivedCategoryRecognition](https://github.com/higher-category-formalization/higher-algebra/blob/581cb3f57443aac2125d791b2f09f534a962ce39/HABook/Ch01/S03/S03/I007.lean), mounted via [Hub #6142](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/6142). | — | — |
| [#5466](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5466) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=144) | Lemma 1.4.2.15(2); proof of 1.4.2.13 | 144–145 | The displayed composite η_(Σ_C τ)∘θ is ill-typed: θ lands in Ω_D F(Σ_C W). Use the comparison for Ω_D F on the suspended square. [HA #210](https://github.com/higher-category-formalization/higher-algebra/pull/210) records the corrected statement. The typed correction is now proved and mounted via [Hub PR #5968](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5968); the suspension-loop criterion 1.4.2.13 is also mounted via [Hub PR #5980](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5980). | — | — |
| [#5082](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5082) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=179) | Proposition 2.1.2.5 | 179 | In proof (3), the chosen lifted p-coCartesian edge over γ ∈ S_L belongs to the lifted left class, not the lifted right class. For the identity fibration of [1], take all arrows as left class, equivalences as right. The proposition and statement-level formalization are unaffected. [Source report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5082#issuecomment-8146381218); [HA #38](https://github.com/higher-category-formalization/higher-algebra/pull/38). | — | — |
| [#5204](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5204) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=197) | Proposition 2.2.1.9 | 197–199 | In (2) and the first proof triangle on p. 199 the base must be O⊗, not N(Fin*). For the operad with one color and only the unary identity operation, take p=id and identity localizations: its projection to finite pointed sets lacks a lift of the binary active operation. The relative O-monoidal conclusion is the corrected one. [HA #107](https://github.com/higher-category-formalization/higher-algebra/pull/107) records the statement-level repair. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5204#issuecomment-8154272139) | — |
| [#5795](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5795) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=220) | Remark 2.2.5.4 | 220 | The core comparison θ_C must land in Mul(P,Q;C), not Mul(P,Q;R) (the printed O″): an R-algebra in C composed with P×Q→R is a bifunctor into C. The next sentence and Definition 2.2.5.3 use this target. The corrected criterion is verified in the mounted HA catalog; [proof review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5914#issuecomment-8233956823). | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5795#issuecomment-8227758119)<br>[Machine](https://github.com/higher-category-formalization/higher-algebra/blob/92e2069243f1b3f6473d31b19f1ba31a5c2bfb28/HABook/Ch02/S02/S05/I004.lean#L15-L23) | — |
| [#4442](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4442) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=245) | Corollary 2.3.1.7 | 245 | Replace ⟨0⟩ by ⟨1⟩ throughout: the latter is the tensor unit. Smashing with ⟨0⟩ gives an operad with no colors, whereas E₀ has a color. The corrected arity-one statement is verified via [Hub PR #5939](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5939); its localization applications 2.3.1.8–9 are mounted via [Hub PR #5979](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5979) and [Hub PR #5973](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5973). The mounted Lean theorem also refutes each printed comparison at arity zero, using the zero-arity test operad. | [Machine](https://github.com/higher-category-formalization/higher-algebra/blob/92e2069243f1b3f6473d31b19f1ba31a5c2bfb28/HABook/Ch02/S03/S01/I007.lean#L12-L57) | — |
| [#5727](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5727) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=278) | Proposition 2.3.4.8(2) | 278 | The proof gives weak approximation, not approximation. For Δ¹ with its Cartesian product (minimum) and the map of nonunital operads to Comm, the active source categories have initial objects, but the binary lift targeting 0 would require a final object of {(0,0),(0,1),(1,0)}. Even unitality alone is insufficient: the chain 0<1<2 with tensor min(2,x+y), unit 0, has initial all-zero active inputs but no final binary lift targeting 1 (incomparable (0,1),(1,0)). The proof of 2.3.4.5(2) on p. 281 only uses the weak assertion. Replace the conclusion by weak approximation; the strong upgrade also requires the source color category to be Kan. Scope and formal refutation remain pending ([HA #341](https://github.com/higher-category-formalization/higher-algebra/pull/341)). | — | — |
| [#4440](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4440) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=299) | Remark 2.4.3.6; Theorem 2.4.3.18 | 299, 302 | The restriction need not be vertex-surjective; replace trivial Kan fibration by equivalence (proposed general proof). The approximation argument for the remark requires C Kan; a heterogeneous active input in Δ¹ is a counterexample. | — | — |
| [#5853](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5853) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=303) | Proposition 2.4.3.19 | 303–304 | The homotopy category cannot detect higher mapping spaces: additive K(F₂,2) has terminal homotopy category but noninitial unit. In pointed finite sets, the projection satisfies the printed one-sided unit law without giving coproducts. Even both unit laws and pointwise naturality fail: in the reported groupoid-enriched finite-set category the fold loses two mixed tensor tracks, giving a restriction on π₁ from F₂⁴ to F₂². Use actual coproduct mapping-space equivalences, or coherent naturality on mapping spaces with both units, initial unit and interchange. The first repeated composite on p. 304 is reversed. The coherent commutative-algebra application on p. 372 must be checked separately. Source report, not a Lean result. | — | — |
| [#5729](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5729) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=306) | Lemma 2.4.4.5; application in Thm. 2.4.4.3 | 306–307, 313–314 | False as printed: for n=1 and one leaf take B=Δ², A=Λ²₂=N(0→2←1), X=B, Y=A over B. Last-cone restrictions are identities. The identity over A cannot extend (no edge 0→1). Require the joint relative mapping-space comparison Map^(i→n)(y,z)→∏ₛ Map^(i→s)(y,zₛ) along actual last-cone coCartesian lifts to be an equivalence, including the empty product. The independent report explains why this suffices and how the inert block Segal comparison supplies it in the local wreath-product application. Scope decision and formalization remain open; no general proof credit. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5729#issuecomment-8223049713) | — |
| [#5854](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5854) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=376) | Definition 3.3.1.4; Remarks 3.3.1.5–7 | 376–377 | Known correction: [Pourcelot, arXiv:2302.12206, Def. 2.6 and Rem. 2.8](https://arxiv.org/pdf/2302.12206#page=8) requires morphisms to preserve newly added inputs, rather than a full undercategory. In Comm, collapsing the new point to an old one gives a noninvertible endomorphism; the two selected-output extensions of id on ⟨2⟩ are connected in the literal full category. A last-edge endomorphism need not extend over a two-edge chain. Use extension-compatible morphisms (not indiscriminately the core for non-Kan colors); restrict the output decomposition to nonempty proper downward-closed subsets. No new novelty or formal credit. | — | — |
| [#5857](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5857) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=519) | Remarks 4.2.2.21–23; Proposition 4.2.2.24 | 519–520 | For the forgetful p to the algebra tuple category, local coCartesianity only tests the module map for a fixed base arrow. In Cartesian finite sets C₁=M=∗, C₂=D₁=N=2, the local arrow with a₁:1→2 and μ:C₂×M≅N composes with the next local arrow to P=D₁×N as a noninvertible 2→4 inclusion. Two maps from P to 2 agree on its image, so global p-coCartesianity fails. Require the retained block maps acting in the subsequent suffix to be equivalences (sufficient); for canonical inclusions require p(f) coCartesian over N(Δ)ᵒᵖ. Part (1) is not refuted. Source-level report only. | — | — |
| [#5535](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5535) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=529) | Remark 4.2.3.8 | 529 | In the final sentence read §4.6.2 for [§4.4.3](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=580). The cited [Proposition 4.6.2.17](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=627) constructs the left adjoint to restriction by relative tensor product under weaker hypotheses. The preceding assertion about both adjoints is unchanged. | — | — |
| [#5714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5714) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=574) | Definition 4.4.2.3; Theorem 4.4.2.8; Proposition 4.4.2.14 | 574, 576–577, 579 | In 4.4.2.3, the extension condition is operadic q-left Kan extension, as in Proposition 4.4.2.5. In 4.4.2.8, the algebra maps are A→A′ and C→C′ and the target is the (A′, C′)-bimodule category. The middle algebra B is unchanged. In the codomain of 4.4.2.14, the right algebra is C′. [Source review](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5714#issuecomment-8220623187) and the mounted statements for [4.4.2.3](https://github.com/higher-category-formalization/higher-algebra/blob/6f7873269fd96802baa112916a60fa54a01175d3/HASpec/Ch04/S04/S02/I003.lean#L39-L46), [4.4.2.8](https://github.com/higher-category-formalization/higher-algebra/blob/6f7873269fd96802baa112916a60fa54a01175d3/HASpec/Ch04/S04/S02/I008.lean#L470-L475) and [4.4.2.14](https://github.com/higher-category-formalization/higher-algebra/blob/6f7873269fd96802baa112916a60fa54a01175d3/HASpec/Ch04/S04/S02/I014.lean#L367-L370). | — | — |
| [#5636](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5636) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=589) | Lemma 4.4.3.20 (proof) | 589 | Use the smallest element of S₊, not its largest, to bound the extension at the missing point u. With μ=(0,2,3), ν=id on [2], u=1, the possible values are 0 and 1, not 2. [HA #279](https://github.com/higher-category-formalization/higher-algebra/pull/279) uses a separate contraction; the lemma is unchanged. [Source report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5636#issuecomment-8195508265). | — | — |
| [#5628](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5628) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=590) | Proposition 4.4.3.21 (proof) | 590–591 | In the Step proof the intermediate hull must use im(αγ) in [k′]. Before the claimed ordered-span product, expand collapsed original labels and bound each gap block by its neighboring endpoint images. Two nonisomorphic reduced intermediates can have empty gap; the unrestricted gap span can also violate monotonicity. A nerve-equivalence normalization and bounded spans are proposed, not a refutation of flatness. [Source report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5628#issuecomment-8195618519). | — | — |
| [#5715](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5715) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=679) | Proposition 4.7.2.8; Remark 4.7.2.10 | 679, 682 | Reported failure of the Joyal homotopy pushout: a natural section of T U → U need not satisfy the extra-degeneracy relation sₙ₊₁sₙ=σ₀sₙ. The given cosk₂ example distinguishes the two composites. The sum complexity can increase under a composition face, so the simplicial subset generated by low-complexity simplices is not simply the low-complexity collection. The chosen-section classification in 4.7.2.10 needs more data; existence-only consequences are not refuted by this example. Scope decision pending. | — | — |
| [#5698](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5698) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=758) | Definition 5.1.0.1; Lemma 5.1.1.3 (proof) | 758, 761–762 | The affine-coefficient locus is not ambient-open: the identity (a,b)=(1,0) is approached by (1+ε,0). U is relatively open. In the enlargement used in the proof, the constant-map locus overlaps U when the labels are empty or k=0; treat those empty or one-point cases directly. In the distance formula use distinct labels a,b rather than the same a twice. The configuration-space comparison is unchanged. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5698#issuecomment-8198669699) | — |
| [#5886](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5886) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1018) | Proposition 6.1.1.15 (proof of (1) ⇒ (2)) | 1018 | Replace the impossible inclusion N(P₁)⊆N(P₀) by N(P₁)⊆N(P). For T={0,1}, T′={2}, the corner T is absent from P₀. Every A∈P has a least corner containing it (T∩T′ if A lies in both, otherwise the side containing A), so the corrected inclusion is cofinal by HTT 4.1.3.1. The subsequent left Kan extension from P₀ is correct; proposition unchanged. | — | — |
| [#5730](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5730) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1281) | Definition 7.3.1.1(3); Remark 7.3.1.2 | 1280–1281 | The fiber map C′_D→C_D must be a stable envelope of its codomain C_D, not of C′_D. The absolute definition and specialization over a point confirm the correction. The corrected statement was mounted via [Hub PR #5956](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5956); the comparison over a point is verified via [Hub PR #5995](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/5995). Neither verifies every later tangent-bundle statement. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5730#issuecomment-8222668779) | — |
| [#4441](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4441) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1292) | Proposition 7.3.2.6; Corollary 7.3.2.7 | 1292 | Two Cartesian/coCartesian misprints in the proposition's proof. The corollary additionally requires F to preserve coCartesian arrows, not just inert arrows: the zero algebra in tensor vector spaces fails relative adjunction on nullary maps. | — | — |
| [#5702](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5702) | [Author PDF, 2017-09-18](https://www.math.ias.edu/~lurie/papers/HA.pdf#page=1447) | Proposition A.8.11; Remark A.8.19 | 1447, 1455 | In A.8.11 the recollement subcategories are essential images of the right adjoints to evaluation. For the poset of nonpositive integers with C₀={0} and C₁=C, a left adjoint with image C₀ would force 0→−1. In the A.8.19 diagram, j_! goes from C₁ to C, and the bottom arrow C→C₁ is j^*. [Statement review and counterexample](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5702#issuecomment-8192754505). Mounted statements [A.8.11](https://github.com/higher-category-formalization/higher-algebra/blob/6f7873269fd96802baa112916a60fa54a01175d3/HASpec/AppA/S08/I011.lean#L21-L38) and [A.8.19](https://github.com/higher-category-formalization/higher-algebra/blob/6f7873269fd96802baa112916a60fa54a01175d3/HASpec/AppA/S08/I019.lean#L23-L32). The corrected A.8.11 and A.8.19 are now verified by [HABook.correspondenceOfRecollement](https://github.com/higher-category-formalization/higher-algebra/blob/581cb3f57443aac2125d791b2f09f534a962ce39/HABook/AppA/S08/I011.lean) and [HABook.stableRecollementAdjoints](https://github.com/higher-category-formalization/higher-algebra/blob/581cb3f57443aac2125d791b2f09f534a962ce39/HABook/AppA/S08/I019.lean), mounted by Hub #6142 and #6067. | — | — |

### Denis-Charles Cisinski — Higher Categories and Homotopical Algebra

<a id="chapter-2--cisinski"></a>

#### Chapter 2 — Basic homotopical algebra

<a id="section-21--cisinski"></a>

##### Section 2.1 — Factorisation systems

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4233](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4233) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=45) | Def. 2.1.2; Prop. 2.1.4(f,g) | 29–30 | For the identity chain in ℕ all strict-prefix composites exist and lie in the left lifting class of the empty test set, but the final colimit does not exist. State closure when the final (co)limit exists, or require ambient existence. | — | — |

<a id="section-24--cisinski"></a>

##### Section 2.4 — Model structures ex nihilo

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4282](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4282) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=78) | Lemmas 2.4.32, 4.3.15; Theorem 4.3.11 | 62, 153 | Attach the {1}⊗L face using ar and evaluate at ∂₀; cite (v), not (vi), in 4.3.11; subdivide ∂Δⁿ rather than Δⁿ in 4.3.15. | — | — |
| [#4273](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4273) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=80) | Lemmas 2.4.37–38 | 64–66 | A well-order of cardinality α may have small cofinality. Require cofinality at least κ for κ-presentable generating domains in 2.4.37(iii)(d). Choose regular α>κ and use a κ-length closure chain in 2.4.38; the latter is a proof gap, not a refutation of its conclusion. | — | — |

<a id="chapter-3--cisinski"></a>

#### Chapter 3 — The homotopy theory of ∞-categories

<a id="section-31--cisinski"></a>

##### Section 3.1 — Kan fibrations and the Kan-Quillen model structure

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4177](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4177) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=92) | Cor. 3.1.7 | 76 | Interchange base and second factor: the target is X^K ×_{Y^K} Y^L. The cartesian lifting adjunction gives the trivial fibration. | — | — |
| [#4487](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4487) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=93) | Lemma 3.1.11 | 77 | Use rj=id_A, not the ill-typed pj. The typed equality is independently reviewed in [Shared #952](https://github.com/higher-category-formalization/lean-formalizations/pull/952#pullrequestreview-6514593214). | [Independent](https://github.com/higher-category-formalization/lean-formalizations/pull/952#pullrequestreview-6514593214) | — |

<a id="section-34--cisinski"></a>

##### Section 3.4 — Left or right fibrations, joins and slices

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4175](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4175) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=115) | Prop. 3.4.5 | 99 | Left fibrations require evaluation at vertex 0, right fibrations at vertex 1. The terminal vertex inclusion into Δ¹ misses the identity arrow in the incorrectly oriented comparison. | — | — |
| [#4698](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4698) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=120) | Theorem 3.4.19 | 104–105 | The proof should start with the monomorphism S→T, not S→Y. For Δ¹⊂Δ² over the point, the constant square into N[1] has a filler but S→Y is not monic. The statement already has the correct inclusion; the existing relative overcategory criterion uses it. | — | — |

<a id="section-35--cisinski"></a>

##### Section 3.5 — Invertible natural transformations

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4276](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4276) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=126) | Theorem 3.5.9 | 110 | The last vertical edge is {n,n+1}, not {n−1,n}; the bottom composite uses the unprimed cₙ and b (top uses a′c′ₙ). | — | — |

<a id="section-38--cisinski"></a>

##### Section 3.8 — Serre’s long exact sequence

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#5007](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5007) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=141) | §3.8.8, after (3.8.8.2) | 125 | The unpointed adjunction must have Hom(X×Y,Z), not Hom(X×Y,Y). For X=Y=Δ[0] and Z two points, the printed left side has one element and the right two. The pointed adjunction and completed left unit are unchanged. [Source report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/5007#issuecomment-8196130926). | — | — |
| [#4279](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4279) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=145) | Remark 3.8.13 | 129–130 | Opposite multiplication is (g,h)↦hg rather than h⁻¹g⁻¹; inversion is the isomorphism to the opposite group, not its multiplication. The printed law fails even for C₃. | — | — |

<a id="chapter-4--cisinski"></a>

#### Chapter 4 — Presheaves: externally

<a id="section-41--cisinski"></a>

##### Section 4.1 — Catégories fibrées en ∞-groupoïdes

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#1908](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1908) | [Author’s PDF, 2019-07-04](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=157) | §4.1.12 and square (4.1.13.1) | 141 | Precomposition along F → F′ restricts sections over F′ to sections over F. The displayed arrows run backwards. | — | — |

<a id="section-43--cisinski"></a>

##### Section 4.3 — Final objects

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4217](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4217) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=166) | Cor. 4.3.8 (proof) | 150 | The join-monoid unit is ∅ → Δ⁰. The map (X/x)/1_x → X/x is a counit, and its section repeats the final vertex by comultiplication. The corollary is unaffected. | — | — |

<a id="section-44--cisinski"></a>

##### Section 4.4 — Grothendieck base change formulas and Quillen’s Theorem B

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4284](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4284) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=180) | Theorem 4.4.26 | 164 | Require smoothness of p, not v, in the author's convention (right fibrations smooth). Over Δ¹ take endpoint 1 for p and 0 for v: the right-fibration base-change comparison is empty→point. [Shared convention check](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4284#issuecomment-8083014838) uses the opposite orientation; do not conflate the two. | — | — |

<a id="chapter-5--cisinski"></a>

#### Chapter 5 — Presheaves: internally

<a id="section-51--cisinski"></a>

##### Section 5.1 — Minimal fibrations

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4278](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4278) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=205) | Lemma 5.1.7 | 189 | The prescribed homotopies disagree at a corner. Use H(t) at s=0, x at t=0, K(s) at t=1, and the resulting moving boundary at s=1. | — | — |
| [#4712](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4712) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=206) | Lemma 5.1.9 | 190–191 | In the boundary composite use I⊗X, not I⊗a, because z:∂a→X and h:I⊗X→X. The terminal section in the union must be y, not x (the [earlier endpoint note](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4618) already records this). The mounted proof uses both corrections. | [Machine](https://github.com/higher-category-formalization/lean-formalizations/blob/94f30183f25de6be662cb5df57ca37b8d4095e5f/LeanFormalizations/CategoryTheory/EilenbergZilberMinimalRigidity.lean#L147-L151) | — |

<a id="section-54--cisinski"></a>

##### Section 5.4 — Rectification of morphisms

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4260](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4260) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=234) | §5.4.2 | 218 | For general arrows use covariant model fibrations for the terminal and relative components, not merely left fibrations. The terminal-vertex inclusion over a point is left but not Kan. The left-fibration criterion applies between fibrant diagrams; if read only as necessary it is correct. | — | — |

<a id="section-56--cisinski"></a>

##### Section 5.6 — The twisted diagonal

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4257](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4257) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=258) | Lemma 5.6.11 | 242 | Reverse the join-factor anodyne polarities: first right or second left. The two intervals glued at their common source map into a V-poset with incomparable endpoints, but cannot extend across the new endpoint edge. The corrected thin-join horn argument and fat/thin comparison preserve 5.6.12. | — | — |

<a id="section-58--cisinski"></a>

##### Section 5.8 — The Yoneda Lemma

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4281](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4281) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=265) | Section 5.8.1 | 249–250 | Retain the left-fibration classifier on Aᵒᵖ×A, through the fat-simplex comparison S(A)→S⋄(A). Replacing it by S(Aᵒᵖ)ᵒᵖ reverses the relevant fiber; A=[1] distinguishes empty from point. | — | — |

<a id="chapter-6--cisinski"></a>

#### Chapter 6 — Adjoints, limits and Kan extensions

<a id="section-62--cisinski"></a>

##### Section 6.2 — Limits and colimits

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4259](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4259) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=300) | Prop. 6.2.19 (proof) | 284 | The second cone square is not Cartesian. For two discrete vertices and X=N[1], both cone tips at 1, the comparison is the diagonal N[1] → N([1]×[1]). Insert the relative slice pullback over X; the right-fibration criterion proves the needed comparison. The proposition stands; p′F has its limit in Y′. | — | — |

<a id="section-64--cisinski"></a>

##### Sections 6.4–6.6 — Kan extensions and presheaf pullbacks

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#9](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=311) | 6.4.2, 6.4.4, 6.4.9, 6.4.11; 6.6.11; 7.2.2, 7.2.7–12; 7.3.3, 7.3.7, 7.3.12; 7.4.11 | 295–299, 315, 332–337, 343–344, 347, 350, 365 | In 6.4.2 require right adjoints for p*, q*, not u*, v*: the mate uses the p-counit. Even identities horizontally and a two-to-one fold vertically fail in a poset without binary products. In 6.4.4 replace the undefined r_! with v_!. In 6.6.11 require π a right fibration: the left fibration a→c←b over [1] sends the two disjoint representables over h_c to coincident representables over h₁, so left Kan extension does not preserve their pullback. For a right fibration classified by G, pushforward is the slice forgetful functor P(A)/G→P(A), which creates and reflects pullbacks. The space-over-point case and proper/smooth base change are unaffected. In 6.4.9 use F:Aᵒᵖ→C, Φ:X→Fun(Aᵒᵖ,S) and x∈X; in 6.4.11 use R in the middle expression. For 7.2.2/7–12 the raw spine Λ²₁ has final vertex 2 but its slice over 2 misses 0; mapped (0,1,1) to Δ¹ it satisfies the literal calculus yet gives the wrong localization mapping space (all arrows W) or presheaf value (identities W). Require a quasicategory with terminal object or coherent W-denominators at every vertex; the full repair is not formally verified. In 7.3.3 restore F_i(a) and naturality across F(u); 7.3.7 uses v on i(f)e_a→e_b; 7.3.12 requires an inner-anodyne replacement L→D, not arbitrary inner fibration. In 7.4.11 use the local matching boundary ∂(I/i), not whole ∂I. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9#issuecomment-8162069224)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9#issuecomment-8162241701)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9#issuecomment-8162670869)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9#issuecomment-8163347331)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9#issuecomment-8163877489)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/9#issuecomment-8164056039) | — |

<a id="section-67--cisinski"></a>

##### Section 6.7 — Duality

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4263](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4263) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=333) | Lemma 6.7.5 | 317 | Require I U-small; a V-small discrete I on a non-U-small set with B=∗ has a constant point presheaf of non-U-small support. The proof needs S(I) U-small, already true in the main application. | — | — |

<a id="chapter-7--cisinski"></a>

#### Chapter 7 — Homotopical algebra

<a id="section-73--cisinski"></a>

##### Section 7.3 — Constructions of limits

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4286](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4286) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=361) | Proposition 7.3.5(b) | 345 | The strict fiber may lack a final object; it retracts onto the star after moving each extra leaf to its adjacent vertex. The retract and natural transformation give contractibility. | — | — |

<a id="section-74--cisinski"></a>

##### Section 7.4 — Finite direct diagrams

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4267](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4267) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=377) | Sections 7.4.7–9 | 361–363 | The canonical relative matching object is ∂F×_{∂G}G. The diagrams wrongly use G×_{∂G}F instead of G×_{∂G}∂F. In the finite sieve induction remove a maximal missing sink; S empty does not imply I=J. | — | — |
| [#4269](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4269) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=384) | Sections 7.4.18–20 | 368–369 | Use Reedy-fibrant G in 7.4.19; πᵢ has source H(i). For 7.4.18 retain the specified fibrant objects and restrict relative matching maps to trivial fibrations. | — | — |

<a id="section-75--cisinski"></a>

##### Section 7.5 — Derived functors

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4270](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4270) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=397) | Proposition 7.5.21 | 381–382 | Both bases must be fibrant. A five-object poset with a nonfibrant upper-right base has p and v weak equivalences but neither other edge invertible after localization. | — | — |

<a id="section-76--cisinski"></a>

##### Section 7.6 — Equivalences of ∞-categories with finite limits

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4289) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=407) | Proposition 7.6.15 | 391–392 | Necessity of (b) fails for nonsaturated target weak equivalences. Finite-dimensional F₂-vector spaces with parity weak equivalences localize to a point, but the square requires contradictory parity conditions. | — | — |
| [#4288](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4288) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=411) | Corollary 7.6.18 | 395–396 | The Reedy presheaf indexing category is N(I)ᵒᵖ throughout. For a walking cospan and a five-element lattice 0<a,b<c<1 (a,b incomparable) the discrete diagram cores have 48 versus 50 elements; this does not refute the separate covariant comparison. | — | — |

<a id="section-77--cisinski"></a>

##### Section 7.7 — Homotopy completeness

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4271](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4271) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=415) | Remark 7.7.10 | 399 | Intersect classes containing both the original weak equivalences and S. With all arrows weak on [1] and S empty, the printed intersection is only the identities. The localization is homotopy cocontinuous. | — | — |

<a id="section-78--cisinski"></a>

##### Section 7.8 — The homotopy hypothesis

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4298](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4298) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=418) | Section 7.8.5 | 402 | Remove the extraneous opposites on the two horizontal nerve maps in (7.8.5.2) and on the category-of-elements colimit index in (7.8.5.3). | — | — |
| [#4297](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4297) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=420) | Lemma 7.8.8 | 404 | It is the composite ρ=(τ_X)!j, not j, that inverts contravariant weak equivalences; degree-zero evaluation of the right-anodyne endpoint inclusion distinguishes them. | — | — |

<a id="section-79--cisinski"></a>

##### Section 7.9 — Homotopy limits as limits

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4294](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4294) | [Author PDF, 2026-07-30](https://cisinski.app.uni-regensburg.de/CatLR.pdf#page=425) | Theorem 7.9.8 | 409–411 | The localized free-diagram generator domain is N(Iᵒᵖ)×L(C) and the generating colimit is initially formed in the localized diagram category. For I=[1] the required covariant arrow need not exist. | — | — |

### Cisinski, Cnossen and Walde — Synthetic Category Theory, Vol. I

<a id="chapter-13--synthetic-category-theory"></a>

#### Chapter 13 — Kan extensions, categorical colimits, and descent

<a id="section-134--synthetic-category-theory"></a>

##### Section 13.4 — Descent and Quillen’s Theorem B

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#1535](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1535) | 2026-12-10 / 2026-11-14 | Thm. 13.4.5, (i) ⇒ (ii) | 415 / 407 respectively | Presheaf restriction preserves colimits pointwise. Having a left adjoint explains preservation of limits. | — | — |

### Emily Riehl and Dominic Verity — Elements of ∞-Category Theory

Author-distributed PDFs of December 17, 2022 and June 5, 2025; each entry identifies the edition checked. The publisher edition is not checked here.

<a id="chapter-3--riehlverity"></a>

#### Chapter 3 — Comma ∞-Categories

<a id="section-31--riehlverity"></a>

##### Section 3.1 — Smothering Functors

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4524](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4524) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=82) | Exercise 3.1.i; Lemma 3.1.1 | 65, 68 | A total singular complex is Kan, and the comparison h(Q²) → (hQ)² is then fully faithful. The hint can witness noninjectivity on objects, but not nonfaithfulness. If both failures are intended, use the reported coherent nerve of a two-object simplicial category whose forward hom is the nerve of a two-object groupoid with hom sets F₂. The lemma remains valid; the simultaneous negative example is a mathematical argument, not a Lean result. The distinct direct two-color quasicategory in [Shared #1215](https://github.com/higher-category-formalization/lean-formalizations/pull/1215) is now independently reviewed and mounted, with contracted tagged loops and nonzero endosquare flux detected by the tetrahedral cocycle. This proves the simultaneous negative example without formalizing the coherent-nerve construction above. | — | — |

<a id="chapter-10--riehlverity"></a>

#### Chapter 10 — Change-of-Model Functors

<a id="section-104--riehlverity"></a>

##### Section 10.4 — Inverse Cosmological Biequivalences

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4714](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4714) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=329) | Definition 10.4.2 | 315 | The lower-right unit coherence cell is the unit of G at x, not y: its boundaries are id of Gx and G(id of x). The pseudonaturality axiom is unchanged. | — | — |

<a id="appendix-a--riehlverity"></a>

#### Appendix A — Basic Concepts of Enriched Category Theory

<a id="section-a2--riehlverity"></a>

##### Section A.2 — Enriched Categories and Enriched Functors

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4256](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4256) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=411) | Prop. A.2.9; Ex. A.2.vi | 397–398 | Free enrichment is not always fully faithful: in Set×Set the unit on the C₂ hom-set is the diagonal C₂ → C₂×C₂. The canonical copower-point map must be bijective; the free/underlying adjunction remains valid. | — | — |

<a id="section-a6--riehlverity"></a>

##### Section A.6 — Weighted Limits and Colimits

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4220](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4220) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=422) | Def. A.6.1(i) | 408 | The colimit weight is covariant A(a,−), not A(−,a). Enriched Yoneda gives the corrected evaluation. | — | — |

<a id="appendix-b--riehlverity"></a>

#### Appendix B — 2-Category Theory

<a id="section-b2--riehlverity"></a>

##### Section B.2 — The 3-Category of 2-Categories

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4394](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4394) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=440) | Definition B.2.3 | 426 | The 2-cell α belongs to C, not D: Fα and Gα are its images. | — | — |

<a id="section-b3--riehlverity"></a>

##### Section B.3 — Adjunctions and Mates

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4424](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4424) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=441) / [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=441) | Equation (B.3.2) | 427 / 427 | For f:b→a left adjoint to u:a→b, h:b→z and k:a→z, the domain-side transpose is hu⇒k ↔ h⇒kf; the printed composites are not typed. | — | — |
| [#4397](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4397) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=443) / [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=443) | Lemma B.3.9 | 429–430 / 429–430 | The inverse counit has source id_a and target ℓi, as the following diagram and conclusion require. | — | — |

<a id="section-b6--riehlverity"></a>

##### Section B.6 — Representable Characterizations of 2-Categorical Notions

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4400](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4400) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=454) | Proposition B.6.6(iii) | 440 | Evaluate the lifting at the arbitrary probe z:x→c, giving (rz,ρz) lifting gz rather than evaluation at c. | — | — |

<a id="appendix-c--riehlverity"></a>

#### Appendix C — Abstract Homotopy Theory

<a id="section-c1--riehlverity"></a>

##### Section C.1 — Abstract Homotopy Theory in a Category of Fibrant Objects

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4401](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4401) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=463) | Definition C.1.19 | 449 | A fibrant tower is indexed by ωᵒᵖ, not ω. | — | — |
| [#8](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=464) | 6.3.14; 7.1.4, 7.1.6, 7.3.2; 8.3.18; 10.1.4(ix); C.1.21(i), C.1.iii(i)–(ii) | 205, 221–222, 228–229, 254, 299–300, 450, 452 | Proof labels: 6.3.14 Cartesian, not cocartesian fibrations; 7.1.4 use qp₁; 7.1.6 reduce vertical ordinal-map exponents by one; 7.3.2 use coCart(K)/A and the domain projection. In 8.3.18 strict 1-cell composition does not force identity coherence (Z/2 with associator xyz); the unit-cell universal property supplies strictness. In 10.1.4(ix), preserving existing limits need not imply preservation of newly appearing internal limits under Fun([1],−); a finite-poset inclusion adding x<y preserves every existing meet but changes a product of arrows. Require completeness for the shape in the mate criterion. On p. 300 use cotensors and cosmological functors. In nonempty sets with surjections as fibrations and all maps weak equivalences, take i→j⇉k with equal composites, and X_k=2, X_j=2×2, X_i=2 with projections and diagonal. Matching maps are surjective but the diagonal is not, including as limit projection. For all fibrant diagrams in all such categories, the projection to i is a fibration iff each Hom(i,k) has at most one element; a diagram arrow is universally a fibration iff it is epic. Inverse posets suffice for both. Limit existence and the relative-fibration clause are not contradicted. | [Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8#issuecomment-8160095418)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8#issuecomment-8163477891)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/8#issuecomment-8163831990) | — |

<a id="section-c2--riehlverity"></a>

##### Section C.2 — Lifting Properties, Weak Factorization Systems, and Leibniz Closure

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4516](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4516) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=469) | Proposition C.2.9(i) | 455–456 | Type-compatible bifunctors alone do not suffice: with finite sets and the squared-variable products described in the report, the two iterated Leibniz arrows have domain sizes 9 and 7 and target size 16. Require the outer functors to preserve the relevant inner pushouts; separate cocontinuity suffices. If this is included in the intended scope of “suitably composable”, the intended theorem is unchanged. | — | — |

<a id="section-c3--riehlverity"></a>

##### Section C.3 — Model Categories and Quillen Functors

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4303](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4303) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=478) | Theorem C.3.16 | 464–465 | Change of enrichment also requires F(Q_V1)→1_W weakly invertible (e.g. cofibrant source unit). A three-element chain gives a strong Cartesian left Quillen functor failing the weak unit axiom. | — | — |
| [#4296](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4296) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=479) | Exercise C.3.iv(ii) | 465 | The all-weak-equivalences model on Set cannot enrich every model category in the Quillen sense. For discrete Set, the pushout-product with ∅→1 can be noninvertible. Ordinary Set enrichment is unaffected. | — | — |

<a id="section-c4--riehlverity"></a>

##### Section C.4 — Reedy Categories as Cell Complexes

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4219](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4219) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=480) | Def. C.4.1(i) | 466 | For nonidentity inverse f:a→b the degree of the domain is greater than the degree of the codomain, not greater than itself. | — | — |

<a id="section-c5--riehlverity"></a>

##### Section C.5 — The Reedy Model Structure

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4295](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4295) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=492) | Theorem C.5.15 | 478 | For a→b the relation summand is F(b)⊗G(a), not F(a)⊗G(b); the printed summand can be nonempty with empty target. | — | — |
| [#4305](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4305) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=493) | Lemma C.5.19 | 479–480 | All vertex inclusions have the same retraction. Separate vertices via [n]→[1]. In degree one use the cross-pullback of δ⁰ and δ¹, not the self-pullback of the latching comparison. | — | — |

<a id="appendix-d--riehlverity"></a>

#### Appendix D — The Combinatorics of (Marked) Simplicial Sets

<a id="section-d2--riehlverity"></a>

##### Section D.2 — The Join and Slice Constructions

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4229](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4229) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=509) | Def. D.2.13 | 495 | The raw cylinder quotient omits endpoint labels when an augmentation misses points. Δ[0] ⋄ Δ[−1] has one vertex although the raw cylinder is empty. Keep the pushout; include both endpoint-label summands. | — | — |
| [#4285](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4285) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=510) | Proposition D.2.16 | 496–498 | With literal minimal markings in all positive degrees, a marked mixed triangle maps to a nondegenerate triangle. Such homotopies fix the 1-skeleton; fat-join collapse identifies two mixed edges. Ordinary homotopies with degenerate vertical edges suffice for categorical equivalence. | — | — |

<a id="appendix-e--riehlverity"></a>

#### Appendix E — ∞-Cosmoi Found in Nature

<a id="section-e2--riehlverity"></a>

##### Section E.2 — ∞-Cosmoi of (∞, 1)-Categories

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4215](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4215) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=554) | Lemma E.2.5 (proof) | 540 | A horizontal 0-coskeleton on D has isomorphic matching maps above degree zero, but D→∗ in degree zero; take non-Kan Δ¹. The actual discretization uses discrete Kan D and Reedy-fibrant X. The printed power needs n+1 factors. | — | — |

<a id="appendix-f--riehlverity"></a>

#### Appendix F — The Analytic Theory of Quasi-Categories

<a id="section-f1--riehlverity"></a>

##### Section F.1 — Initial and Terminal Elements

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4264](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4264) | [Author PDF, 2022-12-17](https://elements-book.github.io/elements.pdf#page=567) | Ex. F.1.i | 553 | A terminal-preserving map into a contractible Kan complex with a nondegenerate loop need not strictly lift that loop from a point. Require an isofibration for strict lifting, or permit natural isomorphism on the lower triangle while keeping the upper one strict. | — | — |

<a id="section-f3--riehlverity"></a>

##### Section F.3 — Right Adjoint Right Inverse Adjunctions

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4398](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4398) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=570) | Lemma F.3.1 | 556 | The unit components ua→ufu(a)=ua are isomorphisms in B, not A. | — | — |

<a id="section-f4--riehlverity"></a>

##### Section F.4 — Cartesian and Cocartesian Fibrations

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4403](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4403) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=572) | Proposition F.4.1 | 558–559 | The section of the prism quotient does not restrict to the asserted horn domain: even the diagonal edge of the square is outside the boundary plus top. Use the relative slice lifting criterion instead; the printed theorem is not refuted. | — | — |
| [#4405](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4405) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=576) | Lemma F.4.8(ii) | 562 | The prescribed final cylinder is included for n≥2, not n=1. The latter case is treated by (i); see also the retract defect in [#4403](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4403). | — | — |

<a id="section-f5--riehlverity"></a>

##### Section F.5 — Adjunctions

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4291](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4291) | [Author PDF, 2025-06-05](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/elements.pdf#page=580) | Proposition F.5.5 | 566–567 | The mapping-cylinder comparison need not be a monomorphism, hence is not inner anodyne: Δ¹→Δ⁰ identifies two mixed simplices. Retain the categorical-equivalence conclusion. For any simplicial f, the comparison is monic exactly when fₙ is injective on every initial-vertex fiber for n≥1. A subsequent source-level argument proves the actual image inclusion inner anodyne via mixed-simplex pairing (not a mounted Lean theorem). Strict downstream lifting arguments still need separate checking. | — | — |

### Emily Riehl and Dominic Verity — Homotopy coherent adjunctions and the formal theory of monads

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#4591](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4591) | [Adv. Math. 286 (2016), author-hosted PDF](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/adjunctions.pdf#page=21) | Example 3.1.11; eq. (3.3.3) | 822, 827 | The identities are interchanged: f:+→− and u:−→+ give η:id₊⇒uf and ε:fu⇒id₋, as in (3.3.3). [Shared #1094](https://github.com/higher-category-formalization/lean-formalizations/pull/1094) checks the corresponding faces on the actual enriched homs and is mounted by [Hub #4593](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/pull/4593). This is not a proof of the full coherent adjunction. | [Machine](https://github.com/higher-category-formalization/lean-formalizations/pull/1094)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4589#issuecomment-8100457002) | — |
| [#4748](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4748) | [Adv. Math. 286 (2016), author-hosted PDF](https://raw.githubusercontent.com/emilyriehl/emilyriehl.github.io/6465dc10f67e79a6025fd2508d0a6a3b32c830a2/files/adjunctions.pdf#page=46) | Observations 4.4.1, 4.4.14 | 847–848, 854 | The arbitrary-parameter icon bijection requires a nonempty connected parameter or a fixed object function. For a point source and two-object discrete target, two parameter points give two functors versus four maps into the global icon; the empty parameter gives two versus one. Degreewise standard-simplex comparison and the coproduct-of-homs description are unaffected. Shared PR 1161 is independently reviewed, merged and mounted for the corrected criterion and counterexamples; no unrestricted cotensor assertion or general 4.4.14 claim is made. | [Machine](https://github.com/higher-category-formalization/lean-formalizations/pull/1161)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4748#issuecomment-8113488884) | — |

### Emily Riehl and Michael Shulman — A Type Theory for Synthetic ∞-Categories

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#1421](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1421) | [arXiv:1705.07442v5](https://arxiv.org/pdf/1705.07442v5#page=40) | Prop. 8.13 | 40–41 | Covariance at one point controls composites starting there. The converse needs every starting point. Theorem 9.1 uses only the forward implication. | — | — |

### Nima Rasekh — Yoneda Lemma for Simplicial Spaces

| Issue | Edition | Passage | Page or lines | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| [#1543](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1543) | [arXiv:1711.03160v3](https://arxiv.org/pdf/1711.03160v3#page=31) | Between Lemma 3.43 and Thm. 3.44 | 31 | The undercategory fixes the source d₁ at x. Its projection returns the target d₀. | — | — |

## Formalization and implementation

Short labels in the Code column link to the [declaration names and file paths](#code-references). Lean names omit the enclosing namespace.

### Lean (HTT Book)

| Issue | Repository | Code | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- |
| [#722](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/722) | higher-topos-theory | [Fixed section](#code-references) | Compare a moving section with the fixed-section correction to [HTT 2.1.2.11](#section-21). | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/82)<br>[Independent](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355#issuecomment-7629171951) | — |
| [#2065](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2065) | higher-topos-theory | [Fiberwise test](#code-references) | A finite example illustrates why the local criterion cannot be strengthened to a global one (HTT Remark 2.4.2.12). | — | — |
| [#2348](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2348) | higher-topos-theory | [Interval collapse](#code-references) | Tensoring with the marked unit sends the interval collapse to a map that fails Cartesian equivalence (HTT Remark 3.1.4.5). | — | — |
| [#2467](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2467) | higher-topos-theory | [Pushout map](#code-references) | For [HTT 4.1.2.3](#section-41), the induced map of pushouts is cofinal under the printed hypotheses. If that induced map is also monic, it is right anodyne. The same issue treats pushout stability of cofinal maps in 4.1.2.7. | — | — |
| [#2089](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2089) | higher-topos-theory | [Initial fiber](#code-references) | Apply the [shared result](#lean-shared-library) to [HTT 5.3.2.6](#section-53). The right-fibration case also gives Kan. | — | — |
| [#3185](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3185) | higher-topos-theory | Chapter 6, UniversalColimits: hasUniversalColimits_tfae | The mounted convenience wrapper quantifies over shapes in the entire ambient universe, which forces thinness by the same-universe coproduct argument. The per-shape result does not have this restriction. The bounded statement is now mounted via [Book PR #1107](https://github.com/higher-category-formalization/higher-topos-theory/pull/1107). This is not an HTT source erratum. | — | — |
| [#3373](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3373) | higher-topos-theory | [Square-zero cofibrancy](#code-references) | [Book PR #1204](https://github.com/higher-category-formalization/higher-topos-theory/pull/1204) machine-checks a noncofibrant object in Harpaz’s model satisfying A1–A4. This verifies one part of [#3253](#section-a3), not the claims about strict inversion. | [Machine](https://github.com/higher-category-formalization/higher-topos-theory/pull/1204) | — |
| [#4070](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4070) | higher-topos-theory | [`bot_refinement_example`](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/Examples/HypercoverFiniteRefinement.lean#L310-L325) | In the test for HTT Example 7.1.6.9(2), both lift equations hold automatically for maps to the terminal presheaf. For ∂Δ[1] ↪ Δ[1], [prescribe label j at endpoint j](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4070#issuecomment-8090069234) in the nerve E of the codiscrete category on two objects. Take the section of (yX × Δ[1]) × E → yX × Δ[1] with these labels. Swapping its labels preserves the projection equation but violates the prescribed boundary at 0. [Book PR #2218](https://github.com/higher-category-formalization/higher-topos-theory/pull/2218) later supplies an independently reviewed scoped regression, still unmerged at this update. Neither the full example nor the separate Čech test is settled here. | — | — |

### Lean (Shared library)

| Issue | Repository | Code | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- |
| [#625](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/625) | lean-formalizations | [Cartesian triangle](#code-references) | Over an arbitrary simplicial base the second and composite edges can be Cartesian while the first fails to be Cartesian (HTT 2.4.1.7). | — | — |
| [#1955](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1955) | lean-formalizations | [Filtered fibration](#code-references) | Separate filteredness from the Kan condition with an explicit initial fiber. See [HTT 5.3.2.6](#section-53). | — | — |

### Rzk and mRsk

| Issue | Repository | Code | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- |
| [#689](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/689) | rzk-lean-core | [Conversion certificate](#code-references) | Check conversion traces and replay variance counterexamples as checker regression tests. | — | — |
| [#1833](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1833) | rzk-shott | [`I-detects-discreteness`](https://github.com/higher-category-formalization/rzk-shott/blob/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae/src/simplicial-hott/07-discrete.rzk.md#L1318-L1326) | An arbitrary equivalence between A and its interval maps need not certify that the constant-map function is an equivalence. The report questions the encoding of GWB Axiom 6. | — | — |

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

| Issue | Repository | Code | Report | Checks | Checked by |
| --- | --- | --- | --- | --- | --- |
| [#3738](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3738) | rzk-lean-core | C1Guard.relativeTest; C1ReedyLift.lifting | Pointwise relative lifts need not assemble naturally over the walking parallel pair. The checked contributor handoff under [#1732](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1732) gives a global lifting-property criterion and marks-compatible subfunctors; repository adoption and independent review remain pending. | — | — |

## Unclassified

No entries in this selection. Reports with an uncertain source or implementation target belong here until the issue identifies it.

[huber-valuation]: https://math.stanford.edu/~conrad/Perfseminar/refs/Huberformalrigid.pdf#page=31
