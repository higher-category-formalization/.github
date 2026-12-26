# How to review an HTT passage

[Dashboard](README.md) · [Book prompts and Lean links](BOOK.md) · [Fixed sample](sample.csv) · [New decisions](reviews.csv) · [Earlier evidence](prior.csv)

Choose a pending row. If possible, reconstruct the relevant definitions, hypotheses and conclusion from the cited edition before reading prior judgments. Record the source passage, maps, universe bounds and notion of equality. Note if you authored the item, contributed to the proof or saw an earlier review. This is an open pilot, with no claim of blinding.

### Two different questions

* **Book.** At the pinned revision, inspect the named declarations and the definitions they use. Try applying the result with exactly the printed assumptions. Record **matches** if the ledger entry covers that scope, **partial** for a valid restriction or missing direction, **mismatch** for an incompatible claim, or **inconclusive** if you cannot decide. For a definition, give an example that distinguishes plausible readings. Identify a correction to the source explicitly.
* **Findings.** Compare the reported discrepancy with the source. Record **supported**, **partial**, **disputed** or **inconclusive**. Cite the edition, printed page, issue and exact wording or formula reviewed. Record the issue version or date because reports can be edited. Check the frozen guide separately for transcription errors. Support for the discrepancy leaves the proposed repair and author acceptance open.

For a Findings row, reply to the linked public issue. For a Book row, link a relevant public HCF issue or PR, or [start a Hub discussion in an issue](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/new). A public comment shows your GitHub account. If you prefer private attribution, arrange a redacted public report with a maintainer first. Credit by GitHub handle in a separate list requires explicit permission for the stated work. A review of one passage never implies endorsement of HCF.

Suggested evidence to include in the public record

    Track, ID, edition and page
    Version and exact passage or declarations
    Independent reading and any prior involvement
    Hypotheses, conclusion, definitions and distinguishing example
    Verdict, limits, disputed points and possible corrections

### Updating the dashboard

A maintainer checks the public evidence and adds one row to [reviews.csv](reviews.csv) in a PR. Use the exact sample track and ID, a lowercase outcome above, and a public HCF issue or PR URL, preferably a permalink to the human finding. For Findings use the corresponding Hub issue. Preserve disagreements and prior outcomes in the discussion. A contested result can be marked inconclusive pending independent adjudication. Regenerate with `python3 scripts/audit.py --write`. Submit the CSV and dashboard together. CI verifies the draw and rendering. It cannot establish that someone read the source.

Earlier evidence in [prior.csv](prior.csv) predates sampling. It does not earn a fresh reading. Absence here says nothing about other reviews. Do not replace a hard, disputed, previously reviewed or unresolved sample item. Keep the sample and prior register unchanged for this round. In a new round, archive these files and publish new eligibility rules, revisions, seed and sample before collecting results.

### Reproduce the draw

The Book population consists of 1,153 proved and 59 reused ledger entries, including definitions. The Findings population consists of 145 HTT reports in the reading guide. Each unit is a ledger reference or a Hub issue number. Sort each population by the SHA-256 digest of the UTF-8 string `HCF-HTT-pilot-1|BOOK_SHA|GUIDE_SHA|TRACK|ID`, substituting the full commit IDs below and the case-sensitive track name. Keep the first 20 distinct entries per track. The script verifies both source files by checksum.

From the organization profile repository, with Git and a sibling Book checkout containing the revisions below, run

```sh
set -eu
tmp=$(mktemp -d)
git -C ../higher-topos-theory show bc5b14c375e2f96467bddb248483541777a63b6f:docs/ledger.csv > "$tmp/ledger.csv"
git show 3233defaa609ed4979554af04c6c60cc66719cc6:profile/finding/README.md > "$tmp/guide.md"
python3 scripts/audit.py --verify-sample "$tmp/ledger.csv" "$tmp/guide.md"
python3 -B -m unittest discover -s scripts
```

This reproducible pilot measures review effort and tests the rubric. It cannot rule out rare faults. Estimating the precision of AI reports would require provenance and a separate population including rejected and withdrawn reports. High-impact definitions also deserve targeted inspection outside these samples.

### Finding replies to review

Open the latest successful [review inbox run](https://github.com/higher-category-formalization/.github/actions/workflows/review-inbox.yml) for all nine Findings guides and the two fixed HTT samples. The inbox shows a separate human reading count for each guide. A comment already linked from **Checked by** is kept out of the new reply list. A second reading does not increase the number of reports checked. The summary highlights possible replies, disagreements and changes since a check was cited. Compare both versions before deciding whether a fresh reading would help. Some differences are corrections already made.

Reply on the listed issue using the [Findings prompt](../REVIEW.md#copy-a-review). For a Book sample you can include `HCFBookCheck` and the sample ID in a public HCF issue or PR conversation to help maintainers find it. This marker is optional. Keep the evidence link with the decision.

The read-only scan runs every twelve hours and on demand. The `review-inbox` artifact keeps links to other unrecorded replies for 30 days. Wording is only a search aid. Search indexing can lag. Check unmarked Book discussions and inline code reviews separately. A maintainer still verifies scope, records the outcome and checks permission for credit.
