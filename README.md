# HTT reliability updates

Checked 30 Dec 2026, 16:48 UTC · [Hub 97c9015](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/97c90155384de6ebff1f11ed848fd902bb885404/okf/generated/progress.md) · [Book 02b83b6](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/docs/ledger.csv) · [Guide 9dc1449](https://github.com/higher-category-formalization/.github/blob/9dc14490d59b2269beea3fd429e500cbc18c693d/profile/finding/htt.md)

[24 December report](https://github.com/higher-category-formalization/.github/blob/9dc14490d59b2269beea3fd429e500cbc18c693d/profile/reliability/README.md) · [Latest runs and full change lists](https://github.com/higher-category-formalization/.github/actions/workflows/reliability-live.yml)

## Book

| Entries | Pilot | Current | Change |
| --- | ---: | ---: | ---: |
| **Covered** | 1,212 (70.1%) | 1,620 (93.6%) | +408 |
| Proved | 1,153 | 1,560 | +407 |
| Reused | 59 | 60 | +1 |
| Refuted | 47 | 66 | +19 |
| Excluded | 0 | 27 | +27 |
| Planned | 471 | 0 | -471 |
| Blocked | 0 | 5 | +5 |
| Deferred | 0 | 9 | +9 |
| External | 0 | 3 | +3 |

All 1,730 references remain in the denominator. Coverage counts proved and reused entries. Of 528 edited rows, 57 kept the same status. Notes or declaration lists can still change.

## Findings

[Pilot guide](https://github.com/higher-category-formalization/.github/blob/26867bb9fe7a85a88c182656df4b2eed7171014d/profile/finding/README.md) and current guide. Checks may overlap and cover only part of a report. Selected reviews cannot estimate accuracy.

| Reports | Pilot | Current | Change |
| --- | ---: | ---: | ---: |
| Reports | 146 | 205 | +59 |
| Any check | 37 | 57 | +20 |
| Machine | 6 | 19 | +13 |
| Independent | 3 | 19 | +16 |
| Human | 32 | 34 | +2 |
| Supported | 32 | 34 | +2 |
| Partial | 0 | 0 | +0 |
| Disputed | 0 | 0 | +0 |
| Inconclusive | 0 | 0 | +0 |

[Fresh readings of the fixed samples](https://github.com/higher-category-formalization/.github/blob/9dc14490d59b2269beea3fd429e500cbc18c693d/profile/audit/README.md) · Book 0/20 · Findings 0/20. Earlier evidence is separate.

## Selected definitions

Text compares the declaration and its indented lines, including explicit assumptions. A file edit may be unrelated. This comparison does not check ambient variables or imported dependencies or establish semantic equivalence.

| HTT | Selected declaration | Pilot → current | Text | Source file |
| --- | --- | --- | --- | --- |
| 1.1.2.4 | [`quasicategory_iff_innerHornFilling`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter1/Quasicategories.lean#L24-L35) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter1/Quasicategories.lean#L24-L35) | proved → proved | Unchanged | Unchanged |
| 1.1.5.14 | [`IsCategoricalEquivalence`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter1/GeometricEnrichedComparison.lean#L176-L177) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter1/GeometricEnrichedComparison.lean#L176-L177) | proved → proved | Unchanged | Unchanged |
| 1.2.13.4 | [`IsInfinityLimit`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter2/InfinityColimits.lean#L128-L130) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/InfinityColimits.lean#L128-L130) | proved → proved | Unchanged | Changed |
| 1.2.13.4 | [`IsInfinityColimit`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter2/InfinityColimits.lean#L121-L123) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/InfinityColimits.lean#L121-L123) | proved → proved | Unchanged | Changed |
| 2.0.0.3 | [`IsRightFibration`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter2/OneSidedFibrationDuality.lean#L31-L32) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/OneSidedFibrationDuality.lean#L31-L32) | proved → proved | Unchanged | Unchanged |
| 2.1.2.2 | [`simplicialUndercategoryProjection`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter2/UndercategoryLeftFibration.lean#L34-L37) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/UndercategoryLeftFibration.lean#L34-L37) | proved → proved | Unchanged | Unchanged |
| 2.4.2.1 | [`IsCartesianFibration`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter2/CartesianFibrations.lean#L209-L214) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter2/CartesianFibrations.lean#L209-L214) | reused → reused | Unchanged | Changed |
| 4.1.1.1 | [`IsCofinal`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter4/Cofinality.lean#L61-L63) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter4/Cofinality.lean#L61-L63) | reused → reused | Unchanged | Unchanged |
| 4.1.3.1 | [`IsWeaklyContractible`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter1/WeakContractibility.lean#L25-L26) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter1/WeakContractibility.lean#L25-L26) | reused → reused | Unchanged | Unchanged |
| 5.3.1.7 | [`IsKappaFiltered`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter5/Filtered.lean#L67-L70) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter5/Filtered.lean#L67-L70) | reused → reused | Unchanged | Unchanged |
| 5.5.0.1 | [`IsPresentableQuasicategory`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter6/SlicePresentability.lean#L83-L84) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter6/SlicePresentability.lean#L75-L76) | planned → proved | Unchanged | Changed |
| 6.1.0.4 | [`IsInfinityTopos`](https://github.com/higher-category-formalization/higher-topos-theory/blob/02b83b6a26d6e78d545f935fe19aea5cac65304f/HigherToposTheory/Chapter6/GeometricMorphismComposition.lean#L54-L59) · [pilot](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/HigherToposTheory/Chapter6/GeometricMorphismComposition.lean#L54-L59) | proved → proved | Unchanged | Unchanged |
