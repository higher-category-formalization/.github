# HTT definitions and selected dependencies

[Report](README.md) · [Book ledger at bc5b14c](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv) · [Three-definition pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/195bbc6d26210add7c545b3c7f768681be7fe8ca/docs/statement-fidelity.md)

The **ledger** column concerns the numbered passage. **Inspection** records the scope of the dedicated AI-assisted pilot. None of the twelve rows carries a human audit verdict here. A dash means this register contains no dedicated inspection for that row.

**Other files** counts other Book Lean files containing the short name as a word, including comments and namesakes. Implicit uses may be missed. Use this to find places to look. The arrows below follow selected source references, independently of these counts.

| HTT | Book declaration | Ledger | Other files | Inspection | Question |
| --- | --- | --- | ---: | --- | --- |
| 1.1.2.4 | [`quasicategory_iff_innerHornFilling`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter1/Quasicategories.lean#L24) | proved | 0 | — | Are precisely the inner horns quantified over? This row locates the comparison theorem. |
| 1.1.5.14 | [`IsCategoricalEquivalence`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter1/GeometricEnrichedComparison.lean#L176) | proved | 298 | — | Which homotopy enrichment and notion of equivalence are used? |
| 1.2.13.4 | [`IsInfinityLimit`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/InfinityColimits.lean#L128) | proved | 63 | — | Is the vertex final in the overcategory of the diagram? |
| 1.2.13.4 | [`IsInfinityColimit`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/InfinityColimits.lean#L121) | proved | 115 | — | Is the vertex initial in the undercategory of the diagram? |
| 2.0.0.3 | [`IsRightFibration`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/OneSidedFibrationDuality.lean#L31) | proved | 94 | — | Which outer horn is included? |
| 2.1.2.2 | [`simplicialUndercategoryProjection`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/UndercategoryLeftFibration.lean#L34) | proved | 174 | [AI reading](https://github.com/higher-category-formalization/higher-topos-theory/blob/195bbc6d26210add7c545b3c7f768681be7fe8ca/docs/statement-fidelity.md) | Which join factor does the projection retain? |
| 2.4.2.1 | [`IsCartesianFibration`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/CartesianFibrations.lean#L209) | reused | 256 | — | Is the target vertex fixed in the lift? |
| 4.1.1.1 | [`IsCofinal`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/Cofinality.lean#L61) | reused | 130 | [AI reading](https://github.com/higher-category-formalization/higher-topos-theory/blob/195bbc6d26210add7c545b3c7f768681be7fe8ca/docs/statement-fidelity.md) | Does the quantifier cover every right fibration in the stated universe? |
| 4.1.3.1 | [`IsWeaklyContractible`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter1/WeakContractibility.lean#L25) | reused | 139 | [AI reading](https://github.com/higher-category-formalization/higher-topos-theory/blob/195bbc6d26210add7c545b3c7f768681be7fe8ca/docs/statement-fidelity.md) | Is a Kan hypothesis imposed on the input? This row locates a use of the definition. |
| 5.3.1.7 | [`IsKappaFiltered`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/Filtered.lean#L67) | reused | 124 | — | How is the cardinal bound on nondegenerate simplices represented? |
| 5.5.0.1 | [`IsPresentableQuasicategory`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter6/SlicePresentability.lean#L75) | planned | 23 | — | What is still needed to identify the accessibility condition? |
| 6.1.0.4 | [`IsInfinityTopos`](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter6/GeometricMorphismComposition.lean#L54) | proved | 88 | — | In which universe is the indexing category small? Which composite preserves colimits? |

## Selected paths through the Book

Read each arrow from a prerequisite to a use. These paths omit other premises. The lower two paths show why an error in the printed Kan claim does not invalidate the separate weak contractibility theorem.

```mermaid
flowchart TD
    IsCofinal["Cofinality"]
    IsRightFibration --> IsCofinal
    isCofinal_iff_isWeaklyContractible_pullback["4.1.3.1 · Theorem A"]
    IsCofinal --> isCofinal_iff_isWeaklyContractible_pullback
    simplicialUndercategoryProjection --> isCofinal_iff_isWeaklyContractible_pullback
    IsWeaklyContractible --> isCofinal_iff_isWeaklyContractible_pullback
    isKappaFiltered_of_isCofinal_functorDiagonal["Diagonal implies filtered"]
    isCofinal_iff_isWeaklyContractible_pullback --> isKappaFiltered_of_isCofinal_functorDiagonal
    isCofinal_functorDiagonal_of_isKappaFiltered["Filtered implies diagonal cofinal"]
    isCofinal_iff_isWeaklyContractible_pullback --> isCofinal_functorDiagonal_of_isKappaFiltered
    isKappaFiltered_iff_isCofinal_functorDiagonal["5.3.1.22 · Equivalence"]
    isKappaFiltered_of_isCofinal_functorDiagonal --> isKappaFiltered_iff_isCofinal_functorDiagonal
    isCofinal_functorDiagonal_of_isKappaFiltered --> isKappaFiltered_iff_isCofinal_functorDiagonal
    isWeaklyContractible_initialFiber_of_isCartesianFibration["5.3.2.6 · Weak contractibility"]
    IsCartesianFibration --> isWeaklyContractible_initialFiber_of_isCartesianFibration
    IsKappaFiltered --> isWeaklyContractible_initialFiber_of_isCartesianFibration
    IsWeaklyContractible --> isWeaklyContractible_initialFiber_of_isCartesianFibration
    exists_isKappaFiltered_isCartesianFibration_initialFiber_not_kanComplex["5.3.2.6 · Non-Kan example"]
    IsCartesianFibration --> exists_isKappaFiltered_isCartesianFibration_initialFiber_not_kanComplex
    IsKappaFiltered --> exists_isKappaFiltered_isCartesianFibration_initialFiber_not_kanComplex
```

### Inspect the sources

- [Cofinality](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/Cofinality.lean#L61-L63)
- [4.1.3.1 · Theorem A](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/QuillenTheoremA.lean#L103-L106)
- [Diagonal implies filtered](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L388-L396)
- [Filtered implies diagonal cofinal](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L543-L550)
- [5.3.1.22 · Equivalence](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/DiagonalCofinal.lean#L555-L560)
- [5.3.2.6 · Weak contractibility](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/FilteredInitialFiber.lean#L190-L195)
- [5.3.2.6 · Non-Kan example](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/FilteredInitialFiber.lean#L236-L241)

For 5.3.1.22 the two implications invoke opposite directions of Theorem A. The final equivalence depends on them indirectly and retains the regular cardinal and diagram size hypotheses. For 5.3.2.6 compare the assumptions and the actual fiber in the two statements before drawing conclusions about a particular application.
