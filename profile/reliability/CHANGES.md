# What changed in HTT coverage?

**24–26 December 2026 · fixed comparison** · [Original pilot](README.md) · [All edited entries](changes.csv) · [Live progress](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean)

**309 more numbered entries count toward coverage.** Of the entries previously marked `planned`, 308 moved to `proved`, one to `reused` and eight to `refuted`. No other status transitions appear between these two snapshots. A counterexample can settle a question while adding zero to the coverage curve.

Compare the [24 Dec Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv) with the [26 Dec Book ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/docs/ledger.csv) used in [this Hub snapshot](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/de47bc6c01c0f0eca9736d0808015cdb0adc0423/okf/generated/progress.md#higher-topos-theory-in-lean). Both have the same numbered items, kinds, subsections and page references. Coverage counts `proved` and `reused` once each. The total includes partial work and refutations.

<!-- counts:start -->

| Book ledger | 24 Dec | 26 Dec | Net change |
| --- | ---: | ---: | ---: |
| **Covered** | **1,212 (70.1%)** | **1,521 (87.9%)** | **+309** |
| Proved | 1,153 | 1,461 | +308 |
| Reused | 59 | 60 | +1 |
| Refuted | 47 | 55 | +8 |
| Planned | 471 | 154 | -317 |
| Total | 1,730 | 1,730 | 0 |

Of 309 newly covered entries, 13 carry the book label **Theorem** and 25 carry **Definition**.

Of 437 edited entries, 317 changed status. The other 120 kept their status. Of those, 96 changed the declaration field and 24 changed only the notes.

<!-- counts:end -->

The [CSV](changes.csv) gives one row per edited entry. Look up its `ref` in each ledger for the full notes. A change to the declaration field can be as small as a rename. An unchanged field can point to Lean code that changed.

## Eight entries moved to refuted

Each link goes to a specific Lean statement in the later Book revision. The last column identifies the point to inspect. The [Book convention](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/README.md) requires a counterexample to at least one printed assertion. A corrected theorem can coexist with that counterexample.

| HTT reference | Kind | What to inspect in Lean |
| --- | --- | --- |
| 5.4.7.10 | Proposition | [Intersection of accessible subcategories](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter5/AccessibleSubcategoryNonRepleteRefutation.lean#L484). Compare the [positive result with closure under equivalence](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter5/AccessibleIntersections.lean#L1299-L1306). |
| 5.4.7.11 | Proposition | [The statement about locally coCartesian sections](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter5/LimitClosedSectionNonRepleteRefutation.lean#L601) without the closure assumption. |
| 7.2.4.15 | Corollary | [Pushforward along a continuous map](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/HeytingPushforwardCounterexample.lean#L3822) when the map need not be spectral. |
| A.2.9.23 | Remark | [Existence of the Reedy model structure](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/Examples/ReedyModelQuillenEquivalencesComplete.lean#L475) in the presence of nontrivial endomorphisms. |
| A.3.2.20 | Lemma | [Transfer of excellence](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter3/EnrichedModel/ExcellentTransfer.lean#L407-L413) when the first four axioms hold. |
| A.3.5.8 | Remark | [Colimit comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter3/EnrichedModel/FilteredLocalizationCrossRank.lean#L838) for a marked arrow crossing filtration ranks. |
| A.3.5.10 | Proposition | [Homotopy colimit comparison](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter3/EnrichedModel/FilteredHomotopyColimitCrossRank.lean#L1192) for the localized target in the same construction. |
| A.3.6.7 | Remark | [Preservation of homotopy colimits by multiplication](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter1/HomotopyColimitMultiplicationCounterexample.lean#L278) across a Quillen equivalence. |

## What the graph misses

- **Evidence can improve at the same status.** Lemma 7.1.5.2 was marked `refuted` in both ledgers. Its previously empty declaration field now points to [a mapping space that fails the Kan condition](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/BaseChangeRealization.lean#L1526-L1535).
- **A definition can exist while coverage remains open.** At this pin, the [Book headline check](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/tools/check_ledger_drift.py#L54-L59) flags one entry. [Definition 7.3.4.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/LeftExactLocalizationFilteredColimits.lean#L313-L319) has Lean code. Its [ledger notes](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/docs/ledger.csv?plain=1#L1477) leave the comparison in arbitrary ambient universes open. The row stays `planned` and contributes zero to coverage.
- **Read the hypotheses.** Remark 6.5.1.15 is unchanged in both ledgers. Its declaration field names [a result for integer degrees](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/InfinityToposTruncationConnectivity.lean#L156-L170). The notes point separately to [a counterexample at infinity](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/Examples/InfinityConnectiveLocalizations.lean#L30-L47). Counting declarations alone would miss the distinction.

This comparison checks ledger data at two endpoints. It makes no claim about intervening commits, a fresh Lean build, independent source review or author acceptance of a correction. [Human audit samples](../audit/README.md) and [Findings](../FINDINGS.md) have their own populations.

## Reproduce the comparison

From this repository, use Python 3.10+ and two unmodified CSV files. The [script](../../scripts/coverage_changes.py) checks both SHA-256 digests before comparing entries by reference. The command below verifies the generated counts and CSV without writing to the checkout. The explanations and Lean links above are editorial.

```sh
set -eu
tmp=$(mktemp -d)
book=https://raw.githubusercontent.com/higher-category-formalization/higher-topos-theory
curl -fsSL --retry 3 "$book/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv" -o "$tmp/24.csv"
curl -fsSL --retry 3 "$book/49aa15618acb953ee3f1f2df92f300e5260f7d8f/docs/ledger.csv" -o "$tmp/26.csv"
python3 scripts/coverage_changes.py --check "$tmp/24.csv" "$tmp/26.csv"
```
