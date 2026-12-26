# Check an HTT passage against Lean

[Pending Book readings](README.md#book) · [Review method](METHOD.md) · [Check a reported discrepancy instead](../REVIEW.md)

Choose one pending item from the [fixed sample](sample.csv). Use the printed pages of Jacob Lurie's *Higher Topos Theory*, IAS edition of 9 April 2017.

1. **Read the source first.** Write down the hypotheses, conclusion, maps, universe bounds and meaning of equality. For a definition, try an example that separates two plausible readings.
2. **Expand the item.** Compare your reading with the linked declaration, then check the whole ledger row. Follow the other names, definitions and notes for any remaining clauses. The prompt and first link are starting points only.
3. **Report the scope you checked.** Follow the [review method](METHOD.md#two-different-questions) to share a verdict or explain what remains unclear. A partial reading is useful. Leave the overall verdict open if you only checked one clause.

The links use [Book bc5b14c](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv). A.1.3.5 uses [Mathlib at the version in the Book manifest](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/lake-manifest.json#L5-L13). The order follows the original draw. These prompts are public and do not constitute a blinded study.

## Book sample

<details>
<summary><strong>Proposition 2.1.4.7 · IAS p. 69 · Covariant model structure</strong><br>Which three classes of maps does the proposition specify, and what assumptions does it make on the base?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/CovariantModelCategory.lean#L105) · [Ledger row and all 5 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L147)

</details>

<details>
<summary><strong>Corollary 4.4.2.4 · IAS p. 296 · Finite colimits</strong><br>Write out both implications. What does each require of the ambient category?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/FiniteColimits.lean#L2480) · [Ledger row and all 7 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L539)

</details>

<details>
<summary><strong>Definition 6.1.6.4 · IAS p. 567 · Relative compactness</strong><br>In a test square, which edge is fixed and which objects must be compact?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter6/RelativelyCompactFilteredApex.lean#L34) · [Ledger row and notes](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1068)

</details>

<details>
<summary><strong>Corollary 2.3.4.8 · IAS p. 108 · Functor categories</strong><br>What is quantified over the source, target and truncation level?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/NCategoryCharacterizations.lean#L364) · [Ledger row and all 2 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L221)

</details>

<details>
<summary><strong>Remark 6.1.2.3 · IAS p. 537 · Simplicial objects</strong><br>Identify the variance of the indexing category and the kind of comparison claimed.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter6/OrdinarySimplicialObjects.lean#L279) · [Ledger row and all 3 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1021)

</details>

<details>
<summary><strong>Remark 2.3.3.3 · IAS p. 102 · Inner fibrations</strong><br>Separate the assertions about the total space, minimality and equivalences. Which hypotheses enter each?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/MinimalInnerFibrations.lean#L1057) · [Ledger row and all 4 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L208)

</details>

<details>
<summary><strong>Corollary 7.2.4.16 · IAS p. 748 · Global sections</strong><br>How do dimension and connectivity determine the bound? Record any conditions on the space and the sheaf.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter7/HeytingVanishing.lean#L4047) · [Ledger row and notes](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1428)

</details>

<details>
<summary><strong>Remark 1.1.5.4 · IAS p. 22 · Simplicial thickening</strong><br>Trace the endpoints through an order-preserving map, including when the endpoints coincide.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter1/SimplicialNerve.lean#L84) · [Ledger row and all 2 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L31)

</details>

<details>
<summary><strong>Definition 3.1.0.1 · IAS p. 146 · Marked simplicial sets</strong><br>Which edges must be marked? Which maps qualify as morphisms? Check the two extreme markings.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter3/MarkedSimplicialSets.lean#L49) · [Ledger row and all 9 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L294)

</details>

<details>
<summary><strong>Example 2.3.4.2 · IAS p. 107 · Low truncation levels</strong><br>Test the empty simplicial set and a point separately at each stated level.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/NCategories.lean#L206) · [Ledger row and all 3 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L215)

</details>

<details>
<summary><strong>Corollary 2.3.2.5 · IAS p. 101 · Pullback of mapping objects</strong><br>Draw the comparison map. Which lifting properties are required in each case?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/InnerFibrationsJoyal.lean#L309) · [Ledger row and all 5 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L205)

</details>

<details>
<summary><strong>Remark 5.4.2.10 · IAS p. 426 · Change of accessibility cardinal</strong><br>Record the quantifiers on the two cardinals and the exact accessibility condition being tested.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/Examples/AccessibleCardinalRaising.lean#L306) · [Ledger row and all 4 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L795)

</details>

<details>
<summary><strong>Notation 3.2.1.1 · IAS p. 170 · Simplicial presheaves</strong><br>Track the direction of the action on a simplex. List the other constructions in the notation separately.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter3/MarkedCoherentStraightening.lean#L485) · [Ledger row and all 20 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L333)

</details>

<details>
<summary><strong>Corollary 2.1.2.10 · IAS p. 65 · Left fibrations</strong><br>Draw the endpoint comparison and identify the lifting tests in both directions.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/HomotopyExtensionLifting.lean#L53) · [Ledger row and notes](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L134)

</details>

<details>
<summary><strong>Definition A.1.3.5 · IAS p. 794 · Monoidal functors</strong><br>Draw the tensor and unit maps before translating the book's laxness conventions into library names.</summary>

[Lax](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/CategoryTheory/Monoidal/Functor.lean#L65) · [Oplax](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/CategoryTheory/Monoidal/Functor.lean#L250) · [Monoidal](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/CategoryTheory/Monoidal/Functor.lean#L387) · [Conversion](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/CategoryTheory/Monoidal/Functor.lean#L753) · [Transformation](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/CategoryTheory/Monoidal/Functor.lean#L984) · [Ledger row and all 5 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1522)

</details>

<details>
<summary><strong>Remark 2.0.0.6 · IAS p. 54 · Functorial factorizations</strong><br>List the pairs of map classes and the functoriality required of the choices.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/SimplicialFactorizations.lean#L157) · [Ledger row and notes](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L117)

</details>

<details>
<summary><strong>Remark 4.3.3.3 · IAS p. 286 · Left Kan extensions</strong><br>Identify the cylinder, its projection and the conditions on the factorization.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/LeftKanFactorizationCocartesian.lean#L724) · [Ledger row and all 2 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L527)

</details>

<details>
<summary><strong>Proposition 4.2.2.4 · IAS p. 244 · Parametrized undercategories</strong><br>Which fibration hypotheses belong to the parameter and to the map? How are Cartesian edges detected?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/ParametrizedFatUndercategoryCartesian.lean#L1019) · [Ledger row and notes](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L463)

</details>

<details>
<summary><strong>Lemma 5.4.7.6 · IAS p. 450 · Smallness of limits</strong><br>Separate the size of the indexing diagram from the size of each value and the bound on the limit.</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/KappaSmallLimitsOfSmallSpaces.lean#L344) · [Ledger row and notes](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L841)

</details>

<details>
<summary><strong>Proposition 5.2.1.3 · IAS p. 336 · Cartesian correspondences</strong><br>Track both endpoint fibers. What is the comparison between correspondences and in which direction does the functor go?</summary>

[Start in Lean](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/CartesianIntervalCorrespondence.lean#L776) · [Ledger row and all 3 names](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L621)

</details>

## Share a reading

Use an existing public HCF discussion about the item or [open a Hub issue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/new). A public comment displays your account. See [credit and privacy](../REVIEW.md#credit-and-privacy) before posting.

    Book · HTT reference and printed page · IAS, 9 April 2017
    My reading before consulting the ledger
    Book bc5b14c · declarations and definitions compared
    Clauses checked, assumptions, test case and remaining uncertainty
    Outcome under the review method (matches / partial / mismatch / inconclusive)
    Prior involvement or earlier reviews I saw
