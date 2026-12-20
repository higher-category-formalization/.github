# Findings by source and implementation

> **This is an index of reports, not a list of author-confirmed errata.**
> Neither inclusion nor issue closure establishes that a correction has been accepted.
> A Lean check is evidence for the exact test or counterexample it verifies.

[Source texts](#source-texts) · [Formalization and implementation](#formalization-and-implementation) · [Unclassified](#unclassified) · [Mathematical notes (PDF)](findings.pdf) · [Automatic issue index](../FINDINGS.md)

This reading guide groups reports by the passage or code they concern. A problem in a proof can leave the theorem intact. Some implementation tasks illustrate a limitation the author already describes. Follow the issue number for the argument or to suggest a correction. This guide can include relevant passages documented in implementation issues that do not match the automatic title and label rules.

## Source texts

### Jacob Lurie — Higher Topos Theory

**IAS** denotes the [April 2017 PDF](https://www.math.ias.edu/~lurie/papers/HTT.pdf). Pages refer to printed numbers unless marked PDF. **TeX** denotes the [fixed transcript at 38bec533](https://github.com/mjdonovan/HTT/tree/38bec533b6c3f80180a4d33425dd329e21602a67). Line numbers locate transcript reports where the printed wording remains uncertain.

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
| [#312](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312) | TeX | Prop. 2.1.2.5 | chap2sec1-leftfib.tex L281–296 | A discrete two-point example tests whether left fibrancy alone suffices for the relative comparison. |
| [#355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355) | IAS | Prop. 2.1.2.11 | 65 | A homotopy over the base can move the section. The lifting square needs it fixed throughout. [Lean example](#lean-htt-book) |

##### Section 2.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#1306](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1306) | IAS | Lemma 2.2.3.7 | 83 | The final face begins at n−i, so the retraction should use the fiber over n−i. |
| [#1289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289) | IAS | Cor. 2.2.3.14 | 86–87 | The lifting argument on p. 87 concerns a contravariant fibration. |
| [#1037](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1037) | TeX | 2.2.4.1 | chap2sec2-equivalence.tex L841 | Evaluating at x instead of y makes the target of f′ match the source of f″. |
| [#1499](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1499) | TeX | Lemma 2.2.5.2 | chap2sec2-equivalence.tex L1242 | In dimension two the cube inclusion is an endpoint of an interval. It fails a lift required of a trivial fibration. |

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
| [#1869](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1869) | PDF, date unspecified | Prop. 2.4.7.10 | 142 | Use D × C. The report also identifies a failure of the filtration for n ≥ 2. |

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

##### Section 4.4

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2390](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2390) | IAS | Lemma 4.4.2.1 (proof) | 295 (PDF 313) | In the right-square comparison, use the span on {y, z, y′} and a right anodyne inclusion. The pasting law is unchanged; its corrected form is implemented in `HigherToposTheory/Chapter4/PushoutPasting.lean`. |

#### Chapter 5

##### Section 5.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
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

#### Appendix A

##### Section A.1

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2761](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761) | IAS | Example A.1.5.4 | 800 | Each stage map is a pushout of a member of S. It need not belong to S unless the class is closed under pushouts. |
| [#2965](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2965) | IAS; 2012 author PDF | Lemma A.1.5.11 | 806 (PDF 824); 805 (PDF 823) | Compactness is asserted for the descended root X′, not the arbitrary original root X. |

##### Section A.2

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2910](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2910) | IAS | Lemma A.2.6.9, observation (ii) | 822–823 | The intermediate subset in the proof needs to be **good**, not just small. The lemma statement is unchanged in the proposed reading. |
| [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881) | IAS | Remark A.2.9.10 | 836–837 (PDF 854–855) | The incoming colimit computes the latching object. The dual outgoing limit computes the matching object. If nonidentity right endomorphisms are allowed, the incoming slice must exclude equal endpoints. |
| [#2852](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2852) | IAS | Prop. A.2.9.14, Lemma A.2.9.17, Prop. A.2.9.19 | 837–841 (PDF 855–859) | A one-object category with endomorphism monoid ℕ passes the printed degree condition. It can have an empty earlier-factorization nerve and a failed stage pushout; a fixed-point-free action also obstructs the asserted lifting axiom. Exclude nonidentity endomorphisms in the distinguished classes for the strict Reedy setting. |

##### Section A.3

| Issue | Edition | Passage | Page or lines | Report |
| --- | --- | --- | --- | --- |
| [#2938](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2938) | IAS | Prop. A.3.1.10 | 854–856 | The proposed correction reverses the displayed tensor comparison so its direction matches the hom-set computation used in the proof. |
| [#2949](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2949) | IAS | Lemma A.3.2.26 | 865–866 | A [Lean-checked counterexample in #2944](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2944#issuecomment-7884152869) shows that the fixed-object-function mapping-space corners need not be fibrant and the indicated vertical maps need not be fibrations. This does not refute A.3.2.24. Reviewed [Shared draft 857](https://github.com/higher-category-formalization/lean-formalizations/pull/857) checks the fixed-label ordinary diagonal for supplied batched relative cell complexes. Retracts and the full theorem remain separate. |
| [#2868](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2868) | IAS | Prop. A.3.3.9 (proof) | 873–874 (PDF 891–892) | The claim stands. Use the retract of restriction functors constructed with left Kan extensions and Beck–Chevalley mates; a raw restriction along either retraction need not preserve projective cofibrations. |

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
