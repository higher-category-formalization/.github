# HTT audit dashboard

[Choose an HTT passage](../REVIEW.md#choose-a-passage) · [Method](METHOD.md) · [Sample](sample.csv) · [New reviews](reviews.csv) · [Prior evidence](prior.csv) · [HTT guide](../finding/htt.md)

The **Book** sample asks whether the Lean declarations capture the cited passage. The **Findings** sample asks whether the source supports a reported discrepancy. Each row needs a fresh human reading for this pilot. Earlier checks are shown separately. The eligible counts refer to the [fixed editions used for sampling](METHOD.md#reproduce-the-draw). Later additions to the ledger and reading guide do not change the sample.

| Sample | Eligible | Selected | New readings | Pending | Prior records |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Book](#book) | 1,212 | 20 | 3 | 17 | 0 |
| [Findings](#findings) | 145 | 20 | 0 | 20 | 4 |

A reading can be inconclusive. Pending means no new decision is recorded. These counts measure review progress. Neither sample estimates the accuracy of all AI output.

### A discrepancy in our own summary

For [#1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805#issuecomment-7892029952), the issue body gives the intended simplex and cylinder terms. The frozen guide reverses the substitutions. See the [correction](https://github.com/higher-category-formalization/.github/commit/f5faba9687cf60ef162fe7ec4f8ae86f9160ebc0). Check the original report and the summary separately.

### Related checks

[The archived Book pilot](https://github.com/higher-category-formalization/higher-topos-theory/pull/1900) examines three definitions in the cofinality criterion and exercises seven text mutations. Its [CI run](https://github.com/higher-category-formalization/higher-topos-theory/actions/runs/51525003914) tests change detection. No blinded reviewer score is available.

## Book

Matches **3** · Partial **0** · Mismatch **0** · Inconclusive **0**

[Read a passage first, then open its Lean declarations](BOOK.md) · [Fixed ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv) · Rows marked proved or reused, including definitions.

| HTT | IAS edition, April 2017 | New reading | Prior evidence |
| --- | --- | --- | --- |
| [2.1.4.7](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L147) | Proposition p. 69 | Pending | — |
| [4.4.2.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L539) | Corollary p. 296 | Pending | — |
| [6.1.6.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1068) | Definition p. 567 | Pending | — |
| [2.3.4.8](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L221) | Corollary p. 108 | Pending | — |
| [6.1.2.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1021) | Remark p. 537 | Pending | — |
| [2.3.3.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L208) | Remark p. 102 | Pending | — |
| [7.2.4.16](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1428) | Corollary p. 748 | Pending | — |
| [1.1.5.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L31) | Remark p. 22 | [matches](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/764#issuecomment-8115411188) | — |
| [3.1.0.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L294) | Definition p. 146 | Pending | — |
| [2.3.4.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L215) | Example p. 107 | Pending | — |
| [2.3.2.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L205) | Corollary p. 101 | [matches](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1811#issuecomment-8214262835) | — |
| [5.4.2.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L795) | Remark p. 426 | Pending | — |
| [3.2.1.1](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L333) | Notation p. 170 | Pending | — |
| [2.1.2.10](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L134) | Corollary p. 65 | [matches](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/344#issuecomment-8209761509) | — |
| [A.1.3.5](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L1522) | Definition p. 794 | Pending | — |
| [2.0.0.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L117) | Remark p. 54 | Pending | — |
| [4.3.3.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L527) | Remark p. 286 | Pending | — |
| [4.2.2.4](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L463) | Proposition p. 244 | Pending | — |
| [5.4.7.6](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L841) | Lemma p. 450 | Pending | — |
| [5.2.1.3](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv?plain=1#L621) | Proposition p. 336 | Pending | — |

## Findings

Supported **0** · Partial **0** · Disputed **0** · Inconclusive **0**

[Fixed reading guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md) · Review the reported discrepancy in the cited edition. Issue discussions can change after selection.

| Hub report | Frozen summary | New reading | Prior evidence |
| --- | --- | --- | --- |
| [#3974](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3974) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L319) | Pending | — |
| [#1805](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L61) | Pending | [supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1805#issuecomment-7892029952) |
| [#3640](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3640) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L171) | Pending | — |
| [#3655](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3655) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L100) | Pending | — |
| [#3583](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3583) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L254) | Pending | — |
| [#3443](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3443) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L32) | Pending | — |
| [#2959](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L150) | Pending | [supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2959#issuecomment-7892039502) |
| [#3062](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3062) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L149) | Pending | — |
| [#2873](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2873) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L173) | Pending | — |
| [#3647](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3647) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L236) | Pending | — |
| [#3854](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3854) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L269) | Pending | — |
| [#3091](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3091) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L320) | Pending | — |
| [#2881](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2881) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L302) | Pending | — |
| [#2761](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L294) | Pending | [supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2761#issuecomment-7892042135) |
| [#3052](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3052) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L176) | Pending | — |
| [#3645](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3645) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L235) | Pending | — |
| [#3384](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3384) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L91) | Pending | — |
| [#1289](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L47) | Pending | [supported](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1289#issuecomment-7892027285) |
| [#3232](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3232) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L187) | Pending | — |
| [#3304](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/3304) | [Guide](https://github.com/higher-category-formalization/.github/blob/3233defaa609ed4979554af04c6c60cc66719cc6/profile/finding/README.md?plain=1#L248) | Pending | — |
