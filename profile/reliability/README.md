# Transparency and reliability report

**HTT pilot · 24 December 2026** · [Definition map](DEFINITIONS.md) · [Reproduction and publication](RELEASE.md) · [Live progress](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean)

This snapshot covers the HTT Book, a proposed revision of the Findings guide and the initial review samples. The three have different denominators. The linked revisions make this report reproducible as the live pages change.

[What changed between 24 and 26 December?](CHANGES.md) Compare the Book ledgers entry by entry, including new counterexamples and revised evidence at unchanged status.

## What has been checked?

| Question | Evidence at the stated revision | Limit |
| --- | --- | --- |
| How much of the Book is covered? | [Book bc5b14c](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv) · **1,212 / 1,730** numbered entries (70.1%). 1,153 proved and 59 reused. | Includes definitions, examples and remarks. 471 planned and 47 refuted entries contribute zero. A refutation can concern a single clause. |
| How many reported discrepancies have supporting records? | [Findings guide proposal 26867bb](https://github.com/higher-category-formalization/.github/blob/26867bb9fe7a85a88c182656df4b2eed7171014d/profile/finding/README.md) · **37 / 146** HTT rows link at least one check. 6 link machine evidence, 3 independent checks and 32 human readings. | The categories overlap. An independent check may use AI. Evidence can cover only one part of a report. A missing link means the check is undocumented here. |
| What did the human readers confirm? | **32 / 146** rows record support for the reported discrepancy. None record a partial, disputed or inconclusive decision in this snapshot. | These cases were selected. They cannot estimate the precision of AI reports. This register excludes rejected reports and does not establish author acceptance. |
| How many fresh pilot decisions are recorded? | [Pilot d965545](https://github.com/higher-category-formalization/.github/blob/d965545e82affdf857f815c69eb23be8d0509217/profile/audit/README.md) · **0 / 20** Book and **0 / 20** Findings. Four sampled reports have prior evidence. | The earlier frozen guide contained 145 reports. One later report, [#4075](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4075), did not change the sample. |
| Which definitions received closer inspection? | [12 selected declarations](DEFINITIONS.md) · 3 have a dedicated AI-assisted reading in the linked Book pilot. | No human verdict for these definitions is claimed here. The 12 entries are a targeted selection. |
| What can the automated pilot detect? | [Book #1900](https://github.com/higher-category-formalization/higher-topos-theory/pull/1900) compares selected declarations and ledger transitions. [Python CI](https://github.com/higher-category-formalization/higher-topos-theory/actions/runs/51528467771) at 195bbc6 exercises seven public text edits. | A change notification does not determine mathematical correctness. No blinded accuracy estimate or fresh full Lean rebuild is reported here. |

## Corrections and disagreements

| Record | What changed | What remains outside the claim |
| --- | --- | --- |
| [HTT 2.4.1.8](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805#issuecomment-7892029952) | A source reader identified reversed substitutions in HCF's summary. [The guide patch](https://github.com/higher-category-formalization/.github/commit/f5faba9687cf60ef162fe7ec4f8ae86f9160ebc0) gives the simplex and the extension domain. | The issue concerns proof notation. The proposition was unchanged. |
| [#312](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/312), [#1037](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1037), [#1499](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1499) | Three discrepancies confined to a third-party transcription were excluded from the IAS list. | This is a record of three exclusions. The total number of discarded suggestions is unknown. |
| [Book pilot feedback](https://github.com/higher-category-formalization/higher-topos-theory/pull/1900#issuecomment-8023361400) | [195bbc6](https://github.com/higher-category-formalization/higher-topos-theory/commit/195bbc6d26210add7c545b3c7f768681be7fe8ca) tightens CSV headers and handles wrapped Lean names. | Text scanning can miss semantic changes and can flag harmless edits. |

No complete history of retractions, rejected suggestions or independent reviews of every Book declaration has been reconstructed. These rates remain unknown. To challenge an entry, reply on the linked issue with the source version, the exact claim and your reasoning, or [open a Hub issue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/new). Preserve the original evidence and link the dated correction.

## What to check next

Start with [the definition map](DEFINITIONS.md). For example, an available definition of presentability still has a planned entry at this revision. Check the accessibility comparison before counting that passage as covered. Independently, use the [review guide proposal](https://github.com/higher-category-formalization/.github/pull/22) to compare one report with the cited edition. Please include disagreements.

## Changes since the pilot

The [rolling comparison](https://github.com/higher-category-formalization/.github/blob/hcf-live-reliability/README.md) checks the Book revision selected by the Hub, the current Findings guide and fresh sample readings every six hours. The [workflow runs](https://github.com/higher-category-formalization/.github/actions/workflows/reliability-live.yml) include a CSV of changed entries for 30 days. Check the timestamp and revisions before citing a result. This dated report retains its original sources.
