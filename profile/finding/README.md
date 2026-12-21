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
| [#1827](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1827) | IAS | Lemma 2.3.3.6 | 103 | Use the edge {0,2} in the product with Δⁿ and give H target Δ² × Δⁿ. |
| [#1831](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1831) | IAS | Prop. 2.3.4.5 | 107–108 | The proof uses conditions (1) and (2) of Definition 2.3.4.1. |

##### Section 2.4

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805) | IAS | Prop. 2.4.1.8 | 118–119 | Use Δᵐ⁺¹ for the simplex and K × Δ¹ for the cylinder. |
| [#1785](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1785) | IAS | Prop. 2.4.2.11 | 126 | Three references to p in the proof concern the map r. |
| [#1786](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1786) | IAS | Remarks 2.4.2.13–14 | 126–127 | Trace the two claims to 2.4.1.7 and 2.4.2.7 respectively. |
| [#1730](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1730) | IAS | Before Prop. 2.4.4.2 | 130 | Repeating the first vertex gives the required slice vertex σ = s₀(ē). |
| [#626](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/626) | IAS | Cor. 2.4.4.5 | 132 | Choosing an object whose image is equivalent to p(X) uses essential surjectivity of q. |
| [#2103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2103) | IAS | Lemma 2.4.4.8 | 133 | The vertex over 0 must be initial in the pullback total space. |
| [#615](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/615) | IAS | Lemma 2.4.5.1 | 135 | The two boundary restrictions stay within C and D respectively. |
| [#2159](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2159) | IAS | Lemma 2.4.6.2 | 136 | The edge hypothesis concerns the given horn h₀. The filler h appears only in the conclusion. |
| [#1789](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1789) | IAS | Def. 2.4.7.2 and Lemma 2.4.7.5 | 140 | Both passages use S as the base where the text says T. |
| [#2123](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2123) | IAS | Prop. 2.4.7.7 and Lemma 2.4.7.8 | 141 | The comparison lands over A × T. The following homotopy takes values in Y. |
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

##### Section 3.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3006](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3006) | IAS | Cor. 3.3.1.6 | 208–209 | The comparison of the two pullbacks is contravariant, not covariant, as the right-fibration fiber test requires. |

#### Chapter 4

##### Section 4.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2567](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2567) | IAS | Cor. 4.1.2.3 | 229 | Folding two intervals joined at their terminal vertex identifies their initial vertices. The induced map fails to be monic, so it cannot be right anodyne. [Lean correction](#lean-htt-book) |

##### Section 4.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2024](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2024) | IAS | Prop. 4.2.1.6 | 241 | Keep K on the left of the join. The left anodyne inclusion acts on the right. |
| [#2091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2091) | IAS | After Def. 4.2.2.1 | 243 | The left adjoint sends X to K ⋄ₛ X, keeping K fixed. |
| [#2033](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2033) | IAS | Lemma 4.2.2.3 | 243–244 | For n ≥ 2 the intermediate prism attachments fail to be horn pushouts. |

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
| [#3131](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3131) | IAS | Lemma 5.1.5.4 | 326 | The proof uses a covariant equivalence, as in clause (1) and the left-fibration test cited there. |

##### Section 5.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3062](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3062) | IAS | Lemma 5.2.6.7 | 364 | The functor extended along j_C is j_C′ ∘ f, as the displayed Kan-extension equation already indicates. |
| [#2959](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959) | IAS | Prop. 5.2.8.17 (proof) | 378 (PDF 396) | Invertibility of sᵣ(f), not sₗ(f), detects membership in the left class. Correct the sentence after the degenerate triangle and the criterion (*). |

##### Section 5.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2410](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2410) | IAS | Remark 5.3.1.6 | 382 | Model the n-sphere by the boundary of the (n+1)-simplex. For n = 0 the two endpoints of an interval give the required two points. |
| [#1974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1974) | IAS | Lemma 5.3.1.14 | PDF 402 | A simplex can have identified boundary faces. The induction needs a justification for applying an inclusion lemma. |
| [#2375](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2375) | IAS | Prop. 5.3.1.15 | 385 | The mapping space and nullhomotopy domain are both spheres of dimension n−2. |
| [#2379](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2379) | IAS | Prop. 5.3.1.15 | 385 | The added last-horn face sets the penultimate coordinate to zero. |
| [#1956](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1956) | IAS | Lemma 5.3.2.6 | 392 | The initial fiber is weakly contractible but can fail the Kan condition. [Shared example](#lean-shared-library) · [Book version](#lean-htt-book) |
| [#2106](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2106) | IAS | Prop. 5.3.3.3 | 394 | The cofinal map N(A) → I has the target needed for restriction from Fun(I, 𝒮). |

##### Section 5.4

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2873](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2873) | IAS | Lemma 5.4.5.11 | 440–441 (PDF 458–459) | In part (1), add the τ-small bound on K. The identity diagram on ℕ has no cone if only κ-smallness with κ > ℵ₀ is required. The weakly contractible test shape in part (2) is K′. |
| [#2872](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2872) | IAS | Lemma 5.4.5.13 and Cor. 5.4.6.7 (proofs) | 441, 448 (PDF 459, 466) | Restrict the cylinder to both ends. The end not fixed by p is the constant diagram at the varying cone vertex, on opposite ends in the two proofs. |
| [#3039](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3039) | IAS | Lemma 5.4.6.4 | 446 | The lower right corner of the restriction square is the undercategory in J, since the restricted composite lands in J. |
| [#3052](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3052) | IAS | Lemma 5.4.6.5 | 447 | The last line of the proof uses κ-cofinality for u and v, not τ-cofinality. |
| [#3053](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3053) | IAS | Props. 5.4.6.6 and 5.5.3.12 | 447, 469 | Both projections have source X′; use f : C → X′ and specialize to id_X′ in both propositions. |

##### Section 5.5

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3181](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3181) | IAS | Lemma 5.5.2.1 | 462–463 | Use the opposite Yoneda embedding followed by the mapping-space functor represented by f. At a point the printed functor need not recover f. |
| [#3104](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3104) | IAS | Lemmas 5.5.4.3–4 | 474–475 | Require κ < τ in addition to the printed sharp-bound relation. At inaccessible equality the global colimit can be an equivalence although no small filtered restriction is. |

#### Chapter 6

##### Section 6.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3163](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3163) | IAS | Construction 6.2.2.9 | 580 | The final plus arrow is ρ!, left Kan extension along ρ, not π!. |
| [#3080](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3080) | IAS | Prop. 6.2.3.7(3) | 588 | Read F : X → Y. It takes an effective epimorphism in X to one in Y. |
| [#3143](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3143) | IAS | Remark 6.2.3.8 | 588 | The base change of X → T along S → T is X ×_T S → S. The other projection need not be an effective epimorphism. |

##### Section 6.5

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3085](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3085) | IAS | Lemma 6.5.2.3 | 666–667 | The conclusion is a C′-subcategory localization of the object C. Taking all objects as local would incorrectly force an equivalence. |

#### Chapter 7

##### Section 7.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3103](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3103) | IAS | Lemma 7.1.4.1(2) | 698 | Require the test subset to be nonempty. The empty test would force a greatest index, not just the least index in the hypothesis. |

##### Section 7.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3184](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3184) | IAS | Prop. 7.2.2.4(2) | 725 | The second product factor is U(S′), as in the displayed pair of restriction maps. |
| [#3013](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3013) | IAS | Lemma 7.2.4.12 | 744–745 | The stronger printed bound fails even on a point. The bound used in 7.2.4.13 is < m − k; the argument from strong connectivity applies to compact open U. |

##### Section 7.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#3130](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3130) | IAS | Lemma 7.3.5.1 and Thm. 7.3.5.2 | 777–778 | Reverse both displayed restriction squares: they start at the value on the union and end at the intersection. |

#### Appendix A

##### Section A.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2761](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761) | IAS | Example A.1.5.4 | 800 | Each stage map is a pushout of a member of S. It need not belong to S unless the class is closed under pushouts. |
| [#2965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965) | IAS; 2012 author PDF | Lemma A.1.5.11 | 806 (PDF 824); 805 (PDF 823) | Compactness is asserted for the descended root X′, not the arbitrary original root X. |

##### Section A.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2910](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2910) | IAS | Lemma A.2.6.9, observations (ii)–(iii) | 822–823 | The intermediate subset needs to be **good**. In (iii) the pushout gives the bottom horizontal leg, not the lower vertical leg. The statement is unchanged. |
| [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881) | IAS | Remark A.2.9.10 | 836–837 (PDF 854–855) | The incoming colimit computes the latching object. The dual outgoing limit computes the matching object. If nonidentity right endomorphisms are allowed, the incoming slice must exclude equal endpoints. |
| [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852) | IAS | Props. A.2.9.14, A.2.9.19 and Lemmas A.2.9.17, A.2.9.20 | 837–842 (PDF 855–860) | A one-object category with endomorphism monoid ℕ passes the printed degree condition. It can have an empty earlier-factorization nerve and a failed stage pushout; a fixed-point-free action also obstructs the asserted lifting axiom. Exclude nonidentity endomorphisms in the distinguished classes for the strict Reedy setting. [A.2.9.20](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=859) needs the right-sided condition; its induction claims a cofibration, not an equivalence. |

##### Section A.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938) | IAS | Prop. A.3.1.10 | 854–856 | The proposed correction reverses the displayed tensor comparison so its direction matches the hom-set computation used in the proof. |
| [#2949](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2949) | IAS | Lemma A.3.2.26 | 865–866 | A [Lean-checked counterexample in #2944](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869) shows that the fixed-object-function mapping-space corners need not be fibrant and the indicated vertical maps need not be fibrations. This does not refute A.3.2.24. Reviewed [Shared draft 857](https://github.com/higher-category-formalization/lean-formalizations/pull/857) checks the fixed-label ordinary diagonal for supplied batched relative cell complexes. Retracts and the full theorem remain separate. |
| [#2868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2868) | IAS | Prop. A.3.3.9 (proof) | 873–874 (PDF 891–892) | The claim stands. Use the retract of restriction functors constructed with left Kan extensions and Beck–Chevalley mates; a raw restriction along either retraction need not preserve projective cofibrations. |
| [#3109](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3109) | IAS | Remark A.3.5.8 | 894 | A cross-rank marked zero morphism in integer-module enrichment may belong to no lower chart. Strict gluing needs support for the marks. |
| [#3176](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3176) | IAS | Prop. A.3.5.10 | 895 | The displayed comparison and proof concern the localized category, not the original one. A one-rank walking arrow distinguishes them. |
| [#3093](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3093) | IAS | Def. A.3.6.5 | 899 | Read the unspecified strong cofibrancy of F′ as projective cofibrancy, matching the proof's two tensor diagrams. |
| [#3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091) | IAS | Prop. A.3.6.10 | 900 | The final Hom target in (ii) ⇒ (i) is [X] rather than the repeated [P]. |
| [#3100](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3100) | IAS | Lemma A.3.6.14 | 902 | The projection lands in Aᵒᵖ, so G must have source Aᵒᵖ for π*G and the right Kan extension to type-check. |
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
- **Conversion certificate** (#689) — `RzkCore/ConversionCertificate.lean`

### Lean–Rzk bridge

No report in this selection primarily concerns the bridge.

## Unclassified

No entries in this selection. Reports with an uncertain source or implementation target belong here until the issue identifies it.
